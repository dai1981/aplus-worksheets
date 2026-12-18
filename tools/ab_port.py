# -*- coding: utf-8 -*-
"""
Alberta math (country `ca-ab`, subject `math`) from this site's B.C. math units.

  python3 tools/ab_port.py [grade …] [--check]

Alberta and B.C. share the WNCP math heritage, so each B.C. unit becomes the Alberta unit of the
same grade (K–9) or the matching course (Mathematics 10C, 20-1, 30-1, 31, 20-2, 30-2).
The 100 questions come first from the B.C. unit's extra questions ("more", made with shifted seeds),
so most of them are not the ones shown on the B.C. page; B.C. places become Alberta places,
PST, ferries, the ocean and the like are dropped. The rest of the B.C. questions become the
Alberta unit's "more" (python3 tools/more_build.py ports ca-ab).
"""
import base64, glob, gzip, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ws_common import write_unit, balance

ROOT = os.path.abspath(os.path.join(HERE, ".."))
UPDATED = "2026-12-18"

# Alberta grade: (name, sort, B.C. grades, skipped B.C. slugs, moved in "grade/slug")
GRADES = {
    "kindergarten": ("Kindergarten", 0, ["kindergarten"]),
    **{"grade-%d" % n: ("Grade %d" % n, n, ["grade-%d" % n]) for n in range(1, 10)},
    "mathematics-10c": ("Mathematics 10C", 10, ["foundations-and-pre-calculus-10"]),
    "mathematics-20-1": ("Mathematics 20-1", 11, ["pre-calculus-11"]),
    "mathematics-30-1": ("Mathematics 30-1", 12, ["pre-calculus-12"]),
    "mathematics-31": ("Mathematics 31", 13, ["calculus-12"]),
    "mathematics-20-2": ("Mathematics 20-2", 14, ["foundations-of-mathematics-11"]),
    "mathematics-30-2": ("Mathematics 30-2", 15, ["foundations-of-mathematics-12"]),
}
SKIP = {"grade-9/budgets-and-transactions", "foundations-and-pre-calculus-10/arithmetic-sequences",
        "foundations-of-mathematics-11/systems-of-inequalities-and-optimization", "foundations-of-mathematics-11/compound-interest",
        "foundations-of-mathematics-12/compound-interest-growth-and-decay", "foundations-of-mathematics-12/conic-sections"}
EXTRA = {"mathematics-20-1": ["foundations-and-pre-calculus-10/arithmetic-sequences"]}

URL_K6 = "https://curriculum.learnalberta.ca/curriculum/en"
URL_79 = "https://education.alberta.ca/media/3115252/2016_k_to_9_math_pos.pdf"
URL_HS = "https://education.alberta.ca/mathematics-10-12/programs-of-study/"

COURSE = [(r"Foundations (?:of Mathematics )?and Pre-?[Cc]alculus 10", "Mathematics 10C"), (r"Pre-?[Cc]alculus 11", "Mathematics 20-1"),
          (r"Pre-?[Cc]alculus 12", "Mathematics 30-1"), (r"Foundations of Mathematics 11", "Mathematics 20-2"),
          (r"Foundations of Mathematics 12", "Mathematics 30-2"), (r"Calculus 12", "Mathematics 31")]
CITY = [("North Vancouver", "Calgary"), ("Vancouver", "Calgary"), ("Victoria", "Edmonton"), ("Kelowna", "Red Deer"), ("Kamloops", "Lethbridge"),
        ("Surrey", "Airdrie"), ("Nanaimo", "Medicine Hat"), ("Prince George", "Grande Prairie"), ("Burnaby", "St. Albert"),
        ("Richmond", "Spruce Grove"), ("Coquitlam", "Okotoks"), ("Vernon", "Camrose"), ("Abbotsford", "Cochrane"), ("Tofino", "Jasper"),
        ("Saanich", "Sherwood Park"), ("Penticton", "Brooks"), ("Squamish", "Canmore"), ("Whistler", "Banff")]
