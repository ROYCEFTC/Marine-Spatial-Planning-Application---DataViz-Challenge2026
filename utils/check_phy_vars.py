#!/usr/bin/env python3
"""Check variables in hourly physical dataset"""
import sys
import time
sys.stdout.reconfigure(encoding='utf-8')
import copernicusmarine

ds_id = 'cmems_mod_glo_phy_anfc_0.083deg_PT1H-m'
print(f"Checking: {ds_id}")
result = copernicusmarine.describe(dataset_id=ds_id)

products = result.products if isinstance(result.products, list) else []
for prod in products:
    print(f"Product: {getattr(prod, 'product_id', '?')}")
    for ds in getattr(prod, 'datasets', []):
        for ver in getattr(ds, 'versions', []):
            for part in getattr(ver, 'parts', []):
                for svc in getattr(part, 'services', []):
                    vars_list = getattr(svc, 'variables', [])
                    if vars_list:
                        print(f"\n  Service: {svc.service_name} | Format: {svc.service_format}")
                        print(f"  URI: {svc.uri[:100] if svc.uri else 'N/A'}")
                        print(f"  Variables ({len(vars_list)}):")
                        for v in vars_list:
                            name = getattr(v, 'short_name', '?')
                            std = getattr(v, 'standard_name', '?')
                            units = getattr(v, 'units', '?')
                            print(f"    {name:20s} | {std:50s} | {units}")
