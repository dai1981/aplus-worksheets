#!/usr/bin/env python3
"""PH Science: animals, plants, places and names from other countries -> Philippine ones (run after the gen_ph_science_* scripts, then apply_distractors.py). Safe to run again. --dry shows the changes."""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# whole phrases first, then single words; only text between tags and aria-labels is changed
R = [("The Alpine Fault in New Zealand is at", "The Philippine Fault is at"), ("The Alpine Fault", "The Philippine Fault"), ("forms the Southern Alps of New Zealand pushing up?", "pushes up the Cordillera mountains of Luzon?"), ("an Arctic civet", "a polar bear"), ("Which habitat does bluebells live in?", "Where do ferns grow best?"),
     ("watches a robin. A robin eats", "watches a bulbul. A bulbul eats"), ("sees a robin near some plants", "sees a bulbul near some plants"), ("A robin helps with", "A bulbul helps with"), ("a burdock plant", "an amorseco plant"), ("A burdock plant", "An amorseco plant"),
     ("the seeds of a sycamore", "the seeds of the apitong tree"), ("the seeds of a blackberry", "the seeds of a guava"), ("the seeds of a cherry", "the seeds of the aratiles tree"), ("finds cherries.", "finds aratiles fruits."), ("trout", "tilapia"), ("mollusc", "mollusk"), ("Mollusc", "Mollusk"), ("cut deep into the sandstone", "cut deep into the rock"),
("Thirteen people died.", "A shallow earthquake close to a town shakes it hard, most of all on soft ground."), ("low diversity makes the devils grow too fast", "low diversity makes the plants grow too fast"), ("the devils", "the plants"), ("A bear lives in a forest because it finds food and a den in the woods.", "A deer lives in a forest because it finds leaves to eat and places to hide."),
     ("The Organ Pipes in Victoria is basalt (igneous).", "Basalt is an igneous rock."), ("in the 1,770s", "in the 1770s"), ("It sets sustainable diversion limits.", "It sets how much water each user may take."), ("Kings Canyon", "Kings Canyon"),("Tasmanian devils have very low genetic diversity. Why has this made devil facial tumor disease worse?", "Almost all Cavendish banana plants are copies of one plant, so their genetic diversity is very low. Why is Panama disease so dangerous for them?"),
     ("their immune systems do not recognize tumor cells from other devils as foreign", "a fungus that can infect one plant can infect nearly all of them"), ("Tasmanian devils have low genetic diversity, which helped facial tumor disease spread.", "Genetic diversity gives a population a chance that some members survive a new disease."),
     ("the Alpine Fault in New Zealand", "the Philippine Fault"), ("the Southern Alps of New Zealand pushing up", "the Cordillera mountains of Luzon pushing up"), ("the Alpine Fault", "the Philippine Fault"),
     ("Why did the 1989 Newcastle earthquake cause so much damage despite a magnitude of only 5.6?", "A magnitude 5.6 earthquake is not very strong. Why can it still cause much damage in a town?"), ("Thredbo (1997) was a landslide disaster.", "Guinsaugon in Southern Leyte (2006) was a landslide disaster after days of heavy rain."),
     ("Which process mainly formed the Twelve Apostles in Victoria?", "Which process mainly formed the undercut limestone islets of the Hundred Islands in Pangasinan?"), ("Waves eroded the limestone cliffs", "Waves eroded the limestone"), ("the wide floodplain beside the Hawkesbury River", "the wide floodplain beside the Cagayan River"),
     ("Kings Canyon in the Northern Territory", "the river gorge at Pagsanjan"), ("How did the rock of Kata Tjuta form?", "How does a conglomerate form?"), ("What kind of rock is Kata Tjuta made of?", "What kind of rock is made of rounded pebbles in a natural cement?"), ("Kata Tjuta is conglomerate (sedimentary)", "Conglomerate is a sedimentary rock"),
     ("How did the rock of the Organ Pipes in Victoria form?", "How did the basalt columns on an old lava flow form?"), ("What kind of rock is the Organ Pipes in Victoria made of?", "What kind of rock are the tall six-sided columns on an old lava flow made of?"), ("Hawkesbury sandstone (sedimentary)", "coral limestone (sedimentary)"),
     ("The Super Pit at Kalgoorlie is open-cut.", "Many copper mines in the Philippines are open-pit mines."), ("stromatolites of the Pilbara", "stromatolites of Western Australia"), ("Lake Victoria, ", "Lake Victoria in Africa, "),
     ("What is the Murray–Darling Basin Plan?", "What is a river basin plan?"), ("when a lyrebird and a bandicoot both dig in the leaf litter for the same insects", "when a jungle fowl and a shrew both dig in the leaf litter for the same insects"), ("the blood of a bandicoot", "the blood of a carabao"),
     ("A single eucalyptus supports", "A single narra tree supports"), ("the smell of eucalyptus", "the smell of durian"), ("Is banksia a producer", "Is bamboo a producer"), ("Is wattle a producer", "Is ipil-ipil a producer"), ("Anzac cookie mixture", "Bibingka batter"),
     ("Kudzu vines spread over forests in the South.", "Hagonoy, a plant from another continent, spreads over grazing land."), ("Kudzu", "Hagonoy"), ("kudzu", "hagonoy"), ("Hunters remove most of the sea otters from a coast.", "Fishers remove most of the triggerfish from a reef."), ("Sea otters were overhunted.", "Triggerfish were overfished."),
     ("Sea otters eat sea urchins, and sea urchins eat kelp.", "Triggerfish eat sea urchins, and sea urchins eat seaweed."), ("Sea otters eat sea urchins, which eat kelp. Otters disappear.", "Triggerfish eat sea urchins, which eat seaweed. The triggerfish disappear."), ("Urchins increase and kelp forests shrink.", "Urchins increase and the seaweed shrinks."),
     ("Fewer otters means", "Fewer triggerfish means"), ("sea otters", "triggerfish"), ("sea otter", "triggerfish"), ("Sea otters", "Triggerfish"), ("kelp forests", "seaweed beds"), ("eat more kelp", "eat more seaweed"), ("the kelp", "the seaweed"), ("The kelp", "The seaweed"),
     ("The Grand Canyon separates two groups of squirrel.", "A wide sea channel separates two groups of squirrels."), ("Hunters target the largest elk antlers, and average antler size shrinks.", "Fishers keep only the largest groupers, and the average size of adult groupers shrinks."), ("240 elk live", "240 wild pigs live"),
     ("Wolves returned to Yellowstone. What happened to the elk?", "In the United States, wolves returned to Yellowstone National Park. What happened to the elk (large deer)?"), ("melting glaciers in the Rocky Mountains", "melting glaciers in high mountains such as the Himalayas"),
     ("How did many Indigenous Peoples use the night sky?", "How did many Indigenous Peoples of the Philippines use the night sky?"), ("squirrel and jays gather the same acorns", "squirrels and hornbills eat the same figs"), ("two squirrel using acorns under one tree", "two squirrels eating the figs of one tree"),
     ("the squirrel that bury them", "squirrels that bury them"), ("squirrel that bury them", "squirrels that bury them"), ("It buries acorns that grow into new trees.", "It drops figs, and the seeds grow into new trees."), ("Scientists mark 76 squirrel", "Scientists mark 76 squirrels"), ("Number of squirrel ", "Number of squirrels "), ("number of squirrel ", "number of squirrels "),
     ("such as squirrels, that bury them", "such as squirrels, that bury them"), ("How are the seeds of an acorn usually dispersed?", "How are the seeds of a mango usually dispersed?"), ("a sunflower seed or an acorn?", "a sunflower seed or a pili nut?"), ("an acorn", "a pili nut"), ("a red oak", "a narra"), ("a white birch", "an acacia"), ("a sugar narra", "a mango tree"), ("an eastern white pine", "a Benguet pine"),
     ("oak seedlings using", "narra seedlings using"), ("oak leaves", "narra leaves"), ("Oak leaves", "Narra leaves"), ("oak tree", "narra tree"), ("an oak", "a narra"), ("blue tits", "sunbirds"), ("blue tit", "sunbird"), ("sparrowhawk", "crested goshawk"), ("Sparrowhawk", "Crested goshawk"), ("song thrushes", "coucals"), ("song thrush", "coucal"), ("dandelions", "lettuce plants"), ("dandelion leaves", "kangkong leaves"),
     ("dandelion seeds with fluffy parachutes", "kapok seeds in fluffy white fibers"), ("How are the seeds of a dandelion usually dispersed?", "How are the seeds of the kapok tree usually dispersed?"), ("dandelion", "lettuce"), ("Dandelion", "Lettuce"), ("red-tailed hawk", "serpent eagle"), ("garter snake", "wolf snake"), ("eaten by hawks", "eaten by eagles"), ("clover", "camote leaves"),
     ("blackbird", "bulbul"), ("Blackbird", "Bulbul"), ("nettles", "eggplant leaves"), ("herring gull", "heron"), ("→ gull ", "→ heron "), ("robins", "mynahs"), ("a robin", "a maya"), ("A robin", "A maya"), ("robin", "maya"), ("magpies", "bulbuls"), ("limpet", "sea snail"), ("bluebells live in", "ferns live in"), ("or bluebells", "or ferns"), ("bluebells", "ferns"), ("a woodland", "a forest"), ("woodland", "forest"),
     ("Is a bluebell a flowering", "Is a gumamela a flowering"), ("A bluebell", "A gumamela"), ("a pot of cress", "a pot of pechay"), ("A pot of cress", "A pot of pechay"), ("cress seeds", "pechay seeds"), ("if cress needs", "if pechay needs"), ("cress", "pechay"), ("a spring peeper", "a tree frog"), ("A spring peeper", "A tree frog"), ("burdock", "amorseco"), ("Burdock", "Amorseco"),
     ("in Cedar City", "in a city in Japan"), ("to Cedar City", "to a city in Japan"), ("Is pulling a cracker at Christmas", "Is pulling a rope in tug of war"), ("a Christmas beetle", "a rhinoceros beetle"), ("the blue veins in Stilton cheese", "the soft white layer on tempeh"), ("The blue veins in Stilton cheese: mold.", "The soft white layer on tempeh: mold."), ("yoghurt and amasi", "yogurt and in puto"),
     ("aluminum for cooldrink cans", "aluminum for soft drink cans"), ("a cricketer pull", "a baseball catcher pull"), ("a bear live in a forest", "a deer live in a forest"), ("because it finds food and a den in the woods", "because it finds leaves to eat and places to hide"), ("sees a bear. Where", "sees a wild deer. Where"), ("A bear lives in a forest because it finds food and a den in the woods.", "A deer lives in a forest because it finds leaves to eat and places to hide."),
     ("reads about a bear. What", "reads about a wild pig. What"), ("Which one does a bear NOT need", "Which one does a carabao NOT need"), ("sees a bear near some plants", "sees a fruit bat near some plants"), ("A bear helps with", "A fruit bat helps with"), ("A wolf eats Philippine deer", "A python eats Philippine deer"), ("prairie dogs", "field rats"), ("prairie", "grassland"),
     ("two male Philippine deer", "two male Philippine deer"), ("bicarbonate of soda", "baking soda"), ("burning more rubbish", "burning more trash"), ("Ladybirds are predators", "Ladybugs are predators"), ("Minibeasts live", "Small animals live"), ("Minibeasts", "Small animals"), ("minibeasts", "small animals"), ("faeces", "feces"), ("the only the color", "only the color"), ("only the colour", "only the color"), ("brighter colour", "brighter color"), ("grey in colour", "gray in color"), ("grey", "gray"), ("colour", "color"),
     ("e.g. brinjal", "for example, in eggplant"), ("brinjal", "eggplant"), ("chiku", "chico"), ("the angsana", "the narra"), ("vernier calliper", "vernier caliper"), ("calliper", "caliper"), ("What is a place with sacred groves", "What is a place with sacred groves"), ("Found in Meghalaya, Rajasthan, the Western Ghats and elsewhere.", "Indigenous communities in the Philippines and in many other countries protect such forests."),
     ("Khasi and Jaintia Hills, Meghalaya", "the muyong forests of Ifugao"), ("the muyong forests of Ifugao: a place with sacred groves", "the muyong forests of Ifugao: forests looked after by families and clans"), ("Which place or event is a place with sacred groves?", "Which is an example of forests looked after by local families and clans?"), ("the Indo-Burma region", "the Sahara Desert"),
     ("squirrel using", "squirrels using"), ("more squirrel survive", "more squirrels survive"), ("junkyard crane magnet", "junkyard crane magnet"), ("a skipping rope", "a jump rope"), ("from the mains or a battery", "from an outlet or a battery"), ("a basketball ball", "a basketball"), ("Jellyfish", "Jellyfish")]
