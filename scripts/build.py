"""Build a static, cache-versioned website, without external dependencies."""
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = ['index.html', 'styles.css', 'app.js', 'update.js', 'ewr_satellite.webp',
         'plane_delta.png', 'plane_fedex.png', 'plane_united.png', 'plane_jetblue.png']
digest = hashlib.sha256()
for name in FILES:
    digest.update(name.encode() + b'\0' + (ROOT / name).read_bytes())
build = digest.hexdigest()[:16]
dist = ROOT / 'dist'
if dist.exists():
    shutil.rmtree(dist)
assets = dist / 'assets' / build
assets.mkdir(parents=True)
for name in FILES[1:]:
    shutil.copyfile(ROOT / name, assets / name)
html = (ROOT / 'index.html').read_text()
html = html.replace('name="ewr-build" content="development"', f'name="ewr-build" content="{build}"')
for name in ['styles.css', 'app.js', 'update.js']:
    html = html.replace(f'"{name}"', f'"assets/{build}/{name}"')
(dist / 'index.html').write_text(html)
(dist / 'version.json').write_text(json.dumps({'build': build}) + '\n')
(dist / '.nojekyll').touch()
print(f'Built EWR simulator {build}')
