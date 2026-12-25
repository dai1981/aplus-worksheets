# -*- coding: utf-8 -*-
"""
Canadian English: Ontario Language (Grades 1-8, 2023) and English (Grades 9-12: ENG1W, ENG2D, ENG3U, ENG4U),
and BC English Language Arts (Kindergarten to Grade 9).
Each unit is built from the matching US ELA unit with a new seed, then given Canadian spelling
(colour, favourite, neighbour, centre, grey, travelled, cancelled) and Canadian wording, and the provincial standard.
Runner:  python3 ca_ela.py on|bc [grade [slug|number ...]]
seed: Ontario 640000, BC 650000 (+ 1000 x grade + sort)
"""
import re
import sys
import ela_common as C
import ela_run
import ela_local
from ws_common import write_unit

UPDATED = "2026-12-08"
GN = {"kindergarten": 0, **{"grade-%d" % i: i for i in range(1, 13)}}
GNAME = {g: ("Kindergarten" if n == 0 else "Grade %d" % n) for g, n in GN.items()}


def half(src, first):
    def pick():
        u = ela_run.units(src)
        n = len(u) // 2
        return u[:n] if first else u[n:]
    return pick


def whole(src):
    return lambda: ela_run.units(src)


PROV = {
    "on": {"country": "ca-on", "seed": 640000,
           "grades": {**{"grade-%d" % i: ("language", whole("grade-%d" % i)) for i in range(1, 9)},
                      "grade-9": ("english", half("grades-9-10", True)), "grade-10": ("english", half("grades-9-10", False)),
                      "grade-11": ("english", half("grades-11-12", True)), "grade-12": ("english", half("grades-11-12", False))}},
    "bc": {"country": "ca-bc", "seed": 650000,
           "grades": {**{g: ("english-language-arts", whole(g)) for g in ["kindergarten"] + ["grade-%d" % i for i in range(1, 9)]},
                      "grade-9": ("english-language-arts", whole("grades-9-10"))}},
}
COURSE = {9: "ENG1W", 10: "ENG2D", 11: "ENG3U", 12: "ENG4U"}

SP = [(r"\b([Cc])olor(s|ful|less|ing|ed|ation)?\b", r"\1olour\2"), (r"\b([Ff])avorite(s)?\b", r"\1avourite\2"), (r"\b([Nn])eighbor(s|hood|hoods|ing|ly)?\b", r"\1eighbour\2"),
      (r"\b([Hh])umor(s)?\b", r"\1umour\2"), (r"\b([Hh])onor(s|ed|ing|able)?\b", r"\1onour\2"), (r"\b([Ff])lavor(s|ed|ful)?\b", r"\1lavour\2"),
      (r"\b([Bb])ehavior(s|al)?\b", r"\1ehaviour\2"), (r"\b([Ll])abor(s|ed|ing)?\b", r"\1abour\2"), (r"\b([Hh])arbor(s)?\b", r"\1arbour\2"),
      (r"\b([Rr])umor(s)?\b", r"\1umour\2"), (r"\b([Vv])apor\b", r"\1apour"), (r"\b([Ss])avor(y)?\b", r"\1avour\2"), (r"\b([Vv])alor\b", r"\1alour"),
      (r"\b([Gg])ray\b", r"\1rey"), (r"\b([Cc])enter(s|ed)?\b", r"\1entre\2"), (r"\b([Tt])heater(s)?\b", r"\1heatre\2"),
      (r"(\d|\b[Kk]ilo|\b[Cc]enti|\b[Mm]illi|\bsquare |\bcubic |\bthree |\bten |\bhundred |\bfew |\bmany )(\s?)meter(s)?\b", r"\1\2metre\3"),
      (r"\bmeters\b(?! (on|of a))", "metres"), (r"\b([Ll])iter(s)?\b", r"\1itre\2"), (r"\b([Ff])iber(s)?\b", r"\1ibre\2"), (r"\b([Dd])efense\b", r"\1efence"),
      (r"\b([Oo])ffense\b", r"\1ffence"), (r"\b([Jj])ewelry\b", r"\1ewellery"), (r"\b([Pp])ajamas\b", r"\1yjamas"), (r"\b([Cc])atalog(s)?\b", r"\1atalogue\2"),
      (r"\b([Cc])ancel(ed|ing)\b", r"\1ancell\2"), (r"\b([Tt])ravel(ed|ing|er|ers)\b", r"\1ravell\2"), (r"\b([Ll])abel(ed|ing)\b", r"\1abell\2"),
      (r"\b([Mm])odel(ed|ing)\b", r"\1odell\2"), (r"\b([Mm])arvel(ed|ing|ous)\b", r"\1arvell\2"), (r"\b([Ff])uel(ed|ing)\b", r"\1uell\2"),
      (r"\b([Ee])qual(ed|ing)\b", r"\1quall\2"), (r"\b([Qq])uarrel(ed|ing)\b", r"\1uarrell\2"), (r"\b([Jj])ewel(ed|er|ers)\b", r"\1ewell\2"),
      (r"\b([Ff])ulfill\b", r"\1ulfil"), (r"\b([Ee])nroll\b", r"\1nrol"), (r"\b([Cc])hecks? (from|for \$)", r"\1heque \2"), (r"\b([Pp])low(s|ed)?\b", r"\1lough\2"),
      (r"\b([Mm])ustache", r"\1oustache"), (r"\b([Ss])keptic", r"\1ceptic")]
