"""Generate JS with embedded overlay images as base64 data URIs"""
import base64, os

overlays = {}
d = 'web/tiles/overlays'
for f in ['nitrates.png','salinity.png','chlorophyll.png','sst.png','spm.png']:
    path = os.path.join(d, f)
    with open(path, 'rb') as img:
        b64 = base64.b64encode(img.read()).decode()
        var_name = f.replace('.png', '')
        overlays[var_name] = 'data:image/png;base64,' + b64

# Generate JS file
js = '// Embedded overlay images (base64) - no file loading needed\n'
js += 'const OVERLAY_DATA = {\n'
for name, uri in overlays.items():
    js += f'  {name}: "{uri}",\n'
js += '};\n'
js += 'const OVERLAY_BOUNDS = {minLon:14,maxLon:34,minLat:-36,maxLat:-26};\n\n'

js += '''// Create a composite canvas texture: earth base + overlay at correct position
function createOverlayTexture(baseEarthImg, overlayDataUrl) {
  return new Promise((resolve) => {
    const overlayImg = new Image();
    overlayImg.onload = function() {
      const canvas = document.createElement('canvas');
      canvas.width = 2048; canvas.height = 1024;
      const ctx = canvas.getContext('2d');
      ctx.drawImage(baseEarthImg, 0, 0);
      const b = OVERLAY_BOUNDS;
      const x = (b.minLon + 180) / 360 * 2048;
      const y = (90 - b.maxLat) / 180 * 1024;
      const w = (b.maxLon - b.minLon) / 360 * 2048;
      const h = (b.maxLat - b.minLat) / 180 * 1024;
      ctx.drawImage(overlayImg, x, y, w, h);
      const tex = new THREE.CanvasTexture(canvas);
      tex.needsUpdate = true;
      resolve(tex);
    };
    overlayImg.src = overlayDataUrl;
  });
}
'''

with open('web/js/overlay_data.js', 'w') as f:
    f.write(js)
print('Generated web/js/overlay_data.js')
for name, uri in overlays.items():
    print(f'  {name}: {len(uri)} chars')
