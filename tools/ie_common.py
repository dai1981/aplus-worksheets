# -*- coding: utf-8 -*-
"""
Ireland の共通部品（NCCA: Primary Mathematics Curriculum 2023, Junior Cycle, Leaving Certificate）。
・単元は UK（England）の生成スクリプトを sandbox で seed をずらして動かし（ie_sandbox）、出てきた JSON を ie_text で直す。
・アイルランド英語（UK と同じ綴り）、€ と c（cent）、km・litre、アイルランドの名前・地名。
・「Year N」→ アイルランドの学年（1st Class … 6th Year）。National Curriculum・GCSE・A level・SATs などはアイルランドの制度に。
・LEAKS（英国の制度・地名・ヤードポンド法・VAT 20 % など）が残る問題は落とし、本文・FAQ に残ると止まる。
"""
import re

UPDATED = "2026-12-08"
NB = " "

# UK Year → Irish grade (slug, name, level)
GRADES = {1: ("senior-infants", "Senior Infants", "P"), 2: ("first-class", "1st Class", "P"), 3: ("second-class", "2nd Class", "P"),
          4: ("third-class", "3rd Class", "P"), 5: ("fourth-class", "4th Class", "P"), 6: ("fifth-class", "5th Class", "P"),
          7: ("sixth-class", "6th Class", "P"), 8: ("first-year", "1st Year", "J"), 9: ("second-year", "2nd Year", "J"),
          10: ("third-year", "3rd Year", "J"), 11: ("fifth-year", "5th Year", "S"), 12: ("sixth-year", "6th Year", "S"),
          13: ("sixth-year", "6th Year", "S")}
SORT = {"senior-infants": 0, "first-class": 1, "second-class": 2, "third-class": 3, "fourth-class": 4, "fifth-class": 5, "sixth-class": 6,
        "first-year": 7, "second-year": 8, "third-year": 9, "fifth-year": 11, "sixth-year": 12}

NAMES = {"Amelia": "Aoife", "Olivia": "Niamh", "Isla": "Saoirse", "Freya": "Ciara", "Poppy": "Róisín", "Ava": "Orla", "Grace": "Caoimhe",
         "Ruby": "Sinéad", "Evie": "Clodagh", "Lily": "Áine", "Oliver": "Seán", "Harry": "Oisín", "George": "Cian", "Alfie": "Fionn",
         "Leo": "Darragh", "Theo": "Tadhg", "Charlie": "Eoin"}
_NAME_RE = re.compile(r"\b(%s)\b" % "|".join(sorted(NAMES, key=len, reverse=True)))
PLACES = {"London": "Dublin", "Manchester": "Cork", "Birmingham": "Galway", "Leeds": "Limerick", "Liverpool": "Waterford",
          "Bristol": "Kilkenny", "Glasgow": "Sligo", "Edinburgh": "Athlone", "Cardiff": "Wexford", "Newcastle": "Drogheda",
          "Sheffield": "Dundalk", "Oxford": "Ennis", "Cambridge": "Tralee", "York": "Killarney", "Brighton": "Bray",
          "Nottingham": "Navan", "Leicester": "Carlow", "Bath": "Kinsale", "Plymouth": "Westport", "Coventry": "Mullingar",
          "Southampton": "Wicklow", "Wales": "Kerry", "Norwich": "Tullamore", "Exeter": "Clonmel", "Reading": "Naas", "Derby": "Letterkenny"}
_PLACE_RE = re.compile(r"(?<!New )\b(%s)\b(?!(?<=Reading)(?! station| to | is \d)|(?<=Bath) (?:salts|water))" % "|".join(sorted(PLACES, key=len, reverse=True)))

LEAKS = ["£", "GCSE", "A level", "A-level", "KS1", "KS2", "KS3", "KS4", "Key Stage", "SATs", "National Curriculum", "Ofsted", "DfE",
         "England", "Scotland", "British", "UK", "NHS", "Royal Mail", "Thames", "Severn", "Ben Nevis", "Snowdon",
         "Scafell", "VAT 20", "mph", "mile", "ounce", " lb", "lbs", "pence", "penny", "pound",
         "Tables Check", "MTC", "Bonfire Night", "Guy Fawkes", "Remembrance", "Year 1", "Year 2", "Year 3", "Year 4", "Year 5", "Year 6", "Year 7", "Year 8",
         "Year 9", "Year 10", "Year 11", "Year 12", "Year 13", "Reception"]
