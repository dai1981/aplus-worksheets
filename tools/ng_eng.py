# -*- coding: utf-8 -*-
"""
NG English (NERDC 9-Year Basic Education Curriculum: English Studies, Primary 1 to JSS 3; Senior Secondary English Language, WAEC/NECO) - country `ng`, subject `english`.
Primary 1 to SSS 2: the UK English unit for the same age (Primary N <- UK Year N, JSS N <- Year N+6, SSS 1-2 <- Year 10-11), run with a new seed,
then the AU place swaps (au_eng.PH) and Nigerian places, names and wording (NG2). Pupils in primary, students in secondary.
SSS 3: the US ELA Grades 11-12 units, made Canadian by ca_ela.ca (no US places or units) and then Nigerian (NG3) with -ise spelling.
Runner:  python3 ng_eng.py jss-2 [slug|number ...]  (--dry: check only)    seed: 720000 + 1000 x level + sort
"""

import re
import sys
import ela_common as C
import ela_run
import ca_ela
import in_core
import uk_eng
import au_eng
from sci_common import Unit
from ws_common import write_unit

UPDATED = "2026-12-08"
GRADES = ["kindergarten"] + ["primary-%d" % i for i in range(1, 7)] + ["jss-%d" % i for i in range(1, 4)] + ["sss-%d" % i for i in range(1, 4)]
LV = {g: i for i, g in enumerate(GRADES)}
NAME = {g: ("Kindergarten" if n == 0 else "Primary %d" % n if n <= 6 else "JSS %d" % (n - 6) if n <= 9 else "SSS %d" % (n - 9)) for g, n in LV.items()}
URL = "https://nerdc.gov.ng/"
DROP = au_eng.DROP
RENAME = {"capitals-and-periods": "capital-letters-and-full-stops", "inverted-commas": "quotation-marks", "spelling-for-gcse": "commonly-misspelt-words"}
SKILL = {"G": "Grammar", "P": "Grammar", "V": "Vocabulary Development", "S": "Vocabulary Development", "R": "Reading Comprehension and Literature",
         "W": "Writing (Composition)", "L": "Speech Work and Oral English"}
NG2 = [("Yes. Australian books usually call them quotation marks.", "Yes. Most books in Nigeria call them quotation marks."),
       ("Most Australian books call them quotation marks.", "Most books in Nigeria call them quotation marks."), ("Both are used in Australian books.", "Both are used in books."),
       ("Are these questions like NAPLAN?", "Are these questions like school exams?"), ("The NAPLAN language conventions test", "School English tests"),
       ("Australian spelling", "British spelling"), ("Australian English", "British English"),
       ("Mount Kosciuszko is 2,228 metres high.", "Chappal Waddi is 2,419 metres high."), ("highest mountain in Australia", "highest mountain in Nigeria"),
       ("starts in the Snowy Mountains", "starts in the Guinea Highlands"), ("is in the Snowy Mountains", "is in Taraba State"), ("in the Snowy Mountains", "in Taraba State"), ("Mount Kosciuszko", "Chappal Waddi"),
       ("The Murray", "The River Niger"), ("Murray", "River Niger"), ("longest river in Australia", "longest river in Nigeria"), ("flows through three states", "flows through five countries"),
       ("Albany, Western Australia", "Jos, Plateau State"), ("Hobart, Tasmania", "Calabar, Cross River State"), ("Cairns, Queensland", "Abeokuta, Ogun State"),
       ("famous for its harbour", "famous for its cool weather"), ("famous for its gold", "famous for its carnival"), ("famous for its lake", "famous for Olumo Rock"),
       ("has a famous lake", "has a famous rock"), ("capital of Australia", "capital of Nigeria"), ("Canberra", "Abuja"),
       ("Q1", "NECOM House"), ("is on the Gold Coast", "is in Lagos"), ("Thylacines once lived on mainland Australia.", "Elephants once lived across much of Nigeria."),
       ("Echidnas eat ants, termites and beetle larvae.", "Pangolins eat ants and termites."), ("They shelter in hollow logs and burrows.", "They shelter in burrows and hollow trees."),
       ("Some rest under bushes or piles of rocks.", "Some rest high up in trees."), ("Echidnas eat ants.", "Pangolins eat ants."),
       ("Echidnas live in forests, woodlands and dry scrub", "Pangolins live in forests and savanna"),
       ("In cold places, echidnas hibernate in winter", "Pangolins sleep in their burrows during the day"), ("When an echidna is scared, it curls into a ball", "When a pangolin is scared, it rolls into a ball"),
       ("Its sharp spines protect it from foxes", "Its hard scales protect it from leopards"), ("Winter sleep", "Sleeping by day"), ("They wake up again in spring.", "They wake up again at night."),
       ("an echidna", "a pangolin"), ("An echidna", "A pangolin"), ("echidnas", "pangolins"), ("Echidnas", "Pangolins"), ("echidna", "pangolin"), ("Echidna", "Pangolin"),
       ("a wombat", "a grasscutter"), ("Brisbane", "Ibadan"), ("a farm in Victoria", "a farm in Benue State"), ("Uluru", "Zuma Rock"), ("over five hundred million years old", "very old"), ("in the Northern Territory", "near Abuja"), ("twenty bucks", "two thousand naira"), ("it snowed in Melbourne", "it hailed in Kano"), ("the Snowy Mountains", "the Jos Plateau"), ("Tasmania", "Cross River State"),
       ("Australia", "Nigeria"), ("Sydney", "Lagos"), ("Perth", "Port Harcourt"), ("Darwin", "Kano"), ("Cairns", "Calabar"), ("Hobart", "Enugu"), ("Ballarat", "Jos"), ("Geelong", "Benin City"),
       ("Mia", "Amaka"), ("Tom", "Chidi"), ("Leo", "Tunde"), ("Amy", "Ngozi"), ("Ella", "Aisha"), ("Ben", "Emeka"), ("Lily", "Funmi"), ("Jack", "Musa"), ("Ruby", "Zainab"),
       ("Grandad", "Grandpa"), ("Gran", "Grandma")]
