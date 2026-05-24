#!/usr/bin/env python3
"""
Ocean Colour Processor: Convert Copernicus CHL/SPM NetCDF to:
  1. Colored point cloud JS for Three.js globe
  2. GeoJSON for web overlay  
  3. PNG image for static reports
"""
import sys, os, json, math, struct, logging
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).parent.parent.parent
DATA_DIR = ROOT / "data" / "ocean_colour"
OUTPUT_DIR = ROOT / "ocean-claw" / "outputs" / "ocean_colour"
LOG_DIR = ROOT / "ocean-claw" / "logs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger("oc-processor")

# Copernicus-style SPM color ramp (brown-to-beige, for sediment plumes)
SPM_COLORS = [
    (0.0, (0x1a, 0x3b, 0x5c)),   # Clear water - deep blue
    (0.2, (0x2c, 0x5f, 0x7a)),   
    (0.4, (0x4a, 0x7c, 0x6f)),   
    (0.6, (0x8b, 0xa3, 0x5b)),   
    (0.8, (0xc9, 0xb5, 0x3b)),   # Moderate sediment - yellow-brown
    (1.0, (0xf5, 0xf5, 0xf5)),   # High sediment - white/beige
]

# Chlorophyll color ramp (blue-green-yellow-red)
CHL_COLORS = [
    (0.0,  (0x08, 0x30, 0x6b)),  # Low - dark blue
    (0.2,  (0x23, 0x8b, 0x45)),  # 
    (0.4,  (0x41, 0xab, 0x5d)),  # 
    (0.6,  (0xfe, 0xd9, 0x76)),  # 
    (0.8,  (0xfd, 0x8d, 0x3c)),  # 
    (1.0,  (0x80, 0x00, 0x26)),  # High bloom - dark red
]

# Turbidity color ramp (FNU)
TUR_COLORS = [
    (0,   (0x08, 0x40, 0x81)),  # Clear
    (2,   (0x2c, 0x7f, 0xb8)),  # Low
    (5,   (0x41, 0xb7, 0xc4)),  # Moderate
    (10,  (0x7f, 0xcd, 0xbb)),  # High
    (20,  (0xfd, 0xd4, 0x9e)),  # Very high
    (50,  (0xe3, 0x4a, 0x33)),  # Extreme
]


def interpolate_color(value, vmin, vmax, colors):
    """Map value in [vmin, vmax] to interpolated RGB from color ramp."""
    if value <= vmin:
        return colors[0][1]
    if value >= vmax:
        return colors[-1][1]
    
    norm = (value - vmin) / (vmax - vmin)
    
    for i in range(len(colors) - 1):
        if colors[i][0] <= norm <= colors[i+1][0]:
            t = (norm - colors[i][0]) / (colors[i+1][0] - colors[i][0])
            r = int(colors[i][1][0] + t * (colors[i+1][1][0] - colors[i][1][0]))
            g = int(colors[i][1][1] + t * (colors[i+1][1][1] - colors[i][1][1]))
            b = int(colors[i][1][2] + t * (colors[i+1][1][2] - colors[i][1][2]))
            return (r, g, b)
    
    return colors[-1][1]


def color_to_hex(r, g, b):
    return f"#{r:02x}{g:02x}{b:02x}"