_LEAK_RE = re.compile(r"(?<![A-Za-z])(%s)(?![a-z])" % "|".join(re.escape(w.strip()) for w in LEAKS))


YEARMAP = None    # Year → grade slug (je Fach, ie_port); None = GRADES (maths)
CURR = None       # {"P": …, "J": …, "S": …} Name des Lehrplans (je Fach); None = Mathematik


def _yname(y):
    if YEARMAP:
        g = YEARMAP.get(y) or YEARMAP[max(k for k in YEARMAP if k <= y)] if any(k <= y for k in YEARMAP) else YEARMAP[min(YEARMAP)]
        return [v[1] for v in GRADES.values() if v[0] == g][0]
    return GRADES[min(13, max(1, y))][1]


def _curr(level):
    if CURR:
        return CURR[level]
    return {"P": "Primary Mathematics Curriculum", "J": "Junior Cycle Mathematics specification", "S": "Leaving Certificate Mathematics syllabus"}[level]


PRE = [
    ("In England it is often called BODMAS or BIDMAS", "In Ireland it is usually called BIMDAS"),
    ("What is BODMAS or BIDMAS?", "What is BIMDAS?"),
    ("Brackets, Orders or Indices (squares and cubes), Division and Multiplication, then Addition and Subtraction",
     "Brackets, Indices (squares and cubes), Multiplication and Division, then Addition and Subtraction"),
    ("Do you always divide before you multiply in BIDMAS?", "Do you always multiply before you divide in BIMDAS?"),
    ("How much is VAT in the UK?", "How much is VAT in Ireland?"),
    ("The standard rate is 20%. To add VAT, multiply the price by 1.2.", "The standard rate is 23%. To add VAT, multiply the price by 1.23."),
    ("all the UK coins (1p, 2p, 5p, 10p, 20p, 50p, £1, £2) and notes (£5, £10, £20)", "all the euro coins (1c, 2c, 5c, 10c, 20c, 50c, €1, €2) and notes (€5, €10, €20)"),
]
PRE_RE = [(r"\b(?:DfE )?(?:GCE AS and A level|GCSE|National Curriculum) [A-Za-z ]+ subject content:\s*", ""),
          (r"\bThe KS2 grammar, punctuation and spelling test\b", "Grammar and spelling tests"), (r"\bthe KS2 (spelling |grammar )?test\b", r"\1tests"),
          (r"\bin the KS2 spelling test\b", "in spelling tests"), (r"\bThe KS2 (spelling )?test\b", r"\1Tests"), (r"\bIn KS2, no\b", "In primary school, no"),
          (r"\bBritish English\b", "Irish English"), (r"\bBritish spellings?\b", lambda m: m.group(0).replace("British", "Irish")),
          (r"\bBritish books\b", "Irish books"), (r"\bIn England, use\b", "In Ireland, use"),
          (r"\bKS3 English\b", "Junior Cycle English"),(r"\bPounds and [Pp]ence\b", lambda m: "Euro and " + ("Cent" if "Pence" in m.group(0) else "cent")), (r"\bpounds and pence\b", "euro and cent"),
          (r"\bPounds or pence\b", "Euro or cent"), (r"\bp means pence\b", "c means cent"), (r"\bwith a small p\b", "with a small c"),
          (r"\bPence\b", "Cent"), (r"\bPounds\b", "Euro"), (r"\ba penny\b", "a cent"), (r"\bis a penny\b", "is a cent"),
          (r"\bBODMAS\b|\bBIDMAS\b", "BIMDAS"), (r"\bthe UK coins\b", "the euro coins"), (r"\bUK (coins|notes)\b", r"euro \1"),
          (r"\bUK money\b", "euro money"), (r"\b(per|every|each|a) mile\b", r"\1 kilometre"), (r"\b(\d+)-mile\b", r"\1-km"),
          (r"\bnearest penny\b", "nearest cent"), (r"\bnearest pound\b", "nearest euro"), (r"\bpounds\b", "euro"),
          (r"(?<!-)\bpound\b(?! coin)", "euro"), (r"\bpence\b", "cent")]


