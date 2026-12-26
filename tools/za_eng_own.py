#!/usr/bin/env python3
"""ZA English: British snow, birds, trees, places and food -> South African ones (run after za_eng.py, then apply_distractors.py). Safe to run again.
usage: za_eng_own.py [--dry]"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nz_eng_own import walk
from in_eng_own import sub, nodup
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ALL = [("zanele pad", "lily pad"), ("foxes", "jackals"), ("fox", "jackal"), ("wellies", "gumboots"), ("robins", "weavers"), ("robin", "weaver"), ("red feathers", "yellow feathers"), ("an oak tree", "a thorn tree"), ("oak tree", "thorn tree"), ("oak", "baobab"), ("an old oak", "an old baobab"), ("an ancient oak", "an ancient baobab"),
       ("old oak", "old baobab"), ("headteachers", "principals"), ("headteacher", "principal"), ("lorry", "truck"), ("jumper", "jersey"), ("crisps", "chips"), ("bacon", "boerewors"), ("bonfire", "braai fire"), ("rang 999", "phoned 112"), ("sledge", "sledge"),
       ("Belfast", "Upington"), ("belfast", "upington"), ("for miles", "for kilometres"), ("on the pier", "on the jetty"), ("Grandad", "Oupa"), ("grandad", "oupa"), ("grandma", "gogo"), ("Grandma", "Gogo"), ("My grandma", "My gogo"), ("my grandma", "my gogo"), ("the pond has frozen over", "the puddle has frozen over"),
       ("Pretoria (the seat of South Africa’s government) has a famous castle", "Pretoria (the seat of South Africa’s government) has a famous lagoon"), ("a famous castle", "many jacaranda trees"), ("a famous lagoon", "many jacaranda trees")]
NAMES = [("Isla", "Lindiwe"), ("Freya", "Nomsa"), ("Amelia", "Ayanda"), ("Oliver", "Bongani"), ("Theo", "Themba"), ("Poppy", "Palesa"), ("Evie", "Zinhle"), ("Alfie", "Dumisani"), ("Ellie", "Refilwe"), ("Olivia", "Nandi"), ("Sophie", "Karabo"), ("George", "Johan"), ("Harry", "Hendrik"), ("Oscar", "Lwazi"), ("Ethan", "Riaan"),
         ("Mr Okafor", "Mr Khumalo"), ("Okafor", "Khumalo"), ("Mr Okoro", "Mr Mokoena"), ("Okoro", "Mokoena"), ("Mr Hughes", "Mr Botha"), ("Hughes", "Botha"), ("Mrs Bright", "Mrs Dlamini"), ("Loch Ness", "Lake Fundudzi")]
RAIN = [("snowed", "rained"), ("snowing", "raining"), ("snow", "rain")]
ROME = [("Ancient Rome", "Mapungubwe"), ("Johannesburg began as a Roman town", "Potters and smiths lived near the hill"), ("Rich Romans lived in big houses called villas", "Many families lived in round houses with clay walls"), ("Some of our roads still follow the Roman routes", "Some paths led to the salt pans"),
        ("The Romans built long, straight roads", "The traders used paths that led to the sea"), ("The Romans built towns with markets and bathhouses", "The town lay round the foot of a steep hill"), ("The Romans ruled a huge empire nearly two thousand years ago", "The kingdom of Mapungubwe grew up about eight hundred years ago"),
        ("Their army was strong and well trained", "Its people came to the land near the Limpopo River"), ("Their roads helped soldiers travel quickly", "These paths helped traders carry gold and ivory"), ("They soon took control of much of the land", "They found good grass for their cattle"),
        ("Children played games with dice and marbles", "Children looked after the goats and played games"), ("People went to the baths to wash and chat", "People wove cloth and made beads"), ("Many towns had walls around them", "Stone walls stood round some parts of it")]
U = {
    "grade-3/direct-speech": [("eight hundred years", "three hundred years")], "grade-5/synonyms-antonyms-and-cohesion": [("1250", "1666")],
    "grade-1/joining-words": RAIN, "grade-1/making-nouns": [("snowman", "watchman"), ("snowflake", "raindrop"), ("snow + man", "watch + man"), ("snow + flake", "rain + drop"), ("snow + ", "rain + ")], "grade-1/noun-phrases": [("furry bear", "furry meerkat"), ("the bear", "the meerkat"), ("bear", "meerkat")],
    "grade-1/statements-questions-exclamations-and-commands": [("What a lot of snow", "What a lot of rain")],
    "grade-r/capital-letters-and-full-stops": [("The snow is cold", "The ice is cold"), ("the snow is cold", "the ice is cold")], "grade-r/question-marks-and-exclamation-marks": [("The snow is cold", "The ice is cold"), ("it is snowing", "it is raining")],
    "grade-r/joining-with-and": [("snowman", "scarecrow")], "grade-r/putting-sentences-in-order": [("It started to snow", "It started to rain"), ("We put on our hats and gloves", "We put on our raincoats and gumboots"), ("We built a snowman", "We jumped in the puddles"), ("We went in to get warm", "We went in to get dry")],
    "grade-r/capital-letters-for-names-and-i": [("zanele and Sam", "zanele and Sam")],
    "grade-2/adverbs-and-prepositions-for-time-and-cause": [("The roads were icy", "The roads were flooded"), ("the roads were icy", "the roads were flooded"), ("a snowman after the snow stopped", "a sandcastle after the wind dropped"), ("snowman", "sandcastle"), ("the snow", "the rain")] + RAIN,
    "grade-2/paragraphs-headings-and-subheadings": ROME, "grade-2/word-families": [],
    "grade-3/fronted-adverbials-and-commas": [("snow covered the village", "mist covered the village"), ("night snow", "night mist"), ("night, snow", "night, mist"), ("the, night snow", "the, night mist")],
    "grade-3/expanded-noun-phrases": [("the crooked chimney on the cottage roof", "the crooked aerial on the shack roof"), ("chimney", "aerial")],
    "grade-3/standard-english-verb-forms": [("The pond has", "The puddle has")],
    "grade-4/fronted-adverbials": [("Each winter the pond freezes over", "Each spring the desert fills with flowers"), ("the pond freezes over", "the desert fills with flowers"), ("pond freezes over", "desert fills with flowers"), ("Each winter", "Each spring"), ("Each, winter", "Each, spring")],
    "grade-4/relative-clauses": [("freezes in winter", "dries up in winter"), ("ducks", "flamingos"), ("that we visited had a moat", "that we visited had thick walls"), ("The castle we visited had a moat", "The castle we visited had thick walls"), ("a moat", "thick walls"), ("the summer when it snowed", "the summer when it hailed"), ("it snowed in Johannesburg", "it hailed in Johannesburg")],
    "grade-4/brackets-dashes-and-commas": [("Loch Ness", "Lake Fundudzi"), ("a deep Scottish lake", "a sacred lake in Venda"), ("Deep Scottish lake", "Sacred lake in Venda"), ("famous for its monster", "guarded by a python in the legend"), ("A deep Scottish lake", "A sacred lake in Venda")],
    "grade-4/modal-verbs-and-possibility": [("snow at the weekend", "rain at the weekend")],
    "grade-5/parenthesis-and-commas": [("The Eden Project", "Addo Elephant Park"), ("two giant domes", "hundreds of elephants"), ("The castle (built", "The Castle (built"), ("1250", "1666"), ("a wolf howled", "a hyena called"), ("wolf howled", "hyena called"), ("a, wolf howled", "a, hyena called")],
    "grade-5/colons-semi-colons-and-dashes": [("The river was frozen", "The river was dry"), ("the children skated", "the children played soccer"), ("children skated", "children played soccer"), ("frozen", "dry")], "grade-5/modal-verbs-and-adverbs-of-possibility": RAIN, "grade-5/subject-and-object": [("The snow covered", "The mist covered"), ("The snow", "The mist"), ("the snow", "the mist")],
    "grade-5/the-subjunctive-and-formal-language": [("the snow’s mad", "the storm’s mad"), ("snow", "storm")],
    "grade-6/figurative-language": [("starving wolf", "starving hyena")], "grade-6/simple-compound-and-complex-sentences": [("The jackal crossed the frozen river", "The jackal crossed the dry river"), ("the frozen river", "the dry river"), ("1280", "1666")],
    "grade-6/purpose-and-text-types": [("in autumn", "in autumn")], "grade-7/sentence-functions": [("It snowed heavily in January", "It rained heavily in January"), ("by the Romans", "by the miners")],
    "grade-9/connotations": [("snow", "beach")], "grade-9/sensory-description": [], "grade-10/proofreading-and-accuracy": [], "grade-10/nineteenth-century-vocabulary": [],
    "grade-11/sentence-variety-and-syntax": [("Across the frozen lake", "Across the silent lake"), ("the snow", "the rain")], "grade-11/commonly-confused-words": [("a snow day", "a day off")], "grade-12/academic-vocabulary": [("A snowstorm in May", "A snowstorm in Durban")],
    "grade-12/satire-and-irony": [("a little snow", "a little water")], "grade-11/hyperbole-paradox-and-understatement": [("a little snow", "a little water"), ("a huge amount of snow", "a huge amount of water")],
}
KEEP = {"grade-1/spelling-patterns", "grade-3/spelling-patterns", "grade-4/silent-letters", "grade-1/homophones", "grade-r/plurals-s-and-es", "grade-r/ff-ll-ss-zz-and-ck"}
HS = [("one food truck downtown", "one food stall in town"), ("potholes downtown", "potholes in town"), ("stadium is downtown", "stadium is in town"), ("by ten cents", "by two rand"), ("movies", "films"), ("movie", "film"), ("a stoplight", "a robot"), ("one stoplight", "one robot"), ("apartment", "flat"), ("cafeteria", "tuckshop"),
      ("vacation", "holiday"), ("frosting", "icing"), ("Mom", "Mum"), ("After the blizzard buried the cars", "After the storm flooded the street"), ("Kenji", "Kabelo"), ("Imani", "Itumeleng"), ("Rosa", "Rethabile"), ("Nora", "Nthabiseng"), ("Ms. Park", "Ms Pillay"), ("Ms. Rivera", "Ms Radebe"), ("city council", "town council"), ("In states with mail voting", "In countries with mail voting"), ("in states with mail voting", "in countries with mail voting")]
ER = {"sad": ("Kagiso is ___ than his sister today", "It was the ___ day of all"), "big": ("An elephant is ___ than a buffalo", "This is the ___ pumpkin of all"), "funny": ("My joke is ___ than your joke", "Thabo tells the ___ jokes of all"), "safe": ("The pavement is ___ than the road", "This is the ___ place to cross"),
      "busy": ("The taxi rank is ___ than the park", "Friday is our ___ day of all"), "late": ("Today the taxi is ___ than yesterday", "This is the ___ taxi of all"), "long": ("A train is ___ than a taxi", "This is the ___ river of all"), "fat": ("This pumpkin is ___ than that one", "This is the ___ hippo of all"),
      "wet": ("Durban is ___ than Upington", "This is the ___ month of all"), "thin": ("A thread is ___ than a rope", "This is the ___ book of all"), "cold": ("Sutherland is ___ than Durban", "July is the ___ month of all"), "easy": ("This sum is ___ than that one", "This is the ___ sum of all"),
      "loud": ("A vuvuzela is ___ than a flute", "This is the ___ drum of all"), "noisy": ("The playground is ___ than the library", "This is the ___ class of all"), "hot": ("Upington is ___ than Cape Town", "This is the ___ day of all"), "wide": ("The river is ___ than the road", "This is the ___ door of all"),
      "fast": ("A cheetah is ___ than a lion", "She is the ___ runner of all"), "nice": ("A mango is ___ than a lemon", "This is the ___ cake of all"), "happy": ("Zara is ___ than she was yesterday", "Today is the ___ day of all"), "quick": ("A taxi is ___ than a donkey cart", "This is the ___ way of all"),
      "tall": ("A giraffe is ___ than a zebra", "Sipho is the ___ boy of all"), "small": ("A mouse is ___ than a rat", "This is the ___ egg of all"), "strong": ("An ox is ___ than a goat", "He is the ___ man of all")}


def er(d):
    for s in d["sets"]:
        for i in s["items"]:
            m = re.search(r"\((\w+)\)", re.sub(r"<[^>]+>", "", i["q"]))
            if m and m.group(1) in ER:
                a, b = ER[m.group(1)]; i["q"] = i["q"].replace("The tree is ___ than the house", a).replace("This is the ___ of all", b)


def conv(t, u):
    for a, b in U.get(u, []) + (HS if u[:8] in ("grade-11", "grade-12") else []) + ([] if u in KEEP else ALL) + NAMES: t = sub(t, a, b)
    return t


def main():
    n = 0; dry = "--dry" in sys.argv
    for p in sorted(glob.glob(ROOT + "/content/za/english/*/*.json")):
        u = p.split("/za/english/")[1][:-5]; raw = open(p, encoding="utf-8").read(); d = json.loads(raw)
        e = walk(d, lambda t: conv(t, u))
        if u == "grade-1/er-and-est": er(e)
        nodup(e)
        if e == d: continue
        for s in e["sets"]:
            for i in s["items"]:
                if len(set(i["c"])) < 4: print("DUP", u, i["q"], i["c"])
        n += 1
        if dry: continue
        ind = 1 if raw.startswith("{\n \"") else (2 if raw.startswith("{\n  ") else None)
        out = json.dumps(e, ensure_ascii=False, indent=ind) if ind else json.dumps(e, ensure_ascii=False, separators=(",", ":") if '","' in raw[:300] else None)
        open(p, "w", encoding="utf-8").write(out + ("\n" if raw.endswith("\n") else ""))
    print("changed", n)


if __name__ == "__main__": main()