def sample_grid_for_globe(nc_path, variable, sample_step=4):
    """
    Sample raster data at regular intervals for Three.js point cloud.
    Returns list of {lat, lon, value, r, g, b} dicts.
    """
    import xarray as xr
    import numpy as np
    
    ds = xr.open_dataset(nc_path)
    da = ds[variable]
    
    # Get coordinates
    lats = da.latitude.values if 'latitude' in da.dims else da.lat.values
    lons = da.longitude.values if 'longitude' in da.dims else da.lon.values
    data = da.values.squeeze()
    
    # Determine appropriate value range for color mapping
    valid = data[~np.isnan(data)]
    if len(valid) == 0:
        log.warning("No valid data in file")
        return []
    
    vmin = float(np.percentile(valid, 2))
    vmax = float(np.percentile(valid, 98))
    
    color_ramp = SPM_COLORS if variable == 'SPM' else CHL_COLORS
    unit_str = "g/m3" if variable == 'SPM' else "mg/m3"
    
    log.info(f"{variable}: {len(valid)} valid pixels, range [{valid.min():.4f}, {valid.max():.4f}] {unit_str}")
    log.info(f"Color mapping: vmin={vmin:.4f}, vmax={vmax:.4f}")
    
    points = []
    for i in range(0, len(lats), sample_step):
        for j in range(0, len(lons), sample_step):
            val = data[i, j] if data.ndim == 2 else data[0, i, j]
            if np.isnan(val):
                continue
            
            r, g, b = interpolate_color(val, vmin, vmax, color_ramp)
            
            # Filter to SA coastal focus area
            # Only include points near coast or with significant values
            if val > vmin * 1.5 or (14 <= float(lons[j]) <= 34 and -36 <= float(lats[i]) <= -26):
                points.append({
                    "lat": round(float(lats[i]), 3),
                    "lon": round(float(lons[j]), 3),
                    "val": round(float(val), 4),
                    "r": r, "g": g, "b": b,
                })
    
    log.info(f"Generated {len(points)} points for globe visualization")
    return points, vmin, vmax, unit_str


def create_globe_js_embed(points, vmin, vmax, unit, variable_name):
    """Generate the JS code to embed ocean colour points on the Three.js globe."""
    js_points = json.dumps(points)
    
    js_code = f"""
    // === OCEAN COLOUR LAYER (added by Ocean-Claw) ===
    const oceanColourData = {js_points};
    var oceanColourGroup = new THREE.Group();
    var oceanColourVisible = true;
    
    function buildOceanColourLayer() {{
        oceanColourData.forEach(function(pt) {{
            var phi = (90 - pt.lat) * Math.PI / 180;
            var theta = pt.lon * Math.PI / 180;
            var r = 1.01;  // slightly above globe surface
            var x = r * Math.sin(phi) * Math.cos(theta);
            var y = r * Math.cos(phi);
            var z = r * Math.sin(phi) * Math.sin(theta);
            
            var color = new THREE.Color(pt.r/255, pt.g/255, pt.b/255);
            var geom = new THREE.SphereGeometry(0.008, 4, 4);
            var mat = new THREE.MeshBasicMaterial({{ color: color, transparent: true, opacity: 0.7 }});
            var mesh = new THREE.Mesh(geom, mat);
            mesh.position.set(x, y, z);
            mesh.userData = {{ lat: pt.lat, lon: pt.lon, val: pt.val }};
            oceanColourGroup.add(mesh);
        }});
        scene.add(oceanColourGroup);
    }}
    buildOceanColourLayer();
    
    function toggleOceanColour() {{
        oceanColourVisible = !oceanColourVisible;
        oceanColourGroup.visible = oceanColourVisible;
        var btn = document.getElementById('oc-toggle');
        if (btn) btn.textContent = (oceanColourVisible ? 'Hide' : 'Show') + ' Ocean Colour';
    }}
    """
    return js_code


def create_ocean_colour_badge(variable_name, stats):
    """Generate a small HTML badge showing ocean colour data."""
    mean_val = stats.get("mean", 0)
    max_val = stats.get("max", 0)
    unit = stats.get("units", "g/m3")
    
    return f'''
    <div id="oc-badge" style="position:fixed;bottom:60px;right:10px;z-index:1000;
                background:rgba(0,0,0,0.85);padding:6px 10px;border-radius:6px;
                font-size:9px;color:#88ff88;font-family:monospace;
                border-right:2px solid #f5f5f5;display:none;">
        🌊 OCEAN COLOUR<br>
        {variable_name}: {mean_val:.2f} {unit} (max: {max_val:.2f})<br>
        Updated: {datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")} UTC
    </div>
    '''


