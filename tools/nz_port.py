# -*- coding: utf-8 -*-
"""
New Zealand: オーストラリアの単元を NZ の学年に移す（AU Year N → NZ Year N + 1、Foundation → Year 1）。
  python3 tools/nz_port.py gen SUBJECT [auYear …]     AU の生成を sandbox で seed をずらして動かし、VAR/SUBJECT/auYear/slug/k.json に保存
  python3 tools/nz_port.py build SUBJECT [auYear …]   nz_common.nz_text で直して content/nz/SUBJECT/year-N に書く（--check は書かずに漏れを出す）
subject: maths・science・english・digital-technologies。auYear は 0（Foundation）〜12。
The New Zealand Curriculum (Years 1–10: maths and English refreshed 2025, phases 1–4) と NCEA（Years 11–13）。
"""
import glob
import json
import os
import random
import re
import shutil
import subprocess
import sys
import nz_common as N
import ie_math as M
from ws_common import write_unit, balance

SB, ROOT = M.SB, M.ROOT
VAR = os.path.join(SB, "nzvar")
AUG = lambda y: "foundation" if y == 0 else "year-%d" % y


def _files(pat):
    return [[os.path.basename(f)] for f in sorted(glob.glob(os.path.join(ROOT, "tools", pat)))]


def _maths_jobs(y):
    if y <= 8:
        return _files("gen_au_maths_%s_*.py" % ("f" if y == 0 else "y%d" % y))
    import importlib
    if y in (9, 10):
        return [["au_y910.py", u[2]] for u in importlib.import_module("au_y910").UNITS if u[0] == y]
    return [["au_senior.py", u[2]] for u in importlib.import_module("au_senior").UNITS if u[0] == y]


CONF = {
    "maths": dict(jobs=_maths_jobs, years=range(0, 13), name="Maths",
                  skip={"year-8/time-zones-and-duration", "year-6/timetables-and-itineraries", "year-1/word-problems-and-money", "year-2/money",
                        "year-3/money", "year-4/money-and-financial-problems", "year-2/calendars-and-dates"}),
    "science": dict(jobs=lambda y: _files("gen_au_science_%s_*.py" % ("f" if y == 0 else "y%d" % y)), years=range(0, 13), name="Science", skip=set()),
    "english": dict(jobs=lambda y: [["au_eng.py", AUG(y)]] if y <= 10 else [["au_sr_eng.py", AUG(y)]], years=range(0, 13), name="English", skip=set()),
    "digital-technologies": dict(jobs=lambda y: [["au_cs.py", AUG(y)]], years=range(0, 11), name="Digital Technologies",
                                 skip={"year-10/privacy-law-and-ethics"}),
}
NZC = "https://newzealandcurriculum.tahurangi.education.govt.nz/"
NCEA = "https://ncea.education.govt.nz/"


def phase(n):
    return 1 if n <= 3 else 2 if n <= 6 else 3 if n <= 8 else 4


def domain(subj, n, dom, slug):
    d = dom.lower()
    if subj == "maths":
        if n >= 12:
            if re.search(r"differentiat|integrat|calculus|derivative|kinematic|limit|rates-of-change|stationary|tangent", slug):
                return "Calculus"
            if re.search(r"probab|distribution|statistic|sampling|hypothesis|binomial|normal|data", slug):
                return "Statistics and Probability"
            if re.search(r"trig|vector|radian|circle|sector|geometry", slug):
                return "Geometry and Trigonometry"
            return "Algebra"
        return {"space": "Geometry"}.get(d, dom)
    if subj == "science":
        if n >= 12:
            return {"Earth and Environmental Science": "Earth and Space Science"}.get(dom, dom)
        return {"biological sciences": "Living World", "chemical sciences": "Material World", "physical sciences": "Physical World",
                "earth and space sciences": "Planet Earth and Beyond", "science inquiry": "Nature of Science"}.get(d, "Nature of Science")
    if subj == "english":
        if re.search(r"spoken", d):
            return "Oral language"
        if re.search(r"reading|vocabulary|literature|literacy", d):
            return "Reading"
        return "Writing"
    if re.search(r"data|generating|producing|acquiring", d):
        return "Computational thinking for digital technologies"
    return "Designing and developing digital outcomes"


def code_of(subj, n, dom):
    if subj == "maths":
        if n >= 11:
            return "NCEA Level %d Mathematics and Statistics · %s" % (n - 10, dom)
        return "NZ Curriculum Mathematics and Statistics · Phase %d · %s" % (phase(n), dom)
    if subj == "science":
        if n >= 12:
            return "NCEA Level %d %s" % (n - 10, dom)
        if n == 11:
            return "NCEA Level 1 Science · " + dom
        return "NZ Curriculum Science · " + dom
    if subj == "english":
        if n >= 11:
            return "NCEA Level %d English · %s" % (n - 10, dom)
        return "NZ Curriculum English · Phase %d · %s" % (phase(n), dom)
    if n >= 11:
        return "NCEA Level 1 Digital Technologies · " + dom
    return "NZ Curriculum Technology · " + dom


