# -*- coding: utf-8 -*-
"""
UK: GCSE practice, 1000 questions per unit (50 sets × 20, easy → exam level).
country `uk`, subject `gcse` (name "GCSE"), grade = the GCSE subject:
  mathematics, biology, chemistry, physics, english-language, computer-science

  python3 tools/uk_gcse_exam.py mathematics [slug|n …] [--dry]

Sources (tools/uk_gcse_exam_units.py) are this site's England units:
  ("maths", "year-10", slug)      tools/gen_uk_maths_y10_<slug>.py
  ("science", "year-11", slug)    tools/gen_uk_science_y11_<slug>.py
  ("english", "year-9", slug)     tools/uk_eng.py year-9 <slug>
  ("computing", "year-10", slug)  tools/uk_cs.py year-10 <slug>
The generators run in a sandbox (/tmp/claude-0/uk_gcse_sb, symlinks to tools) with the random seeds shifted
(run_shift.py), so every run gives a new variant of the unit; variants are pooled, duplicates removed
(names hidden), and the items are spread over the 50 sets by their level (the set they came from).
seed: 2000000 + 1000 × subject + sort.
"""
import glob, json, os, random, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
SB = "/tmp/claude-0/uk_gcse_sb"
VAR = os.path.join(SB, "var")
UPDATED = "2026-12-16"
TIMEOUT = 900            # seconds per generator run (some generators loop with an unlucky seed)
sys.path.insert(0, HERE)
from ws_common import write_unit, balance
import uk_ks3

TIERS = ["Starter", "Core", "Stretch", "Challenge", "Exam level"]
NAMES = re.compile(r"\b(%s)\b" % "|".join(sorted(set(uk_ks3.GIRLS + uk_ks3.BOYS), key=len, reverse=True)))
LEAK = re.compile(r"\b(Year (?:[1-9]|1[0-3])\b|KS[1-5]\b|[Kk]ey [Ss]tage|A[ -]level|SATs?\b|11\+|National Curriculum|programmes? of study)")

RUN_SHIFT = '''import random, runpy, sys, os
OFF = sys.argv[1]
path = sys.argv[2]
_seed = random.Random.seed
def seed(self, a=None, version=2):
    return _seed(self, None if a is None else "%r|%s" % (a, OFF), version)
random.Random.seed = seed
random.seed("g|" + OFF)
sys.argv = [path] + sys.argv[3:]
sys.path.insert(0, os.path.dirname(path))
os.chdir(os.path.dirname(path))
runpy.run_path(path, run_name="__main__")
'''


def sandbox():
    if not os.path.isdir(os.path.join(SB, "tools")):
        os.makedirs(SB, exist_ok=True)
        subprocess.check_call(["cp", "-rs", HERE, os.path.join(SB, "tools")])
    os.makedirs(os.path.join(SB, "content"), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "content", "catalog.json"), os.path.join(SB, "content"))
    open(os.path.join(SB, "run_shift.py"), "w").write(RUN_SHIFT)


def _cmd(src):
    subj, grade, slug = src
    y = grade.split("-")[1]
    T = os.path.join(SB, "tools")
    if subj in ("maths", "science"):
        cmd = [os.path.join(T, "gen_uk_%s_y%s_%s.py" % (subj, y, slug.replace("-", "_")))]
    elif subj == "english":
        cmd = [os.path.join(T, "uk_eng.py"), grade, slug]
    else:
        cmd = [os.path.join(T, "uk_cs.py"), grade, slug]
    return cmd, os.path.join(SB, "content", "uk", subj, grade, slug + ".json")


def _vdir(src):
    return os.path.join(VAR, *src)


def variant(src, k):
    dst = os.path.join(_vdir(src), "%d.json" % k)
    if os.path.exists(dst):
        return dst
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    cmd, out = _cmd(src)
    for t in range(3):
        before = os.path.getmtime(out) if os.path.exists(out) else 0
        try:
            r = subprocess.run(["python3", os.path.join(SB, "run_shift.py"), "gc%d" % (k + 1000 * t)] + cmd,
                               cwd=os.path.join(SB, "tools"), capture_output=True, text=True, timeout=TIMEOUT)
        except subprocess.TimeoutExpired:
            continue
        if r.returncode == 0 and os.path.exists(out) and os.path.getmtime(out) != before:
            shutil.copy(out, dst)
            return dst
    if k == 1:
        print("FAIL", src, (r.stderr or "")[-400:], flush=True)
    return None


def harvest(src, ks):
    return [p for p in (variant(src, k) for k in ks) if p]


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()


def key(it):
    q = re.sub(r"\s+", " ", NAMES.sub("N", re.sub(r"<[^>]+>", " ", it["q"]))).strip()
    return q + "|" + plain(it["c"][it["a"]])


SING = re.compile(r"(?<![\d.,/])\b1 (minute|hour|mark|day|second|metre|year|week)s\b")


def sing(it):
    it["q"] = SING.sub(r"1 \1", it["q"])
    it["c"] = [SING.sub(r"1 \1", c) for c in it["c"]]
    return it


def ok_item(it):
    sing(it)
    if len({plain(c) for c in it["c"]}) != 4:
        return False
    return not LEAK.search(plain(" ".join([it["q"], it.get("e", "")] + list(it["c"]))))


