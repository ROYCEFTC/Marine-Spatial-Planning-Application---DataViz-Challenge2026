#!/usr/bin/env python3
"""Find physical oceanography datasets with thetao, so, uo, vo variables"""
import sys
import time
sys.stdout.reconfigure(encoding='utf-8')
import copernicusmarine

# Test various dataset IDs that might have thetao (temperature)
candidates = [
    "cmems_mod_glo_phy_anfc_0.083deg_P1D-m",
    "cmems_mod_glo_phy_anfc_0.083deg_PT1H-m",
    "cmems_mod_glo_phy_anfc_0.083deg_2D-m",
    "cmems_mod_glo_phy_anfc_0.083deg_3D-m",
    "cmems_mod_glo_phy_anfc_0.083deg_static",
]

# Also search for products containing 'thetao' or 'GLOBAL_ANALYSISFORECAST_PHY'
# to find all datasets in the product
print("=== Searching for ALL datasets in GLOBAL_ANALYSISFORECAST_PHY_001_024 ===")
start = time.time()
result = copernicusmarine.describe(contains=["GLOBAL_ANALYSISFORECAST_PHY"])
elapsed = time.time() - start
print(f"Searched in {elapsed:.1f}s")

products = result.products if isinstance(result.products, list) else []
for prod in products:
    pid = getattr(prod, 'product_id', 'unknown')
    print(f"\nProduct: {pid}")
    datasets = getattr(prod, 'datasets', [])
    for ds in datasets:
        did = ds.dataset_id
        print(f"  Dataset: {did}")
        versions = getattr(ds, 'versions', [])
        for ver in versions:
            parts = getattr(ver, 'parts', [])
            for part in parts:
                services = getattr(part, 'services', [])
                for svc in services:
                    variables = getattr(svc, 'variables', [])
                    var_names = [v.short_name for v in variables]
                    # Check for key variables
                    has_thetao = 'thetao' in var_names
                    has_so = 'so' in var_names
                    if has_thetao or has_so:
                        print(f"    Service: {svc.service_name} (HAS thetao={has_thetao}, so={has_so})")
                        print(f"      Variables: {', '.join(var_names)}")

if not products:
    print("No products found with contains filter.")
    print("Trying individual dataset candidates...")
    for ds_id in candidates:
        print(f"\nTesting: {ds_id}")
        try:
            res = copernicusmarine.describe(dataset_id=ds_id)
            print(f"  EXISTS")
        except Exception as e:
            print(f"  NOT FOUND: {type(e).__name__}")
