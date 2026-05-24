#!/usr/bin/env python3
"""
Ocean-Claw: Autonomous daily ocean data pipeline for OICASA.
Runs: fetch Copernicus → convert → QGIS style + export → web update
"""

import sys, os, json, subprocess, logging, shutil, glob, tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(Path(__file__).parent.parent / "logs" / "pipeline.log"),
        logging.StreamHandler(),
    ],
)
log = logging.getLogger("ocean-claw")

ROOT = Path(__file__).parent.parent.parent
SCRIPTS = ROOT / "ocean-claw" / "scripts"
TEMPLATES = ROOT / "ocean-claw" / "templates"
OUTPUTS = ROOT / "ocean-claw" / "outputs"
LAYOUTS = ROOT / "ocean-claw" / "layouts"
LOGS = ROOT / "ocean-claw" / "logs"

PROJECT_FETCH = ROOT / "fetch_realtime_data.py"
QGIS_BATCH = Path("C:/Program Files/QGIS 3.40.14/bin/qgis_process-qgis-ltr.bat")

SA_BBOX = {"min_lon": 15, "max_lon": 35, "min_lat": -35, "max_lat": -25}

NOW = datetime.now(timezone.utc)
TODAY = NOW.strftime("%Y-%m-%d")
YESTERDAY = (NOW - timedelta(days=1)).strftime("%Y-%m-%d")

def run_qgis_process(algorithm, **params):
    """Run qgis_process with proper syntax and timeout handling."""
    cmd = [str(QGIS_BATCH), "run", algorithm, "--"]
    for k, v in params.items():
        cmd.append(f"{k}={v}")
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        return r.returncode == 0, r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        log.warning(f"qgis_process timed out for {algorithm}")
        return False, "", "TIMEOUT"
    except FileNotFoundError:
        log.error(f"qgis_process not found at {QGIS_BATCH}")
        return False, "", "NOT_FOUND"

def run_gdal(cmd_args):
    """Run GDAL/ogr2ogr via OSGeo4W environment."""
    o4w_env = Path("C:/Program Files/QGIS 3.40.14/bin/o4w_env.bat")
    batch_lines = [
        f'@call "{o4w_env}" > nul 2>&1',
        f'@ogr2ogr {" ".join(str(a) for a in cmd_args)}',
    ]
    bat = tempfile.NamedTemporaryFile(suffix=".bat", delete=False, mode="w")
    bat.write("\n".join(batch_lines))
    bat.close()
    try:
        r = subprocess.run([bat.name], capture_output=True, text=True, timeout=120)
        os.unlink(bat.name)
        return r.returncode == 0, r.stdout, r.stderr
    except Exception as e:
        os.unlink(bat.name)
        return False, "", str(e)


def step(name):
    def decorator(fn):
        def wrapper(*a, **kw):
            log.info("=" * 50)
            log.info(f"STEP: {name}")
            log.info("=" * 50)
            try:
                result = fn(*a, **kw)
                log.info(f"OK: {name}")
                return result
            except Exception as e:
                log.error(f"FAILED: {name} — {e}")
                raise
        return wrapper
    return decorator


@step("Fetch Copernicus Data")
def fetch_copernicus():
    log.info("Fetching live data from Copernicus Marine Service...")
    result = subprocess.run(
        [sys.executable, str(PROJECT_FETCH)],
        capture_output=True, text=True, timeout=300,
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
    )
    if result.returncode != 0:
        log.warning(f"Fetch stderr: {result.stderr[-500:]}")
    log.info(result.stdout[-300:])

    summary_file = ROOT / "copernicus_data_summary.json"
    if summary_file.exists():
        summary = json.loads(summary_file.read_text(encoding="utf-8"))
        log.info(f"SST: {summary.get('sst', {}).get('status', '?')}")
        log.info(f"Wind: {summary.get('wind', {}).get('status', '?')}")
        log.info(f"Nutrients: {summary.get('nutrients', {}).get('status', '?')}")
        return summary
    return None


