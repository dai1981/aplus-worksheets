# -*- coding: utf-8 -*-
"""
Ireland / Maths（NCCA: Primary Mathematics Curriculum 2023 — Senior Infants to 6th Class; Junior Cycle Mathematics — 1st to 3rd Year;
Leaving Certificate Mathematics — 5th and 6th Year）。country `ie`、subject `maths`。
UK（England）の Year N の単元をアイルランドの学年に：Year 1 → Senior Infants、Year 2 → 1st Class … Year 7 → 6th Class、
Year 8 → 1st Year、Year 9 → 2nd Year、Year 10 → 3rd Year、Year 11 → 5th Year、Year 12 → 6th Year（力学の単元は除く）。

  python3 tools/ie_math.py gen [Y …]      UK の生成スクリプトを sandbox（tools の symlink の写し）で seed をずらして動かし、出力を VAR に保存
  python3 tools/ie_math.py build [Y …]    VAR の出力を ie_common.ie_text で直して content/ie/maths に書く
seed のずらし方：random.Random.seed を "<元の seed>|<OFF>" に（run_shift）。OFF は "ie{k}-<ファイル名>"（k = 0, 1, 2 … 変種）。
英国だけの内容（ヤードポンド法・VAT 20 %・英国の地名と事実）の問題は落とし、同じ単元の別の変種の同じセットから埋める。
"""
import glob
import json
import os
import random
import re
import shutil
import subprocess
import sys
import ie_common as I
from ws_common import write_unit, balance

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SB = "/tmp/claude-0/ie_sb"
VAR = os.path.join(SB, "var")
SKIP = {"year-5/converting-units", "year-6/converting-units", "year-8/units-and-scale-drawings", "year-5/roman-numerals-to-1000",
        "year-4/roman-numerals", "year-6/pie-charts-and-line-graphs", "year-12/kinematics", "year-12/forces-and-newtons-laws"}
URL = {"P": "https://www.curriculumonline.ie/primary/curriculum-areas/mathematics/",
       "J": "https://www.curriculumonline.ie/junior-cycle/junior-cycle-subjects/mathematics/",
       "S": "https://www.curriculumonline.ie/senior-cycle/senior-cycle-subjects/mathematics/"}
STRANDS = {
    "P": [("Algebra", r"pattern|sequence|algebra|equation|missing"), ("Data and Chance", r"graph|chart|pictogram|tally|data|statistic|mean|chance|probab|table"),
          ("Shape and Space", r"shape|angle|symmetr|line|coordinate|position|direction|reflection|translation|circle|net|turn|2d|3d|polygon"),
          ("Measures", r"time|money|length|mass|capacity|measur|perimeter|area|volume|unit|clock"), ("Number", r".")],
    "J": [("Statistics and Probability", r"probab|statistic|frequency|average|mean|data|scatter|chart|graph-?s?-and|correlation|venn|tree"),
          ("Geometry and Trigonometry", r"angle|triangle|pythagoras|trigonometr|circle|polygon|transformation|similar|congruen|bearing|elevation|prism|volume|area|perimeter|plan|loci|construct|sector|arc|cylinder|sphere|cone"),
          ("Algebra and Functions", r"algebra|equation|express|formula|factoris|expand|inequalit|sequence|graph|quadratic|simultaneous|function|substitut|indices|proportion"),
          ("Number", r".")],
    "S": [("Statistics and Probability", r"probab|statistic|distribution|hypothesis|sampling|data|histogram|cumulative|venn|tree|scatter|box"),
          ("Geometry and Trigonometry", r"trigonometr|circle|vector|angle|triangle|bearing|sine|cosine|chord|tangent|similar|congruen|sector|arc|3d|line|coordinate"),
          ("Functions", r"function|graph|differentiat|integrat|calculus|exponential|logarithm|turning|iteration|velocity|composite|inverse|transformations-of"),
          ("Algebra", r"algebra|equation|quadratic|polynomial|binomial|surd|indices|inequalit|simultaneous|fraction|proof|sequence|series|partial"),
          ("Number", r".")],
}
LEVEL_NAME = {"P": "Primary Mathematics Curriculum (NCCA, 2023)", "J": "Junior Cycle Mathematics specification (NCCA)",
              "S": "Leaving Certificate Mathematics syllabus"}


