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


# Professional is an isolated sibling site. Classic output and hash stay unchanged.
pro_files = ['index.html', 'styles.css', 'app.js', 'environment.js', 'lounge.js']
media = {key: name for key, name in [('background', 'lounge-background.webp'), ('startup', 'startup.mp3')] if (ROOT / 'professional' / name).is_file()}
pro_files += list(media.values())
pro_digest = hashlib.sha256()
for name in pro_files:
    pro_digest.update(name.encode() + b'\0' + (ROOT / 'professional' / name).read_bytes())
for name in FILES[3:]:
    pro_digest.update(name.encode() + b'\0' + (ROOT / name).read_bytes())
pro_build = pro_digest.hexdigest()[:16]
pro = dist / 'professional'
pro_assets = pro / 'assets' / pro_build
pro_assets.mkdir(parents=True)
for name in pro_files[1:]:
    shutil.copyfile(ROOT / 'professional' / name, pro_assets / name)
for name in FILES[3:]:
    shutil.copyfile(ROOT / name, pro_assets / name)
pro_html = (ROOT / 'professional' / 'index.html').read_text()
pro_html = pro_html.replace('name="ewr-build" content="development"', f'name="ewr-build" content="{pro_build}"')
for name in ['styles.css', 'app.js', 'environment.js', 'lounge.js']:
    pro_html = pro_html.replace(f'"{name}"', f'"assets/{pro_build}/{name}"')
pro_html = pro_html.replace('"../update.js"', f'"assets/{pro_build}/update.js"')
pro_html = pro_html.replace('<script src="'+f'assets/{pro_build}/lounge.js'+'"', '<script>globalThis.EWRLoungeMedia='+json.dumps(media)+'</script><script src="'+f'assets/{pro_build}/lounge.js'+'"')
(pro / 'index.html').write_text(pro_html)
(pro / 'version.json').write_text(json.dumps({'build': pro_build}) + '\n')
print(f'Built EWR Tower Professional {pro_build}')
