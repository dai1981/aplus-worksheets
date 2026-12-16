# -*- coding: utf-8 -*-
"""
US adult exams, 1000 questions per unit (50 sets × 20, easy → test level), built like us_ap.py.
country `us`, subjects:
  ged      (GED: math, reasoning-through-language-arts, science, social-studies)   units: us_ged_units.py
  asvab    (ASVAB subtests)                                                         units: us_asvab_units.py
  python3 tools/us_adult.py ged math [slug|n …] [--dry]

Sources are this site's US generators (math Grade 6–8, Algebra 1, Geometry; ELA Grade 4–12; science Grade 6–8 and
high school; social studies; computer science): they run in the AP sandbox with shifted random seeds, the variants are
pooled (duplicates removed, names hidden) and spread over the 50 sets by level (us_ap.pool, uk_gcse_exam.arrange).
Own makers (us_ap_own.MAKERS, plus the exam's own module) fill topics the sources do not cover.
seed: BASE[subject] + 1000 × area + sort.
"""
import importlib, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ws_common import write_unit, balance
import uk_gcse_exam as G
import us_ap as A

UPDATED = "2026-12-16"
BASE = {"ged": 2200000, "asvab": 2300000}
RUNNER = {"social-studies": "us_ss.py", "ela": "ela_run.py", "computer-science": "us_cs.py", "sat": "us_sat.py", "act": "us_act.py",
          "11-plus": "uk_11p.py"}
A.FAQ_BAD = re.compile(A.FAQ_BAD.pattern + r"|\bSAT\b|\bACT\b|\bAP\b|reporting category|Integrating Essential Skills|College Board|11\+", A.FAQ_BAD.flags)
A.LEAK = re.compile(A.LEAK.pattern.replace("|India|Indian|", "|India(?!n)|") + r"|\bGrade [1-8]\b|\b[Gg]rades? [1-8]\b|\bAP (?:Biology|Chemistry|Physics|exam)|C3 Framework|CSTA|\bSAT\b|\bACT\b")


def script(src):
    if "@" in src:
        path, sc = src.split("@")
        return [sc, path.split("/")[-1]]
    cc, subj, grade, slug = src.split("/")
    if subj in RUNNER:
        return [RUNNER[subj], grade, slug]
    if subj == "math" and grade.startswith("grade-"):
        return [_math_script(grade, slug)]
    return A.__dict__["_script0"](src)


_MS = {}


def _math_script(grade, slug):
    """Grade 6–8 math generators are not named after their slugs: find the one that writes the slug"""
    k = (grade, slug)
    if k not in _MS:
        p = "gen_us_math_g%s_%s.py" % (grade[-1], slug.replace("-", "_"))
        assert os.path.exists(os.path.join(HERE, p)), (grade, slug)
        return p
    return _MS[k]


def _ms_init():
    if True:
        import glob
        for f in glob.glob(os.path.join(HERE, "gen_us_math_g[1-8]_*.py")):
            t = open(f).read()
            for g, sl in re.findall(r'"grade": "(grade-\d)", "slug": "([a-z0-9-]+)"', t):
                _MS.setdefault((g, sl), os.path.basename(f))
            m = re.search(r'"slug": "([a-z0-9-]+)"', t)
            g = "grade-" + re.search(r"_g(\d)_", f).group(1)
            if m:
                _MS.setdefault((g, m.group(1)), os.path.basename(f))


_ms_init()


_FX0 = A.fx
_YR = re.compile(r"\b((?:[Ii]n|[Aa]round|[Aa]bout|[Bb]y|circa|[Ss]ince|[Uu]ntil|[Ff]rom|[Bb]efore|[Aa]fter|[Tt]he|early|late|mid-|[Dd]uring) )(1),(\d\d\d)\b")


def fx(s):
    s = _FX0(s)
    s = re.sub(r"\b([12]),(\d\d0s)\b", r"\1\2", s)
    return _YR.sub(r"\1\2\3", s)


A.fx = fx
A._script0 = A.script
A.script = script


def refresh_sandbox():
    """link tools files added after the AP sandbox was made"""
    A.sandbox()
    T = os.path.join(A.SB, "tools")
    for root, dirs, files in os.walk(HERE):
        if "__pycache__" in root:
            continue
        rel = os.path.relpath(root, HERE)
        os.makedirs(os.path.join(T, rel), exist_ok=True)
        for f in files:
            dst = os.path.join(T, rel, f)
            if not os.path.lexists(dst):
                os.symlink(os.path.join(root, f), dst)


refresh_sandbox()


def make(subj, area, u, sort, dry):
    UN = importlib.import_module("us_%s_units" % subj)
    cname, url, std0 = UN.SECT[area]
    R = random.Random(BASE[subj] + 1000 * (UN.ORDER.index(area) + 1) + sort)
    A.DROP = re.compile(u["drop"]) if u.get("drop") else None
    if hasattr(UN, "OWN"):
        import us_ap_own
        us_ap_own.MAKERS.update(UN.OWN)
    got, tot = A.pool(u["src"], 1150, own=u.get("own"), cap=u.get("cap"))
    sets, n = G.arrange(got, R)
    if not sets:
        A.BAD.append((u["slug"], "only %d sets (%d unique)" % (n, tot)))
        print("SHORT", u["slug"], n, tot, flush=True)
        return
    if u.get("body"):
        body, faq = u["body"], u["faq"]
    else:
        v = dict(u)
        v["src"] = sorted(u["src"], key=lambda x: x.startswith(("us/sat/", "us/act/", "uk/", "us/ap/")))
        body, faq = A.texts(v)
    for a, b in UN.BODY_FIX:
        body = re.sub(a, b, body)
    title = "%s %s: %s" % (UN.NAME, cname, u["title"])
    seo = "%s %s %s – 1000 Practice Questions with Answers" % (UN.NAME, cname, u["title"])
    meta = ("Free %s %s practice: 1000 questions on %s with answers and explanations, from the basics to test level."
            % (UN.NAME, cname, u["short"].lower()))
    for t in (title, u["kb"], u["ks"], seo, meta):
        assert "<" not in t, t
    assert len(title) <= 90 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, u["kb"], u["ks"])
    unit = {"slug": u["slug"], "title": title, "seo_title": seo, "short_title": u["short"], "domain": u["dom"],
            "standard_code": "%s %s: %s" % (UN.NAME, cname, u["code"]), "standard_url": url,
            "standard_text": u["std"] + " (" + std0 + ")",
            "meta_desc": meta, "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": faq, "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    lk = A.LEAK.findall(A.plain(body + " " + " ".join(f["q"] + " " + f["a"] for f in faq)))
    if lk:
        A.BAD.append((u["slug"], lk[:5]))
    balance(unit["sets"], random.Random("pos:%s%s" % (subj, u["slug"])))
    print(u["slug"], "unique pool", tot, flush=True)
    if dry:
        if os.environ.get("ADDUMP"):
            json.dump(unit, open(os.path.join(os.environ["ADDUMP"], u["slug"] + ".json"), "w"), ensure_ascii=False, indent=0)
        return
    write_unit("us", subj, area, unit)


if __name__ == "__main__":
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    subj, area, want = args[0], args[1], args[2:]
    UN = importlib.import_module("us_%s_units" % subj)
    for i, u in enumerate(UN.units(area), 1):
        if not want or u["slug"] in want or str(i) in want:
            make(subj, area, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in A.BAD:
        print("BAD", b)
