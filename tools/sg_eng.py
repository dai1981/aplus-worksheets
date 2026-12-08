# -*- coding: utf-8 -*-
"""
SG English (MOE English Language Syllabus 2020, Primary and Secondary) - country `sg`, subject `english`.
Each unit is built from the UK English unit for the same age (Primary N <- UK Year N+1, Secondary N <- UK Year N+7),
run with a new seed. The text first takes the AU English place swaps (au_eng.PH: no England, KS2, SATs or GCSE),
then Singapore places and wording (SG2), and the SG level in every "Year N".
Runner:  python3 sg_eng.py primary-4 [slug|number ...]    seed: 660000 + 1000 x level (P1-P6 = 1-6, Sec 1-4 = 7-10) + sort
"""
import re
import sys
from sci_common import Unit
from ws_common import write_unit
import uk_eng
import au_eng

UPDATED = "2026-12-08"
GRADES = ["primary-%d" % i for i in range(1, 7)] + ["secondary-%d" % i for i in range(1, 5)]
LV = {g: i + 1 for i, g in enumerate(GRADES)}
NAME = {g: ("Primary %d" % i if i <= 6 else "Secondary %d" % (i - 6)) for g, i in LV.items()}
URL_P = "https://www.moe.gov.sg/primary/curriculum/syllabus"
URL_S = "https://www.moe.gov.sg/api/media/5039d1de-488f-4819-b5b9-3bbef1639358/2020%20G2%20and%20G3%20English%20Language%20Syllabus.pdf"
DROP = au_eng.DROP
RENAME = {"inverted-commas": "quotation-marks", "spelling-for-gcse": "commonly-misspelt-words"}
AREA = {"G": "Grammar", "P": "Grammar", "V": "Vocabulary", "S": "Writing and Representing", "R": "Reading and Viewing", "W": "Writing and Representing", "L": "Speaking and Representing"}
SG2 = [("Yes. Australian books usually call them quotation marks.", "Yes. Most Singapore textbooks call them quotation marks."),
       ("Most Australian books call them quotation marks.", "Most Singapore textbooks call them quotation marks."), ("Both are used in Australian books.", "Both are used in books."),
       ("Are these questions like NAPLAN?", "Are these questions like the PSLE?"), ("The NAPLAN language conventions test", "Grammar exercises"),
       ("Australian spelling", "British spelling"), ("Australian English", "British English"),
       ("Mount Kosciuszko is 2,228 metres high.", "Bukit Timah Hill is 163 metres high."), ("highest mountain in Australia", "highest hill in Singapore"),
       ("is in the Snowy Mountains", "is in Bukit Timah Nature Reserve"), ("starts in the Snowy Mountains", "starts near Lower Peirce Reservoir"), ("Mount Kosciuszko", "Bukit Timah Hill"), ("in the Snowy Mountains", "in Bukit Timah Nature Reserve"),
       ("The Murray", "The Kallang River"), ("Murray", "Kallang River"), ("longest river in Australia", "longest river in Singapore"), ("flows through three states", "flows into Marina Bay"),
       ("Albany, Western Australia", "Penang, Malaysia"), ("Hobart, Tasmania", "Bali, Indonesia"), ("Cairns, Queensland", "Phuket, Thailand"),
       ("famous for its harbour", "famous for its history"), ("famous for its gold", "famous for its food"), ("famous for its lake", "famous for its towers"),
       ("has a famous lake", "has famous twin towers"), ("capital of Australia", "capital of Malaysia"), ("Canberra", "Kuala Lumpur"),
       ("Q1", "Marina Bay Sands"), ("is on the Gold Coast", "is in Singapore"), ("Thylacines once lived on mainland Australia.", "Tigers once lived in Singapore."),
       ("Echidnas eat ants, termites and beetle larvae.", "Pangolins eat ants and termites."), ("They shelter in hollow logs and burrows.", "They shelter in burrows and tree hollows."),
       ("Some rest under bushes or piles of rocks.", "Some rest high up in the trees."), ("Echidnas eat ants.", "Pangolins eat ants."),
       ("Echidnas live in forests, woodlands and dry scrub", "Pangolins live in forests and nature reserves"),
       ("In cold places, echidnas hibernate in winter", "Pangolins sleep in their burrows during the day"), ("When an echidna is scared, it curls into a ball", "When a pangolin is scared, it rolls into a ball"),
       ("Its sharp spines protect it from foxes", "Its hard scales protect it from predators"), ("Winter sleep", "Sleeping by day"), ("They wake up again in spring.", "They wake up again at night."),
       ("an echidna", "a pangolin"), ("An echidna", "A pangolin"), ("echidnas", "pangolins"), ("Echidnas", "Pangolins"), ("echidna", "pangolin"), ("Echidna", "Pangolin"),
       ("a wombat", "an otter"), ("Brisbane", "Kuala Lumpur"), ("a farm in Victoria", "a farm in Lim Chu Kang"), ("Uluru", "Raffles Hotel"), ("over five hundred million years old", "over one hundred years old"), ("in the Northern Territory", "on Beach Road"), ("twenty bucks", "twenty dollars"), ("the Snowy Mountains", "Cameron Highlands"), ("Tasmania", "Malaysia"), ("Australia", "Singapore"),
       ("Sydney", "Singapore"), ("Perth", "Johor Bahru"), ("Darwin", "Penang"), ("Cairns", "Ipoh"), ("Hobart", "Malacca"), ("Ballarat", "Kuching"), ("Geelong", "Batam")]