def inject_into_portfolio(html_path, js_code, badge_html):
    """Inject ocean colour layer JS and badge into portfolio HTML."""
    html = open(html_path, encoding='utf-8').read()
    
    # Add JS before the animate() function
    js_marker = "function animate()"
    if js_marker in html and "oceanColourGroup" not in html:
        html = html.replace(js_marker, js_code + "\n        " + js_marker)
        log.info(f"  Injected JS into {html_path.name}")
    
    # Add toggle button HTML before </body>
    toggle_btn = '''
    <button id="oc-toggle" onclick="toggleOceanColour()"
            style="position:fixed;bottom:10px;left:10px;z-index:1000;
                   background:rgba(0,0,0,0.85);color:#88ff88;border:1px solid #44ff44;
                   padding:6px 12px;border-radius:6px;cursor:pointer;
                   font-family:monospace;font-size:10px;">
        Show Ocean Colour
    </button>'''
    
    if '</body>' in html and 'oc-toggle' not in html:
        html = html.replace('</body>', toggle_btn + badge_html + '\n</body>')
        log.info(f"  Injected toggle button into {html_path.name}")
    
    open(html_path, 'w', encoding='utf-8').write(html)


def main():
    log.info("=" * 50)
    log.info("OCEAN COLOUR PROCESSOR")
    log.info("=" * 50)
    
    nc_files = {
        "SPM": DATA_DIR / "spm_2026-02-15.nc",
        "CHL": DATA_DIR / "chl_2026-05-19.nc",
    }
    
    all_js_parts = []
    all_badges = []
    
    for var_name, nc_path in nc_files.items():
        if not nc_path.exists():
            log.warning(f"{var_name} file not found: {nc_path}")
            continue
        
        log.info(f"Processing {var_name} from {nc_path}")
        points, vmin, vmax, unit = sample_grid_for_globe(nc_path, var_name, sample_step=5)
        
        if not points:
            log.warning(f"No valid points for {var_name}")
            continue
        
        # Save as GeoJSON
        gj = {
            "type": "FeatureCollection",
            "features": [{
                "type": "Feature",
                "geometry": {"type": "Point", "coordinates": [p["lon"], p["lat"]]},
                "properties": {"value": p["val"], "color": f"rgb({p['r']},{p['g']},{p['b']})"}
            } for p in points]
        }
        gj_path = OUTPUT_DIR / f"{var_name.lower()}_points.geojson"
        with open(gj_path, "w") as f:
            json.dump(gj, f)
        log.info(f"GeoJSON: {gj_path}")
        
        # Generate statistics
        values = [p["val"] for p in points]
        stats = {
            "mean": sum(values) / len(values),
            "max": max(values),
            "min": min(values),
            "count": len(values),
            "units": unit,
            "variable": var_name,
        }
        
        # Generate JS for Three.js - compact flat array format
        var_key = var_name.lower()
        # Compact format: [lat, lon, val, r, g, b] flat array
        flat = []
        for p in points:
            flat.extend([p["lat"], p["lon"], p["val"], p["r"], p["g"], p["b"]])
        js_data = json.dumps(flat)
        layer_js = f"""
    // OCEAN COLOUR: {var_name}
    var od_{var_key} = {js_data};
    if (typeof ocLayers === 'undefined') var ocLayers = [];
    var og_{var_key} = new THREE.Group();
    for (var i=0;i<od_{var_key}.length;i+=6){{
        var lat=od_{var_key}[i],lon=od_{var_key}[i+1];/*,val=od_{var_key}[i+2]*/
        var r_=od_{var_key}[i+3]/255,g_=od_{var_key}[i+4]/255,b_=od_{var_key}[i+5]/255;
        var phi=(90-lat)*Math.PI/180,theta=(lon+180)*Math.PI/180;
        var x=-Math.sin(phi)*Math.cos(theta),y=Math.cos(phi),z=Math.sin(phi)*Math.sin(theta);
        var m=new THREE.Mesh(
            new THREE.SphereGeometry(0.005,4,4),
            new THREE.MeshBasicMaterial({{color:new THREE.Color(r_,g_,b_),transparent:true,opacity:0.55}})
        );
        m.position.set(x,y,z);
        og_{var_key}.add(m);
    }}
    og_{var_key}.visible=false;scene.add(og_{var_key});ocLayers.push({{group:og_{var_key}}});
"""
        all_js_parts.append(layer_js)
        
        # Create badge
        badge = create_ocean_colour_badge(var_name, stats)
        all_badges.append(badge)
    
    if not all_js_parts:
        log.warning("No ocean colour data to inject")
        return
    
    # Combined toggle function
    toggle_js = """
    var ocVisible = false;
    function toggleOceanColour() {
        ocVisible = !ocVisible;
        for (var i = 0; i < ocLayers.length; i++) {
            ocLayers[i].group.visible = ocVisible;
        }
        var btn = document.getElementById('oc-toggle');
        if (btn) btn.textContent = (ocVisible ? 'Hide' : 'Show') + ' Ocean Colour';
        var badge = document.getElementById('oc-badge');
        if (badge) badge.style.display = ocVisible ? 'block' : 'none';
    }
"""
    all_js_parts.append(toggle_js)
    
    # Combined toggle button and badges
    toggle_btn = '''
    <button id="oc-toggle" onclick="toggleOceanColour()"
            style="position:fixed;bottom:10px;left:10px;z-index:1000;
                   background:rgba(0,0,0,0.85);color:#f5d76e;border:1px solid #f5d76e;
                   padding:6px 12px;border-radius:6px;cursor:pointer;
                   font-family:monospace;font-size:10px;">
        Show Ocean Colour
    </button>'''
    
    combined_badges = '\n'.join(all_badges)
    
    js_code = '\n'.join(all_js_parts)
    
    # Inject into all portfolios
    for pf_name in ["green_ocean_complete.html", "blue_ocean_complete.html", "white_ocean_complete.html"]:
        pf_path = ROOT / pf_name
        if not pf_path.exists():
            continue
        
        html = open(pf_path, encoding='utf-8').read()
        
        # Remove old injection if present - force re-inject by removing old code
        if "ocLayers" in html:
            log.info(f"  Removing old ocean colour layer from {pf_name}")
            # Remove everything from "// OCEAN COLOUR:" through "function toggleOceanColour() { ... }"
            import re as _re
            html = _re.sub(
                r'// OCEAN COLOUR:.*?function toggleOceanColour\(\) \{.*?\n    \}',
                '',
                html,
                flags=_re.DOTALL
            )
            # Remove any leftover oc-related code
            html = _re.sub(r'\n\s*var ocVisible = (false|true);', '', html)
            # Remove the toggle button + badge block
            html = _re.sub(
                r'<button id="oc-toggle".*?</button>',
                '',
                html,
                flags=_re.DOTALL
            )
            html = _re.sub(r'<div id="oc-badge".*?</div>', '', html, flags=_re.DOTALL)
            log.info(f"  Removed old ocean colour, re-injecting fresh")
        
        # Inject JS before the animate() function
        js_marker = "function animate()"
        if js_marker in html:
            html = html.replace(js_marker, js_code + "\n        " + js_marker)
        
        # Inject toggle button + badges before </body>
        if '</body>' in html:
            html = html.replace('</body>', toggle_btn + combined_badges + '\n</body>')
        
        open(pf_path, 'w', encoding='utf-8').write(html)
        log.info(f"  Injected into {pf_name}")
    
    log.info("Done")


if __name__ == "__main__":
    main()