CITY_RE = re.compile(r"\b(%s)\b" % "|".join(re.escape(a) for a, _ in CITY))
WORDS = [(r"\bStanley Park\b", "Fish Creek Park"), (r"\bseawall\b", "river pathway"), (r"\bSkyTrain\b", "CTrain"),
         (r"\bGrouse Mountain\b", "Sulphur Mountain"), (r"\bthe Okanagan\b", "southern Alberta"), (r"\bOkanagan\b", "southern Alberta"),
         (r"\bFraser River\b", "Bow River"), (r"\bcoho salmon\b", "rainbow trout"), (r"\bsalmon\b", "trout"), (r"\bSalmon\b", "Trout"),
         (r"\bDouglas firs?\b", "lodgepole pine"), (r"\bcedars?\b", "spruce"), (r"\bCedar\b", "Spruce"),
         (r"\b([Aa])n orca\b", r"\1 bison"), (r"\borcas?\b", "bison"), (r"\bOrcas?\b", "Bison"),
         (r"\bBritish Columbia\b", "Alberta"), (r"\bB\.C\.’s\b", "Alberta’s"), (r"\bB\.C\.", "Alberta"),
         (r"\bBC(?=’s\b|'s\b)", "Alberta"), (r"\b([Aa]) BC (river|lake|park|school|class|town|city|farm)\b", r"\1n Alberta \2"),
         (r"\bBC(?= (?:[Cc]urriculum|[Mm]ath|students|schools|learners|class|classes|animals?|rivers?|lakes?|parks?|towns?|cities|farms?|trail|families|kids))", "Alberta"),
         (r"\bin BC\b", "in Alberta"), (r"good FSA numeracy practice", "good test practice"), (r"\bFSA numeracy\b", "provincial test"),
         (r"\bFSA\b", "provincial test")]
WORDS = [(re.compile(a), b) for a, b in WORDS + COURSE]
DROP = re.compile(r"\b(ferr(?:y|ies)|Island|Haida|Sea-to-Sky|Pacific|oceans?|whales?|sea stars?|starfish|crabs?|tides?|PST|killer|Tsawwassen|"
                  r"Swartz|Spirit bear|Kermode|sea otters?|sea lions?|Salish|Cowichan|Capilano|Lions Gate)\b|\d people and", re.I)
TAXDROP = re.compile(r"(?=.*\b(?:GST|tax|taxes)\b)(?=.*(?:\b12 ?%|\b1\.12\b))", re.I | re.S)
ITEM_FIX = [(re.compile(a), b) for a, b in [
    (r"cars wait for the ferry", "cars wait at the train crossing"), (r"On BC Ferries, (\w+) counts", r"At the train crossing, \1 counts"),
    (r"A BC Ferries boat has (\d+) cars on one deck\. It has (\d+) cars on the other deck\.", r"A parkade has \1 cars on one level. It has \2 cars on the other level."),
    (r"cars drive onto a BC Ferry", "cars drive into a parkade"), (r"A BC Ferries car deck has", "A parking lot has"), (r"\bBC Ferries car deck\b", "parking lot"),
    (r"Seeing a whale from the beach is unlikely", "Seeing a moose in the schoolyard is unlikely"),
    (r"You ride BC Ferries\. Which is more likely: a seagull or an orca\?</p><p class='sn-ex-s'>Seagulls are near the ferry on most trips\. Orcas come by only sometimes\.",
     "You walk by Sylvan Lake. Which is more likely: a seagull or a pelican?</p><p class='sn-ex-s'>Seagulls are at the lake on most days. Pelicans come by only sometimes."),
    (r"A ferry drives on the highway\.", "A canoe drives on the highway."), (r"\b[Ff]erry and transit schedules", "Bus and train schedules"),
    (r"\bIn BC we leave\b", "In Canada we leave"), (r"\b([Aa]) ferry leaves at", r"\1 bus leaves at"),
    (r"Read a ferry schedule", "Read a bus schedule"),
    (r"A ferry leaves Tsawwassen at 13:00 and arrives at Swartz Bay at 14:35\. How long is the crossing\?",
     "A bus leaves Calgary at 13:00 and arrives in Banff at 14:35. How long is the trip?"),
    (r"5% GST and 7% PST make 12% on most items in BC, so multiply by 1\.12\.", "Alberta has only the 5% GST, so multiply by 1.05."),
    (r"5% GST and 7% PST make 12% on most items in BC\.", "Alberta has only the 5% GST."),
    (r"In BC, 5% GST \+ 7% PST = 12%, so multiply a price by 1\.12\.", "In Alberta there is only the 5% GST, so multiply a price by 1.05."),
    (r"\bBC (blueberries|cherries|apples|berries|peaches|honey|potatoes|salmon)\b", r"Alberta \1"), (r"\baround BC\b", "around Alberta"),
    (r"\bBC Ferries and SkyTrain\b", "buses and CTrain"), (r"\bBC populations and distances\b", "populations and distances"),
    (r"\breal-life BC numbers\b", "real-life numbers"), (r"Word problems: ferries, ", "Word problems: parking lots, "),
    (r"\bsalmon, SkyTrain and the ferry\b", "salmon, SkyTrain and the bus"),
    (r"\bfrom the ferry\b", "from the car"), (r"\bBC Place\b", "Commonwealth Stadium")]]