_SP = [(re.compile(a), b) for a, b in SP]
EXACT = {"a state": "a province", "states": "provinces", "state": "province", "ohio": "manitoba"}
PH = [("A state agency’s water tests", "A public health unit’s water tests"), ("A soldier’s diary from 1863", "A soldier’s diary from 1917"), ("Lake Tahoe", "Lake Nipissing"), ("12 Oak Street, Denver, Colorado", "12 Oak Street, Ottawa, Ontario"), ("names a state", "names a province"), ("a <b>state</b>", "a <b>province</b>"), (">state</b>", ">province</b>"), ("we drove to lake tahoe", "we drove to lake nipissing"), ("Red Cross, Spanish, the Civil War", "Red Cross, French, the First World War"), ("President Lincoln, Aunt Rosa", "Mayor Lopez, Aunt Rosa"), ("our doctor, the president, my aunt", "our doctor, the mayor, my aunt"), ("the President of our club", "the Mayor of our town"), ("canyon, doctor", "waterfall, doctor"), ("Grand canyon", "Niagara falls"), ("my cousin lives in ohio.", "my cousin lives in manitoba."), ("Ohio is a state.", "Manitoba is a province."), (" is a state.", " is a province."), ("the city and state", "the city and province"),
      ("the city and the state", "the city and the province"), ("Cities, states and dates", "Cities, provinces and dates"), ("between a city and a state", "between a city and a province"), ("Presidents’ Day", "Family Day"), ("Presidents' Day", "Family Day"), ("run five miles", "run eight kilometres"), ("We stood at the edge, and I held Dad's hand tightly. The canyon was so deep that the river looked like a thin ribbon.",
       "We stood at the railing, and I held Dad's hand tightly. The falls roared so loudly that I could not hear my own voice."),
      ("The trail to the waterfall is two miles long. It climbs about five hundred feet", "The trail to the waterfall is three kilometres long. It climbs about one hundred and fifty metres"),
      ("Data from the U.S. Geological Survey", "Data from Natural Resources Canada"), ("The Grand Canyon is about one mile deep. Millions of people visit it each year to see the layers of colorful rock.",
       "Niagara Falls is about fifty metres high. Millions of people visit it each year to see the thundering water."),
      ("two inches", "five centimetres"), ("Mississippi", "St. Lawrence"), ("Yellowstone", "Banff"), ("for two miles", "for three kilometres"),
      ("about 70 miles per hour", "about 110 kilometres per hour"), ("four thousand miles", "six thousand kilometres"), ("twenty-five miles per hour", "forty kilometres per hour"),
      ("15 miles per hour", "30 kilometres per hour"), ("a state or country", "a province or country"), ("the California condor", "the Vancouver Island marmot"),
      ("Skateboards were invented in California.", "Basketball was invented by a Canadian."), ("The U.S. Geological Survey’s", "Natural Resources Canada’s"), ("The Statue of Liberty is a copper statue in New York Harbor. It is about 151 feet tall from its base to the torch. It is green because the copper changed color over time.",
       "The CN Tower is a concrete tower in Toronto. It is about 553 metres tall from its base to the tip of its antenna. For over thirty years it was the tallest free-standing structure in the world."),
      ("In 1776, the Declaration of Independence was signed. In 1787, leaders wrote the Constitution. Two years later, George Washington became the first president.",
       "In 1864, leaders met in Charlottetown to talk about uniting the colonies. In 1867, Confederation created the Dominion of Canada. That same year, John A. Macdonald became the first prime minister."),
      ("Water freezes at 32 degrees Fahrenheit.", "Water freezes at 0 degrees Celsius."), ("Water boils at 212 degrees Fahrenheit.", "Water boils at 100 degrees Celsius."),
      ("George Washington was the first president of the United States.", "John A. Macdonald was the first prime minister of Canada."),
      ("The Statue of Liberty is in New York Harbor.", "The CN Tower is in Toronto."), ("The Statue of Liberty is a famous symbol of freedom.", "The CN Tower is a famous symbol of Toronto."),
      ("The statue was a gift from the people of France.", "It was finished in 1976."), ("It stands on an island in New York Harbor.", "It stands near the shore of Lake Ontario."),
      ("Lady Liberty", "The CN Tower"), ("Statue of Liberty", "CN Tower"), ("New York Harbor", "Toronto"),
      ("The Mississippi River flows into the Gulf of Mexico.", "The St. Lawrence River flows into the Atlantic Ocean."), ("the Mississippi River", "the St. Lawrence River"),
      ("A History of the Mississippi", "A History of the St. Lawrence"), ("Yellowstone Park", "Banff National Park"), ("the Grand Canyon", "Niagara Falls"), ("Grand Canyon", "Niagara Falls"),
      ("Independence Day", "Canada Day"), ("Memorial Day", "Remembrance Day"), ("Super Bowl", "Stanley Cup"), ("Little League", "minor hockey"),
      ("from Canada and the United States to Mexico", "from Canada to Mexico"), ("thousands of miles", "thousands of kilometres"), ("three thousand miles", "five thousand kilometres"),
      ("The storm dropped four inches of rain", "The storm dropped ten centimetres of rain"), ("nearly seven inches of rain", "nearly eighteen centimetres of rain"),
      ("six feet above flood stage", "two metres above flood stage"), ("two feet above flood stage", "sixty centimetres above flood stage"),
      ("two feet of snow", "sixty centimetres of snow"), ("three feet long", "a metre long"), ("growed two inches", "growed five centimetres"), ("grew two inches", "grew five centimetres"),
      ("seven thousand gallons of water", "twenty-six thousand litres of water"), ("one million gallons a day", "four million litres a day"), ("gained fifty pounds", "gained twenty kilograms"),
      ("Zoos breed animals like the California condor", "Zoos breed animals like the Vancouver Island marmot"), ("Skateboarding was invented in California.", "Basketball was invented by a Canadian."),
      ("Skateboards were first made in California.", "Basketball was invented by a Canadian, James Naismith."), ("Many students take the SAT.", "Many students write the literacy test."),
      ("the U.S. Geological Survey’s earthquake records", "Natural Resources Canada’s earthquake records"), ("data from the U.S. Geological Survey", "data from Natural Resources Canada"),
      ("How did women gain the right to vote in the U.S.?", "How did women gain the right to vote in Canada?"), ("the National Archives’ collection of suffrage documents", "Library and Archives Canada’s collection of suffrage documents"),
      ("the U.S. Census Bureau’s data", "Statistics Canada’s data"), ("How fast are glaciers in Alaska melting?", "How fast are glaciers in the Yukon melting?"), ("Alaska’s glaciers", "Yukon glaciers"),
      ("The American Heart Association recommends", "Heart & Stroke recommends"), ("In American usage", "In Canadian usage"),
      ("The river divides Ohio and Kentucky", "The Ottawa River divides Ontario and Quebec"), ("We visited three states", "We visited three provinces"), ("the two states", "the two provinces"),
      ("put another comma after the state too", "put another comma after the province too"), ("between the city and the state", "between the city and the province"),
      ("Austin, the capital of Texas", "Edmonton, the capital of Alberta"), ("Austin, Texas", "Edmonton, Alberta"), ("Miami, Florida", "Halifax, Nova Scotia"),
      ("Boston, Massachusetts", "Halifax, Nova Scotia"), ("Seattle, Washington", "Vancouver, British Columbia"), ("Albany, New York", "Kingston, Ontario"), ("the tallest peak in Washington", "the tallest peak in British Columbia"),
      ("Philadelphia", "Montreal"), ("Baltimore", "Calgary"), ("Chicago", "Winnipeg"), ("Boston", "Halifax"), ("Texas", "Alberta"), ("Ohio", "Manitoba"), ("Florida", "Nova Scotia"),
      ("Indiana", "Saskatchewan"), ("Illinois", "Quebec"), ("Maine", "New Brunswick"), ("Kentucky", "Quebec"), ("Seattle", "Vancouver"), ("Albany", "Kingston"), ("Miami", "Halifax"),
      ("Massachusetts", "Nova Scotia"), ("New York", "Ontario"), ("Washington", "British Columbia"), ("Austin", "Edmonton"), ("Alaska", "the Yukon")]