def _node(s, level):
    for a, b in PRE:
        s = s.replace(a, b)
    for a, b in PRE_RE:
        s = re.sub(a, b, s)
    s = s.replace("£", "€")
    s = re.sub(r"\bDfE\s+", "", s)
    if not re.search(r"\b1s|sub-shell|orbital", s): s = re.sub(r"(?<![\w.])(\d+(?:\.\d+)?)p\b(?!\.m)", r"\1c", s)
    s = re.sub(r"\bpound coins?\b", lambda m: m.group(0).replace("pound", "euro"), s)
    s = re.sub(r"\b(\d+) pence\b", r"\1 cent", s)
    s = re.sub(r"\bpence\b", "cent", s)
    s = re.sub(r"\b(a|one|1) penny\b", r"\1 cent", s)
    s = re.sub(r"\bpennies\b", "cent coins", s)
    s = re.sub(r"\b(\d[\d,]*(?:\.\d+)?) pounds\b", r"\1 euro", s)
    s = re.sub(r"\bpounds and\b", "euro and", s)
    s = re.sub(r"\bin pounds\b", "in euro", s)
    s = re.sub(r"\b(a|one|1) pound\b(?! of)", r"\1 euro", s)
    s = re.sub(r"\bThe National Curriculum\b", "The " + _curr(level), s)
    s = re.sub(r"\bthe National Curriculum\b", "the " + _curr(level), s)
    s = re.sub(r"\bNational Curriculum\b", _curr(level), s)
    s = re.sub(r"\bKS2 SATs\b|\bSATs\b", "standardised tests", s)
    s = re.sub(r"\bKey Stage 2\b|\bKS2\b", "primary school", s)
    s = re.sub(r"(\d+|[Aa]n?|[Tt]he|[Yy]our|[Tt]hese|[Tt]his) (?:Key Stage 3|KS3)\b", r"\1 Junior Cycle", s)
    s = re.sub(r"\bKey Stage 3\b|\bKS3\b", "the Junior Cycle", s)
    s = re.sub(r"\bthe the Junior Cycle\b", "the Junior Cycle", s)
    s = re.sub(r"\bKey Stage 4\b|\bKS4\b", "the Junior Cycle" if level != "S" else "the Leaving Certificate", s)
    s = re.sub(r"\bGCSE\b", "Junior Cycle" if level != "S" else "Leaving Certificate", s)
    s = re.sub(r"\bA[ -]level\b", "Leaving Certificate Higher Level", s)
    s = re.sub(r"\bin England\b", "in Ireland", s)
    s = re.sub(r"\bthe UK\b", "Ireland", s)
    s = re.sub(r"\b([Aa]) UK\b", r"\1n Irish", s); s = re.sub(r"\bUK\b", "Irish", s)
    s = re.sub(r"\bYear (\d+)\b", lambda m: _yname(int(m.group(1))), s)
    s = re.sub(r"\bYears (\d+)[–-](\d+)\b", lambda m: "%s to %s" % (_yname(int(m.group(1))), _yname(int(m.group(2)))), s)
    s = re.sub(r"\b(\d+(?:\.\d+)?) miles\b", r"\1 km", s)
    s = re.sub(r"\b(\d+(?:\.\d+)?) mile\b", r"\1 km", s)
    s = re.sub(r"\bmiles per hour\b", "kilometres per hour", s)
    s = re.sub(r"\bmph\b", "km/h", s)
    s = re.sub(r"\bmiles\b", "kilometres", s)
    s = re.sub(r"\ba mile\b", "a kilometre", s)
    s = re.sub(r"\bBoxing Day\b", "St Stephen’s Day", s)
    s = re.sub(r"(?<![\d.,/])\b1 (minute|hour|day|second)s\b", r"1 \1", s)
    s = _NAME_RE.sub(lambda m: NAMES[m.group(1)], s)
    s = _PLACE_RE.sub(lambda m: PLACES[m.group(1)], s)
    return s


