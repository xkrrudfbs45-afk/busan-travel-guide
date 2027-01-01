#!/usr/bin/env python3
"""Look up pin coordinates for /guides/busan-map/ from OpenStreetMap (Nominatim).

Run from the repo root when the map gains places:
    python3 scripts/geocode-busan-map.py          # look up places that have no coordinate yet
    python3 scripts/geocode-busan-map.py --all    # look every place up again
    python3 scripts/geocode-busan-map.py --check  # offline check of the committed file (used by CI)

A coordinate is stored as "verified" only when Nominatim's result lies inside
Busan and matches the address the linked guide prints (road name, and house
number when OSM has one) or, for landmarks without an address, the Korean place
name. Everything else is stored as "unverified" and gets no pin: the place stays
in the list with its Google Maps links. Follows the Nominatim usage policy:
one request per second, an identifying User-Agent, results cached in the file.
No API key or paid service is involved.

Some places are not in OpenStreetMap under a searchable name or road address.
Those entries are written by hand with evidence + source_url (a Visit Busan
listing, Korea Tourism Organization TourAPI, an OSM place node, or two
independent map listings that agree) and are kept as written: this script never
overwrites a verified entry that has a source_url, even with --all. --check
validates both kinds.
"""
import ast, json, os, re, sys, time, urllib.parse, urllib.request
from datetime import date

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'content', 'maps', 'busan-map-coords.json')
UA = 'Go2Busan-map-build/1.0 (+https://github.com/xkrrudfbs45-afk/busan-travel-guide)'
BUSAN = (34.88, 35.40, 128.75, 129.32)  # lat min/max, lng min/max (Busan Metropolitan City incl. Gijang)


def load_places():
    src = open(os.path.join(ROOT, 'scripts', 'generate-busan-map.py'), encoding='utf-8').read()
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', None) == 'P':
            return ast.literal_eval(node.value)
    raise SystemExit('P not found')


def in_busan(lat, lng):
    return BUSAN[0] <= lat <= BUSAN[1] and BUSAN[2] <= lng <= BUSAN[3]


def split_query(query):
    """'가게 부산 수영구 민락로19번길 18' -> ('부산 수영구 민락로19번길 18', '민락로19번길', '18')"""
    m = re.search(r'부산\S*\s.*', query)
    if not m:
        return None, None, None
    addr = m.group(0)
    road = re.search(r'([가-힣0-9]+(?:로|길)(?:[0-9]+번길)?)\s*([0-9]+(?:-[0-9]+)?)?', addr.split(' ', 2)[-1])
    return addr, (road.group(1) if road else None), (road.group(2) if road else None)


def nominatim(q):
    url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode({
        'q': q, 'format': 'jsonv2', 'limit': 3, 'countrycodes': 'kr', 'accept-language': 'ko',
        'viewbox': f'{BUSAN[2]},{BUSAN[1]},{BUSAN[3]},{BUSAN[0]}', 'bounded': 1, 'addressdetails': 1})
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    time.sleep(1.1)
    return data


def lookup(name, ko, query):
    addr, road, num = split_query(query)
    tries = []
    if addr:
        tries.append(('address', addr))
    tries.append(('name', ko if ' ' not in ko or not addr else ko.split(' ')[0]))
    for kind, q in tries:
        for r in nominatim(q):
            lat, lng = float(r['lat']), float(r['lon'])
            if not in_busan(lat, lng):
                continue
            disp = r.get('display_name', '')
            a = r.get('address', {})
            if kind == 'address':
                ok_road = bool(road) and road in disp.replace(' ', '')
                hn = a.get('house_number', '')
                ok_num = (not num) or (not hn) or hn == num
                if ok_road and ok_num:
                    return {'lat': round(lat, 6), 'lng': round(lng, 6), 'status': 'verified', 'match': 'address' + ('' if hn else ' (road; OSM has no house number)'),
                            'osm': f"{r.get('osm_type')}/{r.get('osm_id')}", 'display_name': disp, 'query': q}
            else:
                if ko.split(' ')[0].replace(' ', '') in (r.get('name', '') + disp).replace(' ', ''):
                    return {'lat': round(lat, 6), 'lng': round(lng, 6), 'status': 'verified', 'match': 'name',
                            'osm': f"{r.get('osm_type')}/{r.get('osm_id')}", 'display_name': disp, 'query': q}
    return {'status': 'unverified', 'query': tries[0][1]}


def check(data, places):
    names = {p[0] for p in places}
    bad = []
    for n, c in data.get('places', {}).items():
        if n not in names:
            bad.append(f'{n}: not on the map')
        if c.get('status') == 'verified':
            if not in_busan(c['lat'], c['lng']):
                bad.append(f'{n}: outside Busan')
            if not (c.get('osm') or c.get('source_url')):
                bad.append(f'{n}: verified without osm or source_url evidence')
    if bad:
        print('\n'.join(bad)); sys.exit(1)
    v = sum(1 for c in data.get('places', {}).values() if c.get('status') == 'verified')
    print(f'busan-map coords ok: {v} verified of {len(places)} places')


def main():
    places = load_places()
    data = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {'places': {}}
    if '--check' in sys.argv:
        return check(data, places)
    again = '--all' in sys.argv
    out = data.get('places', {})
    for name, ko, area, cat, why, guide, query, local in places:
        cur = out.get(name, {})
        if cur.get('status') == 'verified' and (not again or cur.get('source_url')):
            # Hand-checked entries (source_url) are never replaced by a Nominatim lookup.
            continue
        res = lookup(name, ko, query)
        res['checked'] = date.today().isoformat()
        out[name] = res
        print(f"{res['status']:10} {name} {res.get('match', '')}")
    data = {'_note': 'Pin coordinates for /guides/busan-map/, from OpenStreetMap Nominatim (data © OpenStreetMap contributors, ODbL). Only status=verified entries get a pin. Regenerate with python3 scripts/geocode-busan-map.py.',
            'places': {p[0]: out[p[0]] for p in places if p[0] in out}}
    json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(OUT, 'a', encoding='utf-8').write('\n')
    check(data, places)


if __name__ == '__main__':
    main()