UNIT = [(r"\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\d+)( |-)pounds\b", r"\1\2kilograms"), (r"\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\d+)( |-)pound\b", r"\1\2kilogram"),
        (r"\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\d+)( |-)feet\b(?!-)", r"\1\2metres"), (r"\b(two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\d+)( |-)foot\b", r"\1\2metre"),
        (r"\b(four|five|six|seven|eight|nine|ten|eleven|twelve|\d+)( |-)feet(?=-)", r"\1\2metres"), (r"\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\d+)( |-)inch(es)?\b", lambda m: m.group(1) + m.group(2) + "centimetre" + ("s" if m.group(3) else "")), (r"\b(\w+)-foot\b", r"\1-metre"), (r"\b(\w+)-feet\b", r"\1-metres"), (r"\b(\w+)-inch\b", r"\1-centimetre"), (r"\b(\w+)-inches\b", r"\1-centimetres"),
        (r"\b(\w+)-pound\b", r"\1-kilogram"), (r"\b(\w+)-pounds\b", r"\1-kilograms")]
_UNIT = [(re.compile(a), b) for a, b in UNIT]
WORDS = [(r"\bCommon Core\b", "the curriculum"), (r"\bpennies\b", "nickels"), (r"\bpenny\b", "nickel"), (r"\bspring break\b", "March Break"), (r"\bSpring break\b", "March Break"),
         (r"\bsoda\b", "pop")]