def modules(y):
    return sorted(os.path.basename(f)[:-3] for f in glob.glob(os.path.join(ROOT, "tools", "gen_uk_maths_y%d_*.py" % y)))


def sandbox():
    if not os.path.isdir(os.path.join(SB, "tools")):
        os.makedirs(SB, exist_ok=True)
        subprocess.check_call(["cp", "-rs", os.path.join(ROOT, "tools"), os.path.join(SB, "tools")])
        os.makedirs(os.path.join(SB, "content"), exist_ok=True)
        shutil.copy(os.path.join(ROOT, "content", "catalog.json"), os.path.join(SB, "content"))
    rs = os.path.join(SB, "run_shift.py")
    if not os.path.exists(rs):
        open(rs, "w").write(RUN_SHIFT)


RUN_SHIFT = '''import random, runpy, sys, os
OFF = sys.argv[1]
path = sys.argv[2]
_seed = random.Random.seed
def seed(self, a=None, version=2):
    return _seed(self, None if a is None else "%r|%s" % (a, OFF), version)
random.Random.seed = seed
random.seed("g|" + OFF)
sys.argv = [path]
sys.path.insert(0, os.path.dirname(path))
os.chdir(os.path.dirname(path))
runpy.run_path(path, run_name="__main__")
'''


def gen_variant(y, mod, k):
    """Variante k eines UK-Moduls erzeugen → VAR/mod/k.json (bei Fehlern mit k + 10, + 20 … neu versuchen)"""
    dst = os.path.join(VAR, mod, "%d.json" % k)
    if os.path.exists(dst):
        return dst
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    outdir = os.path.join(SB, "content", "uk", "maths", "year-%d" % y)
    for t in range(6):
        before = {f: os.path.getmtime(f) for f in glob.glob(os.path.join(outdir, "*.json"))}
        r = subprocess.run(["python3", os.path.join(SB, "run_shift.py"), "ie%d-%s.py" % (k + 10 * t, mod), os.path.join(SB, "tools", mod + ".py")],
                           cwd=os.path.join(SB, "tools"), capture_output=True, text=True, timeout=1200)
        if r.returncode == 0:
            new = [f for f in glob.glob(os.path.join(outdir, "*.json")) if before.get(f) != os.path.getmtime(f)]
            assert len(new) == 1, (mod, new)
            shutil.copy(new[0], dst)
            return dst
    raise RuntimeError("cannot generate %s: %s" % (mod, r.stderr[-400:]))


def gen(years):
    sandbox()
    for y in years:
        for m in modules(y):
            gen_variant(y, m, 0)
            print("gen", y, m, flush=True)


def conv_item(it, lv):
    if I.orig_bad(it):
        return None
    x = dict(it)
    x["q"], x["e"] = I.ie_text(it["q"], lv), I.ie_text(it["e"], lv)
    x["c"] = [I.ie_text(c, lv) for c in it["c"]]
    return None if I.item_bad(x) else x


def used_later(base, si, lv):
    """Fragen der späteren Runden von Variante 0 (die dort noch gebraucht werden)"""
    out = set()
    for st in base["sets"][si + 1:]:
        for it in st["items"]:
            out.add(re.sub(r"\s+", " ", I.ie_text(it["q"], lv)).strip() + "|" + "|".join(sorted(I.ie_text(c, lv) for c in it["c"])))
    return out


def strand(lv, slug, dom):
    for name, rx in STRANDS[lv]:
        if re.search(rx, slug + " " + dom.lower()):
            return name


