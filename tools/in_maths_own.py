#!/usr/bin/env python3
"""IN Maths: animals, food, sports, places and names of other countries -> Indian ones, also in the extra questions ("more").
Run after the generators (gen_in_maths_*.py, more_build.py), then apply_distractors.py. Safe to run again.
usage: in_maths_own.py [--dry]"""
import base64, glob, gzip, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# plain text, first match first (longer before shorter)
RAW = [("favourite australian animal", "favourite indian animal"), ("in year ", "in class "), ("by year ", "by class "), ("grade 4 students", "class 4 students"), ("grade 5 classes", "class 5 classes"), ("An AFL team has 18 players on the field", "A cricket squad has 18 players"), ("Each ringette team has 6 players on the ice", "Each volleyball team has 6 players on the court"),
       ("Families give mandarin oranges at Chinese New Year.", "Nagpur is famous for its oranges."), ("a mandarin orange", "an orange"), ("A mandarin orange", "An orange"), ("mandarin orange", "orange"),
       ("2 red packets from Grandma at Chinese New Year", "2 gift envelopes from Grandma at Diwali"), ("red packets", "gift envelopes"), ("red packet", "gift envelope"),
       ("camping holiday around Europe", "camping holiday around India"), ("On the way to the cottage, the Chen family", "On the way to their village, the Sharma family"),
       ("canoe trip in Algonquin Park. Each canoe", "boat trip on Dal Lake. Each boat"), ("Anzac biscuits", "coconut biscuits"), ("Salmon cooks on the barbecue", "Dal cooks on the stove"),
       ("the flag of England", "a plus sign"), ("the flag of Scotland", "the letter X"), ("the cedar trees in Stanley Park", "the deodar trees of a hill park"), ("cedar seedlings", "neem seedlings"),
       ("The town of Cedar Falls", "The town of Barod"), ("Cedar Falls", "Barod"), ("Stanley Park", "Lodhi Garden"), ("Little Ashby", "Sitapur"), ("Westbrook", "Rampur"), ("Millford", "Kheri"), ("Oakley", "Nagla"),
       ("Ashford", "Rampur"), ("Brookfield", "Sitapur"), ("Oakfield", "Sarvodaya"), ("Hillside Primary", "Navjeevan Primary"), ("in Queensland", "in Ratnagiri"),
       ("Hot chocolates sold at the rink", "Cups of chai sold at the fair"), ("hot chocolates sold at the rink", "cups of chai sold at the fair"), ("hot chocolates", "cups of chai"), ("Hot chocolates", "Cups of chai"),
       ("skates 4 laps around the rink", "runs 4 laps around the field"), ("does she skate in", "does she run in"), ("does he skate in", "does he run in"), ("takes out her skates", "takes out her cricket pads"),
       ("The sausage sizzle cooked", "The food stall cooked"), ("sausage sizzle", "food stall"), ("Two icicles hang", "Two ropes hang"), ("the long icicle", "the long rope"), ("The surf club", "The beach club"),
       ("A portage on a canoe trip", "A path to a boat jetty"), ("canoe dock", "boat jetty"), ("butter tarts", "sweets"), ("A tourtière", "A large pizza"), ("tourtière", "large pizza"), ("A pie takes 45 minutes to cook", "A cake takes 45 minutes to bake"),
       ("meat pies", "veg puffs"), ("How many pies does it sell", "How many puffs does it sell"), ("terry fox run", "charity run"), ("loaves of bannock", "loaves of bread"), ("for a pantomime", "for a play"),
       ("in the infants", "in the primary section"), ("in the juniors", "in the middle section"), ("The juniors have 7 classes", "The middle section has 7 classes"), ("junior children", "middle-section children"),
       ("paddle-pop sticks", "ice-cream sticks"), ("paddle-pop stick", "ice-cream stick"), ("alligator mouth", "crocodile mouth"), ("favourite Australian animal", "favourite Indian animal"), ("Favourite Australian animal", "Favourite Indian animal"),
       ("Cat, rabbit and guinea pig", "Cat, rabbit and squirrel"), ("fizzy drink", "cold drink"), ("Mme Roy", "Ms. Roy"), ("Mr. Chen", "Mr. Singh"), ("Ms. Lee", "Ms. Das"), ("Ms. Ward", "Ms. Iyer"), ("Mr Tan", "Mr Nair"),
       ("Mrs Lim", "Mrs Rao"), ("Mdm Wong", "Mrs Bose"), ("the SkyTrain", "the metro"), ("SkyTrain", "metro"), ("SKYTRAIN", "METRO"), ("MRT", "Metro"), ("AFL", "Kabaddi"), ("freya’s", "Meera’s"), ("freya's", "Meera's"),
       ("mia’s", "Neha’s"), ("lachlan’s", "Dev’s"), ("Aria", "Riya"), ("Harjot", "Simran")]
