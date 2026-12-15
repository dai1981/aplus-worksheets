"""python3 build.py <kokugo フォルダ> <出力フォルダ> [ページ …]"""
import os, sys, zlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from engine import load, save, check, balance_sets

src, out = sys.argv[1], sys.argv[2]
only = sys.argv[3:]

JOBS = []
import data_t1, t1
for p, d in data_t1.PAGES.items():
    JOBS.append((p, lambda sets, p=p, d=d, seed=0: t1.build(p, sets, [x for x in d["new"].strip().splitlines() if x.strip()], d["ruby"], d["groups"], seed)))
try:
    import data_t2, t2
    for p, d in data_t2.PAGES.items():
        JOBS.append((p, lambda sets, p=p, d=d, seed=0: t2.build(p, sets, [x for x in d["new"].strip().splitlines() if x.strip()], d["ruby"], d.get("groups", {}), seed, d.get("splits"))))
except ImportError:
    pass
try:
    import others
    JOBS += others.JOBS
except ImportError:
    pass

for page, fn in JOBS:
    if only and page not in only:
        continue
    s, sets = load(os.path.join(src, page + ".html"))
    seed = zlib.crc32(page.encode())
    sets = fn(sets, seed=seed) if "seed" in fn.__code__.co_varnames else fn(sets)
    balance_sets(sets, seed)
    cross = check(sets, page)
    save(s, sets, os.path.join(out, page + ".html"))
    print("ok", page, "cross-set repeats:", cross)