W = [(r"sledges", "carts"), (r"sledge", "cart")]
P = {"Newton": "Isaac", "Harvey": "William", "Chadwick": "James", "Planck": "Max", "Faraday": "Michael"}
WEB = {"food web of an ocean": [("humpback whale", "whale shark"), ("krill eats", "zooplankton eats"), ("the krill has", "the zooplankton has"), ("krill", "zooplankton"), ("herring", "sardine"), ("triggerfish", "triggerfish"), ("seal", "tuna"), ("orca", "shark")],
       "food web of a forest": [("Philippine deer's", "grasshopper's"), ("Philippine deer. Without", "grasshoppers. Without"), ("Philippine deer", "grasshopper"), ("grasshoppers. Without them", "grasshoppers. Without them"), ("squirrels survive", "forest rats survive"), ("Only the owl eats squirrel.", "Only the owl eats forest rats."), ("squirrel", "forest rat"), ("maya", "bulbul"), ("wolf", "frog"), ("bear", "civet"), ("of the grasshopper.", "of the grasshoppers.")]}
TEXT = re.compile(r"(<[^>]*>)")


def one(t):
    for a, b in R: t = t.replace(a, b)
    for a, b in W: t = re.sub(r"(?<![\w-])%s(?![\w])" % a, b, t); t = re.sub(r"(?<![\w-])%s(?![\w])" % (a[0].upper() + a[1:]), b[0].upper() + b[1:], t)
    t = re.sub(r"\b(?!Isaac|William|James|Max|Michael|Sir|Edwin|State|Use|By|Investigate|Degrees)[A-Z][a-z]+ (Newton|Harvey|Chadwick|Planck|Faraday)\b(?=$|[ ,.?;/])(?!['’])", lambda m: P[m.group(1)] + " " + m.group(1) if not re.match(r"(?:The|A|An|In|What|How|Why|Did|When|Who|And|From|Which|Is) ", m.group(0)) else m.group(0), t)
    t = re.sub(r"\ba (narra leaves|ferns|eggplant leaves|camote leaves)\b", r"\1", t)
    return re.sub(r"\b([Aa])n (?=(?:narra|mango tree|sunbird|grasshopper)\b)", r"\1 ", re.sub(r"\b([Aa]) (?=(?:acacia|eggplant)\b)", r"\1n ", t))