def curr_name(subj, n):
    if n >= 11:
        return {"maths": "NCEA Level %d Mathematics and Statistics" % (n - 10), "science": "NCEA Level %d science" % (n - 10),
                "english": "NCEA Level %d English" % (n - 10), "digital-technologies": "NCEA Level 1 Digital Technologies"}[subj]
    return {"maths": "The New Zealand Curriculum: Mathematics and Statistics (2025), Phase %d" % phase(n),
            "science": "The New Zealand Curriculum: Science",
            "english": "The New Zealand Curriculum: English (2025), Phase %d" % phase(n),
            "digital-technologies": "The New Zealand Curriculum: Technology (digital technologies)"}[subj]


def outdir(subj, y):
    return os.path.join(SB, "content", "au", subj, AUG(y))


def gen_job(subj, y, job, k):
    od = outdir(subj, y)
    os.makedirs(od, exist_ok=True)
    r = None
    for t in range(6):
        before = {f: os.path.getmtime(f) for f in glob.glob(os.path.join(od, "*.json"))}
        r = subprocess.run(["python3", os.path.join(SB, "run_shift.py"), "nz%d-%s" % (k + 10 * t, "-".join(job)), os.path.join(SB, "tools", job[0])] + job[1:],
                           cwd=os.path.join(SB, "tools"), capture_output=True, text=True, timeout=3000)
        new = [f for f in glob.glob(os.path.join(od, "*.json")) if before.get(f) != os.path.getmtime(f)]
        if r.returncode == 0 or (len(new) > 1):
            for f in new:
                slug = os.path.basename(f)[:-5]
                d = os.path.join(VAR, subj, str(y), slug)
                os.makedirs(d, exist_ok=True)
                json.dump(job if len(new) == 1 or len(job) > 1 else job + [slug], open(os.path.join(d, "job.json"), "w"))
                dst = os.path.join(d, "%d.json" % k)
                if not os.path.exists(dst):
                    shutil.copy(f, dst)
            if r.returncode == 0:
                return
    print("cannot run %s %s: %s" % (subj, job, (r.stderr or "")[-300:]), flush=True)


def gen(subj, years):
    M.sandbox()
    open(os.path.join(SB, "run_shift.py"), "w").write(M.RUN_SHIFT.replace("sys.argv = [path]", "sys.argv = [path] + sys.argv[3:]"))
    for y in years:
        for job in CONF[subj]["jobs"](y):
            gen_job(subj, y, job, 0)
            print("gen", subj, y, job, flush=True)


def variant(subj, y, slug, k):
    f = os.path.join(VAR, subj, str(y), slug, "%d.json" % k)
    if not os.path.exists(f):
        job = json.load(open(os.path.join(VAR, subj, str(y), slug, "job.json")))
        gen_job(subj, y, job, k)
    return json.load(open(f)) if os.path.exists(f) else None


SUBJ = [None]


def conv_item(it):
    if N.orig_bad(it):
        if SUBJ[0] != "maths":
            return None
        it = N.swap_item(it)
        if N.orig_bad(it):
            return None
    x = dict(it)
    x["q"], x["e"] = N.nz_text(it["q"]), N.nz_text(it["e"])
    x["c"] = [N.nz_text(c) for c in it["c"]]
    return None if N.item_bad(x) else N.gst_item(x)


def key_of(x):
    # 問題文と正解で見る（同じ問題が誤答の違いだけで何度も入らないように。図の問題は図も含めた問題文で別になる）
    return re.sub(r"\s+", " ", x["q"]).strip() + "|" + x["c"][x["a"]]


ISSUES = []
RENAME = {"standard-australian-english": "standard-english", "standard-australian-english-verb-forms": "standard-english-verb-forms"}


