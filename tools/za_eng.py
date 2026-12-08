# -*- coding: utf-8 -*-
"""
ZA English (CAPS English Home Language, Grades R-12) - country `za`, subject `english`.
Grades R-10: the UK English unit for the same age (Grade N <- UK Year N+1, Grade R <- Year 1), run with a new seed,
then the AU place swaps (au_eng.PH: no England, KS2, SATs or GCSE) and South African places, names and wording (ZA2).
Grades 11-12: the US ELA Grades 11-12 units (first and second half), made Canadian by ca_ela.ca (no US places or units)
and then South African (ZA3) with -ise spelling.
Runner:  python3 za_eng.py grade-4 [slug|number ...]  (--dry: check only)    seed: 710000 + 1000 x grade + sort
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
GRADES = ["grade-r"] + ["grade-%d" % i for i in range(1, 13)]
LV = {g: (0 if g == "grade-r" else int(g.split("-")[1])) for g in GRADES}
NAME = {g: ("Grade R" if n == 0 else "Grade %d" % n) for g, n in LV.items()}
URL = "https://www.education.gov.za/Curriculum/CurriculumAssessmentPolicyStatements(CAPS).aspx"
PHASE = {0: "Foundation Phase (Grades R–3)", 1: "Foundation Phase (Grades R–3)", 2: "Foundation Phase (Grades R–3)", 3: "Foundation Phase (Grades R–3)",
         4: "Intermediate Phase (Grades 4–6)", 5: "Intermediate Phase (Grades 4–6)", 6: "Intermediate Phase (Grades 4–6)",
         7: "Senior Phase (Grades 7–9)", 8: "Senior Phase (Grades 7–9)", 9: "Senior Phase (Grades 7–9)",
         10: "FET Phase (Grades 10–12)", 11: "FET Phase (Grades 10–12)", 12: "FET Phase (Grades 10–12)"}
DROP = au_eng.DROP
RENAME = {"inverted-commas": "quotation-marks", "spelling-for-gcse": "commonly-misspelt-words"}
SKILL = {"G": "Language Structures and Conventions", "P": "Language Structures and Conventions", "V": "Language Structures and Conventions",
         "S": "Language Structures and Conventions", "R": "Reading and Viewing", "W": "Writing and Presenting", "L": "Listening and Speaking"}
ZA2 = [("Yes. Australian books usually call them quotation marks.", "Yes. Most South African books call them quotation marks."),
       ("Most Australian books call them quotation marks.", "Most South African books call them quotation marks."), ("Both are used in Australian books.", "Both are used in books."),
       ("Are these questions like NAPLAN?", "Are these questions like school tests?"), ("The NAPLAN language conventions test", "Language tests"),
       ("Australian spelling", "South African spelling"), ("Australian English", "South African English"),
       ("Mount Kosciuszko is 2,228 metres high.", "Mafadi is 3,450 metres high."), ("highest mountain in Australia", "highest mountain in South Africa"),
       ("starts in the Snowy Mountains", "starts in the highlands of Lesotho"), ("is in the Snowy Mountains", "is in the Drakensberg"), ("in the Snowy Mountains", "in the Drakensberg"), ("Mount Kosciuszko", "Mafadi"),
       ("The Murray", "The Orange River"), ("Murray", "Orange River"), ("longest river in Australia", "longest river in South Africa"), ("flows through three states", "flows through three countries"),
       ("Albany, Western Australia", "Stellenbosch, Western Cape"), ("Hobart, Tasmania", "Kimberley, Northern Cape"), ("Cairns, Queensland", "Knysna, Western Cape"),
       ("famous for its harbour", "famous for its wine farms"), ("famous for its gold", "famous for its diamonds"), ("famous for its lake", "famous for its lagoon"),
       ("has a famous lake", "has a famous lagoon"), ("capital of Australia", "seat of South Africa’s government"), ("Canberra", "Pretoria"),
       ("Q1", "The Carlton Centre"), ("is on the Gold Coast", "is in Johannesburg"), ("Thylacines once lived on mainland Australia.", "Quaggas once lived in the Karoo."),
       ("Echidnas eat ants, termites and beetle larvae.", "Pangolins eat ants and termites."), ("They shelter in hollow logs and burrows.", "They shelter in burrows."),
       ("Some rest under bushes or piles of rocks.", "Some rest in old aardvark holes."), ("Echidnas eat ants.", "Pangolins eat ants."),
       ("Echidnas live in forests, woodlands and dry scrub", "Pangolins live in savanna and woodland"),
       ("In cold places, echidnas hibernate in winter", "Pangolins sleep in their burrows during the day"), ("When an echidna is scared, it curls into a ball", "When a pangolin is scared, it rolls into a ball"),
       ("Its sharp spines protect it from foxes", "Its hard scales protect it from lions"), ("Winter sleep", "Sleeping by day"), ("They wake up again in spring.", "They wake up again at night."),
       ("an echidna", "a pangolin"), ("An echidna", "A pangolin"), ("echidnas", "pangolins"), ("Echidnas", "Pangolins"), ("echidna", "pangolin"), ("Echidna", "Pangolin"),
       ("a wombat", "a meerkat"), ("Brisbane", "Durban"), ("a farm in Victoria", "a farm in the Free State"), ("Uluru", "Table Mountain"), ("over five hundred million years old", "over two hundred and fifty million years old"), ("in the Northern Territory", "in Cape Town"), ("twenty bucks", "twenty rand"), ("it snowed in Melbourne", "it snowed in Johannesburg"), ("the Snowy Mountains", "the Drakensberg"), ("Tasmania", "the Eastern Cape"),
       ("Australia", "South Africa"), ("Sydney", "Johannesburg"), ("Perth", "Cape Town"), ("Darwin", "Polokwane"), ("Cairns", "Knysna"), ("Hobart", "Kimberley"), ("Ballarat", "Bloemfontein"), ("Geelong", "Gqeberha"),
       ("Mia", "Thandi"), ("Tom", "Sipho"), ("Leo", "Kagiso"), ("Amy", "Lerato"), ("Ella", "Naledi"), ("Ben", "Thabo"), ("Lily", "Zanele"), ("Jack", "Pieter"), ("Ruby", "Anele"),
       ("Grandad", "Grandpa"), ("Gran", "Grandma")]
ZA2 += [(a.lower(), b.lower()) for a, b in ZA2[-11:-2]]
WORDS = [("inverted commas", "quotation marks"), ("Inverted commas", "Quotation marks"), ("Inverted Commas", "Quotation Marks"), ("inverted comma", "quotation mark"),
         ("SPaG questions", "grammar questions"), ("SPaG", "grammar, punctuation and spelling"), ("GCSE English Language worksheets", "English worksheets"),
         ("GCSE English Language", "English"), ("Spelling for GCSE", "Commonly Misspelt Words"), ("GCSE spelling", "Commonly misspelt words"), ("for GCSE", "for the NSC"),
         ("pupils", "learners"), ("Pupils", "Learners"), ("pupil’s", "learner’s"), ("pupil", "learner"), ("Pupil", "Learner"),
         ("students", "learners"), ("Students", "Learners"), ("student’s", "learner’s"), ("student", "learner"), ("Student", "Learner"),
         ("primary school", "primary school"), ("twelve pounds", "two hundred rand"), ("two pounds", "twenty rand"), ("70 miles per hour", "110 kilometres per hour"),
         ("five miles", "eight kilometres"), ("a mile long", "a kilometre long")]
ZA3 = [("The U.S. Census Bureau’s data", "Stats SA data"), ("data from Natural Resources Canada", "data from the Council for Geoscience"), ("Data from Natural Resources Canada", "Data from the Council for Geoscience"),
       ("the Centres for Disease Control and Prevention website", "the National Institute for Communicable Diseases website"), ("The Centres for Disease Control and Prevention website", "The National Institute for Communicable Diseases website"),
       ("NASA’s history office archives", "the National Archives of South Africa"), ("Civil War soldiers", "soldiers of the South African War"), ("the Civil War", "the South African War"),
       ("a law passed by Congress", "a law passed by Parliament"), ("governor’s", "Premier’s"), ("governor", "Premier"), ("county", "district"),
       ("two dollars", "twenty rand"), ("hundred dollars", "thousand rand"), ("dollars", "rand"), ("baseball", "cricket"), ("hurricane", "storm"),
       ("The Ottawa River divides Ontario and Quebec", "The Vaal River divides the Free State and Gauteng"), ("Natural Resources Canada’s", "the Council for Geoscience’s"),
       ("Natural Resources Canada", "the Council for Geoscience"), ("Statistics Canada’s data", "Stats SA data"), ("Library and Archives Canada’s", "the National Archives of South Africa’s"),
       ("How fast are glaciers in the Yukon melting?", "How fast are the Western Cape’s dams emptying?"), ("Yukon glaciers", "Western Cape dams"), ("the Yukon", "the Western Cape"),
       ("Heart & Stroke recommends", "The Heart and Stroke Foundation South Africa recommends"), ("In Canadian usage", "In formal usage"), ("the literacy test", "the NSC exams"),
       ("Edmonton, the capital of Alberta", "Pietermaritzburg, the capital of KwaZulu-Natal"), ("provinces", "provinces"), ("Canadians", "South Africans"), ("Canadian", "South African"),
       ("Montreal", "Johannesburg"), ("Halifax", "Durban"), ("Calgary", "Bloemfontein"), ("Manitoba", "the Free State"), ("Saskatchewan", "Limpopo"), ("Quebec", "Gauteng"), ("Alberta", "KwaZulu-Natal"),
       ("Edmonton", "Pietermaritzburg"), ("Winnipeg", "Polokwane"), ("Toronto", "Johannesburg"), ("Vancouver", "Cape Town"), ("British Columbia", "the Western Cape"), ("Nova Scotia", "the Eastern Cape"),
       ("Ontario", "Gauteng"), ("Kingston", "Stellenbosch"), ("New Brunswick", "Mpumalanga"), ("Canada", "South Africa")]
LEAKS = re.compile(au_eng.LEAKS.pattern.replace("|British", "").replace(r"|\blorr(y|ies)\b", "") +
                   r"|Australia|NAPLAN|echidna|wombat|Kosciuszko|Tasmania|\bYear \d|\$\d|₹|rupee|\bpupils?\b|(?<!university )\bstudents?\b|Canad|Ontario|Quebec|Alberta|Toronto|Manitoba|Yukon|kindergarten")
LEAKS_US = re.compile(ca_ela.LEAKS.pattern + r"|Canad|Ontario|Quebec|Alberta|Toronto|Manitoba|Yukon|\bYear \d|\bkindergarten|(?<!university )(?<!college )\bstudents?\b")
BADS = []
DRY = False


def shift(m):
    if m.group(1) == "Years":
        return m.group(0)
    n = int(m.group(2)) - 1
    return "Grade R" if n < 1 else "Grade %d" % n


def za(s):
    if not isinstance(s, str):
        return s
    out = []
    for p in re.split(r"(<[^>]+>)", s):
        if not p.startswith("<"):
            for a, b in au_eng.PH:
                p = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, p)
            for a, b in ZA2:
                p = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, p)
            p = re.sub(r"\b(Years?) (\d+)\b", shift, p)
            for a, b in WORDS:
                p = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, p)
            p = re.sub(r"\b(university|college|exchange|graduate) learner", r"\1 student", p)
            p = re.sub(r"£(\d+)\.(\d\d)", lambda m: "R%s,%s" % (m.group(1), m.group(2)), p)
            p = p.replace("£", "R")
            p = re.sub(r"\bpence\b", "cents", p)
        out.append(p)
    return "".join(out)


def za_us(s, g):
    if not isinstance(s, str):
        return s
    s = ca_ela.ca(s, "grade-12")
    out = []
    for p in re.split(r"(<[^>]+>)", s):
        if not p.startswith("<"):
            for a, b in ZA3:
                p = re.sub(r"(?<![\w-])%s(?![\w-])" % re.escape(a), b, p)
            for a, b in WORDS[-11:]:
                p = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, p)
            p = re.sub(r"\b(university|college|exchange|graduate) learner", r"\1 student", p)
            p = in_core.ise(p)
            p = re.sub(r"\bGrades? (11|12)\b", NAME[g], p)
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
    n = LV[grade]
    if n <= 10:
        return [(RENAME.get(s, s), "uk", sort, fn) for s, sort, fn in uk_eng.units("year-%d" % (n + 1)) if s not in DROP]
    return [(s, "us", i + 1, fn) for i, (s, so, fn) in enumerate(ca_ela.half("grades-11-12", n == 11)())]


def us_skill(code):
    code = code.split(",")[0].strip()
    if code.startswith(("RL", "RI")):
        return "Reading and Viewing"
    if code.startswith("W"):
        return "Writing and Presenting"
    if code.startswith("SL"):
        return "Listening and Speaking"
    return "Language Structures and Conventions"


def build(grade, slug, src, sort, fn):
    n = LV[grade]
    g = NAME[grade]
    seed = 710000 + 1000 * n + sort
    if src == "uk":
        d = fn(Unit(seed))
        f = za
        sk = SKILL[d["area"]]
        std = re.sub(r"\s*\((?:English Appendix|KS\d|GCSE)[^)]*\)", "", d["std"]).rstrip(".")
        std = re.sub(r";? spell words from the Year \d and \d statutory word list", "", std)
        std = za(std)
        meta = za(d["meta"])
        lex = LEAKS
    else:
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
        f = lambda s: za_us(s, grade)
        sk = us_skill(d["code"])
        std = re.sub(r"\s*\((?:summary of )?(?:CCSS|Common Core)[^)]*\)", "", f(d["std"])).rstrip(".")
        meta = re.sub(r"\s*\((?:Common Core|the curriculum)[^)]*\)", "", f(d["meta"]))
        meta = re.sub(r"\bFree Grades? [\d–-]+", "Free " + g, meta)
        lex = LEAKS_US
    title, short, kb, ks = (f(d[k]) for k in ("title", "short", "kb", "ks"))
    seo = "%s English: %s Worksheets (CAPS)" % (g, short)
    body, faq, sets = f(d["body"]), walk(d["faq"], f), walk(d["sets"], f)
    std = std + ". (Summary of the CAPS English Home Language curriculum, %s, %s: %s.)" % (PHASE[n], g, sk)
    texts = [title, seo, meta, kb, ks, body, std] + [x for fq in faq for x in fq]
    for st in sets:
        for it in st["items"]:
            texts += [it["q"], it["e"]] + it["c"]
    for t in texts:
        tt = re.sub(r"<[^>]+>", " ", t)
        rxs = (lex, uk_eng.UK_BAD) if src == "uk" else (lex,)
        for rx in rxs:
            m = rx.search(re.sub(r"[Qq]uotation [Mm]arks?|\bGrades? [R\d]+(?:[–-]\d+)?", " ", tt) if rx is uk_eng.UK_BAD else tt)
            if m:
                BADS.append((grade, slug, m.group(0), tt[max(0, m.start() - 80):m.start() + 80]))
    lim = (40, 40, 90) if n <= 2 and src == "uk" and LV[grade] + 1 <= 2 else (70, 60, 150)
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
    write_unit("za", "english", grade, unit)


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