PRE_HTML = [(r"Ben Nevis((?:<[^>]+>|\s|,|–|\(|\))*)the highest mountain in Britain((?:<[^>]+>|\s|,|–|\(|\))*)is in Scotland",
             r"Carrauntoohil\1the highest mountain in Ireland\2is in Kerry"),
            (r"the highest mountain in Britain", "the highest mountain in Ireland"),(r" (and|for) the Multiplication Tables Check", ""),(r"<h2>The Multiplication Tables Check</h2><p>.*?</p>", ""),(r"\s*In June of Year 4, children in England take the Multiplication Tables Check \(MTC\)[^.]*\.", ""),
            (r";\s*in England these are taught from Year 7, while Year 6 focuse[^.]*", ""),(r"In England it is often called\s*(<[^>]+>)?\s*BODMAS\s*(</[^>]+>)?\s*or\s*(<[^>]+>)?\s*BIDMAS\s*(</[^>]+>)?",
             r"In Ireland it is usually called \1BIMDAS\2")]


def ie_text(s, level="P"):
    if not isinstance(s, str):
        return s
    for a, b in PRE_HTML:
        s = re.sub(a, b, s)
    out = []
    for p in re.split(r"(<[^>]*>)", s):
        if p.startswith("<"):
            p = re.sub(r"aria-label='([^']*)'", lambda m: "aria-label='%s'" % _node(m.group(1), level).replace("'", "’"), p)
            out.append(p)
        else:
            out.append(_node(p, level))
    return recolor("".join(out))


# euro coins: 1c, 2c, 5c copper; 10c, 20c, 50c Nordic gold; €1, €2 bimetal (shown gold)
COPPER = ("#d9915a", "#8a5428")
GOLD = ("#f1d77a", "#9a7a1c")
_COIN_RE = re.compile(r"(<circle[^>]*/>)((?:<circle[^>]*/>)?)(<text[^>]*>)(1c|2c|5c|10c|20c|50c|€1|€2)</text>")


def recolor(s):
    def f(m):
        col = COPPER if m.group(4) in ("1c", "2c", "5c") else GOLD
        a, b = m.group(1), m.group(2)
        a = re.sub(r"fill='#[0-9a-f]{6}'", "fill='%s'" % col[0], a, 1)
        a = re.sub(r"stroke='#[0-9a-f]{6}'", "stroke='%s'" % col[1], a, 1)
        b = re.sub(r"stroke='#[0-9a-f]{6}'", "stroke='%s'" % col[1], b, 1)
        return a + b + m.group(3) + m.group(4) + "</text>"
    return _COIN_RE.sub(f, s)


_UNIT_RE = re.compile(r"\d\s?(feet|inch|inches|yards?|pints?|gallons?)\b|\bin (feet|inches|yards|pints)\b")


def leak(s):
    t = re.sub(r"<[^>]*>", " ", s)
    return sorted({m.group(1) for m in _LEAK_RE.finditer(t)} | {m.group(0) for m in _UNIT_RE.finditer(t)})


IMPERIAL = re.compile(r"\b(lb|lbs|ounces?|oz|inch|inches|feet|yards?|pints?|gallons?|stones? \d|\d+ stones?|mph|VAT)\b|\d\s?(?:foot|ft)\b|\b1 foot\b|\bin feet\b")


def orig_bad(it):
    """vor dem Umschreiben: Umrechnungen mit britischen Einheiten, Meilen neben Kilometern, VAT"""
    t = re.sub(r"<[^>]*>", " ", it["q"] + " " + " ".join(it["c"]) + " " + it["e"])
    if IMPERIAL.search(t):
        return True
    if re.search(r"\bmiles?\b", t) and re.search(r"\bkm\b|kilomet", t):
        return True
    if re.search(r"\bpounds?\b", t) and re.search(r"kilogram|\bkg\b", t):
        return True
    if re.search(r"\beuros?\b|€|England|Multiplication Tables Check", t):
        return True
    return False


def item_bad(it):
    blob = it["q"] + " " + " ".join(it["c"]) + " " + it["e"]
    t = re.sub(r"<[^>]*>", " ", blob)
    if leak(blob):
        return leak(blob)
    if "km" in t and "kilometre" in t and re.search(r"\b1 km\b.*\b1\.6|\b1\.6", t):
        return ["mile conversion"]
    if len(set(it["c"])) != len(it["c"]):
        return ["dup choices"]
    return []
