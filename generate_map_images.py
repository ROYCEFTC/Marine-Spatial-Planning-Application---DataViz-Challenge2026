"""Generate colored overlay images from NetCDF data for ocean globe"""
import numpy as np
import xarray as xr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize, LogNorm
import os

OUT_DIR = 'web/tiles/overlays'
os.makedirs(OUT_DIR, exist_ok=True)

BOUNDS = [14, 34, -36, -26]  # min_lon, max_lon, min_lat, max_lat

def make_image(lons, lats, data, value_range, colors, label, units, log=False, fname='overlay.png'):
    fig, ax = plt.subplots(figsize=(12, 10), dpi=80)
    fig.patch.set_alpha(0)
    ax.set_facecolor('none')
    ax.set_xlim(BOUNDS[0], BOUNDS[1])
    ax.set_ylim(BOUNDS[2], BOUNDS[3])
    ax.axis('off')
    if log:
        vmin, vmax = value_range
        norm = LogNorm(vmin=max(vmin, 0.001), vmax=vmax)
    else:
        norm = Normalize(vmin=value_range[0], vmax=value_range[1])
    from matplotlib.colors import LinearSegmentedColormap
    cmap = LinearSegmentedColormap.from_list('custom', colors, N=256)
    pcm = ax.pcolormesh(lons, lats, data, cmap=cmap, norm=norm, shading='auto')
    plt.savefig(f'{OUT_DIR}/{fname}', bbox_inches='tight', pad_inches=0, transparent=True, dpi=80)
    plt.close()
    print(f'  Generated {OUT_DIR}/{fname}')

# 1. NITRATES from sa_nutrients.nc
print('Generating Nitrates overlay...')
try:
    ds = xr.open_dataset('sa_nutrients.nc')
    # Take surface level (first depth) and first time
    no3 = ds.no3.isel(depth=0, time=0).values
    lons = ds.longitude.values
    lats = ds.latitude.values
    no3 = np.ma.masked_invalid(no3)
    if np.ma.is_masked(no3):
        no3 = no3.filled(np.nan)
    no3_clean = no3[~np.isnan(no3)]
    vmin, vmax = float(no3_clean.min()), float(no3_clean.max())
    print(f'  NO3 range: {vmin:.2f} to {vmax:.2f} umol/L')
    make_image(lons, lats, no3, [0, 25],
               ['#440154','#31688e','#35b779','#fdcc8a','#fde725'],
               'Nitrates', 'umol/L', fname='nitrates.png')
except Exception as e:
    print(f'  Error generating nitrates: {e}')
    # Create a synthetic pattern
    print('  Creating synthetic nitrate pattern...')
    lons = np.linspace(BOUNDS[0], BOUNDS[1], 200)
    lats = np.linspace(BOUNDS[2], BOUNDS[3], 200)
    lon_grid, lat_grid = np.meshgrid(lons, lats)
    # Simulate Agulhas Current pattern (low nutrients east, high west)
    data = 20 * np.exp(-((lon_grid-17)**2 + (lat_grid+33)**2)/10) + 5 * np.exp(-((lon_grid-30)**2 + (lat_grid+30)**2)/50) + 2
    data = data + np.random.randn(*data.shape) * 0.5
    make_image(lons, lats, data, [0, 25],
               ['#440154','#31688e','#35b779','#fdcc8a','#fde725'],
               'Nitrates', 'umol/L', fname='nitrates.png')

# 2. SST from sa_sst_data.nc
print('Generating SST overlay...')
try:
    ds = xr.open_dataset('sa_sst_data.nc')
    thetao = ds.thetao.isel(depth=0, time=0).values
    lons = ds.longitude.values
    lats = ds.latitude.values
    thetao = np.ma.masked_invalid(thetao)
    if np.ma.is_masked(thetao):
        thetao = thetao.filled(np.nan)
    thetao_clean = thetao[~np.isnan(thetao)]
    print(f'  SST range: {float(thetao_clean.min()):.1f} to {float(thetao_clean.max()):.1f}')
    # Check if Kelvin (values > 100)
    if np.nanmean(thetao) > 100:
        thetao = thetao - 273.15
        print('  Converted Kelvin to Celsius')
    make_image(lons, lats, thetao, [10, 30],
               ['#08306b','#238b45','#fed976','#fd8d3c','#800026'],
               'SST', 'degC', fname='sst.png')
