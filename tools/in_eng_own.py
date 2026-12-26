#!/usr/bin/env python3
"""IN English: British birds, trees, food, money, months and names -> Indian ones (run after in_eng.py and in_core.py, then apply_distractors.py).
usage: in_eng_own.py [--dry]"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nz_eng_own import walk
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ALL = [("fluffy ginger arjun", "fluffy ginger tomcat"), ("wellies", "gumboots"), ("In the box there was", "In my story there was"), ("robins", "mynahs"), ("robin", "mynah"), ("an oak tree", "a banyan tree"), ("oak tree", "banyan tree"), ("an old oak", "an old banyan"), ("an ancient oak", "an ancient banyan"), ("an oak", "a banyan"),
       ("old oak", "old banyan"), ("headteachers", "principals"), ("headteacher", "principal"), ("barn", "cowshed"), ("jumper", "sweater"), ("crisps", "chips"), ("scones", "cookies"),
       ("70 miles per hour", "110 kilometres per hour"), ("miles", "kilometres"), ("a mile", "a kilometre"), ("Christmas", "Diwali"), ("bacon", "dosa"), ("sausages", "rotis"), 
       ("a church bell", "a temple bell"), ("at the church", "at the post office"), ("the church", "the temple"), ("twelve pounds", "two hundred rupees"), ("two pounds", "twenty rupees"), ("Grandad", "Grandpa"),
       ("this summer", "this weekend"), ("In autumn", "In October"), ("a snow day", "a rain holiday"), ("princess", "princess")]
NAMES = [("Isla", "Anika"), ("Freya", "Kavya"), ("Amelia", "Nandini"), ("Oliver", "Kabir"), ("Theo", "Farhan"), ("Poppy", "Sanya"), ("Harry", "Imran"), ("Evie", "Tara"), ("George", "Joseph"), ("Oscar", "Nikhil"),
         ("Okafor", "Iyer"), ("Okoro", "Das"), ("Hughes", "Fernandes"), ("Leah", "Lakshmi"), ("Sam", "Sahil"), ("Noah", "Neel"), ("Emma", "Ira"), ("Mrs Bright", "Mrs Rao"), ("Mr Brown", "Mr Bose"), ("Miss Green", "Miss Gill"), ("Mr Grey", "Mr Reddy"), ("Mrs Lee", "Mrs Nair"), ("Mr Lee", "Mr Nair")]
RAIN = [("snowed", "rained"), ("snow", "rain")]
U = {
    "class-2/quotation-marks": [("I can swim a length", "I can swim across the pool"), ("I can swim a length.", "I can swim across the pool.")],
    "class-1/joining-words": RAIN, "class-1/noun-phrases": [("scarf", "shawl")], "class-1/making-nouns": [("snowman", "watchman"), ("snowflake", "raindrop"), ("snow + man", "watch + man"), ("snow + flake", "rain + drop"), ("Nouns with -er", "More nouns with -ness and -er")],
    "class-1/statements-questions-exclamations-and-commands": [("Snow is cold", "Ice is cold"), ("Hang up your coat", "Hang up your bag")],
    "class-2/adverbs-and-prepositions-for-time-and-cause": [("The roads were icy", "The roads were flooded"), ("the roads were icy", "the roads were flooded"), ("snowman after school", "sandcastle after lunch"), ("a snowman", "a sandcastle"), ("the snow", "the fog"), ("it snowed", "it rained")],
    "class-2/paragraphs-headings-and-subheadings": [("Ancient Rome", "The Harappans"), ("Mumbai began as a Roman town", "Dholavira was one of these towns"), ("Rich Romans lived in big houses called villas", "Many houses were built round an open yard"),
        ("Some of our roads still follow the Roman routes", "The main streets ran from north to south"), ("The Romans built long, straight roads", "The Harappans built wide, straight streets"), ("The Romans built towns with markets and bathhouses", "The Harappans built towns with wells and drains"),
        ("The Romans ruled a huge empire nearly two thousand years ago", "The Harappans came to the Indus valley over four thousand years ago"), ("Their army was strong and well trained", "They found good soil near the river"), ("Their roads helped soldiers travel quickly", "Carts pulled by oxen rolled along them"),
        ("They soon took control of much of the land", "They grew wheat, barley and cotton"), ("Children played games with dice and marbles", "Children played with toy carts made of clay"), ("People went to the baths to wash and chat", "People used stone weights to measure goods"), ("Arriving", "Settling down")],
    "class-3/expanded-noun-phrases": [("the crooked chimney on the cottage roof", "the crooked antenna on the hut roof"), ("the cottage roof", "the hut roof"), ("chimney", "antenna"), ("cottage", "hut"), ("a cold winter morning in December", "a foggy winter morning in Delhi")],
    "class-3/fronted-adverbials-and-commas": [("snow covered the village", "fog covered the village")],
    "class-4/relative-clauses": [("Spring is the season", "Winter is the season")],
    "class-5/modal-verbs-and-adverbs-of-possibility": RAIN, "class-5/parenthesis-and-commas": [("The Eden Project, in Kerala, has two giant domes", "The Gol Gumbaz, in Karnataka, has one giant dome"), ("The Eden Project, in Kerala has two giant domes", "The Gol Gumbaz, in Karnataka has one giant dome"), ("The Eden Project in, Kerala, has two giant domes", "The Gol Gumbaz in, Karnataka, has one giant dome"), ("The Eden Project, in Kerala has, two giant domes", "The Gol Gumbaz, in Karnataka has, one giant dome"), ("The Eden Project", "The Gol Gumbaz")] + RAIN, "class-5/apostrophes": RAIN, "class-5/subject-and-object": [("The snow covered", "The fog covered"), ("the snow", "the fog"), ("the snow covered", "the fog covered")],
    "class-5/the-subjunctive-and-formal-language": [("cos of the snow", "cos of the fog"), ("because of the snow", "because of the fog"), ("the snow", "the fog"), ("owing to the snow", "owing to the fog"), ("due to snow", "due to fog")],
    "class-7/sentence-functions": RAIN, "class-7/tone-and-mood": [], "class-10/comparing-writers": [("loves winter, ___ Writer B hates the cold", "loves the monsoon, ___ Writer B hates the mud")],
    "class-11/noun-relative-and-adverbial-clauses": [("icy", "flooded")], "class-12/commonly-confused-words": [], "class-12/academic-vocabulary": [("A snowstorm in May", "A hailstorm in Chennai"), ("Hail in Chennai", "A hailstorm in Chennai")],
}
KEEP = {"class-1/spelling-patterns", "class-3/spelling-patterns", "class-4/silent-letters", "class-1/homophones"}


# Class 11-12: words left over from the US units
HS = [("one food truck downtown", "one food cart in the market"), ("potholes downtown", "potholes in the market"), ("stadium is downtown", "stadium is by the river"), ("by ten cents", "by two rupees"), ("quarterback", "cricketer"),
      ("The senate voted", "The House voted"), ("senator", "minister"), ("senators", "ministers"), ("movies", "films"), ("movie", "film"), ("a stoplight", "a traffic light"), ("one stoplight", "one traffic light"), ("cold apartment", "cold room"),
      ("her car and her apartment", "her car and her flat"), ("parking lots", "car parks"), ("parking lot", "car park"), ("Call 911", "Call 112"), ("cafeteria", "canteen"), ("high school student", "senior secondary student"), ("a high school", "a school"),
      ("teens", "teenagers"), ("closet", "cupboard"), ("pop quiz", "surprise test"), ("vacation", "holiday"), ("free candy", "free sweets"), ("city council", "municipal council"), ("1863", "1857"), ("up the canyon", "up the hillside"), ("Mom", "Mum"),
      ("After the blizzard buried the cars", "After the rain flooded the whole street"), ("Looks like a little snow", "Looks like a little water"), ("a huge amount of snow", "a huge amount of water"), ("to see the snow", "to see the rain"), ("stared at the snow", "stared at the rain"),
      ("the frozen lake", "the silent lake"), ("Kenji", "Kabir"), ("Imani", "Ishita"), ("Rosa", "Roshni"), ("Nora", "Noor"), ("Kim", "Rao"), ("Ms. Park", "Ms Pillai"), ("Ms. Rivera", "Ms Rawat"), ("Mr. Rao", "Mr Rao"), ("Mr. Kim", "Mr Rao")]


def sub(t, a, b):
    t = re.sub(r"(?<![\w’'-])%s(?![\w-])" % re.escape(a), b, t)
    if a[0].islower():
        t = re.sub(r"(?<![\w’'-])%s(?![\w-])" % re.escape(a[0].upper() + a[1:]), b[0].upper() + b[1:], t)
    return t


# class-1/er-and-est: "The tree is later than the house" -> a sentence that makes sense for each word
ER = {"sad": ("Meera is ___ than her sister today", "sad day"), "big": ("An elephant is ___ than a cow", "This is the ___ mango in the basket"), "funny": ("My joke is ___ than your joke", "Rohan tells the ___ jokes of all"),
      "safe": ("The footpath is ___ than the road", "This is the ___ place to cross"), "busy": ("The market is ___ than the park", "Diwali is our ___ week of all"), "late": ("Today the bus is ___ than yesterday", "This is the ___ bus of all"),
      "tiny": ("An ant is ___ than a bee", "This is the ___ shell of all"), "long": ("A train is ___ than a bus", "This is the ___ ribbon of all"), "fat": ("This pumpkin is ___ than that one", "This is the ___ pumpkin of all"),
      "wet": ("July is ___ than January in Mumbai", "This is the ___ month of all"), "thin": ("A thread is ___ than a rope", "This is the ___ book of all"), "cold": ("Shimla is ___ than Chennai", "January is the ___ month here"),
      "easy": ("This puzzle is ___ than that one", "This is the ___ sum of all"), "loud": ("A drum is ___ than a flute", "This is the ___ bell of all"), "fast": ("A horse is ___ than a donkey", "The cheetah is the ___ of all"),
      "noisy": ("Crows are ___ than sparrows", "This is the ___ street of all"), "tall": ("The palm tree is ___ than the hut", "This is the ___ palm tree of all"), "quick": ("The metro is ___ than the bus", "This is the ___ way to school"),
      "nice": ("This song is ___ than that one", "This is the ___ story of all"), "happy": ("The puppy is ___ than the cat", "It was the ___ day of all"), "strong": ("A bull is ___ than a goat", "Bheem was the ___ of all"),
      "hot": ("May is ___ than January", "This is the ___ day of all")}


SPARE = ["The moon at noon looms over the dunes.", "The rain in May falls on the plain.", "She sells saris by the seashore."]


def nodup(d):
    for s in d["sets"]:
        for i in s["items"]:
            for n, c in enumerate(i["c"]):
                if n != i["a"] and c in i["c"][:n] + i["c"][n + 1:]:
                    i["c"][n] = next(x for x in SPARE if x not in i["c"])


def er(d):
    for s in d["sets"]:
        for i in s["items"]:
            m = re.search(r"\((\w+)\)", re.sub(r"<[^>]+>", "", i["q"]))
            if m and m.group(1) in ER:
                a, b = ER[m.group(1)]
                i["q"] = i["q"].replace("The tree is ___ than the house", a).replace("This is the ___ of all", b)


def conv(t, u):
    for a, b in U.get(u, []) + (HS if u[:8] in ("class-11", "class-12") else []) + ([] if u in KEEP else ALL) + NAMES: t = sub(t, a, b)
    return t


def main():
    n = 0; dry = "--dry" in sys.argv
    for p in sorted(glob.glob(ROOT + "/content/in/english/*/*.json")):
        u = p.split("/in/english/")[1][:-5]; raw = open(p, encoding="utf-8").read(); d = json.loads(raw)
        e = walk(d, lambda t: conv(t, u))
        if u == "class-1/er-and-est": er(e)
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