_WORDS = [(re.compile(a), b) for a, b in WORDS]
LEAKS = re.compile(r"Common Core|CCSS|\bU\.S\.|United States|\bAmerica\b|\bSAT\b|\bAP\b|Fourth of July|Independence Day|Presidents?’? Day|Memorial Day|Labor Day|"
                   r"\bpenn(y|ies)\b|\b(\d+|one|two|three|four|five|six|seven|eight|nine|ten|twelve|fifty|hundred|thousand)[ -](feet|inch|inches|pounds?|gallons?|miles?|yards)\b|Fahrenheit|°F|"
                   r"\bTexas|California|Florida|New York|Chicago|Boston|Ohio|Grand Canyon|Yellowstone|Mississippi|Washington|Super Bowl|\bstate test|Statue of Liberty|"
                   r"Grades 9[–-]10|Grades 11[–-]12|freshman|sophomore|Pledge of Allegiance|\bcolor\b|\bfavorite|\bneighbor\b|\bgray\b|\bcenter\b|\bstates?\b(?= (and|or) )")
BADS = []


def ca(s, g):
    if not isinstance(s, str):
        return s
    if s in EXACT:
        return EXACT[s]
    parts = re.split(r"(<[^>]+>)", s)
    out = []
    for p in parts:
        if not p.startswith("<"):
            p = re.sub(r"\s*\(Common Core [^)]*\)", "", p)
            for a_, b_ in PH:
                p = p.replace(a_, b_)
            for rx, b in _UNIT:
                p = rx.sub(b, p)
            for rx, b in _SP:
                p = rx.sub(b, p)
            for rx, b in _WORDS:
                p = rx.sub(b, p)
            p = re.sub(r"\bGrades 9[–-]10\b", GNAME[g], p)
            p = re.sub(r"\bGrades 11[–-]12\b", GNAME[g], p)
        out.append(p)
    return "".join(out)


def walk(x, g):
    if isinstance(x, str):
        return ca(x, g)
    if isinstance(x, list):
        return [walk(i, g) for i in x]
    if isinstance(x, tuple):
        return tuple(walk(i, g) for i in x)
    if isinstance(x, dict):
        return {k: (v if k == "a" else walk(v, g)) for k, v in x.items()}
    return x


def kind(code):
    c = code.split(",")[0].strip()
    if c.startswith(("RL", "RI")):
        return "R"
    if c.startswith("W"):
        return "W"
    if c.startswith("SL"):
        return "S"
    if c.startswith("RF"):
        return "F"
    m = re.match(r"L\.[\dK-]+\.(\d)", c)
    return "V" if m and m.group(1) in "456" else "G"


