#!/usr/bin/env python3
"""SG English: British / American weather, animals, money and names -> Singapore ones (run after sg_eng.py and sg_gp.py, then apply_distractors.py).
usage: sg_eng_own.py [--dry]"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nz_eng_own import walk
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# every unit (whole words, also with a capital)
ALL = [("foxes", "monkeys"), ("fox", "monkey"), ("bushy tail", "long tail"), ("robin", "sunbird"), ("headteacher", "principal"), ("barn", "shed"),
       ("an oak tree", "a rain tree"), ("an oak", "a rain tree"), ("oak tree", "rain tree"), ("the old oak", "the old rain tree"), ("an old oak", "an old rain tree"), ("an ancient oak", "an ancient rain tree"),
       ("70 miles per hour", "100 kilometres per hour"), ("miles", "kilometres"), ("pounds", "dollars"), ("this summer", "this weekend"), ("last spring", "last year"), ("this spring", "this year"),
       ("Grandad", "Grandpa"), ("Bring a jumper", "Bring a jacket"), ("your jumper", "your sweater"), ("jumper", "sweater")]
NAMES = [("Freya", "Devi"), ("Isla", "Siti"), ("Amelia", "Meera"), ("Oliver", "Wei"), ("Theo", "Haziq"), ("Poppy", "Nadia"), ("Harry", "Farid"), ("Evie", "Aisyah"), ("George", "Hafiz"), ("Ruby", "Priya"), ("Oscar", "Ravi"),
         ("Okafor", "Rahman"), ("Okoro", "Lim"), ("Hughes", "Tan"), ("Leah", "Hana")]
KEEP = {"primary-1/spelling-patterns", "primary-3/spelling-patterns"}
RAIN = [("snowed", "rained"), ("snow", "rain")]
JUNE = [("summer", "June")]
U = {
    "primary-1/joining-words": RAIN, "primary-1/statements-questions-exclamations-and-commands": [("Snow is cold", "Rain is wet")] + RAIN,
    "primary-1/commas-in-lists": [("scarf", "raincoat"), ("gloves", "boots")], "primary-1/noun-phrases": [("scarf", "towel")],
    "primary-2/adverbs-and-prepositions-for-time-and-cause": [("cancelled because of the snow", "cancelled because of the haze"), ("cancelled ___ the snow", "cancelled ___ the haze"), ("It snowed all night", "It poured all night"),
        ("snowman after the snow stopped", "sandcastle after the rain stopped"), ("snowman", "sandcastle"), ("icy", "flooded")] + RAIN,
    "primary-3/expanded-noun-phrases": [("oak", "rain"), ("December", "Tokyo"), ("radiator", "doorway"), ("chimney", "antenna"), ("cottage", "kampong")],
    "primary-3/fronted-adverbials-and-commas": [("snow", "mist")] + JUNE,
    "primary-3/pronouns-and-nouns-for-cohesion": [("live in Bukit Timah Nature Reserve", "live in Kampong Lorong Buangkok"), ("keep sheep on a small farm", "keep hens in a small yard")],
    "primary-4/fronted-adverbials": [("each winter", "each December"), ("freezes over", "fills up")] + JUNE,
    "primary-4/modal-verbs-and-possibility": RAIN,
    "primary-4/relative-clauses": [("the summer when it snowed in Melbourne", "the holiday when it snowed in Tokyo"), ("the summer", "the holiday"), ("Melbourne", "Tokyo"), ("sheep", "goats"), ("lambs", "lambs"), ("freezes in winter", "sparkles at night"),
        ("popular with ducks", "popular with joggers"), ("Winter is the time", "Night is the time")],
    "primary-5/apostrophes": RAIN, "primary-5/modal-verbs-and-adverbs-of-possibility": RAIN,
    "primary-5/colons-semi-colons-and-dashes": [("fly south in winter", "fly north in March")],
    "primary-5/parenthesis-and-commas": RAIN + JUNE, "primary-5/subject-and-object": [("snow", "mist")], "primary-5/the-subjunctive-and-formal-language": [("snow", "haze"), ("coat", "badge")],
    "primary-5/word-classes": [("oak", "rain tree")],
    "secondary-1/sentence-functions": RAIN, "secondary-1/tone-and-mood": RAIN, "secondary-3/narrative-structure": [("a farm in winter", "a fishing village in the monsoon")],
    "secondary-3/connotations": [("snow", "sand"), ("all summer", "all June")], "secondary-4/writers-attitude-and-tone": [("the long winter nights", "the long nights")],
    "secondary-4/comparing-writers": [("loves winter, but Writer B hates the cold", "loves the city, but Writer B hates the noise")],
    "jc-1/hyphenation": [("story", "storey"), ("stories", "storeys"), ("twostory", "twostorey")], "jc-1/sentence-variety-and-syntax": RAIN, "jc-1/hyperbole-paradox-and-understatement": RAIN, "jc-1/commonly-confused-words": [("a snow day", "a day off")], "jc-2/academic-vocabulary": [("A snowstorm in May", "A dry December")],
}
# JC: the American school, state and shop words of the senior units
JC = [("one-story", "one-storey"), ("eight-story", "eight-storey"), ("two-story", "two-storey"), ("six-story", "six-storey"), ("four-story", "four-storey"), ("eleven-story", "eleven-storey"), ("synthesize", "synthesise"), ("italicized", "italicised"), ("satirized", "satirised"),
      ("How did the space race begin?", "How did Singapore become independent in 1965?"), ("the space race", "Singapore’s independence"), ("The space race", "Singapore’s independence"),
      ("-grade students", "-placed teams"), ("-grade teachers", "-generation farmers"), ("ten- and twenty-dollar bills", "ten- and fifty-dollar notes"), ("ten-and-twenty-dollar bills", "ten-and-fifty-dollar notes"), ("ten and twenty-dollar bills", "ten and fifty-dollar notes"),
      ("ten-, and twenty-dollar bills", "ten-, and fifty-dollar notes"), ("-dollar bills", "-dollar notes"), ("her apartment", "her flat"), ("apartments", "flats"), ("an apartment", "a flat"), ("apartment", "flat"), ("a closet", "a wardrobe"), ("Her closet", "Her wardrobe"), ("her closet", "her wardrobe"),
      ("a favor", "a favour"), ("cafeteria", "canteen"), ("any city in the state", "any town in the region"), ("The movie", "The film"), ("the movie", "the film"), ("superhero movie", "superhero film"), ("The state should", "The government should"), ("The state can", "The government can"),
      ("in every building", "in every school"), ("A state agency", "A government agency"), ("the state transportation department", "the transport authority"), ("state unemployment", "youth unemployment"), ("Main Street", "Canal Road"),
      ("transportation", "transport"), ("a license", "a licence"), ("college costs", "university costs"), ("College is a big decision", "University is a big decision"), ("for college and careers", "for study and work"),
      ("the college and career readiness level", "the pre-university level"), ("Audits in states with mail voting", "Audits in countries with online voting"), ("States with mail voting", "Countries with online voting"), ("Voting should be allowed by mail for all citizens", "Voting should be allowed online for all citizens"), ("mail voting", "online voting"),
      ("Every high school student", "Every senior student"), ("Homework in middle school", "Homework in lower secondary"), ("middle school", "lower secondary school"), ("a state survey", "a national survey"), ("vacation", "holiday"), ("another pop quiz", "another surprise test"), ("frosting", "icing"), ("ten degrees hotter", "four degrees hotter")]


def sub(t, a, b):
    t = re.sub(r"(?<![A-Za-z])%s(?![A-Za-z])" % re.escape(a), b, t)
    if a[0].islower(): t = re.sub(r"(?<![A-Za-z])%s(?![A-Za-z])" % re.escape(a[0].upper() + a[1:]), b[0].upper() + b[1:], t)
    return t


def conv(t, u):
    if u.startswith("jc-"):
        for a, b in JC: t = t.replace(a, b)
    for a, b in U.get(u, []) + ([] if u in KEEP else ALL) + NAMES: t = sub(t, a, b)
    return re.sub(r"The Eden Project(.*?)Malaysia", r"Gardens by the Bay\1Singapore", t)


def main():
    n = 0; dry = "--dry" in sys.argv
    for p in sorted(glob.glob(ROOT + "/content/sg/english/*/*.json")):
        u = p.split("/sg/english/")[1][:-5]; raw = open(p, encoding="utf-8").read(); d = json.loads(raw)
        e = walk(d, lambda t: conv(t, u))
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
