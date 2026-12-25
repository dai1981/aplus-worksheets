# -*- coding: utf-8 -*-
"""
PH English (DepEd MATATAG English Curriculum, Grades 2-10) - country `ph`, subject `english`.
Each unit is built from the US ELA unit for the same grade (Grade 9 and 10 = the first and second half of US Grades 9-10)
with a new seed. US places, holidays and units become Philippine ones (ca_ela.PH first, then PH2), metric units keep
American spelling (meters, liters), and the MATATAG key stage and subdomain are given.
Runner:  python3 ph_ela.py [grade [slug|number ...]]      seed: 690000 + 1000 x grade + sort
"""
import re
import sys
import ela_common as C
import ela_run
import ca_ela
import ela_local
from ws_common import write_unit

UPDATED = "2026-12-08"
URL = "https://www.deped.gov.ph/wp-content/uploads/MATATAG-ENGLISH-CG-G4-and-7.pdf"
GRADES = {**{"grade-%d" % i: ca_ela.whole("grade-%d" % i) for i in range(2, 9)},
          "grade-9": ca_ela.half("grades-9-10", True), "grade-10": ca_ela.half("grades-9-10", False),
          "grade-11": ca_ela.whole("grades-11-12")}
URL11 = "https://www.deped.gov.ph/wp-content/uploads/EFFECTIVE-COMMUNICATION.pdf"

