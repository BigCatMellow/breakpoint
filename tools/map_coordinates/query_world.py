"""Search the private Auroa reference index or rank locations near a map point."""
import argparse
import json
import math
from pathlib import Path

MAP_ID = 'AUROA-HD-99cd5b07be5c'


def read_index(path):
    data = json.loads(path.read_text(encoding='utf-8'))
    if data.get('map_id') != MAP_ID or data.get('version') != 1:
        raise ValueError('Wrong map ID or index version')
    rows = data['markers']
    seen = set()
    for r in rows:
        if r['id'] in seen or not all(isinstance(r[k], (int, float)) and not isinstance(r[k], bool) and math.isfinite(r[k]) and 0 <= r[k] <= 1000 for k in ('x', 'y')):
            raise ValueError('Invalid or duplicate marker: ' + str(r['id']))
        seen.add(r['id'])
    return rows


def search(rows, query):
    q = query.casefold().strip()
    if not q:
        raise ValueError('Search cannot be empty')
    return sorted((r for r in rows if q in ' '.join(str(r.get(k, '')) for k in ('id', 'name', 'group', 'province', 'faction')).casefold()), key=lambda r: (r['name'].casefold() != q, r['id'].casefold() != q, r['name'].casefold(), r['id']))


def nearest(rows, x, y):
    if not all(math.isfinite(v) and 0 <= v <= 1000 for v in (x, y)):
        raise ValueError('Point outside the 0–1000 map frame')
    result = []
    for r in rows:
        dx, dy = x-r['x'], y-r['y']
        d = math.hypot(dx, dy)
        result.append(dict(r, distance_grid=round(d, 3), bearing_from_reference_deg=None if d < .0005 else round(math.degrees(math.atan2(dx, -dy))) % 360))
    return sorted(result, key=lambda r: (r['distance_grid'], r['id']))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('index', type=Path)
    p.add_argument('--group', action='append', help='Repeat to include multiple groups')
    p.add_argument('--limit', type=int, default=10)
    sub = p.add_subparsers(dest='action', required=True)
    s = sub.add_parser('search'); s.add_argument('query')
    n = sub.add_parser('near'); n.add_argument('x', type=float); n.add_argument('y', type=float)
    a = p.parse_args()
    try:
        if not 1 <= a.limit <= 1000:
            raise ValueError('Limit must be 1–1000')
        rows = read_index(a.index)
        if a.group:
            rows = [r for r in rows if r['group'] in a.group]
        result = search(rows, a.query) if a.action == 'search' else nearest(rows, a.x, a.y)
        print(json.dumps({'map_id': MAP_ID, 'units': 'image-grid, not meters', 'total': len(result), 'results': result[:a.limit]}, ensure_ascii=True, allow_nan=False, indent=2))
    except (ValueError, KeyError, TypeError, OSError) as e:
        p.error(str(e))


if __name__ == '__main__':
    main()
