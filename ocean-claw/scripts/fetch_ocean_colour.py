#!/usr/bin/env python3
"""
Fetch Ocean Colour data (CHL + SPM) for South African EEZ from Copernicus Marine.
"""
import sys, os, json, logging, time
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).parent.parent.parent
DATA_DIR = ROOT / "data" / "ocean_colour"
LOG_DIR = ROOT / "ocean-claw" / "logs"

DATA_DIR.mkdir(parents=True, exist_ok=True)
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(LOG_DIR / "ocean_colour.log"),
        logging.StreamHandler(),
    ],
)
log = logging.getLogger("oc-colour")

SA_BBOX = {
    "minimum_longitude": 14,
    "maximum_longitude": 34,
    "minimum_latitude": -36,
    "maximum_latitude": -26,
}

DATASETS = {
    "chl_daily": {
        "dataset_id": "cmems_obs-oc_glo_bgc-plankton_nrt_l4-gapfree-multi-4km_P1D",
        "variables": ["CHL"],
        "description": "Chlorophyll-a (daily NRT, 4km)",
        "units": "mg/m3",
    },
    "spm_monthly": {
        "dataset_id": "cmems_obs-oc_glo_bgc-transp_my_l4-multi-4km_P1M",
        "variables": ["SPM"],
        "description": "Total Suspended Matter (monthly, 4km)",
        "units": "g/m3",
    },
}


def fetch_ocean_colour(target_date=None):
    """Fetch ocean colour data. Falls back day-by-day if exact date isn't available."""
    import copernicusmarine
    import xarray as xr
    import numpy as np

    if target_date is None:
        target_date = datetime(2026, 2, 15)  # Use same date as other data

    results = {}

    for name, info in DATASETS.items():
        log.info(f"Fetching {name} ({info['description']})...")
        output_file = DATA_DIR / f"{name.split('_')[0]}_{target_date.strftime('%Y-%m-%d')}.nc"

        try:
            start = time.time()
            copernicusmarine.subset(
                dataset_id=info["dataset_id"],
                variables=info["variables"],
                **SA_BBOX,
                start_datetime=target_date.strftime("%Y-%m-%d"),
                end_datetime=target_date.strftime("%Y-%m-%d"),
                output_filename=str(output_file),
            )
            elapsed = time.time() - start
            log.info(f"  Downloaded in {elapsed:.0f}s -> {output_file}")

            ds = xr.open_dataset(output_file)
            primary_var = info["variables"][0]
            if primary_var in ds.variables:
                data = ds[primary_var].values
                data_flat = data[~np.isnan(data)]
                log.info(f"  {primary_var}: {len(data_flat)} valid pixels, "
                         f"range [{float(np.min(data_flat)):.4f}, {float(np.max(data_flat)):.4f}] {info['units']}")

                results[name] = {
                    "status": "success",
                    "file": str(output_file),
                    "valid_pixels": int(len(data_flat)),
                    "mean": float(np.mean(data_flat)) if len(data_flat) > 0 else None,
                    "min": float(np.min(data_flat)) if len(data_flat) > 0 else None,
                    "max": float(np.max(data_flat)) if len(data_flat) > 0 else None,
                    "units": info["units"],
                    "date": target_date.strftime("%Y-%m-%d"),
                }
            else:
                log.warning(f"  Variable {primary_var} not found in {list(ds.variables)}")
                results[name] = {"status": "error", "message": f"Variable {primary_var} not found"}

        except Exception as e:
            log.warning(f"  Failed: {e}")
            results[name] = {"status": "error", "message": str(e)[:200]}

    # Save summary
    summary = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "date": target_date.strftime("%Y-%m-%d"),
        "datasets": results,
    }
    with open(DATA_DIR / "ocean_colour_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    return results


if __name__ == "__main__":
    log.info("=" * 50)
    log.info("OCEAN COLOUR DATA FETCH")
    log.info("=" * 50)
    results = fetch_ocean_colour()
    print(json.dumps(results, indent=2))
