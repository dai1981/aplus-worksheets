# -*- coding: utf-8 -*-
"""
US-TX English Language Arts and Reading (TEKS, 19 TAC Chapter 110, adopted 2017) - country `us-tx`, subject `ela`.
Kindergarten to Grade 8 and the high school courses English I-IV. Each unit is the US ELA unit for the same grade
(English I/II = Grades 9-10 first/second half, English III/IV = Grades 11-12 first/second half), run with a new seed and Texas names,
with the TEKS section and strand as the standard.
Runner:  python3 tx_ela.py [grade [slug|number ...]]   (--dry: check only)    seed: 740000 + 1000 x level + sort
"""
import re
import sys
import ela_common as C
import ca_ela
import ws_common
import tx_common
from ws_common import write_unit

UPDATED = "2026-12-08"
SRC = {**{g: ca_ela.whole(g) for g in ["kindergarten"] + ["grade-%d" % i for i in range(1, 9)]},
       "english-1": ca_ela.half("grades-9-10", True), "english-2": ca_ela.half("grades-9-10", False),
       "english-3": ca_ela.half("grades-11-12", True), "english-4": ca_ela.half("grades-11-12", False)}
GRADES = list(SRC)
LV = {g: i for i, g in enumerate(GRADES)}
NAME = {**{"kindergarten": "Kindergarten"}, **{"grade-%d" % i: "Grade %d" % i for i in range(1, 9)},
        "english-1": "English I", "english-2": "English II", "english-3": "English III", "english-4": "English IV"}
SEC = {"kindergarten": "110.2", "grade-1": "110.3", "grade-2": "110.4", "grade-3": "110.5", "grade-4": "110.6", "grade-5": "110.7",
       "grade-6": "110.22", "grade-7": "110.23", "grade-8": "110.24", "english-1": "110.36", "english-2": "110.37", "english-3": "110.38", "english-4": "110.39"}
TEA = "https://tea.texas.gov/about-tea/laws-and-rules/sboe-rules-tac/sboe-tac-currently-in-effect/"
URL = {"a": TEA + "ch110a.pdf", "b": TEA + "ch110b.pdf", "c": TEA + "ch110c.pdf"}
CRAFT = re.compile(r"structure|argument|claim|evidence|point|rhetor|appeal|fallac|purpose|tone|source|perspective|craft|text-feature|reasons", re.I)
LEAKS = re.compile(r"Common Core|CCSS|Grades 9[–-]10|Grades 11[–-]12|\bGrades? (9|10|11|12)\b")
BADS = []
DRY = False


def strand(code, slug):
    c = code.split(",")[0].strip()
    if c.startswith(("RF", "SL")):
        return "Developing and sustaining foundational language skills"
    if c.startswith("RL"):
        return "Author’s purpose and craft" if CRAFT.search(slug) else "Multiple genres"
    if c.startswith("RI"):
        return "Author’s purpose and craft" if CRAFT.search(slug) else "Comprehension skills"
    if c.startswith("W"):
        return "Composition"
    m = re.match(r"L\.[\dK-]+\.(\d)", c)
    if m and m.group(1) in "456":
        return "Developing and sustaining foundational language skills"
    return "Composition"


def tx(s, g):
    if not isinstance(s, str):
        return s
    out = []
    for p in re.split(r"(<[^>]+>)", s):
        if not p.startswith("<"):
            p = re.sub(r"\s*\((?:the )?Common Core[^)]*\)", "", p)
            p = p.replace("Common Core", "the TEKS")
            p = re.sub(r"\bGrades 9[–-]10\b|\bGrades 11[–-]12\b", NAME[g], p)
        out.append(p)
    return "".join(out)


def walk(x, g):
    if isinstance(x, str):
        return tx(x, g)
    if isinstance(x, list):
        return [walk(i, g) for i in x]
    if isinstance(x, tuple):
        return tuple(walk(i, g) for i in x)
    if isinstance(x, dict):
        return {k: (v if k == "a" else walk(v, g)) for k, v in x.items()}
    return x


def build(g, slug, sort, fn):
    n = LV[g]
    for k_ in range(6):
        try:
            U = C.Unit(740000 + 1000 * n + sort + 7 * k_)
            d = fn(U, C.People(U.R))
            break
        except AssertionError:
            if k_ == 5:
                raise
    gn = NAME[g]
    st = strand(d["code"], slug)
    sub = "a" if n <= 6 else "b" if n <= 9 else "c"
    title, short, meta, kb, ks = (tx(d[x], g) for x in ("title", "short", "meta", "kb", "ks"))
    meta = re.sub(r"\bFree Grades? [\d–-]+", "Free " + gn, meta)
    if n >= 10 and not meta.startswith("Free " + gn):
        meta = re.sub(r"^Free ", "Free %s " % gn, meta)
    meta = meta.replace("  ", " ").strip()
    seo = "%s ELAR: %s Worksheets (TEKS)" % (gn, short)
    body, faq, sets = tx(d["body"], g), walk(d["faq"], g), walk(d["sets"], g)
    std = re.sub(r"\s*\((?:summary of )?(?:CCSS|Common Core)[^)]*\)", "", tx(d["std"], g)).rstrip(".")
    std += ". (Summary of the Texas Essential Knowledge and Skills for English Language Arts and Reading, %s, 19 TAC §%s, strand: %s.)" % (gn, SEC[g], st)
    texts = [title, seo, meta, kb, ks, body, std] + [x for f in faq for x in f]
    for s_ in sets:
        for it in s_["items"]:
            texts += [it["q"], it["e"]] + it["c"]
    for t in texts:
        tt = re.sub(r"<[^>]+>", " ", t)
        m = LEAKS.search(tt)
        if m:
            BADS.append((g, slug, m.group(0), tt[max(0, m.start() - 80):m.start() + 80]))
    if DRY:
        return
    if BADS:
        raise AssertionError(BADS[:3])
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": st,
            "standard_code": "TEKS §%s: %s" % (SEC[g], st), "standard_url": URL[sub], "standard_text": std,
            "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    write_unit("us-tx", "ela", g, unit)


if __name__ == "__main__":
    ws_common.GIRLS[:] = tx_common.GIRLS
    ws_common.BOYS[:] = tx_common.BOYS
    args = [a for a in sys.argv[1:] if a != "--dry"]
    DRY = "--dry" in sys.argv
    gs = [args[0]] if args else GRADES
    want = args[1:]
    for g in gs:
        for i, (slug, so, fn) in enumerate(SRC[g]()):
            sort = i + 1
            if not want or slug in want or str(sort) in want:
                if not DRY:
                    BADS.clear()
                build(g, slug, sort, fn)
                if not DRY:
                    print("wrote", g, slug)
    if DRY:
        seen = set()
        for b in BADS:
            if (b[2], b[3][:50]) not in seen:
                seen.add((b[2], b[3][:50]))
                print(b)
        print(len(BADS))