def build_unit(subj, y, slug, check=False):
    n = y + N.OFFSET
    SUBJ[0] = subj
    base = variant(subj, y, slug, 0)
    out_slug = RENAME.get(slug, slug)
    later = lambda si: {key_of(c) for st in base["sets"][si + 1:] for it in st["items"] for c in [conv_item(it)] if c}
    sets, seen = [], set()
    for si, st in enumerate(base["sets"]):
        items, k = [], 0
        while len(items) < 20 and k < 7:
            src = base if k == 0 else variant(subj, y, slug, k)
            k += 1
            if src is None:
                continue
            for it in src["sets"][si]["items"]:
                x = conv_item(it)
                if x and key_of(x) not in seen and len(items) < 20:
                    seen.add(key_of(x))
                    items.append(x)
        for relax in (False, True):
          if len(items) < 20:
            lt = later(si)
            for kk in range(k):
                v = base if kk == 0 else variant(subj, y, slug, kk)
                for sj in list(range(si + 1, 5)) + list(range(0, si)):
                    for it in (v["sets"][sj]["items"] if v else []):
                        x = conv_item(it)
                        if x and key_of(x) not in seen and (key_of(x) not in lt or relax) and len(items) < 20:
                            seen.add(key_of(x))
                            items.append(x)
        if len(items) < 20:                      # 最後の手: 誤答の違う同じ問題で埋める（選択肢の組で見る）
            ok = {re.sub(r"\s+", " ", x["q"]).strip() + "|" + "|".join(sorted(x["c"])) for st2 in sets for x in st2["items"]} | {re.sub(r"\s+", " ", x["q"]).strip() + "|" + "|".join(sorted(x["c"])) for x in items}
            for kk in range(k):
                v = base if kk == 0 else variant(subj, y, slug, kk)
                for it in (v["sets"][si]["items"] if v else []):
                    x = conv_item(it)
                    kx = re.sub(r"\s+", " ", x["q"]).strip() + "|" + "|".join(sorted(x["c"])) if x else None
                    if x and kx not in ok and len(items) < 20:
                        ok.add(kx)
                        items.append(x)
        if len(items) < 20:
            ISSUES.append("%s %s/%s set %d: only %d items" % (subj, AUG(y), slug, si + 1, len(items)))
            return None
        sets.append({"title": N.fix_title(st["title"]), "items": items})
    balance(sets, random.Random("nz|" + subj + "|" + slug))
    f = N.nz_text
    short = N.fix_title(base["short_title"])
    short = short[:1].upper() + short[1:]
    dom = domain(subj, n, base.get("domain", ""), slug)
    std = re.sub(r"\s*\([^()]*\)\.?\s*$", "", N.fix_std(base["standard_text"])).rstrip(".")
    sj = CONF[subj]["name"] if not (subj == "science" and n >= 12) else dom
    gname = "Year %d" % n
    gname = "Year %d" % n
    g = lambda t: N.gst_text(N.fix_text(f(t)))
    faq = [{"q": g(x["q"]), "a": g(x["a"])} for x in base["faq"] if not re.search(r"NAPLAN|Australian Curriculum|AC9", x["q"] + " " + x["a"])]
    faq = [x for x in faq if not N.leak(x["q"] + " " + x["a"])]
    body, removed = N.clean_body(f(base["body_html"]))
    meta = g(base["meta_desc"])
    if N.leak(meta):
        meta = "Free %s %s worksheets on %s: %s. 100 practice questions with answers and a printable worksheet." % (
            gname, CONF[subj]["name"] if subj != "maths" else "maths", short[0].lower() + short[1:] if not short[:2].isupper() else short,
            ", ".join(s_["title"][0].lower() + s_["title"][1:] for s_ in sets[:4]))
    u = {
        "slug": out_slug, "title": N.fix_title(base["title"]),
        "seo_title": "%s – %s %s Worksheets with Answers (New Zealand)" % (short, gname, sj),
        "short_title": short, "domain": dom, "standard_code": code_of(subj, n, dom), "standard_url": NCEA if n >= 11 else NZC,
        "standard_text": "%s (summary; %s, %s)." % (std, curr_name(subj, n), dom),
        "meta_desc": meta, "key_big": g(base["key_big"]), "key_sub": g(base["key_sub"]),
        "body_html": body, "faq": faq,
        "sets": sets, "pdf_url": "", "sort": 0, "updated": N.UPDATED,
    }
    bad = []
    plain = lambda h: len(re.sub(r"<svg.*?</svg>|<[^>]*>", "", h, flags=re.S))
    if removed > 5 or plain(body) < 0.6 * plain(f(base["body_html"])):
        bad.append(("body removed", removed))
    if not faq:
        bad.append(("faq", "none left"))
    for kk in ("title", "short_title", "meta_desc", "key_big", "key_sub", "body_html", "standard_text", "seo_title"):
        if N.leak(u[kk]):
            bad.append((kk, N.leak(u[kk])))
    for x in u["faq"]:
        if N.leak(x["q"] + " " + x["a"]):
            bad.append(("faq", N.leak(x["q"] + " " + x["a"])))
    for kk in ("meta_desc", "key_big", "key_sub", "body_html"):
        u[kk] = N.gst_text(u[kk])
    for x in u["faq"]:
        x["a"] = N.gst_text(x["a"])
    if bad:
        ISSUES.append("%s %s/%s text: %s" % (subj, AUG(y), slug, bad))
        return None
    return u, base.get("sort", 0)


def build(subj, years, check=False):
    for y in years:
        if y not in CONF[subj]["years"]:
            continue
        rs = []
        for d in sorted(glob.glob(os.path.join(VAR, subj, str(y), "*"))):
            slug = os.path.basename(d)
            if "%s/%s" % (AUG(y), slug) in CONF[subj]["skip"]:
                continue
            r = build_unit(subj, y, slug, check)
            if r:
                rs.append(r)
        rs.sort(key=lambda r: r[1])
        if not check:
            for i, (u, _s) in enumerate(rs, 1):
                u["sort"] = i
                write_unit("nz", subj, "year-%d" % (y + N.OFFSET), u)
        print("built", subj, AUG(y), len(rs), flush=True)
    for s in ISSUES:
        print("ISSUE", s)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--check"]
    cmd, subj = args[0], args[1]
    ys = [int(a) for a in args[2:]] or list(CONF[subj]["years"])
    if cmd == "gen":
        gen(subj, ys)
    else:
        build(subj, ys, "--check" in sys.argv)