LEAK = re.compile(r"\b(B\.C\.|British Columbia|PST|FSA|Vancouver|Pre-?calculus|Foundations of Mathematics)\b|\b[Ii]n BC\b|"
                  r"\bBC(?=[’']s|\s+(?:[Cc]urriculum|[Mm]ath|Grade|students|word|numbers|and Canada|population|[A-Z][a-z]))")
POP = re.compile(r"\b(population|people)\b", re.I)
FAQ_BAD = re.compile(r"\bBC\b|B\.C\.|British Columbia|[Cc]urriculum|FSA|PST|Computational fluency|learning standard|Patterning|"
                     r"Geometry and measurement|Data and probability|Financial literacy|Mathematics 9|standard")
TAX = [(re.compile(r"5% GST and 7% PST"), "5% GST"), (re.compile(r"\bGST (?:and|\+) PST\b"), "GST"), (re.compile(r", GST and PST\b"), ", GST"),
       (re.compile(r"\breal BC numbers\b"), "real Canadian numbers"), (re.compile(r"\bBC word problems\b"), "word problems"),
       (re.compile(r"\bBC and Canada populations\b"), "Alberta and Canada populations"), (re.compile(r"\b[Ff]erry and CTrain\b"), "Bus and CTrain")]


GST_SECTION = ("<h2>Sales tax in Alberta: GST</h2><p>Alberta has no provincial sales tax. Most things you buy have only the "
               "<b>5% GST</b> added, so multiply the price by 1.05. Find the sale price first, then add the tax.</p>"
               "<div class='sn-ex'><span class='sn-ex-t'>Example</span><p class='sn-ex-q'>Headphones cost $60. What is the total with 5% GST?</p>"
               "<p class='sn-ex-s'>GST: $60 × 0.05 = $3.00. Total: $60 + $3.00 = $63.00, the same as $60 × 1.05.</p>"
               "<p class='sn-ex-a'>Answer: $63.00</p></div>")


def page_text(t):
    """titles, keys, meta and the lesson: Alberta has no PST"""
    t = ab_text(t)
    t = re.sub(r"<svg\b(?:(?!</svg>).)*?PST(?:(?!</svg>).)*?</svg>", "", t, flags=re.S)
    t = re.sub(r"<h2>[^<]*PST[^<]*</h2>.*?(?=<h2>|$)", GST_SECTION, t, flags=re.S)
    t = t.replace(GST_SECTION, "\0")
    t = re.sub(r"<(li|tr|p)\b[^>]*>(?:(?!</\1>).)*?</\1>", lambda m: "" if taxy(m.group(0)) else m.group(0), t, flags=re.S)
    t = t.replace("\0", GST_SECTION)
    for a, b in TAX:
        t = a.sub(b, t)
    if "<" not in t:
        t = " ".join(x for x in re.split(r"(?<=[.!?])\s+", t) if not taxy(x))
    return t


def taxy(t):
    t = plain(t)
    return bool(re.search(r"\bPST\b", t) or (re.search(r"\b(GST|tax)\b", t, re.I) and re.search(r"\b12 ?%|\b1\.12\b", t)))


