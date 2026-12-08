# -*- coding: utf-8 -*-
"""
AU English, Year 11-12 (Australian Curriculum: Senior Secondary English, Units 1-4) - country `au`, subject `english`.
Year 11 = US ELA Grades 11-12 (first half), Year 12 = second half, made Canadian by ca_ela.ca (no US places or units),
then Australian (AU3) with -ise spelling.
Runner:  python3 au_sr_eng.py year-11 [slug|number ...]  (--dry: check only)    seed: 750000 + 1000 x year + sort
"""
import re
import sys
import ela_common as C
import ca_ela
import in_core
from ws_common import write_unit

UPDATED = "2026-12-08"
GRADES = ["year-11", "year-12"]
URL = "https://www.australiancurriculum.edu.au/senior-secondary-curriculum/english/english/"
UNIT = {"year-11": "Units 1 and 2", "year-12": "Units 3 and 4"}
AU3 = [("The U.S. Census Bureau’s data", "Australian Bureau of Statistics data"), ("data from Natural Resources Canada", "data from Geoscience Australia"), ("Data from Natural Resources Canada", "Data from Geoscience Australia"),
       ("the Centres for Disease Control and Prevention website", "the Department of Health website"), ("The Centres for Disease Control and Prevention website", "The Department of Health website"),
       ("NASA’s history office archives", "the National Archives of Australia"), ("Civil War soldiers", "First World War soldiers"), ("the Civil War", "the First World War"),
       ("a law passed by Congress", "a law passed by Parliament"), ("governor’s", "Premier’s"), ("governor", "Premier"), ("county", "council area"),
       ("two dollars", "two dollars"), ("baseball", "cricket"), ("hurricane", "cyclone"),
       ("The Ottawa River divides Ontario and Quebec", "The Murray River divides New South Wales and Victoria"), ("Natural Resources Canada’s", "Geoscience Australia’s"),
       ("Natural Resources Canada", "Geoscience Australia"), ("Statistics Canada’s data", "Australian Bureau of Statistics data"), ("Library and Archives Canada’s", "the National Archives of Australia’s"),
       ("How fast are glaciers in the Yukon melting?", "How fast are the Great Barrier Reef’s corals bleaching?"), ("Yukon glaciers", "Great Barrier Reef corals"), ("the Yukon", "Queensland"),
       ("Heart & Stroke recommends", "The Heart Foundation recommends"), ("In Canadian usage", "In Australian usage"), ("the literacy test", "the final-year exams"),
       ("Edmonton, the capital of Alberta", "Brisbane, the capital of Queensland"), ("Canadians", "Australians"), ("Canadian", "Australian"),
       ("Montreal", "Melbourne"), ("Halifax", "Hobart"), ("Calgary", "Adelaide"), ("Manitoba", "South Australia"), ("Saskatchewan", "the Northern Territory"), ("Quebec", "Victoria"), ("Alberta", "Queensland"),
       ("Edmonton", "Brisbane"), ("Winnipeg", "Darwin"), ("Toronto", "Sydney"), ("Vancouver", "Perth"), ("British Columbia", "Western Australia"), ("Nova Scotia", "Tasmania"),
       ("Ontario", "New South Wales"), ("Kingston", "Geelong"), ("New Brunswick", "the ACT"), ("provinces", "states"), ("province", "state"), ("Canada", "Australia")]
LEAKS = re.compile(ca_ela.LEAKS.pattern + r"|Canad|Ontario|Quebec|Alberta|Toronto|Manitoba|Yukon|\bkindergarten|Common Core")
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
            p = p.replace("Canadian", "Australian")
            p = re.sub(r"\b(\w+)-mile\b", r"\1-kilometre", p)
            p = in_core.ise(p)
            p = re.sub(r"\bGrades? (11|12)(?:[–-]12)?\b", "Year " + g[-2:], p)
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
    return [(s, i + 1, fn) for i, (s, so, fn) in enumerate(ca_ela.half("grades-11-12", grade == "year-11")())]


def area(code):
    code = code.split(",")[0].strip()
    if code.startswith("RL"):
        return "Literature"
    if code.startswith(("RI", "W", "SL")):
        return "Literacy"
    return "Language"


def build(grade, slug, sort, fn):
    g = "Year " + grade[-2:]
    seed = 750000 + 1000 * int(grade[-2:]) + sort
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
    meta = re.sub(r"\bFree (?:Grades? [\d–-]+|Year 1[12])", "Free " + g, meta)
    title, short, kb, ks = (f(d[k]) for k in ("title", "short", "kb", "ks"))
    seo = "%s English: %s Worksheets (Australian Curriculum)" % (g, short)
    body, faq, sets = f(d["body"]), walk(d["faq"], f), walk(d["sets"], f)
    std = std + ". (Summary of the Australian Curriculum: Senior Secondary English, %s; %s: %s.)" % (UNIT[grade], g, sk)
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
            "standard_code": "Senior Secondary English: %s" % sk, "standard_url": URL, "standard_text": std,
            "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    write_unit("au", "english", grade, unit)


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
