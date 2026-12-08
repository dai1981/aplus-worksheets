# -*- coding: utf-8 -*-
"""
IN English Core (CBSE 301, Senior Secondary 2025-26) - country `in`, subject `english`, grades class-11 and class-12.
Units written for this site (in_core_own: tenses, modals and determiners, voice, editing, writing formats, note-making)
and US ELA Grades 9-12 units run with a new seed and made Indian: ca_ela.ca (no US places or units) -> IN3 (Indian places and bodies)
-> -ise spelling.
Runner:  python3 in_core.py class-11 [slug|number ...]    seed: 680000 + 1000 x class + sort
"""
import re
import sys
import ela_common as C
import ela_run
import ca_ela
import in_core_own as O
import uk_eng
import in_eng
from sci_common import Unit
from ws_common import write_unit

UPDATED = "2026-12-08"
URL = "https://www.cbseacademic.nic.in/web_material/CurriculumMain26/SrSec/English_core_SrSec_2025-26.pdf"
UNITS = {"class-11": [("tenses", "own"), ("modals-and-determiners", "own"), ("active-and-passive-voice", "own"), ("editing-and-error-correction", "own"),
                      ("noun-relative-and-adverbial-clauses", "grades-9-10"), ("types-of-phrases", "grades-9-10"), ("parallel-structure", "grades-9-10"),
                      ("note-making-and-abbreviations", "own"), ("tone-and-word-choice", "grades-9-10"), ("rhetorical-appeals", "grades-9-10"),
                      ("logical-fallacies", "grades-9-10"), ("classified-ads-posters-speeches-and-debates", "own")],
         "class-12": [("notices-and-invitations", "own"), ("letters-articles-and-reports", "own"), ("argument-structure", "grades-11-12"),
                      ("evaluating-sources", "grades-11-12"), ("sentence-variety-and-syntax", "grades-11-12"), ("commonly-confused-words", "grades-11-12"),
                      ("academic-vocabulary", "grades-11-12"), ("hyperbole-paradox-and-understatement", "grades-11-12"), ("advanced-rhetorical-devices", "grades-11-12"),
                      ("satire-and-irony", "grades-11-12"), ("narrative-point-of-view-and-unreliable-narrators", "grades-11-12")]}
IN3 = [("data from Natural Resources Canada", "data from the Geological Survey of India"), ("Data from Natural Resources Canada", "Data from the Geological Survey of India"),
       ("the Centres for Disease Control and Prevention website", "the Indian Council of Medical Research website"), ("The Centres for Disease Control and Prevention website", "The Indian Council of Medical Research website"),
       ("NASA’s history office archives", "ISRO’s archives"), ("Civil War soldiers", "freedom fighters of 1857"), ("the Civil War", "the Revolt of 1857"),
       ("a law passed by Congress", "a law passed by Parliament"), ("governor’s", "Chief Minister’s"), ("governor", "Chief Minister"), ("county", "district"),
       ("two dollars", "twenty rupees"), ("hundred dollars", "thousand rupees"), ("dollars", "rupees"), ("baseball", "cricket"), ("hurricane", "cyclone"), ("The Ottawa River divides Ontario and Quebec", "The Tungabhadra divides Karnataka and Andhra Pradesh"), ("Natural Resources Canada’s", "the National Center for Seismology’s"),
       ("Natural Resources Canada", "the National Center for Seismology"), ("Statistics Canada’s data", "Census of India data"), ("Library and Archives Canada’s", "the National Archives of India’s"),
       ("How fast are glaciers in the Yukon melting?", "How fast are Himalayan glaciers melting?"), ("Yukon glaciers", "Himalayan glaciers"), ("the Yukon", "the Himalayas"),
       ("Heart & Stroke recommends", "The World Health Organization recommends"), ("In Canadian usage", "In formal usage"), ("the literacy test", "the board exam"),
       ("Edmonton, the capital of Alberta", "Jaipur, the capital of Rajasthan"), ("provinces", "states"), ("province", "state"), ("Canadians", "Indians"), ("Canadian", "Indian"),
       ("Montreal", "Mumbai"), ("Halifax", "Chennai"), ("Calgary", "Kolkata"), ("Manitoba", "Kerala"), ("Saskatchewan", "Goa"), ("Quebec", "Punjab"), ("Alberta", "Rajasthan"),
       ("Edmonton", "Jaipur"), ("Winnipeg", "Delhi"), ("Toronto", "Mumbai"), ("Vancouver", "Bengaluru"), ("British Columbia", "Karnataka"), ("Nova Scotia", "Tamil Nadu"),
       ("Ontario", "Maharashtra"), ("Kingston", "Nashik"), ("New Brunswick", "Assam"), ("Canada", "India")]
ROOTS = r"organ|real|recogn|apolog|critic|emphas|summar|memor|priorit|minim|maxim|character|special|symbol|civil|util|author|categor|final|general|ideal|legal|modern|normal|popular|standard|visual|sympath|harmon|mobil|capital|familiar|dramat|fantas|theor|stabil|neutral|global|personal|rational|vocal|hospital|computer|central|social|patron|scrutin|euphemis|jeopard"
IZE = re.compile(r"\b([A-Z]?)(" + ROOTS + r")iz(e|es|ed|ing|ation|ations|er|ers)\b", re.I)
LEAKS = re.compile(ca_ela.LEAKS.pattern + r"|Canad|Ontario|Quebec|Alberta|Toronto|Manitoba|Yukon|\bYear \d|Grade \d|\bkindergarten")
BADS = []