def ab_text(t):
    for a, b in ITEM_FIX:
        t = a.sub(b, t or "")
    parts = re.split(r"(<[^>]+>)", t or "")
    for i, p in enumerate(parts):
        if p.startswith("<"):
            continue
        for a, b in WORDS:
            p = a.sub(b, p)
        p = CITY_RE.sub(lambda m: dict(CITY)[m.group(1)], p)
        parts[i] = p
    return "".join(parts)


def plain(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t or "")).strip()


def conv_item(it):
    raw = " ".join([it["q"], it.get("e", "")] + list(it["c"]))
    raw = " ".join(ab_text(x) if False else x for x in [raw])
    for a, b in ITEM_FIX:
        raw = a.sub(b, raw)
    if DROP.search(plain(raw)) or DROP.search(raw) or TAXDROP.search(plain(raw)):
        return None
    if POP.search(plain(raw)) and (CITY_RE.search(raw) or re.search(r"\b(BC|B\.C\.|British Columbia|Canada)\b", raw)):
        return None
    if len(set(CITY_RE.findall(plain(raw)))) >= 2:      # a distance or a fact between two real places would no longer be true
        return None
    x = dict(it)
    x["q"], x["e"] = ab_text(it["q"]), ab_text(it.get("e", ""))
    x["c"] = [ab_text(c) for c in it["c"]]
    if len({plain(c) for c in x["c"]}) != len(x["c"]) or LEAK.search(plain(x["q"] + " " + x["e"] + " " + " ".join(x["c"]))):
        return None
    return x


def key(it):
    return re.sub(r"\s+", " ", it["q"]).strip() + "|" + plain(it["c"][it["a"]])


def more_of(u):
    return json.loads(gzip.decompress(base64.b64decode(u["more"]))) if u.get("more") else [[] for _ in u["sets"]]


def domain(g, bdom, slug):
    if g.startswith("mathematics-"):
        return bdom
    n = 0 if g == "kindergarten" else int(g.split("-")[1])
    d = bdom.lower()
    if n >= 7:
        return {"patterning": "Patterns and Relations", "geometry and measurement": "Shape and Space",
                "data and probability": "Statistics and Probability"}.get(d, "Number")
    if d == "patterning":
        return "Patterns" if re.search(r"pattern", slug) else "Algebra"
    if d == "geometry and measurement":
        if re.search(r"time|clock|calendar|duration|hour", slug):
            return "Time"
        if re.search(r"length|mass|capacity|perimeter|area|volume|measur|metric|unit", slug):
            return "Measurement"
        return "Geometry"
    if d == "data and probability":
        return "Probability" if re.search(r"likelihood|probab|chance", slug) else "Statistics"
    if d == "financial literacy":
        return "Financial Literacy"
    return "Number"


def curr(g):
    if g.startswith("mathematics-"):
        return "Alberta Program of Studies: " + GRADES[g][0], URL_HS
    if g in ("grade-7", "grade-8", "grade-9"):
        return "Alberta Program of Studies: Mathematics Kindergarten to Grade 9 (2016), " + GRADES[g][0], URL_79
    return "Alberta Mathematics Kindergarten to Grade 6 Curriculum (2022), " + GRADES[g][0], URL_K6


ISSUES = []