PH2 = [("12 Oak Street, Ottawa, Ontario", "12 Mabini Street, Vigan, Ilocos Sur"), ("Lake Nipissing", "Lake Lanao"), ("we drove to lake nipissing", "we drove to lake lanao"), ("Pagsanjan Falls, Red Cross, French, the First World War", "Pagsanjan Falls, Red Cross, Cebuano, the Philippine Revolution"), ("we went to lake erie", "we went to taal lake"), ("my cousin lives in manitoba.", "my cousin lives in bohol."), ("the winter they lived in Winnipeg, the winter the pipes froze and the whole family slept by the oven",
        "the year they lived in Baguio, the year the typhoon knocked out the power and the whole family slept by candlelight"),
       ("In January, a storm dropped sixty centimetres of snow on the city.", "In August, a typhoon dropped heavy rain on the city."),
       ("The storm dropped sixty centimetres of snow", "The typhoon dropped heavy rain"), ("ten-dollar bill", "hundred-peso bill"), ("fifty dollars", "five hundred pesos"),
       ("by ten cents", "by five pesos"), ("was ten dollars", "was five hundred pesos"), ("with every dollar inside", "with every peso inside"),
       ("In 1864, leaders met in Charlottetown to talk about uniting the colonies. In 1867, Confederation created the Dominion of Canada. That same year, John A. Macdonald became the first prime minister.",
        "In 1896, the Philippine Revolution began. In 1898, leaders declared independence in Kawit, Cavite. A year later, Emilio Aguinaldo became the first president."),
       ("John A. Macdonald was the first prime minister of Canada.", "Emilio Aguinaldo was the first president of the Philippines."),
       ("The CN Tower is a concrete tower in Toronto. It is about 553 metres tall from its base to the tip of its antenna. For over thirty years it was the tallest free-standing structure in the world.",
        "Mayon Volcano is an active volcano in Albay. It is about 2,460 meters high. It is famous for its almost perfect cone shape."),
       ("The CN Tower is in Toronto.", "Mayon Volcano is in Albay."), ("The CN Tower is a famous symbol of Toronto.", "Mayon Volcano is a famous symbol of Albay."),
       ("It was finished in 1976.", "It last erupted in 2023."), ("It stands near the shore of Lake Ontario.", "It stands near the city of Legazpi."),
       ("The CN Tower", "Mayon Volcano"), ("the CN Tower", "Mayon Volcano"), ("CN Tower", "Mayon Volcano"),
       ("Niagara Falls is about fifty metres high. Millions of people visit it each year to see the thundering water.",
        "Pagsanjan Falls is about ninety meters high. Many people visit it each year by riding a boat up the river."),
       ("The St. Lawrence River flows into the Atlantic Ocean.", "The Cagayan River flows into the Babuyan Channel."), ("St. Lawrence", "Cagayan"),
       ("Banff National Park", "Mount Apo Natural Park"), ("Banff", "Mount Apo"), ("Niagara Falls", "Pagsanjan Falls"), ("Niagara", "Pagsanjan"),
       ("Canada Day", "Independence Day"), ("Remembrance Day", "National Heroes Day"), ("Family Day", "Bonifacio Day"), ("March Break", "summer break"),
       ("Stanley Cup", "PBA Finals"), ("minor hockey", "youth basketball"), ("hockey", "basketball"), ("the Vancouver Island marmot", "the Philippine eagle"),
       ("Basketball was invented by a Canadian, James Naismith.", "Basketball is the most popular sport in the Philippines."),
       ("Basketball was invented by a Canadian.", "Basketball came to the Philippines in the early 1900s."),
       ("Many students write the literacy test.", "Many students take the National Achievement Test."),
       ("Natural Resources Canada’s", "PHIVOLCS’s"), ("Natural Resources Canada", "PHIVOLCS"), ("Library and Archives Canada’s", "the National Library of the Philippines’"),
       ("Statistics Canada’s", "the Philippine Statistics Authority’s"), ("Heart & Stroke recommends", "The Philippine Heart Association recommends"),
       ("traveled to the Yukon to study glaciers", "traveled to Mount Apo to study its forests"), ("traveled to the Yukon <u>to study glaciers</u>", "traveled to Mount Apo <u>to study its forests</u>"),
       ("The Ottawa River divides Ontario and Quebec", "The Pasig River flows through Metro Manila"), ("Lake Ontario—one of the Great Lakes—borders Canada.", "Laguna de Bay—the largest lake in the country—lies near Manila."),
       ("Edmonton, the capital of Alberta", "Cebu City, the capital of Cebu"), ("Edmonton, Alberta", "Cebu City, Cebu"), ("Halifax, Nova Scotia", "Iloilo City, Iloilo"),
       ("Vancouver, British Columbia", "Davao City, Davao del Sur"), ("Kingston, Ontario", "Baguio City, Benguet"), ("the tallest peak in British Columbia", "the tallest peak in the Philippines"),
       ("Lake Ontario", "Laguna de Bay"), ("Lake Erie", "Taal Lake"), ("Lake erie", "Taal lake"), ("Lake Tahoe", "Lake Lanao"),
       ("Montreal", "Quezon City"), ("Calgary", "Cagayan de Oro"), ("Winnipeg", "Bacolod"), ("Halifax", "Iloilo"), ("Alberta", "Cebu"), ("Manitoba", "Bohol"),
       ("Nova Scotia", "Iloilo"), ("Saskatchewan", "Leyte"), ("Quebec", "Pampanga"), ("New Brunswick", "Palawan"), ("British Columbia", "Davao del Sur"),
       ("Ontario", "Laguna"), ("Toronto", "Manila"), ("Vancouver", "Davao"), ("Kingston", "Baguio"), ("Edmonton", "Cebu City"), ("the Yukon", "Mount Apo"),
       ("monarchs fly from Canada to Mexico", "monarchs fly from C@nada to Mexico"),
       ("Canadians", "Filipinos"), ("Canadian", "Filipino"), ("in Canada", "in the Philippines"), ("of Canada", "of the Philippines"), ("Canada", "the Philippines"), ("C@nada", "Canada"),
       ("which raised $300", "which raised ₱950"), ("Thanksgiving", "Christmas"), ("thanksgiving", "christmas"), ("It was a snow day.", "It was a rainy day."), ("Independence Day in the summer", "Independence Day in June"), ("A nickel saved is a nickel earned.", "A peso saved is a peso earned."), ("nickels", "coins"), ("nickel", "coin")]