NG2 += [(a.lower(), b.lower()) for a, b in NG2[-11:-2]]
WORDS = [("inverted commas", "quotation marks"), ("Inverted commas", "Quotation marks"), ("Inverted Commas", "Quotation Marks"), ("inverted comma", "quotation mark"),
         ("SPaG questions", "grammar questions"), ("SPaG", "grammar, punctuation and spelling"), ("GCSE English Language worksheets", "English worksheets"),
         ("GCSE English Language", "English"), ("Spelling for GCSE", "Commonly Misspelt Words"), ("GCSE spelling", "Commonly misspelt words"), ("for GCSE", "for WAEC"),
         ("primary school", "primary school"), ("twelve pounds", "two thousand naira"), ("two pounds", "two hundred naira"), ("70 miles per hour", "110 kilometres per hour"),
         ("five miles", "eight kilometres"), ("a mile long", "a kilometre long")]
SEC = [("pupils", "students"), ("Pupils", "Students"), ("pupil’s", "student’s"), ("pupil", "student"), ("Pupil", "Student")]
NG3 = [("The U.S. Census Bureau’s data", "National Bureau of Statistics data"), ("data from Natural Resources Canada", "data from the Nigerian Geological Survey Agency"), ("Data from Natural Resources Canada", "Data from the Nigerian Geological Survey Agency"),
       ("the Centres for Disease Control and Prevention website", "the Nigeria Centre for Disease Control website"), ("The Centres for Disease Control and Prevention website", "The Nigeria Centre for Disease Control website"),
       ("NASA’s history office archives", "the National Archives of Nigeria"), ("Civil War soldiers", "soldiers of the Nigerian Civil War"), ("the Civil War", "the Nigerian Civil War"),
       ("a law passed by Congress", "a law passed by the National Assembly"), ("county", "local government area"),
       ("two dollars", "two hundred naira"), ("hundred dollars", "thousand naira"), ("dollars", "naira"), ("baseball", "football"), ("hurricane", "storm"),
       ("The Ottawa River divides Ontario and Quebec", "The River Niger divides Kwara State and Niger State"), ("Natural Resources Canada’s", "the Nigerian Geological Survey Agency’s"),
       ("Natural Resources Canada", "the Nigerian Geological Survey Agency"), ("Statistics Canada’s data", "National Bureau of Statistics data"), ("Library and Archives Canada’s", "the National Archives of Nigeria’s"),
       ("How fast are glaciers in the Yukon melting?", "How fast is Lake Chad shrinking?"), ("Yukon glaciers", "Lake Chad"), ("the Yukon", "the Lake Chad area"),
       ("Heart & Stroke recommends", "The World Health Organization recommends"), ("In Canadian usage", "In formal usage"), ("the literacy test", "the WAEC exams"),
       ("Edmonton, the capital of Alberta", "Ibadan, the capital of Oyo State"), ("provinces", "states"), ("province", "state"), ("Canadians", "Nigerians"), ("Canadian", "Nigerian"),
       ("Montreal", "Lagos"), ("Halifax", "Port Harcourt"), ("Calgary", "Kano"), ("Manitoba", "Kaduna State"), ("Saskatchewan", "Plateau State"), ("Quebec", "Enugu State"), ("Alberta", "Oyo State"),
       ("Edmonton", "Ibadan"), ("Winnipeg", "Kaduna"), ("Toronto", "Lagos"), ("Vancouver", "Abuja"), ("British Columbia", "Rivers State"), ("Nova Scotia", "Cross River State"),
       ("Ontario", "Lagos State"), ("Kingston", "Calabar"), ("New Brunswick", "Ogun State"), ("Canada", "Nigeria")]
