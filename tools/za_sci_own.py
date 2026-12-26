#!/usr/bin/env python3
"""ZA Science: animals, plants and words from other countries -> South African ones (run after the gen_za_science_* scripts, then apply_distractors.py). Safe to run again. --dry shows the changes."""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# whole phrases first, then single words; only text between tags and aria-labels is changed
R = [("How did the rock of the Organ Pipes in Victoria form?", "How did the rock at the top of the Drakensberg form?"), ("from lava that cooled slowly and cracked into columns", "from lava that flowed out and cooled, layer upon layer"), ("The Organ Pipes in Victoria is basalt (igneous).", "The top of the Drakensberg is basalt (igneous)."), ("What kind of rock is the Organ Pipes in Victoria made of?", "What kind of rock is the top of the Drakensberg made of?"), ("It formed from lava that cooled slowly and cracked into columns.", "It formed from lava that flowed out and cooled, layer upon layer."), ("Which process mainly formed the Twelve Apostles in Victoria?", "Which process mainly formed Hole in the Wall near Coffee Bay?"), ("Waves eroded the limestone cliffs, leaving stacks of rock.", "Waves wore away the softer rock below and broke right through the cliff."), ("prairie dogs", "ground squirrels"), ("Prairie dogs", "Ground squirrels"), ("prairie dog", "ground squirrel"), ("Prairie dog", "Ground squirrel"),
     ("Tasmanian devils have very low genetic diversity. Why has this made devil facial tumour disease worse?", "Cheetahs have very low genetic diversity. Why can doctors graft skin between two cheetahs that are not related?"),
     ("the disease is caused by a virus that only attacks devils with very high genetic diversity", "because cheetahs have no immune system at all, like other big cats"), ("the disease is caused by a mutation in the climate", "because the skin mutates to fit"), ("low diversity makes them grow too fast", "because they heal too fast"),
     ("their immune systems do not recognise tumour cells from other devils as foreign", "because their immune systems do not see the other cheetah’s cells as foreign"), ("Similar genes mean the tumour cells are not rejected.", "Similar genes mean that the graft is not rejected. A new disease could therefore harm nearly all of them."),
     ("Tasmanian devils have low genetic diversity, which helped facial tumour disease spread.", "Cheetahs have low genetic diversity, so one new disease could harm nearly all of them."), ("Cheetahs and Tasmanian devils show low diversity.", "Cheetahs show low diversity: they went through at least one bottleneck long ago."),
     ("Hendra virus spreads from flying foxes via horses.", "Rabies spreads from the bite of a dog, a jackal or a mongoose."), ("Marsupial sugar gliders and placental colugos of South-East Asia both glide.", "South African euphorbias and American cacti both have thick green stems that store water."),
     ("A sugar glider has a skin flap between its front and back legs. How does this feature help it survive?", "A chameleon has feet that grip like tongs and a tail that can hold on. How do these features help it survive?"), ("to glide from tree to tree", "to climb along thin twigs without falling"), ("helps the sugar glider survive", "helps the chameleon survive"),
     ("native grass", "grass"), ("Native grass", "Grass"), ("thorny devil", "aardvark"), ("herring gull", "kelp gull"), ("Herring gull", "Kelp gull"), ("Which group of mammals does the Tasmanian devil belong to?", "Which group of mammals does the elephant belong to?"), ("The Tasmanian devil is a marsupial.", "The kangaroo is a marsupial. There are no wild marsupials in South Africa."), ("Tasmanian devil", "kangaroo"),
     ("You saw Orion's stars in the winter sky. Where can you look for them next winter?", "You saw Orion's stars in the summer sky. Where can you look for them next summer?"), ("in the winter sky again", "in the summer sky again"), ("in the summer daytime sky", "in the daytime sky"),
     ("Polaris", "Canopus"), ("Canopus is about 430 light years", "Canopus is about 310 light years"), ("takes about 450 years", "takes about 310 years"), ("Canopus is about 450 light-years away", "Canopus is about 310 light-years away"), ("430 seconds", "310 seconds"), ("430 days", "310 days"), ("430 years", "310 years"), ("430 minutes", "310 minutes"),
     ("A soccer is", "A soccer ball is"), ("Why does a cold drink can get wet on the outside?", "Why does a can of cooldrink from the fridge get wet on the outside?"), ("the Moon from the Northern Hemisphere", "the Moon from South Africa"), ("Waxing phases are lit on the right; waning phases are lit on the left.", "Seen from South Africa, waxing phases are lit on the left and waning phases on the right."), ("squirrels and jays gather the same acorns", "squirrels and hornbills eat the same marula fruits"), ("squirrels and jays", "squirrels and hornbills"),
     ("oak leaves", "thorn tree leaves"), ("Oak leaves", "Thorn tree leaves"), ("blue tits", "white-eyes"), ("blue tit", "white-eye"), ("Blue tits", "White-eyes"), ("Blue tit", "White-eye"),
     ("tawny owls", "eagle-owls"), ("a tawny owl", "an eagle-owl"), ("tawny owl", "eagle-owl"), ("Tawny owl", "Eagle-owl"), ("wood mouse", "striped mouse"), ("wood mice", "striped mice"), ("Wood mouse", "Striped mouse"),
     ("a lynx catches a snowshoe hare", "a caracal catches a scrub hare"), ("snowshoe hares", "scrub hares"), ("snowshoe hare", "scrub hare"), ("Snowshoe hare", "Scrub hare"), ("A lynx", "A caracal"), ("a lynx", "a caracal"), ("lynx", "caracal"), ("Lynx", "Caracal"),
     ("a white-tailed deer", "a bushbuck"), ("white-tailed deer", "bushbuck"), ("White-tailed deer", "Bushbuck"), ("black bear", "chacma baboon"), ("Black bear", "Chacma baboon"),
     ("dams blocking salmon from swimming upstream", "dams blocking eels from swimming upstream"), ("fish ladders", "fish ladders"), ("Caracal eat hares", "Caracals eat hares"), ("a push from the snow", "a push from the sand"),
     ("Wild dogs control zebra and fox numbers", "Wild dogs control impala and hare numbers"), ("fewer wolves than deer", "fewer leopards than bushbuck"), ("fewer wolves", "fewer leopards"), ("Adult wolves teach pups", "Adult wild dogs teach pups"), ("A wolf mum brings", "A wild dog mother brings"),
     ("A wolf eats deer", "A leopard eats bushbuck"), ("They turned into wolves", "They turned into lions"), ("are eaten by bears", "are eaten by jackals"),
     ("A badger eats worms, berries and roots", "A bushpig eats worms, berries and roots"), ("→ badger", "→ honey badger"), ("cookies, cake and sweet pop", "biscuits, cake and cooldrink"), ("cookies", "biscuits"),
     ("blue blue gum", "blue gum"), ("burn gas for energy", "burn petrol for energy"), ("bushfires", "veld fires"), ("Bushfires", "Veld fires"), ("bushfire", "veld fire"), ("Bushfire", "Veld fire"),
     ("toboggan", "sandboard"), ("Toboggan", "Sandboard"), ("bottom of a snowboard", "bottom of a sandboard"), ("snowboard", "sandboard"), ("sledge", "trolley"), ("Sledge", "Trolley"), ("mittens", "gloves"), ("Mittens", "Gloves"),
     ("blackbirds", "thrushes"), ("blackbird", "thrush"), ("Blackbird", "Thrush"), ("a magpie", "a crow"), ("magpie", "crow")]
