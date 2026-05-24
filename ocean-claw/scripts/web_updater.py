#!/usr/bin/env python3
"""
Ocean-Claw: Web Dashboard Updater
Generates interactive Folium map with Copernicus data overlays.
"""

import sys, os, json, logging
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger("ocaw-web")

ROOT = Path(__file__).parent.parent.parent
OUTPUTS = ROOT / "ocean-claw" / "outputs"

TODAY = datetime.utcnow().strftime("%Y-%m-%d")


def load_summary():
    sp = ROOT / "copernicus_data_summary.json"
    if sp.exists():
        return json.loads(sp.read_text(encoding="utf-8"))
    return {}


def load_gpkg_as_geojson(gpkg_path, layer=None):
    """Load GeoPackage layer as GeoJSON dict using GDAL."""
    import subprocess, json as j

    gj_path = gpkg_path.with_suffix(".geojson")
    cmd = ["ogr2ogr", "-f", "GeoJSON", str(gj_path), str(gpkg_path)]
    if layer:
        cmd += [layer]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if r.returncode == 0 and gj_path.exists():
            with open(gj_path) as f:
                return j.load(f)
    except Exception as e:
        log.warning(f"GeoJSON conversion failed: {e}")
    return None


def build_folium_map(summary, hab_risk=None):
    """Build interactive Folium map with all data layers."""
    try:
        import folium
        from folium.plugins import MarkerCluster
    except ImportError:
        log.error("folium not installed")
        return None

    m = folium.Map(
        location=[-30.5, 25.0],
        zoom_start=5,
        tiles="https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png",
        attr="&copy; OpenStreetMap &copy; CARTO",
        control_scale=True,
    )

    sst_data = summary.get("sst", {})
    wind_data = summary.get("wind", {})
    nut_data = summary.get("nutrients", {})

    info_html = f"""
    <div style="position:fixed;top:10px;right:10px;z-index:9999;background:rgba(0,0,0,0.85);
                color:#44ff44;padding:12px;border-radius:8px;font-family:monospace;font-size:11px;
                border-right:3px solid #44ff44;max-width:260px;">
        <b>OICASA Ocean Intelligence</b><br>
        <hr style="border-color:#44ff4455">
        Updated: {TODAY}<br><br>
        <b>SST</b>: {sst_data.get("avg_sst","?")}C ({sst_data.get("min_sst","?")}-{sst_data.get("max_sst","?")}C)<br>
        <b>Wind</b>: {wind_data.get("wind_speed","?")} m/s<br>
        <b>Nitrate</b>: {nut_data.get("avg_nitrate","?")} umol/L<br>
        <hr style="border-color:#44ff4455">
        Status: {"LIVE" if sst_data.get("status")=="success" else "SIMULATED"}<br>
        {"⚠️ HAB ALERT" if hab_risk and hab_risk.get("alert") else ""}
    </div>
    """
    m.get_root().html.add_child(folium.Element(info_html))

    sst_gpkg = OUTPUTS / "sst" / f"sst_{TODAY}.gpkg"
    wind_gpkg = OUTPUTS / "wind" / f"wind_{TODAY}.gpkg"
    nut_gpkg = OUTPUTS / "nutrients" / f"nutrients_{TODAY}.gpkg"

    for gpkg, name, color, field in [
        (sst_gpkg, "SST", "orange", "thetao"),
        (wind_gpkg, "Wind", "blue", "wind_speed"),
        (nut_gpkg, "Nutrients", "green", "no3"),
    ]:
        if gpkg.exists():
            gj = load_gpkg_as_geojson(gpkg)
            if gj:
                fg = folium.FeatureGroup(name=name, show=(name == "SST"))
                folium.GeoJson(gj, name=name).add_to(fg)
                fg.add_to(m)

    fg_stations = folium.FeatureGroup(name="Coastal Stations", show=True)
    coastal = [
        {"name": "Cape Town", "lat": -33.9, "lon": 18.4, "sst": 14.5, "nitrate": 18.5},
        {"name": "Saldanha Bay", "lat": -33.0, "lon": 17.95, "sst": 13.0, "nitrate": 22.3},
        {"name": "Gansbaai", "lat": -34.58, "lon": 19.33, "sst": 15.0, "nitrate": 24.5},
        {"name": "Durban", "lat": -29.86, "lon": 31.03, "sst": 24.0, "nitrate": 5.2},
        {"name": "Port Elizabeth", "lat": -33.96, "lon": 25.64, "sst": 20.0, "nitrate": 6.8},
        {"name": "Richards Bay", "lat": -28.80, "lon": 32.08, "sst": 25.0, "nitrate": 4.8},
    ]
    for s in coastal:
        folium.CircleMarker(
            location=[s["lat"], s["lon"]],
            radius=8,
            color="#44ff44",
            fill=True,
            fillOpacity=0.6,
            popup=f"<b>{s['name']}</b><br>SST: {s['sst']}C<br>Nitrate: {s['nitrate']} umol/L",
        ).add_to(fg_stations)
    fg_stations.add_to(m)

    if hab_risk:
        fg_hab = folium.FeatureGroup(name="HAB Risk", show=False)
        for zone in hab_risk.get("zones", []):
            r = zone["risk"]
            color = "#44ff44" if r < 40 else "#ffaa00" if r < 80 else "#ff4444"
            folium.CircleMarker(
                location=[zone["lat"], zone["lon"]],
                radius=10,
                color=color,
                fill=True,
                fillOpacity=0.5,
                popup=f"<b>{zone['zone']}</b><br>Risk: {r}%",
            ).add_to(fg_hab)
        fg_hab.add_to(m)

    folium.LayerControl(position="bottomleft", collapsed=False).add_to(m)

    output = ROOT / "ocean-claw" / "outputs" / "oicasa_dashboard.html"
    m.save(str(output))
    log.info(f"Dashboard saved: {output}")

    return str(output)


def update_portfolios(summary, hab_risk):
    """Inject data badge and timestamp into portfolio HTML files."""
    badge_html = ROOT / "copernicus_badge.html"
    if not badge_html.exists():
        log.warning("No badge HTML found")
        return

    badge = badge_html.read_text(encoding="utf-8")
    if hab_risk and hab_risk.get("alert"):
        badge = badge.replace("COPERNICUS MARINE SERVICE",
                              "COPERNICUS MARINE SERVICE ⚠️ HAB ALERT")

    for fname in ["green_ocean_complete.html", "blue_ocean_complete.html",
                   "white_ocean_complete.html", "welcome_screen.html"]:
        fp = ROOT / fname
        if not fp.exists():
            continue
        html = fp.read_text(encoding="utf-8")

        import re
        html = re.sub(
            r'<div id="ocaw-timestamp">.*?</div>',
            f'<div id="ocaw-timestamp">{TODAY}</div>',
            html,
        )
        if 'ocaw-timestamp' not in html:
            html = html.replace("</body>",
                                f'<div id="ocaw-timestamp">{TODAY}</div>\n</body>')

        idx = html.find("COPERNICUS MARINE SERVICE")
        if idx > 0:
            start = html.rfind("<div", 0, idx)
            end = html.find("</div>", idx) + 6
            html = html[:start] + badge + html[end:]

        fp.write_text(html, encoding="utf-8")
        log.info(f"Updated: {fname}")


def main():
    summary = load_summary()
    hab_risk = summary.get("hab_risk")

    map_path = build_folium_map(summary, hab_risk)
    if map_path:
        log.info(f"Dashboard: {map_path}")

    update_portfolios(summary, hab_risk)
    log.info("Web update complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
