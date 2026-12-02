#!/usr/bin/env python3
"""App unit numbers (science app, bunpo screens): every unit gets a fixed number from 500001.
   tools/app_ids.json is the master list. Numbers are only added, never changed or reused,
   because the app stores each unit's questions and history under bunpoCategory{number}.
   Writes site/worksheets/inc/app-ids.json (read by api/app.php).
   Run after adding units:  python3 tools/build_app_ids.py"""
import json, os, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER = os.path.join(ROOT, 'tools', 'app_ids.json')
OUT = os.path.join(ROOT, 'site', 'worksheets', 'inc', 'app-ids.json')
FIRST = 500001

cat = json.load(open(os.path.join(ROOT, 'content', 'catalog.json')))
corder = {c['code']: i for i, c in enumerate(sorted(cat['countries'], key=lambda c: c.get('sort', 0)))}
sorder = {(s['country'], s['slug']): s.get('sort', 0) for s in cat['subjects']}
gorder = {(g['country'], g['subject'], g['slug']): g.get('sort', 0) for g in cat['grades']}

ids = json.load(open(MASTER)) if os.path.exists(MASTER) else {}
units = []
for f in glob.glob(os.path.join(ROOT, 'content', '*', '*', '*', '*.json')):
    u = json.load(open(f))
    p = '%s/%s/%s/%s' % (u['country'], u['subject'], u['grade'], u['slug'])
    units.append((corder.get(u['country'], 999), sorder.get((u['country'], u['subject']), 99),
                  gorder.get((u['country'], u['subject'], u['grade']), 99), u.get('sort', 0), p))
nxt = max(ids.values(), default=FIRST - 1) + 1
added = 0
for *_, p in sorted(units):
    if p not in ids:
        ids[p] = nxt; nxt += 1; added += 1
assert len(set(ids.values())) == len(ids), 'duplicate number'
json.dump(ids, open(MASTER, 'w'), ensure_ascii=False, indent=0, sort_keys=True)
json.dump(ids, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'), sort_keys=True)
print('units %d, added %d, last %d' % (len(ids), added, nxt - 1))
