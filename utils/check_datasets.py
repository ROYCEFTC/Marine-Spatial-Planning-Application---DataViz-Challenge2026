#!/usr/bin/env python3
"""Check available variables in Copernicus datasets for the project"""
import sys
import time
sys.stdout.reconfigure(encoding='utf-8')
import copernicusmarine

datasets_to_check = [
    ("cmems_mod_glo_phy_anfc_0.083deg_P1D-m", "Physics Analysis/Forecast"),
    ("cmems_mod_glo_bgc_my_0.25deg_P1D-m",   "Biogeochemistry Reanalysis"),
    ("GLOBAL_MULTIYEAR_PHY_ENS_001_031",      "Ensemble Physics Reanalysis"),
]

for ds_id, desc in datasets_to_check:
    print(f"\n{'='*60}")
    print(f"Dataset: {ds_id}")
    print(f"Description: {desc}")
    print(f"{'='*60}")
    
    start = time.time()
    try:
        result = copernicusmarine.describe(dataset_id=ds_id)
        elapsed = time.time() - start
        print(f"Found in {elapsed:.1f}s")
        
        products = result.products if isinstance(result.products, list) else []
        for prod in products:
            pid = getattr(prod, 'product_id', 'unknown')
            datasets = getattr(prod, 'datasets', [])
            for ds in datasets:
                versions = getattr(ds, 'versions', [])
                for ver in versions:
                    parts = getattr(ver, 'parts', [])
                    for part in parts:
                        services = getattr(part, 'services', [])
                        for svc in services:
                            variables = getattr(svc, 'variables', [])
                            if variables:
                                print(f"\n  Service: {svc.service_name}")
                                print(f"  Format: {svc.service_format}")
                                print(f"  URI: {svc.uri[:100] if svc.uri else 'N/A'}")
                                print(f"  Variables ({len(variables)}):")
                                for var in variables:
                                    name = getattr(var, 'short_name', '?')
                                    std = getattr(var, 'standard_name', '?')
                                    units = getattr(var, 'units', '?')
                                    print(f"    {name:15s} | {std:45s} | {units}")
    except Exception as e:
        elapsed = time.time() - start
        print(f"ERROR ({elapsed:.1f}s): {type(e).__name__}: {str(e)[:150]}")