METRIC = [(r"\b(kilo|centi|milli)?metre(s)?\b", r"\1meter\2"), (r"\blitre(s)?\b", r"liter\1")]
_METRIC = [(re.compile(a), b) for a, b in METRIC]
WORDS = [(r"\bCommon Core\b", "the curriculum"), (r"\bpennies\b", "one-peso coins"), (r"\bpenny\b", "one-peso coin"), (r"\b([Ss])pring break\b", r"\1ummer break"),
         (r"\bwinter break\b", "Christmas break")]
_WORDS = [(re.compile(a), b) for a, b in WORDS]
LEAKS = re.compile(ca_ela.LEAKS.pattern.replace(r"|\bcolor\b|\bfavorite|\bneighbor\b|\bgray\b|\bcenter\b", "").replace("|Independence Day", "").replace("|Labor Day", "") +
                   r"|Ontario|Toronto|Alberta|Manitoba|Nova Scotia|Halifax|Montreal|Calgary|Winnipeg|Vancouver|Yukon|Canad(?!a to Mexico)|province of|hockey|"
                   r"nickel|metre|litre|kilometre|\bcolour|\bfavourite|\bneighbour|Thanksgiving|\$|\bdollars?\b|\bcents\b|snow on the city|winter they lived")
BADS = []


def ph(s, g):
    if not isinstance(s, str):
        return s
    if s in ca_ela.EXACT:
        return "bohol" if s == "ohio" else ca_ela.EXACT[s]
    parts = re.split(r"(<[^>]+>)", s)
    out = []
    for p in parts:
        if not p.startswith("<"):
            p = re.sub(r"\s*\(Common Core [^)]*\)", "", p)
            for a_, b_ in ca_ela.PH:
                p = p.replace(a_, b_)
            for rx, b in ca_ela._UNIT:
                p = rx.sub(b, p)
            for a_, b_ in PH2:
                p = p.replace(a_, b_)
            for rx, b in _METRIC:
                p = rx.sub(b, p)
            for rx, b in _WORDS:
                p = rx.sub(b, p)
            p = re.sub(r"\b(\w+)-dollar\b", r"\1-peso", p).replace("ten- and twenty-peso", "fifty- and hundred-peso").replace("ten and twenty-peso", "fifty and hundred-peso").replace("ten-, and twenty-peso", "fifty-, and hundred-peso").replace("ten-and-twenty-peso", "fifty-and-hundred-peso")
            p = re.sub(r"\b(\w+)-miles?\b", lambda m: m.group(1) + "-kilometer" + ("s" if m.group(0).endswith("s") else ""), p).replace("two miles", "three kilometers").replace("two mile", "three kilometer")
            p = p.replace("an extra hundred dollars", "an extra five thousand pesos").replace("two dollars", "twenty pesos").replace("Yukon glaciers", "Philippine coral reefs")
            p = re.sub(r"\bdollars?([- ])bill", r"peso\1bill", p).replace("dollars-bill", "pesos-bill")
            p = re.sub(r"\$(\d[\d,]*)( million)?", peso, p)
            p = re.sub(r"(^|[.!?]\s+|<br>\s*)the Philippines", lambda m: m.group(1) + "The Philippines", p)
            p = re.sub(r"\bGrades (?:9[–-]10|11[–-]12)\b", "Grade %d" % int(g.split("-")[1]), p)
        out.append(p)
    return "".join(out)


def peso(m):
    v = int(m.group(1).replace(",", "")) * (1000000 if m.group(2) else 1) * 50
    if v >= 1000000:
        x = v / 1000000
        return "₱%s million" % (("%d" % x) if x == int(x) else ("%.1f" % x))
    return "₱{:,}".format(v)


def walk(x, g):
    if isinstance(x, str):
        return ph(x, g)
    if isinstance(x, list):
        return [walk(i, g) for i in x]
    if isinstance(x, tuple):
        return tuple(walk(i, g) for i in x)
    if isinstance(x, dict):
        return {k: (v if k == "a" else walk(v, g)) for k, v in x.items()}
    return x


