# -*- coding: utf-8 -*-
"""
Nigeria: WAEC (WASSCE) and JAMB (UTME) practice, 1000 questions per unit (50 sets × 20, easy → exam level).

  python3 tools/ng_exam.py waec mathematics [slug|n …] [--dry]
  python3 tools/ng_exam.py gen waec mathematics          # only harvest the variants

Sources (tools/ng_exam_units.py):
  ("m", "sss-1", sort)   an NG SSS maths unit (ng_s1/ng_s2/ng_s3.py <sort>)
  ("s", "sss-1", slug)   an NG SSS science unit (gen_ng_science_sssN_<slug>.py)
The generators run in a sandbox (/tmp/claude-0/ng_sb, symlinks to tools) with the random seeds shifted
(run_shift.py), so every run gives a new variant of the unit; variants are pooled, duplicates removed
(names hidden), and the items are spread over 50 sets by their level (the set they came from in the source).
fn makers (w, fn(R, lv)) are generated live (English).
"""
import glob, hashlib, json, os, random, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
SB = "/tmp/claude-0/ng_sb"
VAR = os.path.join(SB, "var")
UPDATED = "2026-12-16"
sys.path.insert(0, HERE)
import ng_common as C
from ws_common import write_unit, balance

EXAMS = {"waec": ("WAEC", "WASSCE", 1900000, "https://www.waecnigeria.org/", 0),
         "jamb": ("JAMB", "UTME", 1950000, "https://www.jamb.gov.ng/", 100)}
TIERS = ["Starter", "Core", "Stretch", "Challenge", "Exam level"]
NAMES = re.compile(r"\b(%s)\b" % "|".join(sorted(set(C.GIRLS + C.BOYS), key=len, reverse=True)))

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
    kind, grade, x = src
    n = grade.split("-")[1]
    if kind == "m":
        return [os.path.join(SB, "tools", "ng_s%s.py" % n), str(x)], os.path.join(SB, "content", "ng", "maths", grade)
    return [os.path.join(SB, "tools", "gen_ng_science_%s%s_%s.py" % (grade.split("-")[0], n, x.replace("-", "_")))], os.path.join(SB, "content", "ng", "science", grade)


def _slug(src):
    if src[0] == "s":
        return src[2]
    for f in glob.glob(os.path.join(ROOT, "content", "ng", "maths", src[1], "*.json")):
        if json.load(open(f))["sort"] == src[2]:
            return os.path.basename(f)[:-5]
    raise KeyError(src)


def _vdir(src):
    return os.path.join(VAR, src[0], src[1], str(src[2]))


def variant(src, k):
    dst = os.path.join(_vdir(src), "%d.json" % k)
    if os.path.exists(dst):
        return dst
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    cmd, outdir = _cmd(src)
    out = os.path.join(outdir, _slug(src) + ".json")
    for t in range(4):
        before = os.path.getmtime(out) if os.path.exists(out) else 0
        r = subprocess.run(["python3", os.path.join(SB, "run_shift.py"), "ng%d" % (k + 1000 * t)] + cmd,
                           cwd=os.path.join(SB, "tools"), capture_output=True, text=True, timeout=900)
        if r.returncode == 0 and os.path.exists(out) and os.path.getmtime(out) != before:
            shutil.copy(out, dst)
            return dst
    return None


def harvest(src, ks):
    """variants ks of one source, one after another (the same output file)"""
    out = []
    for k in ks:
        p = variant(src, k)
        if p:
            out.append(p)
    return out


def key(it):
    q = re.sub(r"\s+", " ", NAMES.sub("N", re.sub(r"<[^>]+>", " ", it["q"]))).strip()
    return q + "|" + re.sub(r"<[^>]+>", "", it["c"][it["a"]])


def pool(srcs, need, k0, step=8, kmax=60):
    """items by source: {src: [(level, item)]} with at least `need` different questions in all (as far as possible)"""
    sandbox()
    got = {s: [] for s in srcs}
    seen = set()
    k = k0
    while True:
        with ThreadPoolExecutor(max_workers=min(8, len(srcs))) as ex:
            res = list(ex.map(lambda s: harvest(s, range(k, k + step)), srcs))
        for s, paths in zip(srcs, res):
            for p in paths:
                u = json.load(open(p))
                for si, st in enumerate(u["sets"]):
                    for it in st["items"]:
                        kk = key(it)
                        if kk in seen:
                            continue
                        seen.add(kk)
                        got[s].append((si, it))
        k += step
        tot = sum(len(v) for v in got.values())
        if tot >= need or k - k0 >= kmax:
            return got, tot


