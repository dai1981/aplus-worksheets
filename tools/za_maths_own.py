#!/usr/bin/env python3
"""ZA Maths: words from other countries -> South African ones (run after the gen_za_maths_* scripts and more_build.py, then apply_distractors.py)."""
import base64, glob, gzip, json, os, re
from fractions import Fraction
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = [(r"a lorry", "a truck"), (r"lorries", "trucks"), (r"lorry", "truck"), (r"cuboids", "rectangular prisms"), (r"cuboid", "rectangular prism"), (r"mum", "mom"), (r"mum’s", "mom’s"),
     (r"minibeasts", "goggas"), (r"minibeast", "gogga"), (r"jumper", "jersey"), (r"durian", "mango"), (r"a beaver has 30 sticks in its dam", "a hamerkop has 30 sticks in its nest"), (r"salmon", "trout"), (r"snoek", "trout"), (r"loons", "flamingos"), (r"a loon", "a flamingo"), (r"loon", "flamingo"), (r"creek", "stream"), (r"granola bars", "muesli bars"), (r"granola bar", "muesli bar"), (r"field trips", "school outings"), (r"field trip", "school outing"), (r"lacrosse", "netball"), (r"snowstorm", "sandstorm"), (r"elevator", "lift"), (r"an elevator", "a lift")]
SPECIAL = [("on the barbecue", "on the braai"), ("BBQ", "BRAAI"), ("barbecue", "braai"), ("Skate one lap of the rink", "Run one lap of the field"), ("to skate one lap of the rink", "to run one lap of the field"), ("Laps skated", "Laps run"),
           ("skates at the rink. He skates", "runs on the school field. He runs"), ("skates at the rink. She skates", "runs on the school field. She runs"), ("At the rink snack bar", "At the tuck shop"), ("An ice rink tank", "A farm dam"),
           ("canoeing at the cottage", "canoeing on the dam"), ("to a cottage near Sault Ste. Marie", "to a holiday house near Hermanus"), ("the cottage", "the holiday house"), ("holiday cottage", "holiday house"), ("Stanley Park", "Kirstenbosch"),
           ("snowboard wax kit", "surfboard wax kit"), ("One BC ferry", "One whale-watching boat"), ("British Columbia had", "one province had"), ("shovels driveways", "sweeps driveways"), ("with two R100 bills", "with two R100 notes"), ("skate in winter", "play soccer in winter"), ("in the city skate", "in the city play soccer"),
           ("Kirstenbosch Seawall", "Sea Point Promenade"), (" kL", " kℓ"), ("Muesli bars", "Rusks"), ("A theater", "A theatre"), ("the theater", "the theatre"), ("Fertilizer", "Fertiliser"), ("the ocean off Haida Gwaii", "the ocean off Durban"), ("Old cheddar", "Mature cheese"), ("Ground beef", "Beef mince"), ("cedar", "yellowwood"), ("Cedar", "Yellowwood"), ("sled", "sandboard"), ("ecimal points", "ecimal commas"), ("ecimal point", "ecimal comma"), ("where the point goes", "where the comma goes"), ("The point has", "The comma has"), ("a number cube", "a dice"), ("Number cubes", "Dice"), ("number cubes", "dice"), ("number cube", "dice"), ("Number cube", "Dice"), ("counted in a BC river", "counted in a Drakensberg river"), ("visitors to five BC parks", "visitors to five nature reserves"), ("actorization", "actorisation"), ("Toothpick", "Matchstick"), ("toothpick", "matchstick"), ("track meet", "athletics day"), ("Room 1<", "Class 1<"), ("Room 2<", "Class 2<"), ("Room 3<", "Class 3<"), ("Room 4<", "Class 4<"), ("Waterfront", "Park"), ("Commercial–Broadway", "Rosebank"), ("Metrotown", "Sandton"), ("New Westminster", "Marlboro"), ("King Pieter", "Midrand"), ("swim meet", "swimming gala"), ("like SkyTrain", "like the Gautrain"), ("like Gautrain", "like the Gautrain"), ("Hot dinner", "Hot meal"), ("hot dinner", "hot meal"), ("a indoor", "an indoor"), ("A indoor", "An indoor"), ("SkyTrain Expo Line", "Gautrain timetable"), ("SkyTrain", "Gautrain"), ("Ashford", "Mbekweni"), ("Brookfield", "Zamdela"), ("School dinners", "School meals"), ("School dinner", "School meal"), ("school dinners", "school meals"), ("school dinner", "school meal"), ("Packed lunches", "Lunch boxes"), ("Packed lunch", "Lunch box"), ("packed lunches", "lunch boxes"), ("packed lunch", "lunch box"), ("mixed numerals", "mixed numbers"), ("mixed numeral", "mixed number"), ("Mixed numeral", "Mixed number"), ("sneakers", "takkies"), ("Blackbird", "Hadeda"), ("blackbird", "hadeda"), ("Magpie", "Hoopoe"), ("magpie", "hoopoe"), ("flying fox", "zip line"), ("ringette team", "indoor hockey team"), ("In a census, Polokwane", "In a census, one city"), ("skates 2 laps on the field", "runs 2 laps on the field"), ("ℓ of gas", "ℓ of petrol"), ("laps does he skate", "laps does he run"), ("laps does she skate", "laps does she run"), ("skates 4 laps around the rink", "runs 4 laps around the field"), ("laps at the rink", "laps on the field"),
           (" bills", " notes"), ("At the 2\u00a0021 census, ", "In a census, "), ("At the 2 021 census, ", "In a census, "), ("on the ice", "on the field"), ("gum tree", "thorn tree"), (">gum<", ">thorn<")]


