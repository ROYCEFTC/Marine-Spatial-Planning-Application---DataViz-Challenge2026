#!/usr/bin/env python3
"""List Copernicus ocean colour products and dataset IDs."""
import sys, copernicusmarine, time
sys.stdout.reconfigure(encoding='utf-8')

print('Fetching full catalogue...')
start = time.time()
r = copernicusmarine.describe()
print(f'Got catalogue in {time.time()-start:.0f}s')

if not hasattr(r, 'products'):
    print('No products attribute found')
    print(type(r))
    print(dir(r)[:20])
    sys.exit(1)

for p in r.products:
    name = getattr(p, 'name', '') or ''
    pid = getattr(p, 'product_id', '') or ''
    combined = f'{pid} {name}'.lower()
    if any(kw in combined for kw in ['colour', 'color', 'ocean', 'oc ', 'spm', 'turbid', 'sediment', 'chl', 'plankton']):
        print(f'\nProduct: {pid}')
        print(f'  Name: {name}')
        for d in getattr(p, 'datasets', []):
            did = getattr(d, 'dataset_id', '?')
            print(f'  Dataset: {did}')
            for v in getattr(d, 'versions', []):
                for part in getattr(v, 'parts', []):
                    for s in getattr(part, 'services', []):
                        vars = getattr(s, 'variables', [])
                        if vars:
                            names = [(x.short_name, x.units) for x in vars[:6]]
                            print(f'    Service={s.service_name} vars={names}')