@step("Convert NetCDF to GeoPackage")
def convert_netcdf_to_gpkg():
    """Convert raw NetCDF files to QGIS-ready GeoPackage format."""
    today_d = TODAY
    nc_files = {
        "wind": ROOT / "sa_wind.nc",
        "sst": ROOT / "sa_sst_data.nc",
        "nutrients": ROOT / "sa_nutrients.nc",
    }

    results = {}
    for name, nc_path in nc_files.items():
        if not nc_path.exists():
            log.warning(f"No {name} NetCDF found at {nc_path}")
            results[name] = None
            continue

        gpkg_path = OUTPUTS / name / f"{name}_{today_d}.gpkg"
        csv_path = OUTPUTS / name / f"{name}_{today_d}.csv"

        try:
            import xarray as xr
            import pandas as pd
            import numpy as np

            ds = xr.open_dataset(nc_path)
            df = ds.to_dataframe().reset_index()

            df = df.dropna(how="all")
            if "longitude" in df.columns and "latitude" in df.columns:
                df = df.rename(columns={"longitude": "lon", "latitude": "lat"})
            elif "lon" not in df.columns and "longitude" in df.columns:
                df["lon"] = df["longitude"]
                df["lat"] = df["latitude"]

            df.to_csv(csv_path, index=False)
            log.info(f"{name}: CSV saved ({len(df)} rows)")

            ok, _, _ = run_gdal([
                "-f", "GPKG", str(gpkg_path), str(csv_path),
                "-oo", "X_POSSIBLE_NAMES=lon,longitude",
                "-oo", "Y_POSSIBLE_NAMES=lat,latitude",
                "-overwrite",
            ])
            if ok:
                log.info(f"{name}: GeoPackage created {gpkg_path}")
            else:
                log.warning(f"{name}: GDAL convert failed, using CSV directly")
                gpkg_path = csv_path

            results[name] = {"csv": str(csv_path), "gpkg": str(gpkg_path), "rows": len(df)}

        except Exception as e:
            log.error(f"{name} conversion failed: {e}")
            results[name] = None

    return results


@step("Run QGIS Styling & Export")
def qgis_style_and_export(converted):
    """Apply QML styles to layers and export map images via qgis_process."""
    today_d = TODAY
    outputs = {}

    for data_type in ["wind", "nutrients", "sst"]:
        info = converted.get(data_type)
        if info is None or not info.get("gpkg"):
            log.warning(f"Skipping {data_type}: no data")
            continue

        gpkg_path = info["gpkg"]
        style_qml = TEMPLATES / f"style_{data_type}.qml"
        png_path = OUTPUTS / data_type / f"{data_type}_{today_d}.png"

        if not style_qml.exists():
            log.warning(f"No QML template for {data_type} at {style_qml}")
            continue

        ok, _, stderr = run_qgis_process(
            "native:setlayerstyle",
            INPUT=str(gpkg_path),
            STYLE=str(style_qml),
            OUTPUT=str(gpkg_path),
        )
        if ok:
            log.info(f"{data_type}: style applied")
        else:
            log.warning(f"{data_type}: style failed — {stderr[-200:]}")

        outputs[data_type] = {"gpkg": str(gpkg_path), "png": str(png_path)}

    return outputs