M = "January|February|March|April|May|June|July|August|September|October|November|December"
YEAR = re.compile(r"\b(?:[Ii]n|[Tt]he year|(?:%s)(?:<[^>]*>|\s)*)[\u00a0 ]?(?:<[^>]*>)*(?:1[\u00a0 ]9|2[\u00a0 ]0)[0-3]\d\b(?![\u00a0 ]?(?:km|cm|mm|m|ℓ|mℓ|g|kg|parts|=))" % M)


YF = ("grade-4/time", "grade-5/pictographs-bar-graphs-and-pie-charts", "grade-7/bar-graphs-histograms-and-pie-charts", "grade-8/histograms-pie-charts-and-line-graphs", "grade-6/addition-and-subtraction", "grade-5/addition-and-subtraction")
FILE = [""]


NW = "one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety"


def recur(m):
    """0,333333 or 7,33333 in a choice -> a fraction."""
    v = float(m.group(1) + "." + m.group(2)); f = Fraction(v).limit_denominator(12)
    if abs(float(f) - v) > 2e-5 or f.denominator == 1: return m.group(0)
    return "<span class='fr'><span class='fn'>%d</span><span class='fd'>%d</span></span>" % (f.numerator, f.denominator)


def conv(t):
    if "decimal" not in FILE[0]: t = re.sub(r"(?<![\d,])(\d+),(\d{5,})(?![\d…])", recur, t)
    t = re.sub(r"(ways can \d+ [a-z]+) are ", r"\1 be ", t)
    t = re.sub(r"\bhundred (?=(?:%s)\b)" % NW, "hundred and ", t); t = re.sub(r"\bthousand (?=(?:%s)(?:-\w+)?\b(?! hundred))" % NW, "thousand and ", t)   # number names with "and"
    for a, b in SPECIAL: t = t.replace(a, b)
    for a, b in W:
        t = re.sub(r"\b%s\b" % a, b, t); t = re.sub(r"\b%s\b" % (a[0].upper() + a[1:]), b[0].upper() + b[1:], t)
    t = re.sub(r"<text [^>]*>,</text>", "", t)   # no comma in a column sum: here the comma is the decimal comma
    if any(y in FILE[0] for y in ("position-and-movement", "transformation", "tessellations", "numeric-patterns", "geometric-patterns")): t = re.sub(r"\((−?\d+), (−?\d+)\)", r"(\1; \2)", t)   # points: (3; 4)
    t = re.sub(r"\ba (octagon|eleven|eight|isosceles|equilateral|obtuse|acute|11-|18-|8-)", r"an \1", t)
    t = re.sub(r"(?<![\d,. \u00a0])(\d)(\d{3}),(\d+ (?:cm|m|km|mm|ℓ|kg|g))", "\\1\u00a0\\2,\\3", t)
    t = re.sub(r"(\d)\.(\d*)<span class='ov'>", r"\1,\2<span class='ov'>", t)   # recurring decimals
    t = re.sub(r"(<text [^>]*>)\.</text>", r"\1 ,</text>", t)   # the decimal comma in a column sum (the space keeps it from the line above)
    if any(y in FILE[0] for y in YF): t = re.sub(r"(?<![\d,\u00a0])2[\u00a0 ]02(\d)\b(?![\u00a0 ]?(?:cans|km|cm|m|people)\b|[\u00a0 ]\d)", r"202\1", t)
    if YEAR.search(t) or "leap year" in t: t = re.sub(r"\b(1[\u00a0 ]9|2[\u00a0 ]0)([0-3]\d)\b(?![\u00a0 ]?(?:km|cm|mm|m|ℓ|mℓ|g|kg|t|learners|people|tickets|litres)\b)", lambda m: m.group(0).replace("\u00a0", "").replace(" ", ""), t)
    return re.sub(r"\b([Aa])n (?=(?:gogga|braai|truck|mango)\b)", r"\1 ", t)


def walk(o):
    if isinstance(o, str): return conv(o)
    if isinstance(o, list): return [walk(x) for x in o]
    if isinstance(o, dict): return {k: (v if k in ("slug", "standard_url", "country", "subject", "grade", "standard_code") else walk(v)) for k, v in o.items()}
    return o


if __name__ == "__main__":
    n = 0
    for f in sorted(glob.glob(ROOT + "/content/za/maths/*/*.json")):
        FILE[0] = f; s = open(f, encoding="utf-8").read(); d = json.loads(s); more = d.pop("more", None); e = walk(d); ch = e != d
        if more:
            m = json.loads(gzip.decompress(base64.b64decode(more))); k = [[q for q in st if len(set(q["c"])) == len(q["c"])] for st in walk(m)]   # two choices may become the same word
            if k != m: ch = True; more = base64.b64encode(gzip.compress(json.dumps(k, ensure_ascii=False, separators=(",", ":")).encode(), 9, mtime=0)).decode()
            e["more"] = more
        if ch:
            for st in e["sets"]:
                for it in st["items"]: assert len(set(it["c"])) == len(it["c"]), (f, it["q"][-80:], it["c"])
            tail = "\n" if s.endswith("\n") else ""; ind = 1 if s[2] == " " and s[3] != " " else None
            open(f, "w", encoding="utf-8").write(json.dumps(e, ensure_ascii=False, indent=ind) + tail); n += 1
    print(n, "units changed")