W = [(r"salmon", "hake"), (r"elk", "eland"), (r"a wolf", "a leopard"), (r"wolves", "springbok"), (r"wolf", "leopard"), (r"oak trees", "yellowwood trees"), (r"an oak tree", "a yellowwood tree"), (r"oak tree", "yellowwood tree"), (r"oak seedlings", "yellowwood seedlings"), (r"oak", "yellowwood"),
     (r"deer’s", "bushbuck’s"), (r"deer's", "bushbuck's"), (r"deer", "bushbuck"), (r"mum’s", "mother’s"), (r"mum", "mother")]
TEXT = re.compile(r"(<[^>]*>)")


def one(t):
    for a, b in R: t = t.replace(a, b)
    if "Arctic fox" not in t and "flying fox" not in t: t = re.sub(r"\bfoxes\b", "jackals", re.sub(r"\bfox\b", "jackal", re.sub(r"\bFox\b", "Jackal", t)))
    t = re.sub(r"\b(in|since|by) 2[\u00a0\u202f ]0([0-3]\d)\b", r"\1 20\2", t)
    for a, b in W: t = re.sub(r"(?<![\w-])%s(?![\w])" % a, b, t); t = re.sub(r"(?<![\w-])%s(?![\w])" % (a[0].upper() + a[1:]), b[0].upper() + b[1:], t)
    return re.sub(r"\b([Aa])n (?=(?:yellowwood|jackal|caracal)\b)", r"\1 ", t)


