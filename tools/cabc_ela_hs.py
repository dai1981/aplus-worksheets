# -*- coding: utf-8 -*-
"""
BC English Language Arts, Grades 10-12 (the ELA 10-12 courses: Composition, Creative Writing, Literary Studies,
New Media, Spoken Language; English Studies 12) - country `ca-bc`, subject `english-language-arts`.
Grade 10 = UK Year 11 English units (au_eng.au removes GCSE and England, then Australian -> Canadian, -ize),
Grade 11 = US ELA Grades 11-12 first half, Grade 12 = second half (ca_ela.ca, then BC places).
Runner:  python3 cabc_ela_hs.py [grade-10|grade-11|grade-12 [slug|number ...]]  (--dry)   seed: 655000 + 1000 x grade + sort
"""
import re
import sys
import json
import ela_common as C
import ca_ela
import uk_eng
import au_eng
import ca_cs
from sci_common import Unit
from ws_common import write_unit

UPDATED = "2026-12-08"
GRADES = ["grade-10", "grade-11", "grade-12"]
COURSE = {10: "English Language Arts 10 (Composition, Creative Writing, Literary Studies, New Media, Spoken Language)",
          11: "English Language Arts 11 (Composition, Creative Writing, Literary Studies, New Media, Spoken Language)",
          12: "English Studies 12 and the English Language Arts 12 courses"}
CAT = {"G": "Language features, structures, and conventions", "P": "Language features, structures, and conventions", "V": "Language features, structures, and conventions",
       "S": "Language features, structures, and conventions", "R": "Text features and structures", "W": "Strategies and processes", "L": "Strategies and processes"}
BC1 = [("Australian English", "Canadian English"), ("Australian spelling", "Canadian spelling"), ("Australian", "Canadian"), ("Australia", "Canada"),
       ("Sydney", "Vancouver"), ("Melbourne", "Victoria"), ("Year 10", "Grade 10"), ("for senior school", "for Grade 10"), ("Standard Australian English", "Standard English")]
BC2 = [("Toronto", "Vancouver"), ("Ontario", "British Columbia"), ("Montreal", "Kelowna"), ("Quebec", "Alberta"), ("The Ottawa River divides British Columbia and Alberta", "The Rocky Mountains divide British Columbia and Alberta"),
       ("The Ottawa River divides Ontario and Quebec", "The Rocky Mountains divide British Columbia and Alberta")]
LEAKS = re.compile(au_eng.LEAKS.pattern.replace("|British", "") + r"|Australia|NAPLAN|echidna|wombat|Kosciuszko|\bYear \d|\$\d|Ontario|Ottawa River")
LEAKS_US = re.compile(ca_ela.LEAKS.pattern + r"|Ontario|Ottawa River|Quebec")
BADS = []
DRY = False


def subs(p, pairs):
    for a, b in pairs:
        p = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, p)
    return p


def bc_uk(s):
    if not isinstance(s, str):
        return s
    s = au_eng.au(s)
    out = []
    for p in re.split(r"(<[^>]+>)", s):
        if not p.startswith("<"):
            p = subs(p, BC1)
            for a, b in ca_cs.FIX[:3]:
                p = re.sub(a, b, p)
            p = re.sub(r"\b([Cc])riticis(e|ed|es|ing)\b", r"\1riticiz\2", p)
            p = re.sub(r"\b([Aa])nalys(e|ed|es|ing)\b", r"\1nalyz\2", p)
            p = re.sub(r"\b([Pp])ractis(e|ed|es|ing)\b", r"\1ractic\2", p)
        out.append(p)
    return "".join(out)


def bc_us(s, g):
    if not isinstance(s, str):
        return s
    s = ca_ela.ca(s, g)
    out = []
    for p in re.split(r"(<[^>]+>)", s):
        if not p.startswith("<"):
            p = subs(p, BC2[4:] + BC2[:4])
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


def units(g):
    if g == "grade-10":
        return [(s, "uk", so, fn) for s, so, fn in uk_eng.units("year-11")]
    return [(s, "us", i + 1, fn) for i, (s, so, fn) in enumerate(ca_ela.half("grades-11-12", g == "grade-11")())]


def build(g, slug, src, sort, fn):
    n = int(g[-2:])
    G = "Grade %d" % n
    seed = 655000 + 1000 * n + sort
    if src == "uk":
        d = fn(Unit(seed))
        f = bc_uk
        cat = CAT[d["area"]]
        std = re.sub(r"\s*\((?:English Appendix|KS\d|GCSE)[^)]*\)", "", d["std"]).rstrip(".")
        std = f(std)
        meta = f(d["meta"])
        lex = LEAKS
    else:
        for k_ in range(6):
            try:
                U = C.Unit(seed + 7 * k_)
                d = fn(U, C.People(U.R))
                break
            except AssertionError:
                if k_ == 5:
                    raise
        f = lambda s: bc_us(s, g)
        k = ca_ela.kind(d["code"])
        cat = {"G": CAT["G"], "F": CAT["G"], "V": CAT["G"], "R": "Text features and structures", "W": "Strategies and processes", "S": "Strategies and processes"}[k]
        std = re.sub(r"\s*\((?:summary of )?(?:CCSS|Common Core)[^)]*\)", "", f(d["std"])).rstrip(".")
        meta = re.sub(r"\s*\((?:Common Core|the curriculum)[^)]*\)", "", f(d["meta"])).replace("  ", " ").strip()
        lex = LEAKS_US
    meta = re.sub(r"\bFree (?:Grades? [\d–-]+|Grade 1[0-2]|Year 1[01])", "Free " + G, meta)
    title, short, kb, ks = (f(d[x]) for x in ("title", "short", "kb", "ks"))
    seo = "%s English Language Arts: %s Worksheets (BC Curriculum)" % (G, short)
    if len(seo) > 95:
        seo = "%s English Language Arts: %s Worksheets" % (G, short)
    body, faq, sets = f(d["body"]), walk(d["faq"], f), walk(d["sets"], f)
    std += ". (Summary of BC's Curriculum: %s, content: %s.)" % (COURSE[n], cat)
    texts = [title, seo, meta, kb, ks, body, std] + [x for fq in faq for x in fq]
    for st in sets:
        for it in st["items"]:
            texts += [it["q"], it["e"]] + it["c"]
            assert len(set(it["c"])) == 4, (slug, it["c"])
    for t in texts:
        tt = re.sub(r"<[^>]+>", " ", t)
        rxs = (lex, uk_eng.UK_BAD) if src == "uk" else (lex,)
        for rx in rxs:
            m = rx.search(re.sub(r"[Qq]uotation [Mm]arks?|\bGrades? \d+|\b\w+iz(e|ed|es|ing|ation)\b", " ", tt) if rx is uk_eng.UK_BAD else tt)
            if m:
                BADS.append((g, slug, m.group(0), tt[max(0, m.start() - 80):m.start() + 80]))
    if DRY:
        return
    if BADS:
        raise AssertionError(BADS[:3])
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": cat,
            "standard_code": "%s: %s" % (G, cat), "standard_url": "https://curriculum.gov.bc.ca/curriculum/english-language-arts/%d/courses" % n,
            "standard_text": std, "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    write_unit("ca-bc", "english-language-arts", g, unit)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--dry"]
    DRY = "--dry" in sys.argv
    gs = [args[0]] if args else GRADES
    want = args[1:]
    for gr in gs:
        for slug, src, sort, fn in units(gr):
            if not want or slug in want or str(sort) in want:
                if not DRY:
                    BADS.clear()
                build(gr, slug, src, sort, fn)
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
