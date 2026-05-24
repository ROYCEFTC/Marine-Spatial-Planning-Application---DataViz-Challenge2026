"""Generate composite globe textures: Earth base + variable overlay"""
import numpy as np
from PIL import Image
import io
import requests
import os

OUT_DIR = 'web/tiles/overlays'
os.makedirs(OUT_DIR, exist_ok=True)

# Download earth texture if needed
earth_path = os.path.join(OUT_DIR, 'earth_atmos.jpg')
if not os.path.exists(earth_path):
    print('Downloading earth texture...')
    url = 'https://threejs.org/examples/textures/planets/earth_atmos_2048.jpg'
    r = requests.get(url)
    with open(earth_path, 'wb') as f:
        f.write(r.content)

earth = Image.open(earth_path).convert('RGBA')
w, h = earth.size  # Should be 2048x1024
print(f'Earth texture: {w}x{h}')

# For each overlay, composite it onto the earth at the correct geographic position
# Equirectangular projection: X = (lon+180)/360 * w, Y = (90-lat)/180 * h
overlay_files = {
    'nitrates': 'nitrates.png',
    'salinity': 'salinity.png',
    'chlorophyll': 'chlorophyll.png',
    'sst': 'sst.png',
    'spm': 'spm.png'
}

for var_name, fname in overlay_files.items():
    overlay_path = os.path.join(OUT_DIR, fname)
    if not os.path.exists(overlay_path):
        print(f'{fname} not found, skipping')
        continue
    
    overlay = Image.open(overlay_path).convert('RGBA')
    ow, oh = overlay.size
    
    # Map overlay bounds to pixel coordinates
    min_lon, max_lon = 14, 34
    min_lat, max_lat = -36, -26
    
    x_start = int((min_lon + 180) / 360 * w)
    x_end = int((max_lon + 180) / 360 * w)
    y_start = int((90 - max_lat) / 180 * h)  # max_lat is -26 (north), maps to lower y
    y_end = int((90 - min_lat) / 180 * h)   # min_lat is -36 (south), maps to higher y
    
    # Resize overlay to match the pixel region
    overlay_resized = overlay.resize((x_end - x_start, y_end - y_start), Image.LANCZOS)
    
    # Composite onto earth
    composite = earth.copy()
    composite.paste(overlay_resized, (x_start, y_start), overlay_resized)
    
    out_path = os.path.join(OUT_DIR, f'composite_{var_name}.png')
    composite.save(out_path)
    print(f'Generated {out_path} ({x_start}-{x_end}, {y_start}-{y_end})')

print('Done!')