WORDS = [("inverted commas", "quotation marks"), ("Inverted commas", "Quotation marks"), ("Inverted Commas", "Quotation Marks"), ("inverted comma", "quotation mark"),
         ("SPaG questions", "grammar questions"), ("SPaG", "grammar, punctuation and spelling"), ("GCSE English Language worksheets", "English worksheets"),
         ("GCSE English Language", "English"), ("Spelling for GCSE", "Commonly Misspelt Words"), ("GCSE spelling", "Commonly misspelt words"), ("for GCSE", "for secondary school"),
         ("lorry", "lorry")]
LEAKS = re.compile(au_eng.LEAKS.pattern.replace("|British", "").replace(r"|\blorr(y|ies)\b", "") + r"|Australia|NAPLAN|echidna|wombat|Kosciuszko|Tasmania|\bYear \d")
BADS = []


def shift(m):
    if m.group(1) == "Years":
        return m.group(0)
    n = int(m.group(2)) - 1
    if n < 1:
        return "Primary 1"
    return "Primary %d" % n if n <= 6 else "Secondary %d" % (n - 6)


def sg(s):
    if not isinstance(s, str):
        return s
    parts = re.split(r"(<[^>]+>)", s)
    out = []
    for p in parts:
        if not p.startswith("<"):
            for a, b in au_eng.PH:
                p = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, p)
            for a, b in SG2:
                p = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, p)
            p = re.sub(r"\b(Years?) (\d+)\b", shift, p)
            for a, b in WORDS:
                p = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, p)
            p = p.replace("£", "$")
        out.append(p)
    return "".join(out)


def walk(x):
    if isinstance(x, str):
        return sg(x)
    if isinstance(x, list):
        return [walk(i) for i in x]
    if isinstance(x, tuple):
        return tuple(walk(i) for i in x)
    if isinstance(x, dict):
        return {k: (v if k == "a" else walk(v)) for k, v in x.items()}
    return x


def units(grade):
    uk = "year-%d" % (LV[grade] + 1)
    return [(RENAME.get(s, s), s, sort, fn) for s, sort, fn in uk_eng.units(uk) if s not in DROP]


def build(grade, slug, sort, fn):
    n = LV[grade]
    d = fn(Unit(660000 + 1000 * n + sort))
    area = d["area"]
    g = NAME[grade]
    title, short, meta, kb, ks = (sg(d[k]) for k in ("title", "short", "meta", "kb", "ks"))
    seo = "%s English: %s Worksheets (MOE Syllabus)" % (g, short)
    body, faq, sets = sg(d["body"]), walk(d["faq"]), walk(d["sets"])
    std = re.sub(r"\s*\((?:English Appendix|KS\d|GCSE)[^)]*\)", "", d["std"]).rstrip(".")
    std = re.sub(r";? spell words from the Year \d and \d statutory word list", "", std)
    std = sg(std) + ". (Summary of the MOE English Language Syllabus 2020, %s: %s.)" % ("Primary" if n <= 6 else "Secondary", AREA[area])
    texts = [title, seo, meta, kb, ks, body, std] + [x for f in faq for x in f]
    for st in sets:
        for it in st["items"]:
            texts += [it["q"], it["e"]] + it["c"]
    for t in texts:
        tt = re.sub(r"<[^>]+>", " ", t)
        for rx in (LEAKS, uk_eng.UK_BAD):
            m = rx.search(re.sub(r"[Qq]uotation [Mm]arks?", " ", tt) if rx is uk_eng.UK_BAD else tt)
            if m:
                BADS.append((grade, slug, m.group(0), tt[max(0, m.start() - 80):m.start() + 80]))
    lim = (40, 40, 90) if n <= 1 else (70, 60, 150)
    assert len(title) <= lim[0] and len(kb) <= lim[1] and len(ks) <= lim[2], (title, kb, ks)
    for st in sets:
        for it in st["items"]:
            assert len(set(it["c"])) == 4, (slug, it["c"])
    if BADS:
        raise AssertionError(BADS[:3])
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": AREA[area],
            "standard_code": "%s: %s" % (g, AREA[area]), "standard_url": URL_P if n <= 6 else URL_S, "standard_text": std,
            "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    write_unit("sg", "english", grade, unit)


if __name__ == "__main__":
    gs = [sys.argv[1]] if len(sys.argv) > 1 else GRADES
    want = sys.argv[2:]
    for gr in gs:
        for slug, ukslug, sort, fn in units(gr):
            if not want or slug in want or str(sort) in want:
                BADS.clear()
                build(gr, slug, sort, fn)
                print("wrote", gr, slug)
