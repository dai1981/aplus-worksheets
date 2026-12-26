#!/usr/bin/env python3
"""Philippine words, animals, food, places and games in the Philippine math questions (they come from generators of other countries).
Run after gen_ph_math_* and more_build.py, then tools/apply_distractors.py. Can be run again and again.   python3 tools/ph_maths_own.py"""
import base64, glob, gzip, json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SPECIAL = [("In volleyball, a player", "In basketball, a player"), ("goes up 1 when his team scores while he is on the ice and down 1 when the other team scores", "goes up 1 for every point his team scores while he is on the court and down 1 for every point of the other team"),
    ("goes up 1 when her team scores while she is on the ice and down 1 when the other team scores", "goes up 1 for every point her team scores while she is on the court and down 1 for every point of the other team"),
    ("on the ice", "on the court"), ("scores 1 goal and the other team", "scores 1 point and the other team"),
    (" (Monday, September 6 is Labour Day.)", ""), ("The first day of school is in", "The first day of the book fair is in"), ("What day is the <b>first day of school</b>", "What day is the <b>first day of the book fair</b>"),
    ("first day of school", "first day of the book fair"), ("School starts on", "The fair starts on"), ("The <b>Terry Fox Run</b>", "The <b>Fun Run</b>"), ("Terry Fox Run", "Fun Run"), (">Remembrance Day<", ">School fair<"), ("until Remembrance Day", "until the school fair"), ("Remembrance Day", "School fair"),
    ("Favorite season", "Favorite fruit"), ("so spring is", "so pineapple is"), ("player’s team scores while the player", "player’s team scores a point while the player"), ("when the other team scores. ", "when the other team scores a point. "), ("chose spring", "chose pineapple"), (">Summer<", ">Mango<"), (">Winter<", ">Banana<"), (">Fall<", ">Papaya<"), (">Spring<", ">Pineapple<"),
    ("kaya toast", "taho"), ("a camping holiday around Europe", "a long road trip with ferries, from Laoag to Davao and back"), ("for a pantomime", "for a concert"), ("Niagara Falls", "Mayon Volcano"), ("car park", "parking lot"), ("swimming carnival", "swimming meet"), ("lost and found box had", "umbrella stand had"),
    ("home. How many mitts are in the box", "home. How many mitts are in the stand"), ("Birds at the Feeder", "Birds Near Our School"), ("Minibeasts We Saw", "Small Animals We Saw"), ("Granola bars", "Banana cue"), ("a lorry", "a truck"), ("fizzy drink", "soft drink"), ("Rangers tag 50 deer", "Rangers in Palawan tag 50 sea turtles"), ("200 deer", "200 turtles"), ("many deer", "many turtles"), ("Primary School", "Elementary School")]
W = [("maple", "mango"), ("snowballs", "clay balls"), ("snowball", "clay ball"), ("mitts", "umbrellas"), ("mitt", "umbrella"), ("robins", "mayas"), ("robin", "maya"), ("magpies", "kingfishers"), ("magpie", "kingfisher"), ("galahs", "doves"), ("galah", "dove"), ("lorikeets", "parrots"), ("lorikeet", "parrot"),
    ("finches", "sunbirds"), ("finch", "sunbird"), ("blue jays", "egrets"), ("blue jay", "egret"), ("Blue Jays", "Egrets"), ("Blue Jay", "Egret"), ("minibeasts", "small animals"), ("minibeast", "animal"), ("prata", "adobo"), ("lacrosse", "badminton"), ("oakfield", "Mabini"), ("hillside", "Rizal"), ("ottawa", "Vigan"),
    ("pence", "pesos"), ("mum", "Mom"), ("yoghurt", "yogurt"), ("flavour", "flavor"), ("slabs", "tiles"), ("slab", "tile"), ("geese", "ducks"), ("goose", "duck"), ("oatmeal", "coconut"), ("paddle-pop", "popsicle"), ("sushi", "pancit"), ("cherries", "calamansi"), ("orchard", "farm"), ("putos", "puto cakes")]


def conv(t):
    if "avorite" in t and ("spring" in t or "Spring" in t) or "Pineapple" in t:
        for a, b in (("Summer", "Mango"), ("Winter", "Banana"), ("Fall", "Papaya"), ("Spring", "Pineapple")): t = re.sub(r"\b%s\b" % a, b, t)
    for a, b in SPECIAL: t = t.replace(a, b)
    for a, b in W: t = re.sub(r"\b%s\b" % re.escape(a), b, t); t = re.sub(r"\b%s\b" % re.escape(a[0].upper() + a[1:]), b[0].upper() + b[1:], t)
    return re.sub(r"\b([Aa]) (?=(?:umbrella|adobo|egret)\b)", r"\1n ", t)


def walk(o):
    if isinstance(o, str): return conv(o)
    if isinstance(o, list): return [walk(x) for x in o]
    if isinstance(o, dict): return {k: (v if k in ("slug", "standard_url", "country", "subject", "grade", "standard_code", "standard_text") else walk(v)) for k, v in o.items()}
    return o


def run(pattern, walk=walk):
    n = 0
    for f in sorted(glob.glob(os.path.join(ROOT, pattern))):
        s = open(f, encoding="utf-8").read(); d = json.loads(s); more = d.pop("more", None); e = walk(d); ch = e != d
        if more:
            m = json.loads(gzip.decompress(base64.b64decode(more))); k = [[q for q in st if len(set(q["c"])) == len(q["c"])] for st in walk(m)]
            if k != m: ch = True; more = base64.b64encode(gzip.compress(json.dumps(k, ensure_ascii=False, separators=(",", ":")).encode(), 9, mtime=0)).decode()
            e["more"] = more
        if ch:
            for st in e["sets"]:
                for it in st["items"]: assert len(set(it["c"])) == len(it["c"]), (f, it["q"][-80:], it["c"])
            tail = "\n" if s.endswith("\n") else ""; ind = 1 if s[2] == " " and s[3] != " " else None
            open(f, "w", encoding="utf-8").write(json.dumps(e, ensure_ascii=False, indent=ind) + tail); n += 1
    print(pattern, n, "units changed")


if __name__ == "__main__": run("content/ph/math/*/*.json")
