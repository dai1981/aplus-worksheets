# -*- coding: utf-8 -*-
"""
SG English, JC 1-2 (Singapore-Cambridge GCE A-Level H1 General Paper 8881) - country `sg`, subject `english`.
JC 1 = US ELA Grades 11-12 (first half), JC 2 = second half, made Canadian by ca_ela.ca (no US places or units),
then Singaporean (SG3) with -ise spelling.
Runner:  python3 sg_gp.py jc-1 [slug|number ...]  (--dry: check only)    seed: 760000 + 1000 x JC + sort
"""
import re
import sys
import ela_common as C
import ca_ela
import in_core
from ws_common import write_unit

UPDATED = "2026-12-08"
GRADES = ["jc-1", "jc-2"]
URL = "https://www.seab.gov.sg/files/A%20Level%20Syllabus%20Sch%20Cddts/2026/8881_y26_sy.pdf"
NAME = {"jc-1": "JC 1", "jc-2": "JC 2"}
UNIT = {"jc-1": "JC 1", "jc-2": "JC 2"}
AU3 = [("The U.S. Census Bureau’s data", "Department of Statistics Singapore data"), ("data from Natural Resources Canada", "data from the Meteorological Service Singapore"), ("Data from Natural Resources Canada", "Data from the Meteorological Service Singapore"),
       ("the Centres for Disease Control and Prevention website", "the Ministry of Health website"), ("The Centres for Disease Control and Prevention website", "The Ministry of Health website"),
       ("NASA’s history office archives", "the National Archives of Singapore"), ("Civil War soldiers", "soldiers in the Second World War"), ("the Civil War", "the Second World War"),
       ("a law passed by Congress", "a law passed by Parliament"), ("governor’s", "minister’s"), ("governor", "minister"), ("county", "town"),
       ("baseball", "football"), ("hurricane", "monsoon storm"),
       ("The Ottawa River divides Ontario and Quebec", "The Johor Strait separates Singapore and Malaysia"), ("Natural Resources Canada’s", "the Meteorological Service Singapore’s"),
       ("Natural Resources Canada", "the Meteorological Service Singapore"), ("Statistics Canada’s data", "Department of Statistics Singapore data"), ("Library and Archives Canada’s", "the National Archives of Singapore’s"),
       ("How fast are glaciers in the Yukon melting?", "How fast is sea level rising around Singapore?"), ("Yukon glaciers", "Singapore’s coastline"), ("the Yukon", "Singapore"),
       ("Heart & Stroke recommends", "The Health Promotion Board recommends"), ("In Canadian usage", "In British usage"), ("the literacy test", "the A-Level examinations"),
       ("Edmonton, the capital of Alberta", "Jurong, in the west of Singapore"), ("Canadians", "Singaporeans"), ("Canadian", "Singaporean"),
       ("Montreal", "Tampines"), ("Halifax", "Changi"), ("Calgary", "Woodlands"), ("Manitoba", "Pasir Ris"), ("Saskatchewan", "Punggol"), ("Quebec", "Malaysia"), ("Alberta", "Jurong"),
       ("Edmonton", "Jurong"), ("Winnipeg", "Bedok"), ("Toronto", "Singapore"), ("Vancouver", "Sentosa"), ("British Columbia", "Sentosa"), ("Nova Scotia", "Pulau Ubin"),
       ("Ontario", "Singapore"), ("Kingston", "Clementi"), ("New Brunswick", "Bishan"), ("provinces", "towns"), ("province", "town"), ("Canada", "Singapore")]
LEAKS = re.compile(ca_ela.LEAKS.pattern + r"|Canad|Ontario|Quebec|Alberta|Toronto|Manitoba|Yukon|\bkindergarten|Common Core|Australia|\bYear 1[12]")
BADS = []
DRY = False