def ise(p):
    p = IZE.sub(lambda m: m.group(1) + m.group(2) + "is" + m.group(3), p)
    return re.sub(r"\b([Aa])nalyz(e|es|ed|ing)\b", r"\1nalys\2", re.sub(r"\b([Pp])aralyz(e|es|ed|ing)\b", r"\1aralys\2", p))


def ind(s, g):
    if not isinstance(s, str):
        return s
    s = ca_ela.ca(s, "grade-12")
    parts = re.split(r"(<[^>]+>)", s)
    out = []
    for p in parts:
        if not p.startswith("<"):
            for a, b in IN3:
                p = re.sub(r"(?<![\w-])%s(?![\w-])" % re.escape(a), b, p)
            p = ise(p)
            p = re.sub(r"\bGrades? (11|12)\b", "Class " + g.split("-")[1], p)
        out.append(p)
    return "".join(out)


def walk(x, g):
    if isinstance(x, str):
        return ind(x, g)
    if isinstance(x, list):
        return [walk(i, g) for i in x]
    if isinstance(x, tuple):
        return tuple(walk(i, g) for i in x)
    if isinstance(x, dict):
        return {k: (v if k == "a" else walk(v, g)) for k, v in x.items()}
    return x


def section(n, kind):
    if kind == "W":
        return "Creative Writing Skills"
    if kind in ("RI", "Rn"):
        return "Reading Skills"
    if kind == "RL":
        return "Literature"
    if kind == "V":
        return "Vocabulary"
    return "Grammar" if n == 11 else "Language and Usage"


def build(grade, slug, sort, src):
    n = int(grade.split("-")[1])
    if src == "own":
        area, fn = O.OWN[slug]
        d = fn(Unit(680000 + 1000 * n + sort))
        title, short, meta, kb, ks, body, faq, sets = d["title"], d["short"], d["meta"], d["kb"], d["ks"], d["body"], d["faq"], d["sets"]
        kind = {"G": "G", "W": "W", "R": "Rn"}[area]
        std = re.sub(r"\s*\(CBSE[^)]*\)", "", d["std"]).rstrip(".")
        meta = meta.replace("Class 11", "Class %d" % n).replace("Class 12", "Class %d" % n)
    else:
        fn = dict((s, f) for s, so, f in ela_run.units(src))[slug]
        for k_ in range(6):
            try:
                U = C.Unit(680000 + 1000 * n + sort + 7 * k_)
                d = fn(U, C.People(U.R))
                break
            except AssertionError:
                if k_ == 5:
                    raise
        code = d["code"].split(",")[0].strip()
        kind = "RL" if code.startswith("RL") else "RI" if code.startswith("RI") else "W" if code.startswith("W") else ("V" if re.match(r"L\.[\d-]+\.[456]", code) else "G")
        title, short, kb, ks = (ind(d[x], grade) for x in ("title", "short", "kb", "ks"))
        meta = re.sub(r"\s*\((?:Common Core|the curriculum)[^)]*\)", "", ind(d["meta"], grade))
        meta = re.sub(r"\bFree Class \d+", "Free Class %d" % n, re.sub(r"\bFree Grades? [\d–-]+", "Free Class %d" % n, meta))
        body, faq, sets = ind(d["body"], grade), walk(d["faq"], grade), walk(d["sets"], grade)
        std = re.sub(r"\s*\((?:summary of )?(?:CCSS|Common Core)[^)]*\)", "", ind(d["std"], grade)).rstrip(".")
    sec = section(n, kind)
    std = std + ". (Summary of the CBSE English Core (301) syllabus 2025-26, Class %d: %s.)" % (n, sec)
    seo = "Class %d English: %s Worksheets (CBSE)" % (n, short)
    texts = [title, seo, meta, kb, ks, body, std] + [x for f in faq for x in f]
    for st in sets:
        for it in st["items"]:
            texts += [it["q"], it["e"]] + it["c"]
    for t in texts:
        tt = re.sub(r"<[^>]+>", " ", t)
        m = LEAKS.search(tt)
        if m:
            BADS.append((grade, slug, m.group(0), tt[max(0, m.start() - 80):m.start() + 80]))
    for st in sets:
        for it in st["items"]:
            assert len(set(it["c"])) == 4, (slug, it["c"])
    assert len(title) <= 70 and len(kb) <= 60 and len(ks) <= 150, (title, kb, ks)
    if BADS:
        raise AssertionError(BADS[:3])
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": sec,
            "standard_code": "Class %d: %s" % (n, sec), "standard_url": URL, "standard_text": std,
            "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    write_unit("in", "english", grade, unit)


if __name__ == "__main__":
    gs = [sys.argv[1]] if len(sys.argv) > 1 else list(UNITS)
    want = sys.argv[2:]
    for g in gs:
        for i, (slug, src) in enumerate(UNITS[g]):
            if not want or slug in want or str(i + 1) in want:
                BADS.clear()
                build(g, slug, i + 1, src)
                print("wrote", g, slug)
