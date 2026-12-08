# -*- coding: utf-8 -*-
"""
Ireland: UK（England）の単元をアイルランドの学年に移す（science・english・computing。maths は ie_math.py）。
  python3 tools/ie_port.py gen SUBJECT [Y …]     UK の生成を sandbox で seed をずらして動かし、VAR/SUBJECT/Y/slug/k.json に保存
  python3 tools/ie_port.py build SUBJECT [Y …]   ie_common.ie_text で直して content/ie/SUBJECT/<grade> に書く
subject: science（Primary Science Curriculum・Junior Cycle Science・Leaving Certificate Biology/Chemistry/Physics）、
         english（Primary Language Curriculum・Junior Cycle English・Leaving Certificate English）、
         computing（Junior Cycle Coding・Leaving Certificate Computer Science）。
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
import ie_math as M
from ws_common import write_unit, balance

SB, ROOT = M.SB, M.ROOT
VAR = os.path.join(SB, "var2")
P_ = ["senior-infants", "first-class", "second-class", "third-class", "fourth-class", "fifth-class", "sixth-class"]

CONF = {
    "science": dict(
        jobs=lambda y: [[m + ".py"] for m in sorted(os.path.basename(f)[:-3] for f in glob.glob(os.path.join(ROOT, "tools", "gen_uk_science_y%d_*.py" % y)))],
        grade={**{y: P_[y - 1] for y in range(1, 8)}, 8: "first-year", 9: "second-year", 10: "third-year", 11: "third-year", 12: "fifth-year", 13: "sixth-year"},
        name="Science", skip=set()),
    "english": dict(
        jobs=lambda y: [["uk_eng.py", "year-%d" % y]],
        grade={**{y: P_[y - 1] for y in range(1, 8)}, 8: "first-year", 9: "second-year", 10: "third-year", 11: "fifth-year"},
        name="English", skip={"year-3/year-3-spelling-words", "year-4/year-3-and-4-word-list", "year-5/statutory-spelling-words",
                              "year-10/assessment-objectives", "year-10/spelling-for-gcse"}),
    "computing": dict(
        jobs=lambda y: [["uk_cs.py", "year-%d" % y]],
        grade={8: "first-year", 9: "second-year", 10: "third-year", 11: "fifth-year", 12: "fifth-year", 13: "sixth-year"},
        name="Computer Science", skip={"year-9/ethical-legal-and-environmental-issues", "year-11/ethical-legal-and-environmental-issues",
                                        "year-13/legal-moral-and-ethical-issues", "year-12/legal-moral-and-ethical-issues"}),
}
LEVEL = {g: ("P" if g in P_ else "S" if g in ("fifth-year", "sixth-year") else "J") for g in P_ + ["first-year", "second-year", "third-year", "fifth-year", "sixth-year"]}
CURR = {
    "science": {"P": "Primary Science Curriculum", "J": "Junior Cycle Science specification", "S": "Leaving Certificate science syllabuses"},
    "english": {"P": "Primary Language Curriculum", "J": "Junior Cycle English specification", "S": "Leaving Certificate English syllabus"},
    "computing": {"P": "Primary Curriculum Framework", "J": "Junior Cycle Coding short course", "S": "Leaving Certificate Computer Science specification"},
}
URL = {
    "science": {"P": "https://www.curriculumonline.ie/primary/curriculum-areas/social-environmental-and-scientific-education/science/",
                "J": "https://www.curriculumonline.ie/junior-cycle/junior-cycle-subjects/science/",
                "S": "https://www.curriculumonline.ie/senior-cycle/senior-cycle-subjects/"},
    "english": {"P": "https://www.curriculumonline.ie/primary/curriculum-areas/primary-language/",
                "J": "https://www.curriculumonline.ie/junior-cycle/junior-cycle-subjects/english/",
                "S": "https://www.curriculumonline.ie/senior-cycle/senior-cycle-subjects/english/"},
    "computing": {"J": "https://www.curriculumonline.ie/junior-cycle/short-courses/coding/",
                  "S": "https://www.curriculumonline.ie/senior-cycle/senior-cycle-subjects/computer-science/"},
}


def domain(subj, lv, dom, area_slug):
    d = dom.lower()
    if subj == "science":
        if lv == "P":
            if re.search(r"working", d):
                return "Working scientifically"
            if re.search(r"material|rock|state|matter", d):
                return "Materials"
            if re.search(r"light|sound|electric|force|magnet|earth and space|season", d):
                return "Energy and forces"
            return "Living things"
        if lv == "J":
            if re.search(r"biolog|animal|plant|living|evolution", d):
                return "Biological World"
            if re.search(r"chemi|material|matter|state", d):
                return "Chemical World"
            if re.search(r"space|earth|atmosphere|rock", area_slug):
                return "Earth and Space"
            if re.search(r"working", d):
                return "Nature of Science"
            return "Physical World"
        return dom if dom in ("Biology", "Chemistry", "Physics") else "Biology"
    if subj == "english":
        if re.search(r"reading|vocabulary", d):
            return "Reading" if lv != "S" else "Comprehending"
        if re.search(r"spoken", d):
            return "Oral Language" if lv != "S" else "Composing"
        return "Writing" if lv != "S" else "Composing"
    return dom


def code_of(subj, lv, dom):
    if subj == "science":
        return {"P": "Primary Science Curriculum · ", "J": "Junior Cycle Science · "}.get(lv, "Leaving Certificate ") + dom
    if subj == "english":
        return {"P": "Primary Language Curriculum (English) · ", "J": "Junior Cycle English · ", "S": "Leaving Certificate English · "}[lv] + dom
    return {"J": "Junior Cycle Coding · ", "S": "Leaving Certificate Computer Science · "}[lv] + dom


def outdir(subj, y):
    return os.path.join(SB, "content", "uk", subj, "year-%d" % y)


def gen_job(subj, y, job, k):
    """Job (Skript + Argumente) mit Variante k laufen lassen; neue Ausgaben nach VAR/subj/y/slug/k.json"""
    od = outdir(subj, y)
    os.makedirs(od, exist_ok=True)
    for t in range(6):
        before = {f: os.path.getmtime(f) for f in glob.glob(os.path.join(od, "*.json"))}
        r = subprocess.run(["python3", os.path.join(SB, "run_shift.py"), "ie%d-%s" % (k + 10 * t, "-".join(job)), os.path.join(SB, "tools", job[0])] + job[1:],
                           cwd=os.path.join(SB, "tools"), capture_output=True, text=True, timeout=3000)
        new = [f for f in glob.glob(os.path.join(od, "*.json")) if before.get(f) != os.path.getmtime(f)]
        if r.returncode == 0 or (len(job) > 1 and new):
            for f in new:
                slug = os.path.basename(f)[:-5]
                d = os.path.join(VAR, subj, str(y), slug)
                os.makedirs(d, exist_ok=True)
                json.dump(job, open(os.path.join(d, "job.json"), "w"))
                dst = os.path.join(d, "%d.json" % k)
                if not os.path.exists(dst):
                    shutil.copy(f, dst)
            if r.returncode == 0:
                return
    raise RuntimeError("cannot run %s %s: %s" % (subj, job, r.stderr[-500:]))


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


def build_unit(subj, y, slug, grade):
    lv = LEVEL[grade]
    I.YEARMAP = CONF[subj]["grade"]
    I.CURR = CURR[subj]
    base = variant(subj, y, slug, 0)
    sets, seen = [], set()
    for si, st in enumerate(base["sets"]):
        items, k = [], 0
        while len(items) < 20:
            src = base if k == 0 else variant(subj, y, slug, k)
            if src is None:
                break
            for it in src["sets"][si]["items"]:
                x = M.conv_item(it, lv)
                key = (re.sub(r"\s+", " ", x["q"]).strip() + "|" + "|".join(sorted(x["c"]))) if x else None
                if x and key not in seen and len(items) < 20:
                    seen.add(key)
                    items.append(x)
            k += 1
            if k >= 3:
                break
        if len(items) < 20:
            for sj in list(range(si + 1, 5)) + list(range(0, si)):
                for it in base["sets"][sj]["items"]:
                    x = M.conv_item(it, lv)
                    key = (re.sub(r"\s+", " ", x["q"]).strip() + "|" + "|".join(sorted(x["c"]))) if x else None
                    if x and key not in seen and key not in M.used_later(base, si, lv) and len(items) < 20:
                        seen.add(key)
                        items.append(x)
        if len(items) < 20:
            raise RuntimeError("not enough clean items: %s %s set %d (%d)" % (subj, slug, si + 1, len(items)))
        sets.append({"title": I.ie_text(st["title"], lv), "items": items})
    balance(sets, random.Random("ie|" + subj + "|" + slug))
    f = lambda t: I.ie_text(t, lv)
    short = f(base["short_title"])
    dom = domain(subj, lv, base.get("domain", ""), slug)
    std = re.sub(r"\s*\([^()]*\)\.?\s*$", "", f(base["standard_text"])).rstrip(".")
    gname = [v[1] for v in I.GRADES.values() if v[0] == grade][0]
    sj = CONF[subj]["name"] if not (subj == "science" and lv == "S") else dom
    u = {
        "slug": slug, "title": f(base["title"]),
        "seo_title": "%s – %s %s Worksheets with Answers (Ireland)" % (short, gname, sj),
        "short_title": short, "domain": dom, "standard_code": code_of(subj, lv, dom), "standard_url": URL[subj][lv],
        "standard_text": "%s (summary; %s, %s)." % (std, CURR[subj][lv], dom),
        "meta_desc": f(base["meta_desc"]), "key_big": f(base["key_big"]), "key_sub": f(base["key_sub"]),
        "body_html": f(base["body_html"]), "faq": [{"q": f(x["q"]), "a": f(x["a"])} for x in base["faq"] if not re.search(r"GCSE|KS\d|Key Stage|SATs|statutory|Appendix|\bAO\d|endorsement|Ofsted|National Curriculum|A level", x["q"] + " " + x["a"])],
        "sets": sets, "pdf_url": "", "sort": 0, "updated": I.UPDATED,
    }
    for kk in ("title", "short_title", "meta_desc", "key_big", "key_sub", "body_html", "standard_text"):
        assert not I.leak(u[kk]), (subj, y, slug, kk, I.leak(u[kk]), re.sub(r"<[^>]+>", " ", u[kk])[:300])
    for x in u["faq"]:
        assert not I.leak(x["q"] + " " + x["a"]), (subj, y, slug, x)
    return u, base.get("sort", 0)


def build(subj, years):
    gm = CONF[subj]["grade"]
    by_grade = {}
    for y in years:
        if y not in gm:
            continue
        for d in sorted(glob.glob(os.path.join(VAR, subj, str(y), "*"))):
            slug = os.path.basename(d)
            if "year-%d/%s" % (y, slug) in CONF[subj]["skip"]:
                continue
            r = build_unit(subj, y, slug, gm[y])
            by_grade.setdefault(gm[y], []).append((y, r))
            print("built", subj, y, slug, flush=True)
    for g, rs in by_grade.items():
        rs.sort(key=lambda t: (t[0], t[1][1]))
        slugs = [r[0]["slug"] for _, r in rs]
        assert len(slugs) == len(set(slugs)), (g, [s for s in slugs if slugs.count(s) > 1])
        for i, (_, (u, _s)) in enumerate(rs, 1):
            u["sort"] = i
            write_unit("ie", subj, g, u)


if __name__ == "__main__":
    cmd, subj = sys.argv[1], sys.argv[2]
    ys = [int(a) for a in sys.argv[3:]] or sorted(CONF[subj]["grade"])
    {"gen": gen, "build": build}[cmd](subj, ys)