def conv(t):
    out = []
    for x in TEXT.split(t): out.append(x if x.startswith("<") and "aria-label" not in x else (re.sub(r"(aria-label=')([^']*)", lambda m: m.group(1) + one(m.group(2)), x) if x.startswith("<") else one(x)))
    return "".join(out)


KEEP = ("slug", "standard_url", "country", "subject", "grade", "standard_code", "more")


def walk(o):
    if isinstance(o, str): return conv(o)
    if isinstance(o, dict):
        if "q" in o and "c" in o:
            s = json.dumps(o, ensure_ascii=False)
            if "elephant belong to?" not in s and "Which group of mammals does the Tasmanian" in s: o = dict(o, a=o["c"].index("placental mammal"), e="An elephant calf grows inside its mother, fed through a placenta.")
            if "from the Northern Hemisphere. Which phase" in s:   # the Moon is upside down here: turn the picture round
                w = float(re.search(r"viewBox='0 0 ([\d.]+)", o["q"])[1]); o = dict(o, q=o["q"].replace("<g font-family", "<g transform='translate(%g,0) scale(-1,1)' font-family" % w, 1)); s = json.dumps(o, ensure_ascii=False); assert "scale(-1" in s, s[:300]
            else: s = json.dumps(o, ensure_ascii=False)
            if re.search("fawn|Yellowstone|acorn does not", s): return o
            if "food web" in s and "bear" in s: s = re.sub(r"\bbear\b", "baboon", re.sub(r"\bBear\b", "Baboon", s))
            if "Site A" in s: s = s.replace("salamander", "gecko").replace("Salamander", "Gecko")
            if "fewer wolves" in s: s = s.replace("Wolves are", "Leopards are").replace("fewer wolves", "fewer leopards")
            p = json.loads(s); n = {k: (walk(v) if k != "a" else v) for k, v in p.items()}
            return n if len(set(n["c"])) == len(n["c"]) else o   # two choices would become the same
        return {k: (v if k in KEEP else walk(v)) for k, v in o.items()}
    return [walk(x) for x in o] if isinstance(o, list) else o


if __name__ == "__main__":
    n = 0; dry = "--dry" in sys.argv
    for f in sorted(glob.glob(ROOT + "/content/za/science/*/*.json")):
        s = open(f, encoding="utf-8").read(); d = json.loads(s); e = walk(d)
        if e == d: continue
        n += 1
        if dry:
            for a, b in zip(d["sets"], e["sets"]):
                for x, y in zip(a["items"], b["items"]):
                    if x != y: print(f[len(ROOT) + 20:-5], "|", re.sub(r"\s+", " ", re.sub(r"<svg.*?</svg>|<[^>]*>", " ", y["q"] + " | " + " / ".join(y["c"]) + " | " + y["e"]))[:230])
        else:
            ind = 1 if s[2] == " " and s[3] != " " else None
            open(f, "w", encoding="utf-8").write(json.dumps(e, ensure_ascii=False, indent=ind) + ("\n" if s.endswith("\n") else ""))
    print(n, "units", "would change" if dry else "changed")