def standard(n, k, lit):
    if n == 11:
        sd = {"G": "Language Conventions", "F": "Language Conventions", "V": "Vocabulary and Word Choice", "R": "Reading and Critical Thinking",
              "W": "Writing and Argument", "S": "Oral Communication"}[k]
        return "Grade 11: Effective Communication (%s)" % sd, sd, "summary of the DepEd Strengthened Senior High School Curriculum, Grade 11 core subject Effective Communication (%s)" % sd
    if n <= 3:
        sd = {"G": "Grammar Awareness and Grammatical Structures", "F": "Phonics and Word Study", "V": "Vocabulary and Word Knowledge",
              "R": "Comprehending and Analyzing Texts", "W": "Creating and Composing Texts", "S": "Creating Oral Texts"}[k]
        ks = "Key Stage 1"
    elif n <= 6:
        sd = {"G": "Language", "F": "Language", "V": "Language", "R": "Listening and Reading", "W": "Speaking and Writing", "S": "Speaking and Writing"}[k]
        ks = "Key Stage 2"
    else:
        sd = {"G": "Language", "F": "Language", "V": "Language", "R": "Literary Texts" if lit else "Informational Texts", "W": "Academic Texts", "S": "Transactional Texts"}[k]
        ks = "Key Stage 3"
    return "Grade %d: %s" % (n, sd), sd, "summary of the DepEd MATATAG English Curriculum, Grade %d (%s: %s)" % (n, ks, sd)


def build(g, slug, sort, fn):
    n = int(g.split("-")[1])
    ela_local.use("ph")
    for k_ in range(6):
        try:
            U = C.Unit(690000 + 1000 * n + sort + 7 * k_)
            d = fn(U, C.People(U.R))
            break
        except AssertionError:
            if k_ == 5:
                raise
    k = ca_ela.kind(d["code"])
    code, domain, src = standard(n, k, d["code"].startswith("RL"))
    title, short, meta, kb, ks = (ph(d[x], g) for x in ("title", "short", "meta", "kb", "ks"))
    meta = re.sub(r"\s*\((?:Common Core|the curriculum)[^)]*\)", "", meta).replace("  ", " ").strip()
    seo = ("Grade %d English: %s Worksheets (MATATAG)" if n <= 10 else "Grade %d English: %s Worksheets (Effective Communication)") % (n, short)
    body, faq, sets = ph(d["body"], g), walk(d["faq"], g), walk(d["sets"], g)
    std = re.sub(r"\s*\((?:summary of )?(?:CCSS|Common Core)[^)]*\)", "", ph(d["std"], g)).rstrip(".") + ". (%s.)" % src
    texts = [title, seo, meta, kb, ks, body, std] + [x for f in faq for x in f]
    for st in sets:
        for it in st["items"]:
            texts += [it["q"], it["e"]] + it["c"]
    for t in texts:
        tt = re.sub(r"<[^>]+>", " ", t)
        m = LEAKS.search(tt)
        if m:
            BADS.append((g, slug, m.group(0), tt[max(0, m.start() - 80):m.start() + 80]))
    for st in sets:
        for it in st["items"]:
            assert len(set(it["c"])) == 4, (slug, it["c"])
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": domain,
            "standard_code": code, "standard_url": URL11 if n == 11 else URL, "standard_text": std, "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    if not DRY:
        write_unit("ph", "english", g, unit)


DRY = False
if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--dry":
        DRY = True
        args = args[1:]
    gs = [args[0]] if args else list(GRADES)
    want = args[1:]
    for g in gs:
        for slug, sort, fn in GRADES[g]():
            if not want or slug in want or str(sort) in want:
                build(g, slug, sort, fn)
    for b in BADS:
        print(b)
    print(len(BADS), "leaks")
    if BADS:
        sys.exit(1)
