"""Read and validate the atlas translation files for the offline build."""
import json
from pathlib import Path

def translations():
    root = Path(__file__).parent
    data = json.loads((root / 'interface.json').read_text(encoding='utf-8'))
    for lang in ('en', 'de', 'pl'):
        places = {}
        for line in (root / f'{lang}.txt').read_text(encoding='utf-8').splitlines():
            if line.startswith('@'):
                id, title, subtitle, *marker = line[1:].split('|')
                assert id not in places
                stop = dict(title=title, subtitle=subtitle, events=[], note='', story=[])
                if marker:
                    stop['markerLabel'], = marker
                places[id] = stop
            elif line.startswith('>'):
                stop['story'].append(line[1:])
            elif line.startswith('!'):
                stop['note'] = line[1:]
            elif line.startswith('+'):
                stop['sources'] = line[1:].split('|')
            elif line:
                event = line.split('|')
                assert len(event) == 3 and all(event), (lang, id, event)
                stop['events'].append(event)
        data[lang]['places'] = places

    assert data['en']['places'].keys() == data['de']['places'].keys() == data['pl']['places'].keys()
    for id, place in data['en']['places'].items():
        for lang in ('de', 'pl'):
            other = data[lang]['places'][id]
            for field in ('events', 'sources', 'story'):
                assert len(place[field]) == len(other[field]), (lang, id, field)
            assert bool(place['note']) == bool(other['note']), (lang, id, 'note')
    return json.dumps(data, ensure_ascii=False, separators=(',', ':'))