LEAKS = re.compile(au_eng.LEAKS.pattern.replace("|British", "").replace(r"|\blorr(y|ies)\b", "") +
                   r"|Australia|NAPLAN|echidna|wombat|Kosciuszko|Tasmania|\bYear \d|\$\d|₹|rupee|\brand\b|Canad|Ontario|Quebec|Alberta|Toronto|Manitoba|Yukon|kindergarten")
LEAKS_US = re.compile(ca_ela.LEAKS.pattern + r"|Canad|Ontario|Quebec|Alberta|Toronto|Manitoba|Yukon|\bYear \d|\bkindergarten|\bpupils?\b")
BADS = []
DRY = False


def shift(m):
    if m.group(1) == "Years":
        return m.group(0)
    n = int(m.group(2))
    return NAME[GRADES[min(n, 11) - 1]]


def za(s, sec=False):
    if not isinstance(s, str):
        return s
    out = []
    for p in re.split(r"(<[^>]+>)", s):
        if not p.startswith("<"):
            for a, b in au_eng.PH:
                p = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, p)
            for a, b in NG2:
                p = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, p)
            p = re.sub(r"\b(Years?) (\d+)\b", shift, p)
            for a, b in WORDS:
                p = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, p)
            if sec:
                for a, b in SEC:
                    p = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, p)
            p = p.replace("£", "₦")
            p = re.sub(r"\bpence\b", "kobo", p)
        out.append(p)
    return "".join(out)


def za_us(s, g):
    if not isinstance(s, str):
        return s
    s = ca_ela.ca(s, "grade-12")
    out = []
    for p in re.split(r"(<[^>]+>)", s):
        if not p.startswith("<"):
            for a, b in NG3:
                p = re.sub(r"(?<![\w-])%s(?![\w-])" % re.escape(a), b, p)
            p = re.sub(r"\b(\w+)-mile\b", r"\1-kilometre", p)
            p = in_core.ise(p)
            p = re.sub(r"\bGrades? (11|12)\b", NAME[g], p)
        out.append(p)
    return "".join(out)


K_FIX = [(r"Capitals and Period", "Capitals and Full Stop"), (r"\bMom(s?)\b", r"Mum\1"), (r"\bmom(s?)\b", r"mum\1"), (r"\bPeriod(s?)\b", r"Full stop\1"), (r"\bperiod(s?)\b", r"full stop\1"),
         (r"^Free Kindergarten (reading )?worksheets", lambda m: "Free Kindergarten English %sworksheets" % (m.group(1) or ""))]


def k_fix(s):
    for a, b in K_FIX:
        s = re.sub(a, b, s)
    return s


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
    n = LV[grade]
    if n == 0:
        return [(RENAME.get(s, s), "us", i + 1, fn) for i, (s, so, fn) in enumerate(ca_ela.whole("kindergarten")())]
    if n <= 11:
        return [(RENAME.get(s, s), "uk", sort, fn) for s, sort, fn in uk_eng.units("year-%d" % n) if s not in DROP]
    return [(s, "us", i + 1, fn) for i, (s, so, fn) in enumerate(ca_ela.whole("grades-11-12")())]


