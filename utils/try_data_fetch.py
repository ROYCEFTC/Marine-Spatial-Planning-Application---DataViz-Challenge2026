#!/usr/bin/env python3
"""Try to actually fetch data from working datasets"""
import sys, os, time, json
sys.stdout.reconfigure(encoding='utf-8')
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')

import copernicusmarine
import xarray as xr
import numpy as np

print("=" * 60)
print("FETCHING GREEN OCEAN (BGC) DATA")
print("=" * 60)

# Green Ocean - Biogeochemistry (this dataset WORKS)
start = time.time()
try:
    result = copernicusmarine.subset(
        dataset_id="cmems_mod_glo_bgc_my_0.25deg_P1D-m",
        variables=["no3", "po4", "si"],
        minimum_longitude=15,
        maximum_longitude=35,
        minimum_latitude=-35,
        maximum_latitude=-25,
        start_datetime="2026-02-15",
        end_datetime="2026-02-15",
        minimum_depth=0.5,
        maximum_depth=0.5,
        output_filename="test_bgc_data.nc"
    )
    print(f"BGC subset SUCCESS in {time.time()-start:.1f}s")
    print(f"Result: {result}")
    
    ds = xr.open_dataset("test_bgc_data.nc")
    print(f"\nDataset variables: {list(ds.variables)}")
    for var in ["no3", "po4", "si"]:
        if var in ds.variables:
            v = ds[var].values
            flat = v[~np.isnan(v)]
            print(f"{var}: {len(flat)} valid values, range [{flat.min():.2f}, {flat.max():.2f}], mean {flat.mean():.2f}")
    
except Exception as e:
    print(f"BGC subset ERROR ({time.time()-start:.1f}s): {type(e).__name__}: {str(e)[:200]}")

print("\n" + "=" * 60)
print("FETCHING BLUE OCEAN (PHYSICS) DATA")
print("=" * 60)

# Blue Ocean - Physics - try the daily analysis/forecast
# First, check what the full dataset details look like
start = time.time()
try:
    # Try open_dataset approach on the ARCO service
    print("Trying open_dataset...")
    ds = copernicusmarine.open_dataset(
        dataset_id="cmems_mod_glo_phy_anfc_0.083deg_P1D-m",
        minimum_longitude=17,
        maximum_longitude=19,
        minimum_latitude=-35,
        maximum_latitude=-33,
        start_datetime="2026-02-15",
        end_datetime="2026-02-15"
    )
    print(f"open_dataset SUCCESS in {time.time()-start:.1f}s")
    print(f"Dataset: {ds}")
    print(f"Variables: {list(ds.variables)[:20]}")
    print(f"Dims: {dict(ds.dims)}")
    
except Exception as e:
    print(f"open_dataset ERROR: {type(e).__name__}: {str(e)[:200]}")

print("\n" + "=" * 60)
print("TRYING REANALYSIS DATASET FOR PHYSICS")
print("=" * 60)

# Try the multi-year reanalysis product
try:
    result = copernicusmarine.describe(contains=["GLOBAL_MULTIYEAR_PHY_001_030"])
    products = result.products if isinstance(result.products, list) else []
    for prod in products:
        if hasattr(prod, 'product_id') and '001_030' in prod.product_id:
            print(f"Product: {prod.product_id}")
            for ds in getattr(prod, 'datasets', []):
                print(f"  Dataset: {ds.dataset_id}")
except Exception as e:
    print(f"Error: {e}")