def standard(prov, g, k, lit):
    n = GN[g]
    if prov == "on" and n <= 8:
        st = {"G": "B3 Language Conventions for Reading and Writing", "F": "B2 Language Foundations for Reading and Writing",
              "V": "B2 Language Foundations for Reading and Writing", "R": "C1 Knowledge about Texts", "W": "D1 Developing Ideas and Organizing Content",
              "S": "B1 Oral and Non-Verbal Communication"}[k]
        name = {"G": "Foundations of Language", "F": "Foundations of Language", "V": "Foundations of Language", "R": "Comprehension", "W": "Composition", "S": "Foundations of Language"}[k]
        return ("Grade %d: %s" % (n, st), name, "https://www.dcp.edu.gov.on.ca/en/curriculum/elementary-language",
                "summary of The Ontario Curriculum, Grades 1–8: Language (2023), Strand %s" % ({"Foundations of Language": "B", "Comprehension": "C", "Composition": "D"}[name] + ": " + name))
    if prov == "on":
        st = {"G": "Writing (Applying Knowledge of Conventions)", "F": "Writing (Applying Knowledge of Conventions)", "V": "Reading and Literature Studies (Understanding Form and Style)",
              "R": "Reading and Literature Studies", "W": "Writing", "S": "Oral Communication"}[k]
        return ("%s: %s" % (COURSE[n], st), st.split(" (")[0], "https://www.dcp.edu.gov.on.ca/en/curriculum/secondary-english",
                "summary of The Ontario Curriculum: English, %s (Grade %d)" % (COURSE[n], n))
    cat = {"G": "Language features, structures, and conventions", "F": "Strategies and processes", "V": "Language features, structures, and conventions",
           "R": "Story/text" if lit else "Strategies and processes", "W": "Strategies and processes", "S": "Strategies and processes"}[k]
    return ("%s: %s" % (GNAME[g], cat), cat, "https://curriculum.gov.bc.ca/curriculum/english-language-arts/%s/core" % ("k" if n == 0 else n),
            "summary of BC's Curriculum: English Language Arts, %s, content: %s" % (GNAME[g], cat))


def build(prov, g, subj, slug, sort, fn):
    P_ = PROV[prov]
    ela_local.use("ca")
    n = GN[g]
    for k_ in range(6):
        try:
            U = C.Unit(P_["seed"] + 1000 * n + sort + 7 * k_)
            d = fn(U, C.People(U.R))
            break
        except AssertionError:
            if k_ == 5:
                raise
    k = kind(d["code"])
    code, domain, url, src = standard(prov, g, k, d["code"].startswith("RL"))
    title, short, meta, kb, ks = (ca(d[x], g) for x in ("title", "short", "meta", "kb", "ks"))
    meta = re.sub(r"\s*\((?:Common Core|the curriculum)[^)]*\)", "", meta).replace("  ", " ").strip()
    sname = {"language": "Language", "english": "English", "english-language-arts": "English Language Arts"}[subj]
    tail = "Ontario Curriculum" if prov == "on" else "BC Curriculum"
    seo = "%s %s: %s Worksheets (%s)" % (GNAME[g], sname, short, tail)
    if len(seo) > 95:
        seo = "%s %s: %s Worksheets" % (GNAME[g], sname, short)
    body, faq, sets = ca(d["body"], g), walk(d["faq"], g), walk(d["sets"], g)
    std = re.sub(r"\s*\((?:summary of )?(?:CCSS|Common Core)[^)]*\)", "", ca(d["std"], g)).rstrip(".") + ". (%s.)" % src
    texts = [title, seo, meta, kb, ks, body, std] + [x for f in faq for x in f]
    for st in sets:
        for it in st["items"]:
            texts += [it["q"], it["e"]] + it["c"]
    for t in texts:
        tt = re.sub(r"<[^>]+>", " ", t)
        m = LEAKS.search(tt)
        if m:
            BADS.append((prov, g, slug, m.group(0), tt[max(0, m.start() - 80):m.start() + 80]))
    for st in sets:
        for it in st["items"]:
            assert len(set(it["c"])) == 4, (slug, it["c"])
    if BADS:
        raise AssertionError(BADS[:3])
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": domain,
            "standard_code": code, "standard_url": url, "standard_text": std, "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    write_unit(P_["country"], subj, g, unit)


def units(prov, g):
    subj, src = PROV[prov]["grades"][g]
    return subj, src()


if __name__ == "__main__":
    prov = sys.argv[1]
    gs = [sys.argv[2]] if len(sys.argv) > 2 else list(PROV[prov]["grades"])
    want = sys.argv[3:]
    for g in gs:
        subj, us = units(prov, g)
        for slug, sort, fn in us:
            if not want or slug in want or str(sort) in want:
                build(prov, g, subj, slug, sort, fn)
                print("wrote", prov, g, slug)