def au(s, g):
    if not isinstance(s, str):
        return s
    s = ca_ela.ca(s, "grade-12")
    out = []
    for p in re.split(r"(<[^>]+>)", s):
        if not p.startswith("<"):
            for a, b in AU3:
                p = re.sub(r"(?<![\w-])%s(?![\w-])" % re.escape(a), b, p)
            p = p.replace("Canadian", "Singaporean")
            p = re.sub(r"\b(\w+)-mile\b", r"\1-kilometre", p)
            p = in_core.ise(p)
            p = re.sub(r"\bGrades? (11|12)(?:[–-]12)?\b", NAME[g], p)
            p = p.replace("$", "S$").replace("SS$", "S$")
        out.append(p)
    return "".join(out)


def walk(x, f):
    if isinstance(x, str):
        return f(x)
    if isinstance(x, list):
        return [walk(i, f) for i in x]
    if isinstance(x, tuple):
        return tuple(walk(i, f) for i in x)
    if isinstance(x, dict):
        return {k: (v if k == "a" else walk(v, f)) for k, v in x.items()}
    return x


def units(grade):
    return [(s, i + 1, fn) for i, (s, so, fn) in enumerate(ca_ela.half("grades-11-12", grade == "jc-1")())]


def area(code):
    code = code.split(",")[0].strip()
    if code.startswith(("RL", "RI")):
        return "Paper 2: Comprehension"
    if code.startswith(("W", "SL")):
        return "Paper 1: Essay"
    return "Use of English"


def build(grade, slug, sort, fn):
    g = NAME[grade]
    seed = 760000 + 1000 * int(grade[-1]) + sort
    for k_ in range(6):
        try:
            U = C.Unit(seed + 7 * k_)
            d = fn(U, C.People(U.R))
            break
        except AssertionError:
            if k_ == 5:
                raise
    f = lambda s: au(s, grade)
    sk = area(d["code"])
    std = re.sub(r"\s*\((?:summary of )?(?:CCSS|Common Core)[^)]*\)", "", f(d["std"])).rstrip(".")
    meta = re.sub(r"\s*\((?:Common Core|the curriculum)[^)]*\)", "", f(d["meta"]))
    meta = re.sub(r"\bFree (?:Grades? [\d–-]+|JC \d)", "Free " + g, meta)
    title, short, kb, ks = (f(d[k]) for k in ("title", "short", "kb", "ks"))
    seo = "%s General Paper: %s Worksheets (H1 GP 8881)" % (g, short)
    body, faq, sets = f(d["body"]), walk(d["faq"], f), walk(d["sets"], f)
    std = std + ". (Summary of the Singapore-Cambridge GCE A-Level H1 General Paper syllabus 8881, %s: %s.)" % (g, sk)
    texts = [title, seo, meta, kb, ks, body, std] + [x for fq in faq for x in fq]
    for st in sets:
        for it in st["items"]:
            texts += [it["q"], it["e"]] + it["c"]
            assert len(set(it["c"])) == 4, (slug, it["c"])
    for t in texts:
        tt = re.sub(r"<[^>]+>", " ", t)
        m = LEAKS.search(tt)
        if m:
            BADS.append((grade, slug, m.group(0), tt[max(0, m.start() - 80):m.start() + 80]))
    if DRY:
        return
    if BADS:
        raise AssertionError(BADS[:3])
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": sk,
            "standard_code": "H1 General Paper (8881): %s" % sk, "standard_url": URL, "standard_text": std,
            "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    write_unit("sg", "english", grade, unit)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--dry"]
    DRY = "--dry" in sys.argv
    gs = [args[0]] if args else GRADES
    want = args[1:]
    for gr in gs:
        for slug, sort, fn in units(gr):
            if not want or slug in want or str(sort) in want:
                if not DRY:
                    BADS.clear()
                build(gr, slug, sort, fn)
                if not DRY:
                    print("wrote", gr, slug)
    if DRY:
        seen = set()
        for b in BADS:
            k = (b[2], b[3][:60])
            if k not in seen:
                seen.add(k)
                print(b)
        print(len(BADS))
