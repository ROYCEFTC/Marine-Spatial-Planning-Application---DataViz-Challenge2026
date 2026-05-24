"""Inject overlay base64 data into ocean_globe.html"""
import base64, os, re

d = 'web/tiles/overlays'
overlays = {}
for f in ['nitrates.png','salinity.png','chlorophyll.png','sst.png','spm.png']:
    path = os.path.join(d, f)
    with open(path, 'rb') as img:
        b64 = base64.b64encode(img.read()).decode()
    name = f.replace('.png', '')
    overlays[name] = b64
    print(f'{name}: {len(b64)} chars')

html = open('ocean_globe.html', encoding='utf-8').read()

for name, b64 in overlays.items():
    placeholder = f'{name}: "IF YOU SEE THIS THE DATA DID NOT LOAD"'
    replacement = f'"{name}": "{b64}"'
    if placeholder in html:
        html = html.replace(placeholder, replacement)
        print(f'  Injected {name}')
    else:
        print(f'  WARNING: placeholder for {name} not found!')

open('ocean_globe.html', 'w', encoding='utf-8').write(html)
print(f'\nFinal file size: {len(html)} bytes')
print('Done!')