# whole words, also with a capital
W = [("wood lice", "beetles"), ("woodlice", "beetles"), ("woodlouse", "beetle"), ("minibeasts", "creatures"), ("minibeast", "creature"), ("blackbirds", "bulbuls"), ("blackbird", "bulbul"), ("blue tits", "hoopoes"), ("blue tit", "hoopoe"),
     ("chickadees", "mynahs"), ("chickadee", "mynah"), ("juncos", "parakeets"), ("junco", "parakeet"), ("cardinals", "koels"), ("cardinal", "koel"), ("blue jays", "kingfishers"), ("blue jay", "kingfisher"),
     ("galahs", "koels"), ("galah", "koel"), ("lorikeets", "parakeets"), ("lorikeet", "parakeet"), ("kookaburras", "kingfishers"), ("kookaburra", "kingfisher"), ("gulls", "egrets"), ("gull", "egret"),
     ("wombats", "bears"), ("wombat", "bear"), ("kangaroos", "tigers"), ("kangaroo", "tiger"), ("koalas", "langurs"), ("koala", "langur"), ("echidnas", "pangolins"), ("echidna", "pangolin"), ("platypuses", "otters"), ("platypus", "otter"),
     ("emus", "peacocks"), ("emu", "peacock"), ("orangutans", "langurs"), ("orangutan", "langur"), ("guinea pigs", "turtles"), ("guinea pig", "turtle"), ("hamsters", "parrots"), ("hamster", "parrot"), ("budgies", "parrots"), ("budgie", "parrot"),
     ("durians", "litchis"), ("durian", "litchi"), ("rambutans", "guavas"), ("rambutan", "guava"), ("blueberries", "guavas"), ("blueberry", "guava"), ("kiwis", "guavas"), ("kiwi", "guava"),
     ("laksa", "idli"), ("satay", "dosa"), ("hawker food", "street food"), ("fish soup", "chaat"), ("curry puffs", "samosas"), ("curry puff", "samosa"), ("sausages", "samosas"), ("sausage", "samosa"), ("bagels", "buns"), ("bagel", "bun"),
     ("crisps", "chips"), ("freezies", "kulfis"), ("freezie", "kulfi"), ("icy poles", "kulfis"), ("icy pole", "kulfi"), ("flapjacks", "laddoos"), ("flapjack", "laddoo"), ("lamingtons", "pastries"), ("lamington", "pastry"), ("pavlova", "cake"),
     ("granola bars", "chikki bars"), ("granola bar", "chikki bar"), ("brownies", "barfis"), ("brownie", "barfi"), ("cordial", "rose sharbat"), ("netball", "kho-kho"), ("loonies", "coins"), ("loonie", "coin"), ("canoes", "boats"), ("canoe", "boat"),
     ("raffle tickets", "lucky draw tickets"), ("raffle ticket", "lucky draw ticket"), ("raffle", "lucky draw"), ("castle", "fort"), ("fete", "mela"), ("jumper", "sweater"), ("beech", "neem"), ("birch", "banyan"), ("oak", "mango"), ("airplane", "aeroplane")]
# only in these units
U = {"class-3/fair-share": [("pancakes", "parathas"), ("pancake", "paratha")], "class-4/data-handling": [("ash", "peepal"), ("autumn", "monsoon"), ("roast", "biryani"), ("rugby", "kabaddi")],
     "class-3/whats-in-a-name": [("rugby", "kabaddi")], "class-4/hide-and-seek": [("bbq", "hut"), ("BBQ", "hut"), ("gum tree", "neem tree"), ("rotunda", "gazebo"), ("oval", "field")], "class-7/expressions-using-letter-numbers": [("Ava", "Diya")]}


_C = {}


def table(u):
    """one regular expression for all the whole words of a unit (fast)"""
    if u not in _C:
        d = {}
        for a, b in W + U.get(u, []):
            d[a] = b
            if a[0].islower(): d[a[0].upper() + a[1:]] = b[0].upper() + b[1:]
        _C[u] = d, re.compile(r"(?<![A-Za-z])(%s)(?![A-Za-z])" % "|".join(re.escape(k) for k in sorted(d, key=len, reverse=True)))
    return _C[u]


def conv(t, u):
    if len(t) < 3: return t
    t0 = t
    for a, b in RAW:
        if a in t: t = t.replace(a, b)
    d, rx = table(u); t = rx.sub(lambda m: d[m.group(1)], t)
    if t != t0:
        t = re.sub(r"\b([Aa])n (?=(<b>)?(langur|pangolin|peacock|mango tree|parrot))", r"\1 ", t); t = re.sub(r"\b([Aa]) (?=(<b>)?(egret|otter|idli|aeroplane))", r"\1n ", t)
    return t


def walk(x, u):
    if isinstance(x, str): return conv(x, u)
    if isinstance(x, list): return [walk(y, u) for y in x]
    if isinstance(x, dict): return {k: (y if k in ("slug", "standard_url", "more") else walk(y, u)) for k, y in x.items()}
    return x


if __name__ == "__main__":
    dry = "--dry" in sys.argv; n = 0
    for p in sorted(glob.glob(ROOT + "/content/in/maths/*/*.json")):
        u = p.split("/maths/")[1][:-5]; s0 = open(p, encoding="utf-8").read(); d = json.loads(s0); e = walk(d, u)
        if d.get("more"):
            m = json.loads(gzip.decompress(base64.b64decode(d["more"]))); m2 = walk(m, u)
            if m2 != m: e["more"] = base64.b64encode(gzip.compress(json.dumps(m2, ensure_ascii=False, separators=(",", ":")).encode(), 9, mtime=0)).decode()
        if e == d: continue
        n += 1
        if not dry: open(p, "w", encoding="utf-8").write(json.dumps(e, ensure_ascii=False, indent=1 if s0.startswith("{\n ") else None) + ("\n" if s0.endswith("\n") else ""))
    print("changed", n, "units", "(dry)" if dry else "")