def pool(srcs, need, step=8, kmax=64, own=None):
    sandbox()
    srcs = list(dict.fromkeys(srcs))   # a source listed twice would be generated twice at once
    got = {s: [] for s in srcs}
    seen = set()
    k = 1
    while True:
        res = []
        if srcs:
            with ThreadPoolExecutor(max_workers=min(8, len(srcs))) as ex:
                res = list(ex.map(lambda s: harvest(s, range(k, k + step)), srcs))
        for s, paths in zip(srcs, res):
            for p in paths:
                try:
                    u = json.load(open(p))
                except ValueError:
                    continue
                for si, st in enumerate(u["sets"]):
                    for it in st["items"]:
                        if not ok_item(it):
                            continue
                        kk = key(it)
                        if kk in seen:
                            continue
                        seen.add(kk)
                        got[s].append((si * 5 // len(u["sets"]), it))
        k += step
        tot = sum(len(v) for v in got.values())
        if own and not got.get("own"):
            got["own"] = own_items(own, seen)
            tot = sum(len(v) for v in got.values())
        print("  pool k=%d: %d" % (k - 1, tot), {(s[2] if isinstance(s, tuple) else s): len(v) for s, v in got.items()}, flush=True)
        if tot >= need or k - 1 >= kmax:
            return got, tot


def own_items(name, seen, n=900, tries=40000):
    """own makers (uk_gcse_own.MAKERS[name]) as one more source"""
    import uk_gcse_own
    if ":" in name:
        name, n = name.split(":")[0], int(name.split(":")[1])
    mk = uk_gcse_own.MAKERS[name]
    R = random.Random("own:" + name)
    out = []
    tot = sum(w for w, _ in mk)
    for t in range(tries):
        if len(out) >= n:
            break
        lv = R.random()
        r = R.random() * tot
        for w, f in mk:
            r -= w
            if r <= 0:
                break
        it = f(R, lv)
        if not it or not ok_item(it):
            continue
        kk = key(it)
        if kk in seen:
            continue
        seen.add(kk)
        out.append((min(4, int(lv * 5)), it))
    return out


def arrange(got, R):
    """50 sets of 20: set si takes items of level si*5//50 (or the nearest), cycling over the sources"""
    by = {s: {l: [] for l in range(5)} for s in got}
    for s, items in got.items():
        for l, it in items:
            by[s][l].append(it)
        for l in range(5):
            R.shuffle(by[s][l])
    srcs = list(got)
    sets = []
    for si in range(50):
        lv = si * 5 // 50
        items = []
        order = srcs[si % len(srcs):] + srcs[:si % len(srcs)]
        i = 0
        while order and len(items) < 20:
            s = order[i % len(order)]
            took = False
            for d in (0, 1, -1, 2, -2, 3, -3, 4, -4):
                l = lv + d
                if 0 <= l < 5 and by[s][l]:
                    items.append(by[s][l].pop())
                    took = True
                    break
            if took:
                i += 1
            else:
                order = [x for x in order if x != s]
        if len(items) < 20:
            return None, si
        R.shuffle(items)
        sets.append({"title": "%s %d" % (TIERS[si // 10], si % 10 + 1), "items": items})
    return sets, 50


FAQ_BAD = re.compile(r"worksheet|Year \d|KS\d|[Kk]ey [Ss]tage|National Curriculum|programmes? of study")


def texts(u):
    if u.get("body"):
        return u["body"], u.get("faq", [])
    body, faq = "", []
    for s in u["src"]:
        p = variant(s, 1)
        if not p:
            continue
        x = json.load(open(p))
        if not body:
            body = x["body_html"]
        for f in x["faq"]:
            if not FAQ_BAD.search(f["q"] + f["a"]) and f["q"] not in [g["q"] for g in faq]:
                faq.append(f)
    return body, faq[:5]


BAD = []


def make(sect, u, sort, dry):
    import uk_gcse_exam_units as UN
    sname, url, std0 = UN.SECT[sect]
    R = random.Random(2000000 + 1000 * (UN.ORDER.index(sect) + 1) + sort)
    got, tot = pool(u["src"], 1150, own=u.get("own"))
    sets, n = arrange(got, R)
    if not sets:
        BAD.append((u["slug"], "only %d sets (%d unique)" % (n, tot)))
        print("SHORT", u["slug"], n, tot, flush=True)
        return
    body, faq = texts(u)
    for a, b in UN.BODY_FIX:
        body = re.sub(a, b, body)
    title = "GCSE %s: %s" % (sname, u["title"])
    seo = "GCSE %s: %s – 1000 Exam Practice Questions with Answers" % (sname, u["title"])
    meta = ("Free GCSE %s revision: 1000 exam-style questions on %s with answers and explanations, from Foundation basics to Higher exam level."
            % (sname, u["short"].lower()))
    for t in (title, u["kb"], u["ks"], seo, meta):
        assert "<" not in t, t
    assert len(title) <= 80 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, u["kb"], u["ks"])
    unit = {"slug": u["slug"], "title": title, "seo_title": seo, "short_title": u["short"], "domain": u["dom"],
            "standard_code": "GCSE %s: %s" % (sname, u["dom"]), "standard_url": url,
            "standard_text": u["std"] + " (" + std0 + ")",
            "meta_desc": meta, "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": faq, "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    if LEAK.search(plain(body + " " + " ".join(f["q"] + " " + f["a"] for f in faq))):
        BAD.append((u["slug"], LEAK.findall(plain(body))[:5]))
    balance(unit["sets"], random.Random("pos:gcse" + u["slug"]))
    print(u["slug"], "unique pool", tot, flush=True)
    if dry:
        if os.environ.get("GCDUMP"):
            json.dump(unit, open(os.path.join(os.environ["GCDUMP"], u["slug"] + ".json"), "w"), ensure_ascii=False, indent=0)
        return
    write_unit("uk", "gcse", sect, unit)


if __name__ == "__main__":
    import uk_gcse_exam_units as UN
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    sect, want = args[0], args[1:]
    us = UN.units(sect)
    for i, u in enumerate(us, 1):
        if not want or u["slug"] in want or str(i) in want:
            make(sect, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