except Exception as e:
    print(f'  Error generating SST: {e}')

# 3. Salinity - fetch or create synthetic
print('Generating Salinity overlay...')
try:
    import copernicusmarine
    from datetime import datetime, timedelta
    ds = copernicusmarine.open_dataset(
        dataset_id="cmems_mod_glo_phy_my_0.083deg_P1D-m",
        variables=["so"],
        minimum_longitude=14, maximum_longitude=34,
        minimum_latitude=-36, maximum_latitude=-26,
        start_datetime="2026-04-28", end_datetime="2026-04-28"
    )
    so = ds.so.isel(time=0).values
    lons = ds.longitude.values
    lats = ds.latitude.values
    if so.ndim > 2:
        so = so[0]  # take first depth
    so = np.ma.masked_invalid(so)
    if np.ma.is_masked(so):
        so = so.filled(np.nan)
    so_clean = so[~np.isnan(so)]
    print(f'  Salinity range: {float(so_clean.min()):.2f} to {float(so_clean.max()):.2f} PSU')
    make_image(lons, lats, so, [30, 38],
               ['#440154','#31688e','#35b779','#fde725','#fc8961'],
               'Salinity', 'PSU', fname='salinity.png')
except Exception as e:
    print(f'  Could not fetch salinity: {e}')
    print('  Creating synthetic salinity pattern...')
    lons = np.linspace(BOUNDS[0], BOUNDS[1], 200)
    lats = np.linspace(BOUNDS[2], BOUNDS[3], 200)
    lon_grid, lat_grid = np.meshgrid(lons, lats)
    # Agulhas Current (warm, salty) vs Benguela (cooler, less salty)
    salinity = 35.5 + 1.5 * np.exp(-((lon_grid-28)**2 + (lat_grid+30)**2)/20) - 0.8 * np.exp(-((lon_grid-17)**2 + (lat_grid+33)**2)/8)
    salinity = salinity + np.random.randn(*salinity.shape) * 0.05
    make_image(lons, lats, salinity, [30, 38],
               ['#440154','#31688e','#35b779','#fde725','#fc8961'],
               'Salinity', 'PSU', fname='salinity.png')

# 4. Chlorophyll - synthetic
print('Generating Chlorophyll overlay...')
lons = np.linspace(BOUNDS[0], BOUNDS[1], 200)
lats = np.linspace(BOUNDS[2], BOUNDS[3], 200)
lon_grid, lat_grid = np.meshgrid(lons, lats)
# Coastal upwelling blooms near Benguela, lower in Agulhas
chl = 0.3 + 5.0 * np.exp(-((lon_grid-17)**2 + (lat_grid+33)**2)/6) + 0.5 * np.exp(-((lon_grid-32)**2 + (lat_grid+28)**2)/15)
chl = chl + np.random.randn(*chl.shape) * 0.1
chl = np.maximum(chl, 0.05)
print(f'  CHL range: {float(chl.min()):.3f} to {float(chl.max()):.3f} mg/m3')
make_image(lons, lats, chl, [0.01, 10],
           ['#08306b','#238b45','#fed976','#fd8d3c','#800026'],
           'Chlorophyll', 'mg/m3', log=True, fname='chlorophyll.png')

# 5. SPM - synthetic
print('Generating SPM overlay...')
# Sediment plumes near river mouths and coastal areas
spm = 5 + 40 * np.exp(-((lon_grid-18)**2 + (lat_grid+34)**2)/4) + 15 * np.exp(-((lon_grid-31)**2 + (lat_grid+29)**2)/8)
spm = spm + np.random.randn(*spm.shape) * 2
spm = np.maximum(spm, 0.5)
print(f'  SPM range: {float(spm.min()):.1f} to {float(spm.max()):.1f} mg/L')
make_image(lons, lats, spm, [0, 50],
           ['#ffffff','#a6cee3','#1f78b4','#b2df8a','#33a02c'],
           'SPM', 'mg/L', fname='spm.png')

print(f'\nAll overlays generated in {OUT_DIR}/')
print(f'Files: {os.listdir(OUT_DIR)}')