def build_unit(g, rel):
    b = json.load(open(os.path.join(ROOT, "content", "ca-bc", "math", rel + ".json")))
    bg, slug = rel.split("/")
    more = more_of(b)
    used = set()
    sets = []
    for si, st in enumerate(b["sets"]):
        items = []
        for pool in (more[si] if si < len(more) else [], st["items"]):     # new questions first, then the B.C. page's own
            for it in pool:
                x = conv_item(it)
                if x and key(x) not in used and len(items) < 20:
                    used.add(key(x))
                    items.append({k: x[k] for k in ("q", "c", "a", "e") if k in x})
        if len(items) < 20:
            for sj in range(len(b["sets"])):                               # a few from the next sets when this one ran short
                for pool in (more[sj] if sj < len(more) else [], b["sets"][sj]["items"]):
                    for it in pool:
                        x = conv_item(it)
                        if x and key(x) not in used and len(items) < 20 and sj != si:
                            used.add(key(x))
                            items.append({k: x[k] for k in ("q", "c", "a", "e") if k in x})
        if len(items) < 20:
            ISSUES.append("%s %s set %d: %d items" % (g, rel, si + 1, len(items)))
            return None
        sets.append({"title": page_text(st["title"]), "items": items})
    balance(sets, random.Random("ab|" + rel))
    gname = GRADES[g][0]
    dom = domain(g, b["domain"], slug)
    cname, url = curr(g)
    std = re.sub(r"\s*\((?:summary|[^()]*Curriculum)[^()]*\)\.?\s*$", "", ab_text(b["standard_text"])).rstrip(".")
    short = page_text(b["short_title"])
    title = re.sub(r"^(Grade \d+|Kindergarten)\b", gname, page_text(b["title"]))
    if g.startswith("mathematics-") and not title.startswith(gname):
        title = "%s: %s" % (gname, short)
    faq = [{"q": ab_text(f["q"]), "a": ab_text(f["a"])} for f in b["faq"]
           if not DROP.search(plain(f["q"] + " " + f["a"])) and not FAQ_BAD.search(plain(f["q"] + " " + f["a"]))]
    body = page_text(b["body_html"])
    meta = page_text(b["meta_desc"])
    meta = re.sub(r"(Alberta|BC) [Cc]urriculum", "Alberta curriculum", meta)
    if DROP.search(plain(meta)):
        meta = "Free %s math worksheets on %s for the Alberta curriculum: %s. 100 questions with an answer key." % (
            gname, short[0].lower() + short[1:] if not short[:2].isupper() else short, ", ".join(s["title"][0].lower() + s["title"][1:] for s in sets[:3]))
    u = {
        "slug": slug, "title": title,
        "seo_title": "%s %s Worksheets: Free Math Practice with Answer Key (Alberta Curriculum)" % (gname, short) if not g.startswith("mathematics-")
        else "%s: %s Worksheets with Answer Key (Alberta)" % (gname, short),
        "short_title": short, "domain": dom, "standard_code": "%s: %s" % (gname, dom), "standard_url": url,
        "standard_text": "%s (summary; %s)." % (std, cname),
        "meta_desc": meta, "key_big": page_text(b["key_big"]), "key_sub": page_text(b["key_sub"]),
        "body_html": body, "faq": faq, "sets": sets, "pdf_url": "", "sort": b.get("sort", 0), "updated": UPDATED,
    }
    bad = []
    for k in ("title", "seo_title", "meta_desc", "key_big", "key_sub", "body_html", "standard_text"):
        for t in (plain(u[k]),):
            m = LEAK.search(t) or DROP.search(t)
            if m:
                bad.append((k, t[max(0, m.start() - 60):m.end() + 40]))
    if not faq:
        bad.append(("faq", "none left"))
    if not u["key_sub"].strip() or not u["key_big"].strip():
        bad.append(("key", "empty"))
    for f in faq:
        m = LEAK.search(plain(f["q"] + " " + f["a"]))
        if m:
            bad.append(("faq", m.group(0)))
    if bad:
        ISSUES.append("%s %s text: %s" % (g, rel, bad))
        return None
    return u


def units(g):
    out = []
    for bg in GRADES[g][2]:
        for f in sorted(glob.glob(os.path.join(ROOT, "content", "ca-bc", "math", bg, "*.json"))):
            rel = bg + "/" + os.path.basename(f)[:-5]
            if rel not in SKIP:
                out.append(rel)
    return out + EXTRA.get(g, [])


def main():
    check = "--check" in sys.argv
    gs = [a for a in sys.argv[1:] if a != "--check"] or list(GRADES)
    for g in gs:
        us = []
        for rel in units(g):
            u = build_unit(g, rel)
            if u:
                us.append(u)
        us.sort(key=lambda u: u["sort"])
        for i, u in enumerate(us, 1):
            u["sort"] = i
            if not check:
                write_unit("ca-ab", "math", g, u)
        print("built", g, len(us), "of", len(units(g)), flush=True)
    for s in ISSUES:
        print("ISSUE", s)


if __name__ == "__main__":
    main()