def build_unit(y, mod):
    gslug, gname, lv = I.GRADES[y]
    base = json.load(open(gen_variant(y, mod, 0)))
    slug = base["slug"]
    if "year-%d/%s" % (y, slug) in SKIP:
        return None
    sets = []
    seen = set()
    for si, st in enumerate(base["sets"]):
        items = []
        k = 0
        while len(items) < 20:
            src = base if k == 0 else json.load(open(gen_variant(y, mod, k)))
            for it in src["sets"][si]["items"]:
                x = conv_item(it, lv)
                key = (re.sub(r"\s+", " ", x["q"]).strip() + "|" + "|".join(sorted(x["c"]))) if x else None
                if x and key not in seen and len(items) < 20:
                    seen.add(key)
                    items.append(x)
            k += 1
            if k >= 4 and len(items) < 20:      # Rest aus anderen Runden desselben Themas (alle Varianten)
                for kk in range(k):
                    v = base if kk == 0 else json.load(open(gen_variant(y, mod, kk)))
                    for sj in list(range(si + 1, 5)) + list(range(0, si)):
                        for it in v["sets"][sj]["items"]:
                            x = conv_item(it, lv)
                            key = (re.sub(r"\s+", " ", x["q"]).strip() + "|" + "|".join(sorted(x["c"]))) if x else None
                            if x and key not in seen and key not in used_later(base, si, lv) and len(items) < 20:
                                seen.add(key)
                                items.append(x)
                if len(items) < 20:
                    raise RuntimeError("not enough clean items: %s set %d (%d)" % (slug, si + 1, len(items)))
        sets.append({"title": I.ie_text(st["title"], lv), "items": items})
    balance(sets, random.Random("ie|" + slug))
    f = lambda t: I.ie_text(t, lv)
    short = f(base["short_title"])
    std = re.sub(r"\s*\([^()]*\)\.?\s*$", "", f(base["standard_text"])).rstrip(".")
    st_name = strand(lv, slug, base.get("domain", ""))
    u = {
        "slug": slug, "title": f(base["title"]),
        "seo_title": "%s – %s Maths Worksheets with Answers (Ireland)" % (short, gname),
        "short_title": short, "domain": st_name,
        "standard_code": "%s · %s" % ({"P": "Primary Mathematics Curriculum", "J": "Junior Cycle Mathematics", "S": "Leaving Certificate Mathematics"}[lv], st_name),
        "standard_url": URL[lv],
        "standard_text": "%s (summary; %s, strand: %s)." % (std, LEVEL_NAME[lv], st_name),
        "meta_desc": f(base["meta_desc"]), "key_big": f(base["key_big"]), "key_sub": f(base["key_sub"]),
        "body_html": f(base["body_html"]),
        "faq": [{"q": f(x["q"]), "a": f(x["a"])} for x in base["faq"] if not re.search(r"Multiplication Tables Check|online check|\bMTC\b", x["q"] + x["a"])],
        "sets": sets, "pdf_url": "", "sort": 0, "updated": I.UPDATED,
    }
    for k in ("title", "short_title", "meta_desc", "key_big", "key_sub", "body_html", "standard_text"):
        assert not I.leak(u[k]), (y, slug, k, I.leak(u[k]), re.sub(r"<[^>]+>", " ", u[k])[:300])
    for x in u["faq"]:
        assert not I.leak(x["q"] + " " + x["a"]), (y, slug, x)
    return u, base.get("sort", 0)


def build(years):
    sandbox()
    for y in years:
        gslug = I.GRADES[y][0]
        out = []
        for m in modules(y):
            r = build_unit(y, m)
            if r:
                out.append(r)
        out.sort(key=lambda r: r[1])
        base = 0
        if y == 12 and os.path.isdir(os.path.join(ROOT, "content", "ie", "maths", gslug)):
            pass
        for i, (u, _) in enumerate(out, 1):
            u["sort"] = i
            write_unit("ie", "maths", gslug, u)


if __name__ == "__main__":
    cmd = sys.argv[1]
    ys = [int(a) for a in sys.argv[2:]] or list(range(1, 13))
    {"gen": gen, "build": build}[cmd](ys)