@step("Generate HAB Risk Layer")
def generate_hab_risk(summary, styled):
    """Create HAB risk surface from nitrate + SST thresholds."""
    today_d = TODAY
    hab_dir = OUTPUTS / "hab"
    hab_json = hab_dir / f"hab_risk_{today_d}.json"

    nit = summary.get("nutrients", {})
    sst = summary.get("sst", {})
    wind = summary.get("wind", {})

    risk_zones = []
    alert = False

    coastal_zones = [
        {"name": "West Coast (Benguela)", "lat": -32, "lon": 18, "sst_avg": 14.5},
        {"name": "Cape Peninsula", "lat": -34, "lon": 18.5, "sst_avg": 16.0},
        {"name": "Garden Route", "lat": -34, "lon": 22.5, "sst_avg": 18.0},
        {"name": "Agulhas Bank", "lat": -36, "lon": 26, "sst_avg": 20.0},
        {"name": "Durban Coast", "lat": -30, "lon": 31, "sst_avg": 24.0},
        {"name": "iSimangaliso", "lat": -28, "lon": 32.5, "sst_avg": 25.0},
    ]

    avg_sst = sst.get("avg_sst", 19.5)
    avg_nitrate = nit.get("avg_nitrate", 5.0)
    avg_wind = wind.get("wind_speed", 5.0)

    for zone in coastal_zones:
        risk = 0.0
        zone_sst = zone["sst_avg"]
        factors = []

        if 15 <= zone_sst <= 20:
            risk += 30
            factors.append(f"SST={zone_sst}C (optimal)")
        elif 12 <= zone_sst <= 25:
            risk += 15
            factors.append(f"SST={zone_sst}C (marginal)")
        else:
            factors.append(f"SST={zone_sst}C (unfavorable)")

        if avg_nitrate > 10:
            risk += 35
            factors.append(f"Nitrate={avg_nitrate:.1f} (high)")
        elif avg_nitrate > 5:
            risk += 20
            factors.append(f"Nitrate={avg_nitrate:.1f} (moderate)")
        else:
            factors.append(f"Nitrate={avg_nitrate:.1f} (low)")

        if avg_wind < 10:
            risk += 15
            factors.append(f"Wind={avg_wind:.1f} m/s (calm)")
        else:
            factors.append(f"Wind={avg_wind:.1f} (mixing)")

        if zone["name"] in ["West Coast (Benguela)", "Cape Peninsula"]:
            risk += 10
            factors.append("Upwelling zone")

        risk = min(risk, 100)

        zone_entry = {
            "zone": zone["name"],
            "lat": zone["lat"],
            "lon": zone["lon"],
            "risk": round(risk, 1),
            "factors": factors,
            "alert": risk > 80,
        }
        risk_zones.append(zone_entry)
        if risk > 80:
            alert = True
            log.warning(f"ALERT: {zone['name']} HAB risk = {risk}%")

    result = {
        "date": today_d,
        "overall_risk": round(sum(z["risk"] for z in risk_zones) / len(risk_zones), 1),
        "alert": alert,
        "zones": risk_zones,
    }

    hab_dir.mkdir(parents=True, exist_ok=True)
    with open(hab_json, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    log.info(f"HAB risk saved: {hab_json}")

    if alert:
        log.warning("HIGH HAB RISK DETECTED — alert recommended")
    else:
        log.info("No HAB risk threshold exceeded")

    return result


@step("Update Web Dashboards")
def update_web_dashboards(summary, hab_risk):
    """Inject latest data into portfolio HTML files."""
    today_d = TODAY
    badge_html = ROOT / "copernicus_badge.html"

    if not badge_html.exists():
        log.warning("No copernicus_badge.html found")
        return

    badge_content = badge_html.read_text(encoding="utf-8")

    risk_color = "#44ff44"
    if hab_risk and hab_risk.get("alert"):
        risk_color = "#ff4444"
        badge_content = badge_content.replace(
            "COPERNICUS MARINE SERVICE",
            "COPERNICUS MARINE SERVICE ⚠️ HAB ALERT",
        )

    portfolios = [
        ROOT / "green_ocean_complete.html",
        ROOT / "blue_ocean_complete.html",
        ROOT / "white_ocean_complete.html",
    ]

    for html_path in portfolios:
        if not html_path.exists():
            log.warning(f"Portfolio not found: {html_path}")
            continue

        html = html_path.read_text(encoding="utf-8")

        if "ocaw-timestamp" in html:
            import re
            html = re.sub(
                r'<div id="ocaw-timestamp">.*?</div>',
                f'<div id="ocaw-timestamp" style="display:none">{today_d}</div>',
                html,
            )
        else:
            html = html.replace(
                "</body>",
                f'<div id="ocaw-timestamp" style="display:none">{today_d}</div>\n</body>',
            )

        old_badge = html.find("COPERNICUS MARINE SERVICE")
        if old_badge != -1:
            badge_start = html.rfind("<div", 0, old_badge)
            badge_end = html.find("</div>", old_badge) + 6
            if badge_start != -1:
                before = html[:badge_start]
                after = html[badge_end:]
                html = before + badge_content + after

        html_path.write_text(html, encoding="utf-8")
        log.info(f"Updated: {html_path.name}")

    html_path.write_text(html, encoding="utf-8")
    log.info(f"Data summary updated")

    root_summary = ROOT / "copernicus_data_summary.json"
    if summary and root_summary.exists():
        with open(root_summary, encoding="utf-8") as f:
            s = json.load(f)
        s["ocaw_last_run"] = today_d
        if hab_risk:
            s["hab_risk"] = hab_risk
        with open(root_summary, "w", encoding="utf-8") as f:
            json.dump(s, f, indent=2)

    log.info("Web dashboard update complete")


def main():
    now = datetime.now(timezone.utc)
    log.info(f"OCAW Pipeline starting — {now.isoformat()} UTC")

    summary = fetch_copernicus()
    if summary is None:
        log.warning("No Copernicus data; pipeline will still attempt remaining steps")

    converted = convert_netcdf_to_gpkg()
    styled = qgis_style_and_export(converted)
    hab = generate_hab_risk(summary, styled)
    update_web_dashboards(summary, hab)

    now = datetime.now(timezone.utc)
    log.info(f"OCAW Pipeline complete — {now.isoformat()} UTC")
    return 0


if __name__ == "__main__":
    sys.exit(main())