def arrange(got, R, fn=None, fshare=0.0, lvmix=None):
    """50 sets of 20: set si takes items of level si*5//50 (or the nearest), cycling over the sources"""
    by = {s: {l: [] for l in range(5)} for s in got}
    for s, items in got.items():
        for l, it in items:
            by[s][l].append(it)
        for l in range(5):
            R.shuffle(by[s][l])
    srcs = list(got)
    # how many items each source gives per level (spread the sources evenly over the sets)
    sets, used = [], set()
    nf = round(20 * fshare)
    gen_seen = set(key(it) for s in got for _, it in got[s])
    for si in range(50):
        lv = si * 5 // 50
        items = []
        order = (srcs[si % len(srcs):] + srcs[:si % len(srcs)]) if srcs else []
        guard = 0
        while order and len(items) < 20 - nf and guard < 400:
            guard += 1
            s = order[len(items) % len(order)]
            took = False
            for d in (0, 1, -1, 2, -2, 3, -3, 4, -4):
                l = lv + d
                if 0 <= l < 5 and by[s][l]:
                    items.append(by[s][l].pop())
                    took = True
                    break
            if not took:
                order = [x for x in order if x != s]
                if not order:
                    break
        tries = 0
        while len(items) < 20 and fn:
            tries += 1
            assert tries < 20000, ("not enough fn questions", si)
            r = R.random() * sum(w for w, _ in fn)
            for w, f in fn:
                r -= w
                if r <= 0:
                    break
            try:
                it = f(R, si / 49.0)
            except (AssertionError, KeyError, IndexError, ValueError, ZeroDivisionError, TypeError):
                it = None
            if not it:
                continue
            it = fix_item(it)
            if not it:
                continue
            kk = key(it)
            if kk in gen_seen:
                continue
            gen_seen.add(kk)
            items.append(it)
        if len(items) < 20:
            return None, si
        R.shuffle(items)
        sets.append({"title": "%s %d" % (TIERS[si // 10], si % 10 + 1), "items": items})
    return sets, 50


def fix_item(it):
    it = dict(it)
    it = C.localize(it) or it
    it["q"], it["e"] = C.ng_text(it["q"]), C.ng_text(it.get("e", ""))
    it["c"] = [C.ng_text(c) for c in it["c"]]
    if len(set(it["c"])) != 4 or not C.ng_ok(it):
        return None
    return it


def texts(u):
    """body and faq from the first source unit (variant 1), unless given"""
    if u.get("text"):
        return u["text"]["body"], u["text"]["faq"]
    body, faq = "", []
    for s in u["src"]:
        p = variant(s, 1)
        if not p:
            continue
        x = json.load(open(p))
        if not body:
            body = x["body_html"]
        for f in x["faq"]:
            if not re.search(r"NERDC|worksheet|Primary \d|JSS \d|SSS \d", f["q"] + f["a"]) and f["q"] not in [g["q"] for g in faq]:
                faq.append(f)
    return body, faq[:5]


BAD = []


def make(exam, sect, u, sort, dry):
    ename, ptitle, base, url, koff = EXAMS[exam]
    import ng_exam_units as UN
    sname = UN.SECT[exam][sect]
    R = random.Random(base + 1000 * UN.ORDER[exam].index(sect) + sort)
    fn = u.get("fn") or []
    fshare = u.get("fshare", 1.0 if not u["src"] else 0.0)
    if u["src"]:
        need = int(1000 * (1 - fshare) * 1.15)
        got, tot = pool(u["src"], need, koff + 1)
    else:
        got, tot = {}, 0
    sets, n = arrange(got, R, fn, fshare)
    if not sets:
        BAD.append((u["slug"], "only %d sets (%d unique)" % (n, tot)))
        print("SHORT", u["slug"], n, tot)
        return
    body, faq = texts(u)
    title = "%s %s: %s" % (ename, sname, u["title"])
    seo = "%s %s: %s – 1000 %s Practice Questions with Answers" % (ename, sname, u["title"], ptitle)
    meta = ("Free %s (%s) %s practice: 1000 objective questions on %s with answers and explanations, from easy to exam level."
            % (ename, ptitle, sname, u["short"].lower()))
    for t in (title, u["kb"], u["ks"], seo, meta):
        assert "<" not in t, t
    assert len(title) <= 80 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, u["kb"], u["ks"])
    unit = {"slug": u["slug"], "title": title, "seo_title": seo, "short_title": u["title"], "domain": u["dom"],
            "standard_code": "%s %s: %s" % (ename, sname, u["title"]), "standard_url": url,
            "standard_text": u["std"] + " (Practice in the style of the %s %s objective paper.)" % (ename, ptitle),
            "meta_desc": meta, "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": faq, "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    balance(unit["sets"], random.Random("pos:" + exam + u["slug"]))
    if dry:
        per = {}
        for s in sets:
            for it in s["items"]:
                pass
        print(u["slug"], "ok, unique pool", tot)
        if os.environ.get("NGDUMP"):
            json.dump(unit, open(os.path.join(os.environ["NGDUMP"], u["slug"] + ".json"), "w"), ensure_ascii=False, indent=0)
        return
    write_unit("ng", exam, sect, unit)


if __name__ == "__main__":
    import ng_exam_units as UN
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    exam, sect, want = args[0], args[1], args[2:]
    us = UN.units(exam, sect)
    for i, u in enumerate(us, 1):
        if not want or u["slug"] in want or str(i) in want:
            make(exam, sect, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
