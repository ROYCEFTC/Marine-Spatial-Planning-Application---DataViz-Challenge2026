import sys
import xarray as xr
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')

ds = xr.open_dataset('../sa_nutrients.nc')
print('NetCDF contents:')
print(ds)
print()
print('Variables:', list(ds.variables))
if 'no3' in ds.variables:
    v = ds['no3'].values
    flat = v[~np.isnan(v)]
    print(f'no3 shape: {v.shape}')
    print(f'no3 non-NaN: {len(flat)}')
    if len(flat) > 0:
        print(f'Range: {flat.min():.2f} - {flat.max():.2f} umol/L')
        print(f'Mean: {flat.mean():.2f} umol/L')
    else:
        print('ALL NaN values - likely failed fetch')
elif 'NITRATE' in ds.variables:
    v = ds['NITRATE'].values
    flat = v[~np.isnan(v)]
    print(f'NITRATE shape: {v.shape}')
    print(f'NITRATE non-NaN: {len(flat)}')