def conv(t):
    out = []
    for x in TEXT.split(t): out.append(x if x.startswith("<") and "aria-label" not in x else (re.sub(r"(aria-label=')([^']*)", lambda m: m.group(1) + one(m.group(2)), x) if x.startswith("<") else one(x)))
    return "".join(out)


BOX = re.compile(r"<rect x='([\d.]+)' y='([\d.]+)' width='([\d.]+)'([^>]*)/>(<text x='([\d.]+)'[^>]*>)([^<]+)</text>")
def boxes(q):   # the box of a food web fits its (new) word
    def f(m):
        w = round(8.6 * len(m[7]) + 14, 1); cx = min(max(float(m[6]), w / 2 + 2), 438 - w / 2)
        return "<rect x='%g' y='%s' width='%g'%s/>%s%s</text>" % (round(cx - w / 2, 1), m[2], w, m[4], m[5].replace("x='%s'" % m[6], "x='%g'" % round(cx, 1)), m[7])
    return BOX.sub(f, q)


KEEP = ("slug", "standard_url", "country", "subject", "grade", "standard_code", "more")


def walk(o):
    if isinstance(o, str): return conv(o)
    if isinstance(o, dict):
        if "q" in o and "c" in o:
            if "running through Luzon and Mindanao" in o["q"]: return o
            n = {k: (walk(v) if k != "a" else v) for k, v in o.items()}
            for k, r in WEB.items():
                if k in n["q"]:
                    s = json.dumps(n, ensure_ascii=False)
                    for a, b in r: s = s.replace(a, b)
                    n = json.loads(s)
            if "food web of" in n["q"]: n["q"] = boxes(n["q"])
            return n if len(set(n["c"])) == len(n["c"]) else o   # two choices would become the same
        return {k: (v if k in KEEP else walk(v)) for k, v in o.items()}
    return [walk(x) for x in o] if isinstance(o, list) else o


if __name__ == "__main__":
    n = 0; dry = "--dry" in sys.argv
    for f in sorted(glob.glob(ROOT + "/content/ph/science/*/*.json")):
        s = open(f, encoding="utf-8").read(); d = json.loads(s); e = walk(d)
        if e == d: continue
        n += 1
        if dry:
            for k in e:
                if k not in ("sets",) and e[k] != d[k]: print(f[len(ROOT) + 20:-5], "|", k, "CHANGED")
            for a, b in zip(d["sets"], e["sets"]):
                for x, y in zip(a["items"], b["items"]):
                    if x != y: print(f[len(ROOT) + 20:-5], "|", re.sub(r"\s+", " ", re.sub(r"<svg.*?</svg>|<[^>]*>", " ", y["q"] + " | " + " / ".join(y["c"]) + " | " + y["e"]))[:330])
        else:
            ind = 1 if s[2] == " " and s[3] != " " else None
            open(f, "w", encoding="utf-8").write(json.dumps(e, ensure_ascii=False, indent=ind) + ("\n" if s.endswith("\n") else ""))
    print(n, "units", "would change" if dry else "changed")
