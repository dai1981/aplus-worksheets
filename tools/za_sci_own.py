#!/usr/bin/env python3
"""ZA Science: animals, plants and words from other countries -> South African ones (run after the gen_za_science_* scripts, then apply_distractors.py). Safe to run again. --dry shows the changes."""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# whole phrases first, then single words; only text between tags and aria-labels is changed
R = [("squirrels and jays gather the same acorns", "squirrels and hornbills eat the same marula fruits"), ("squirrels and jays", "squirrels and hornbills"),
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
