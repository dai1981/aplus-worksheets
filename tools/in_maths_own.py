#!/usr/bin/env python3
"""IN Maths: animals, food, sports, places and names of other countries -> Indian ones, also in the extra questions ("more").
Run after the generators (gen_in_maths_*.py, more_build.py), then apply_distractors.py. Safe to run again.
usage: in_maths_own.py [--dry]"""
import base64, glob, gzip, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# plain text, first match first (longer before shorter)
RAW = [
       # Class 5: words of written division and multiplication as in Indian schools
       ("Use short division to work out", "Divide step by step:"), ("Use short division.", "Divide step by step."), (" uses short division for ", " works out "), ("Did not add an exchanged digit", "Did not add a carried digit"), ("exchanged digit", "carried digit"),
       # Class 4: repair "piece" (an older rule made "cakece"), school life and events
       ("Never Eat Shredded Wheat: N, E, S, W clockwise.", "Going clockwise from the top: N, E, S, W. The sun rises in the east."), ("have school dinners", "eat the midday meal at school"),
       ("In the Multiplication Tables Check there are 25 questions.", "In a tables quiz there are 25 questions."), ("on a camping holiday around India", "on a road trip around India"), ("at the seaside", "by the sea"), ("The journey to the seaside is", "The journey to Puri beach is"),
       ("hot chocolate", "chai"), ("flying fox", "zip line"), ("for the school cake sale", "for the school mela"), ("A hockey arena has", "A stadium has"), ("A farm stand has", "A fruit stall has"), ("118 campers go on an overnight trip. Each cabin sleeps 8 campers. How many cabins", "118 scouts go on an overnight camp. Each tent sleeps 8 scouts. How many tents"),
       ("Grandma bakes 7 loaves of bread", "Nani makes 7 slabs of chikki"), ("How many loaves does each family", "How many slabs does each family"), ("At a football game, 52,786", "At a cricket match, 52,786"), ("A theater has", "A theatre has"), ("A yield sign", "A GIVE WAY sign"), ("beach towel", "cotton towel"), ("hexagon pattern block", "hexagon tile"),
       ("a charity shop", "a library for all"), ("A garden centre had", "A plant nursery had"), ("A secondary school had", "A senior school had"), ("In July, 247 students left. In September, 315 new", "In March, 247 students left. In April, 315 new"), ("a TV program", "a TV programme"), ("A TV program ", "A TV programme "), ("How long is the trip?", "How long is the journey?"),
       ("in March 2,027", "in March 2027"), ("2,028 is a leap year", "2028 is a leap year"), ("February 2,028", "February 2028"), ("pencil crayons", "coloured pencils"), ("A hockey game has 3 periods of the same length. Rehan watches 2 periods. What fraction of the game", "A kabaddi training has 3 parts of the same length. Rehan watches 2 parts. What fraction of the training"),
       ("in a sponsored swim", "in swimming practice"), ("Chips come in multipacks of 6", "Chips come in big packs of 6"), ("buys 9 multipacks", "buys 9 big packs"), ("A school books 4 coaches with", "A school books 4 buses with"), ("30 crackers are shared", "30 biscuits are shared"), ("How many crackers are in each", "How many biscuits are in each"), ("block of cheese", "block of paneer"), ("tub of yoghurt", "tub of dahi"), ("potting mix", "garden soil"), ("The food stall cooks", "The food stall is open"),
       # Class 3-5 leftovers (events, buses, islands, winter things)
       ("On a trip in BC, the Singh family", "On a trip to Rajasthan, the Singh family"), ("A school zone sign in BC", "A school name board"),
       ("<b>BC Day</b> is a holiday", "<b>Tree Planting Day</b> at our school is"), ("the date of BC Day", "the date of Tree Planting Day"), ("So BC Day", "So Tree Planting Day"), ("in 2,027?", "in 2027?"),
       ("A ferry stopped at Salt Spring Island", "A ferry stopped at Neil Island"), ("A ferry to the Gulf Islands", "A ferry to the Andaman islands"), ("Science World", "the Science Centre"), ("in the Lower Mainland", "in Kolkata"),
       ("Shells found at East Coast Park", "Shells found on Puri beach"), ("Retail Park", "Bus Stand"), ("from the High Street", "from the Main Bazaar"), ("to the High Street", "to the Main Bazaar"), ("at the High Street", "at the Main Bazaar"), ("High Street", "Main Bazaar"), ("Market Square", "Clock Tower"), ("from Clock Tower", "from the Clock Tower"), ("to Clock Tower", "to the Clock Tower"),
       ("swimming carnival", "swimming meet"), ("athletics carnival", "athletics meet"), ("sports carnival", "sports meet"), ("on an excursion", "on a picnic"), ("school excursion", "school picnic"),
       ("ice blocks", "kulfis"), ("Ice blocks", "Kulfis"), ("ice block", "kulfi"), ("How much water is in the rain barrel", "How much water is in the water drum"), ("a rain barrel", "a big water drum"), ("A rain barrel", "A big water drum"),
       ("skate park", "play area"), ("Taking out the skates", "Taking out the shoes"), ("hockey rink", "hockey field"), ("because the rink is", "because the field is"), ("is about 60 m long", "is about 90 m long"), ("An ice rink tank", "A water tank"), ("around the rink", "around the field"), ("Zoya skates", "Zoya runs"),
       ("A school has 144 skates.", "A school has 144 sports shoes."), ("his skates", "his kneepads"), ("her skates", "her kneepads"), ("the skates", "the kneepads"), ("the skateboard ramp", "the cycle ramp"), ("A skateboard ramp", "A cycle ramp"),
       ("A pie takes", "A cake takes"), ("The pie", "The cake"), ("the pie", "the cake"), ("A pancake recipe", "A kheer recipe"), ("makes pancakes for", "makes kheer for"), (",224 pies", ",224 puffs"),
       ("school chooks", "school hens"), ("the mass of a mitten", "the mass of a glove"), ("A mitten", "A glove"), ("than in the rainy season", "than in the monsoon"), ("than in autumn", "than in the monsoon"), ("Source: rink snack bar records", "Source: the stall’s record book"), ("A grapes is not", "Grapes are not"),
       ("favourite australian animal", "favourite indian animal"), ("in year ", "in class "), ("by year ", "by class "), ("grade 4 students", "class 4 students"), ("grade 5 classes", "class 5 classes"), ("An AFL team has 18 players on the field", "A cricket squad has 18 players"), ("Each ringette team has 6 players on the ice", "Each volleyball team has 6 players on the court"),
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
U = {"class-5/the-dairy-farm": [("exchange", "carry"), ("exchanged", "carried"), ("exchanges", "carries"), ("exchanging", "carrying")], "class-5/data-through-pictures": [("autumn", "monsoon"), ("spring", "winter"), ("Nicer", "Dry")], "class-3/fair-share": [("pancakes", "parathas"), ("pancake", "paratha")], "class-4/data-handling": [("ash", "peepal"), ("autumn", "monsoon"), ("roast", "biryani"), ("rugby", "kabaddi")],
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
    t = t.replace("cakece", "piece").replace("farm silo", "grain store")
    if u == "class-4/hide-and-seek":
        t = re.sub(r">skate(</text><text[^>]*>)park<", r">play\1area<", t.replace(">gum</text>", ">neem</text>"))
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
