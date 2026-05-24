"""Test Blue Ocean hourly dataset (thetao)"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
import copernicusmarine
import xarray as xr
import numpy as np

bbox = {'minimum_longitude': 17, 'maximum_longitude': 19,
        'minimum_latitude': -35, 'maximum_latitude': -33}

print('Testing Blue Ocean hourly (thetao)...')
result = copernicusmarine.subset(
    dataset_id='cmems_mod_glo_phy_anfc_0.083deg_PT1H-m',
    variables=['thetao'],
    **bbox,
    start_datetime='2026-05-20',
    end_datetime='2026-05-20',
    minimum_depth=0.494,
    maximum_depth=0.494,
)
print(f'Status: {result.status} - {result.message}')
if result.status == '000':
    ds = xr.open_dataset(result.file_path)
    print(f'Variables: {list(ds.variables)}')
    print(f'Dims: {dict(ds.sizes)}')
    if 'thetao' in ds.variables:
        v = ds['thetao'].values
        flat = v[~np.isnan(v)]
        print(f'Thetao shape: {v.shape}')
        print(f'Valid values: {len(flat)} / {v.size}')
        if len(flat) > 0:
            print(f'SST range: {flat.min()-273.15:.1f}C - {flat.max()-273.15:.1f}C')
            print(f'SST mean: {flat.mean()-273.15:.1f}C')
else:
    print(f'Full result: {result}')