def us_skill(code):
    code = code.split(",")[0].strip()
    if code.startswith("RF"):
        return "Phonics and Reading Readiness"
    if code.startswith(("RL", "RI")):
        return "Reading Comprehension and Literature"
    if code.startswith("W"):
        return "Writing (Composition)"
    if code.startswith("SL"):
        return "Speech Work and Oral English"
    if re.match(r"L\.[\d-]+\.[456]", code):
        return "Vocabulary Development"
    return "Grammar"


def build(grade, slug, src, sort, fn):
    n = LV[grade]
    g = NAME[grade]
    seed = 720000 + 1000 * n + sort
    if src == "uk":
        d = fn(Unit(seed))
        f = lambda s: za(s, n >= 7)
        sk = SKILL[d["area"]]
        std = re.sub(r"\s*\((?:English Appendix|KS\d|GCSE)[^)]*\)", "", d["std"]).rstrip(".")
        std = re.sub(r";? spell words from the Year \d and \d statutory word list", "", std)
        std = f(std)
        meta = f(d["meta"])
        lex = LEAKS
    else:
        if n == 0:
            import ws_common
            ws_common.GIRLS = ["Ada", "Bola", "Ife", "Kemi", "Tolu", "Nneka", "Funke", "Amaka", "Ngozi", "Halima", "Zainab", "Chioma"]
            ws_common.BOYS = ["Uche", "Femi", "Bayo", "Sani", "Dayo", "Musa", "Tunde", "Emeka", "Segun", "Yusuf", "Obinna", "Chinedu"]
        for k_ in range(6):
            try:
                U = C.Unit(seed + 7 * k_)
                d = fn(U, C.People(U.R))
                if slug == "hyphenation":
                    d = {k: walk(v, lambda s: s.replace("Canadian", "African")) for k, v in d.items()}
                break
            except AssertionError:
                if k_ == 5:
                    raise
        f = (lambda s: za_us(s, grade)) if n else (lambda s: k_fix(za_us(s, grade)) if isinstance(s, str) else s)
        sk = us_skill(d["code"])
        std = re.sub(r"\s*\((?:summary of )?(?:CCSS|Common Core)[^)]*\)", "", f(d["std"])).rstrip(".")
        meta = re.sub(r"\s*\((?:Common Core|the curriculum)[^)]*\)", "", f(d["meta"]))
        meta = re.sub(r"\bFree Grades? [\d–-]+", "Free " + g, meta)
        lex = LEAKS_US
    title, short, kb, ks = (f(d[k]) for k in ("title", "short", "kb", "ks"))
    seo = "%s English: %s Worksheets (%s)" % (g, short, "NERDC" if n <= 9 else "WAEC/NECO")
    body, faq, sets = f(d["body"]), walk(d["faq"], f), walk(d["sets"], f)
    std = std + (". (Summary of the NERDC English Studies curriculum, %s: %s.)" % (g, sk) if n <= 9 else
                 ". (Summary of the Senior Secondary English Language curriculum and the WAEC/NECO syllabus, %s: %s.)" % (g, sk))
    texts = [title, seo, meta, kb, ks, body, std] + [x for fq in faq for x in fq]
    for st in sets:
        for it in st["items"]:
            texts += [it["q"], it["e"]] + it["c"]
    for t in texts:
        tt = re.sub(r"<[^>]+>", " ", t)
        rxs = (lex, uk_eng.UK_BAD) if src == "uk" else (lex,)
        for rx in rxs:
            m = rx.search(re.sub(r"[Qq]uotation [Mm]arks?|\bGrades? \d+", " ", tt) if rx is uk_eng.UK_BAD else tt)
            if m:
                BADS.append((grade, slug, m.group(0), tt[max(0, m.start() - 80):m.start() + 80]))
    lim = (40, 40, 90) if n <= 1 else (70, 60, 150)
    if not DRY:
        assert len(title) <= lim[0] and len(kb) <= lim[1] and len(ks) <= lim[2], (title, kb, ks)
    for st in sets:
        for it in st["items"]:
            assert len(set(it["c"])) == 4, (slug, it["c"])
    if DRY:
        return
    if BADS:
        raise AssertionError(BADS[:3])
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": sk,
            "standard_code": "%s: %s" % (g, sk), "standard_url": URL, "standard_text": std,
            "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    write_unit("ng", "english", grade, unit)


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
