"""Rebuild the self-contained atlas in site/index.html."""
from base64 import b64encode
import json
import math
from pathlib import Path

from src.locales.load import translations
from src.places import PLACES

root = Path(__file__).resolve().parent
source = root / 'src'
content = (source / 'atlas.html').read_text(encoding='utf-8')
map_data = json.loads((source / 'map-data.json').read_text(encoding='utf-8'))
scale_x = 111195 * math.cos(math.radians(50.373))
locale_payload = translations()
for locale in json.loads(locale_payload).values():
    if 'places' in locale and locale['places'].keys() != set(map_data['anchors']) | {place['id'] for place in PLACES}:
        raise ValueError('Translation stop IDs do not match the atlas')
for place in PLACES:
    lat, lon = place['location']
    map_data['anchors'][place['id']] = [
        round((lon - 16.3) * scale_x, 1),
        round((50.373 - lat) * 111195, 1),
    ]

# The three original films belong to stops defined in atlas.html.
film_ids = ('kasna', 'kostel', 'betlem', *(place['id'] for place in PLACES if place['film']))
film_scripts = []
for name in film_ids:
    scene = root / 'animations' / name
    for kind, asset in (('poster', 'poster.jpg'), ('data', name + '.mp4')):
        encoded = b64encode((scene / asset).read_bytes()).decode('ascii')
        film_scripts.append(f'<script id="film-{name}-{kind}" type="text/plain">{encoded}</script>')

slots = {
    '__MAP_DATA__': json.dumps(map_data, ensure_ascii=False, separators=(',', ':')),
    '__PLACES__': json.dumps(PLACES, ensure_ascii=False),
    '__LOCALES__': locale_payload,
    '__FILM_SCRIPTS__': '\n'.join(film_scripts),
}
for slot, value in slots.items():
    if content.count(slot) != 1:
        raise ValueError(f'Expected one template slot for {slot}')
    content = content.replace(slot, value)

output = root / 'site' / 'index.html'
output.parent.mkdir(exist_ok=True)
output.write_text(content, encoding='utf-8')
