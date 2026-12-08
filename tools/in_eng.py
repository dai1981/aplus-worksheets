# -*- coding: utf-8 -*-
"""
IN English (NCERT English textbooks under NCF-SE 2023 for Classes 1-8, CBSE English Language and Literature (184) for Classes 9-10) - country `in`, subject `english`.
Each unit is built from the UK English unit for the same age (Class N <- UK Year N+1), run with a new seed.
The text first takes the AU English place swaps (au_eng.PH: no England, KS2, SATs or GCSE), then Indian places, names and wording (IN2),
and the class in every "Year N".
Runner:  python3 in_eng.py class-4 [slug|number ...]    seed: 670000 + 1000 x class + sort
"""
import re
import sys
from sci_common import Unit
from ws_common import write_unit
import uk_eng
import au_eng

UPDATED = "2026-12-08"
GRADES = ["class-%d" % i for i in range(1, 11)]
LV = {g: i + 1 for i, g in enumerate(GRADES)}
NAME = {g: "Class %d" % i for g, i in LV.items()}
URL_P = "https://ncert.nic.in/textbook.php"
URL_S = "https://www.cbseacademic.nic.in/web_material/CurriculumMain26/Sec/English_LL_2025-26.pdf"
DROP = au_eng.DROP
RENAME = {"inverted-commas": "quotation-marks", "spelling-for-gcse": "commonly-misspelt-words"}
AREA = {"G": "Grammar", "P": "Grammar", "V": "Vocabulary", "S": "Vocabulary", "R": "Literature", "W": "Writing", "L": "Speaking and Listening"}
AREA_S = {"G": "Writing Skills and Grammar", "P": "Writing Skills and Grammar", "V": "Writing Skills and Grammar", "S": "Writing Skills and Grammar",
          "R": "Literature", "W": "Writing Skills and Grammar", "L": "Assessment of Speaking and Listening"}
SG2 = [("Yes. Australian books usually call them quotation marks.", "Yes. Most Indian textbooks call them quotation marks."),
       ("Most Australian books call them quotation marks.", "Most Indian textbooks call them quotation marks."), ("Both are used in Australian books.", "Both are used in books."),
       ("Are these questions like NAPLAN?", "Are these questions like school exams?"), ("The NAPLAN language conventions test", "Grammar exercises"),
       ("Australian spelling", "British spelling"), ("Australian English", "British English"),
       ("Mount Kosciuszko is 2,228 metres high.", "Kangchenjunga is 8,586 metres high."), ("highest mountain in Australia", "highest mountain in India"),
       ("starts in the Snowy Mountains", "starts in the Himalayas"), ("is in the Snowy Mountains", "is in Sikkim"), ("in the Snowy Mountains", "in Sikkim"), ("Mount Kosciuszko", "Kangchenjunga"),
       ("The Murray", "The Ganga"), ("Murray", "Ganga"), ("longest river in Australia", "longest river in India"), ("flows through three states", "flows through five states"),
       ("Albany, Western Australia", "Shimla, Himachal Pradesh"), ("Hobart, Tasmania", "Mysuru, Karnataka"), ("Cairns, Queensland", "Kochi, Kerala"),
       ("famous for its harbour", "famous for its fort"), ("famous for its gold", "famous for its palaces"), ("famous for its lake", "famous for its gate"),
       ("has a famous lake", "has a famous gate"), ("capital of Australia", "capital of India"), ("Canberra", "New Delhi"),
       ("Q1", "World One"), ("is on the Gold Coast", "is in Mumbai"), ("Thylacines once lived on mainland Australia.", "Cheetahs once lived across India."),
       ("Echidnas eat ants, termites and beetle larvae.", "Pangolins eat ants and termites."), ("They shelter in hollow logs and burrows.", "They shelter in burrows and rock crevices."),
       ("Some rest under bushes or piles of rocks.", "Some rest in hollow trees."), ("Echidnas eat ants.", "Pangolins eat ants."),
       ("Echidnas live in forests, woodlands and dry scrub", "Pangolins live in forests and grasslands"),
       ("In cold places, echidnas hibernate in winter", "Pangolins sleep in their burrows during the day"), ("When an echidna is scared, it curls into a ball", "When a pangolin is scared, it rolls into a ball"),
       ("Its sharp spines protect it from foxes", "Its hard scales protect it from predators"), ("Winter sleep", "Sleeping by day"), ("They wake up again in spring.", "They wake up again at night."),
       ("an echidna", "a pangolin"), ("An echidna", "A pangolin"), ("echidnas", "pangolins"), ("Echidnas", "Pangolins"), ("echidna", "pangolin"), ("Echidna", "Pangolin"),
       ("a wombat", "a mongoose"), ("Brisbane", "Delhi"), ("a farm in Victoria", "a farm in Punjab"), ("Uluru", "The Taj Mahal"), ("over five hundred million years old", "over three hundred and fifty years old"), ("in the Northern Territory", "in Agra"), ("twenty bucks", "twenty rupees"), ("it snowed in Melbourne", "it snowed in Shimla"), ("the Snowy Mountains", "Shimla"), ("Tasmania", "Kerala"),
       ("Australia", "India"), ("Sydney", "Mumbai"), ("Perth", "Chennai"), ("Darwin", "Pune"), ("Cairns", "Kochi"), ("Hobart", "Agra"), ("Ballarat", "Jaipur"), ("Geelong", "Surat"),
       ("Mia", "Ananya"), ("Tom", "Arjun"), ("Leo", "Rohan"), ("Amy", "Priya"), ("Ella", "Diya"), ("Ben", "Aarav"), ("Lily", "Isha"), ("Jack", "Vikram"), ("Ruby", "Meera"),
       ("Grandad", "Grandpa"), ("Gran", "Grandma")]
