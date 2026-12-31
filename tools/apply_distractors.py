#!/usr/bin/env python3
"""Give long correct answers a distractor of similar length.

tools/distractors/*.json maps a correct answer (plain text) to one new, wrong
choice of about the same length. In every unit where that answer appears, the
new choice replaces the distractor it expands (or else the shortest one), so the
answer is no longer the only long choice. ws_common.balance() also applies the
map, so exam units (50 sets) and other regenerated units keep the new choices.
Run after regenerating a unit that does not use balance(), and after
tools/trim_answers.py.

  python3 tools/apply_distractors.py [--dry]
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))

W = lambda t: set(re.findall(r"[a-z]{3,}", t.lower()))


def load():
    m = {}
    for f in sorted(glob.glob(os.path.join(HERE, "distractors", "*.json"))):
        m.update(json.load(open(f)))
    return m


_SP = [("ß", "ss"), ("colour", "color"), ("grey", "gray"), ("metre", "meter"), ("litre", "liter"), ("favourite", "favorite"), ("centre", "center"),
       ("behaviour", "behavior"), ("neighbour", "neighbor"),
       # New Zealand wording of the same distractor (tools/nz_sci_data.py SIMPLE)
       ("mudskippers", "small fish"), ("creek", "stream"), ("eucalyptus", "lavender"), ("bushfire", "wildfire"),
       ("bicarb soda", "baking soda"), ("photosynthesises", "photosynthesizes"),
       # Philippine wording (tools/ph_eng_own.py)
       ("in the spring", "in may"), ("in the fall", "in the dry season"), ("cold in the snow", "cold in the stream"), ("food in winter", "food in the rainy season"), ("hoping for snow", "hoping for sunshine"),
       # Mexican wording (tools/mx_sci_own.py)
       ("es llana y las llanas", "es grave y las graves"), ("come saltamontes", "come chapulín"), ("noria que gira", "rueda de la fortuna que gira"), ("coche antiguo", "auto antiguo"), ("carro antiguo", "auto antiguo"),
       # Rioplatense wording (tools/ar_sci_own.py)
       ("vuelta al mundo que gira", "rueda de la fortuna que gira"), ("la canilla abierta mientras", "el grifo abierto mientras"), ("un caparazón y pie", "una concha y pie"), ("cloro y soda cáustica", "cloro y sosa"),
       # dansk/norsk (tools/dk_own.py)
       ("i parallelforbindelse", "cho đoạn mạch song song"), ("i parallellkobling", "cho đoạn mạch song song"), ("p = u + i for hver resistor", "p = ui för varje resistor"),
       ("del rozamiento", "de la fricción"), ("kilovatio", "kilowatt"), ("de un muelle", "de un resorte"),
       # términos de la escuela argentina (tools/ar_len_own.py)
       ("objeto directo", "complemento directo"), ("objeto indirecto", "complemento indirecto")]


def _norm(c):
    c = c.lower().rstrip(".")
    for a, b in _SP:
        c = c.replace(a, b)
    return c


def apply_item(it, m):
    if len(it["c"]) < 4:
        return False
    a = it["a"]; ans = it["c"][a]
    new = m.get(ans)
    if not new:
        return False
    low = [_norm(c) for c in it["c"]]
    if _norm(new) in low:   # also when spelled the US way
        return False
    others = [i for i in range(len(it["c"])) if i != a]
    q = re.sub(r"<[^>]+>", "", it.get("q", ""))
    if sum(1 for i in others if len(it["c"][i]) > 3 and re.sub(r"<[^>]+>", "", it["c"][i]) in q) >= 2:
        return False  # the choices are listed in the question
    wn = W(new)
    sub = [i for i in others if W(it["c"][i]) and W(it["c"][i]) <= wn]
    k = sub[0] if sub else min(others, key=lambda i: len(it["c"][i]))
    it["c"][k] = new
    return True


_MAP = None


def apply_sets(sets):
    """Apply the map to a unit's sets (used by ws_common.balance)."""
    global _MAP
    if _MAP is None:
        _MAP = load()
    return sum(apply_item(it, _MAP) for s in sets for it in s["items"])


def main():
    dry = "--dry" in sys.argv
    m = load()
    # Switzerland writes ss, never ß
    sm = {k.replace("ß", "ss"): v.replace("ß", "ss") for k, v in m.items()}
    tot = files = 0
    for f in sorted(glob.glob("content/*/*/*/*.json")):
        if f.startswith("content/jp/"):
            continue
        d = json.load(open(f))
        n = sum(apply_item(it, sm if f.startswith("content/ch/") else m) for s in d["sets"] for it in s["items"])
        if n:
            tot += n; files += 1
            if not dry:
                open(f, "w").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("replaced", tot, "distractors in", files, "units", "(dry)" if dry else "")


if __name__ == "__main__":
    main()