SG2 += [(a.lower(), b.lower()) for a, b in SG2[-11:-2]]
WORDS = [("inverted commas", "quotation marks"), ("Inverted commas", "Quotation marks"), ("Inverted Commas", "Quotation Marks"), ("inverted comma", "quotation mark"),
         ("SPaG questions", "grammar questions"), ("SPaG", "grammar, punctuation and spelling"), ("GCSE English Language worksheets", "English worksheets"),
         ("GCSE English Language", "English"), ("Spelling for GCSE", "Commonly Misspelt Words"), ("GCSE spelling", "Commonly misspelt words"), ("for GCSE", "for secondary school"),
         ("lorry", "lorry")]
LEAKS = re.compile(au_eng.LEAKS.pattern.replace("|British", "").replace(r"|\blorr(y|ies)\b", "") + r"|Australia|NAPLAN|echidna|wombat|Kosciuszko|Tasmania|\bYear \d|\$\d|\bcents?\b")
BADS = []


def shift(m):
    if m.group(1) == "Years":
        return m.group(0)
    n = int(m.group(2)) - 1
    if n < 1:
        return "Class 1"
    return "Class %d" % n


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
            p = p.replace("£", "₹")
            p = re.sub(r"\bpence\b", "paise", p)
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
    d = fn(Unit(670000 + 1000 * n + sort))
    area = d["area"]
    g = NAME[grade]
    title, short, meta, kb, ks = (sg(d[k]) for k in ("title", "short", "meta", "kb", "ks"))
    seo = "%s English: %s Worksheets (%s)" % (g, short, "NCERT" if n <= 8 else "CBSE")
    body, faq, sets = sg(d["body"]), walk(d["faq"]), walk(d["sets"])
    std = re.sub(r"\s*\((?:English Appendix|KS\d|GCSE)[^)]*\)", "", d["std"]).rstrip(".")
    std = re.sub(r";? spell words from the Year \d and \d statutory word list", "", std)
    ar = AREA[area] if n <= 8 else AREA_S[area]
    std = sg(std) + (". (Summary of the English learning outcomes for Class %d under NCF-SE 2023 (NCERT): %s.)" % (n, ar) if n <= 8 else
                     ". (Summary of the CBSE English Language and Literature (184) syllabus 2025-26, Class %d: %s.)" % (n, ar))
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
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": ar,
            "standard_code": "%s: %s" % (g, ar), "standard_url": URL_P if n <= 8 else URL_S, "standard_text": std,
            "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    write_unit("in", "english", grade, unit)


if __name__ == "__main__":
    gs = [sys.argv[1]] if len(sys.argv) > 1 else GRADES
    want = sys.argv[2:]
    for gr in gs:
        for slug, ukslug, sort, fn in units(gr):
            if not want or slug in want or str(sort) in want:
                BADS.clear()
                build(gr, slug, sort, fn)
                print("wrote", gr, slug)
