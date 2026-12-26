"""After in_cs.py / in_cs9.py: Indian words for the borrowed questions (animals of a cattle fair, decimal for denary, an Indian city) and two sentences without a verb.
Run: python3 tools/in_cs_own.py ; then python3 tools/apply_distractors.py"""
import glob, json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content/in/computer-science")
# alphabetical order is kept, so ORDER BY answers stay right
FAIR = dict(Bella="Basanti", Coco="Chameli", Daisy="Dhauli", Leo="Kajri", Luna="Kali", Max="Lali", Milo="Moti", Ollie="Nandi", Pip="Pihu", Rex="Raja", Rosie="Rani", Tom="Sheru",
            cat="bull", dog="cow", hamster="goat", rabbit="horse", Pets="Fair")
def fair(t): return re.sub(r"\b(%s)\b" % "|".join(FAIR), lambda m: FAIR[m[0]], t)
WORDS = [(r"\bdenary\b", "decimal"), (r"\bDenary\b", "Decimal"), (r"Delhi, Mumbai and London", "Delhi, Mumbai and Singapore"), (r"\bLondon\b", "Singapore"),
         (r"Which protocol a family of protocols for wired LANs\?", "Which name stands for a family of protocols for wired LANs?"),
         (r"Which protection locks, keycards and cameras that stop people reaching the computers\?", "Which protection consists of locks, keycards and cameras that stop people reaching the computers?")]
def main():
    n = 0
    for f in sorted(glob.glob(ROOT + "/*/*.json")):
        raw = open(f, encoding="utf-8").read(); d = json.loads(raw)
        for s in d["sets"]:
            for it in s["items"]:
                t = json.dumps(it, ensure_ascii=False)
                if "<th>Animal</th>" in t: t = fair(t)
                m = re.search(r"“(\w)” has the (?:ASCII )?code (\d+)\. What is the (?:ASCII )?code for “\1”\?", t)
                if m:  # the letter that is given cannot be asked
                    i = 7 if "class-9" in f else 19; v = int(m[2]) + i; r = v - 65 if m[1].isupper() else v - 97
                    it.update(q=it["q"].replace("code for “%s”" % m[1], "code for “%s”" % chr(v)), c=[str(v - 1), str(v), str(r + 1), str(v + 1)], a=1, e="Letters are in order: “%s” is %d places after “%s”, so %s + %d = %d." % (chr(v), i, m[1], m[2], i, v)); t = json.dumps(it, ensure_ascii=False)
                for a, b in WORDS: t = re.sub(a, b, t)
                it.update(json.loads(t))
        t = json.dumps({k: v for k, v in d.items() if k != "sets"}, ensure_ascii=False)
        for a, b in WORDS[:2]: t = re.sub(a, b, t)
        d.update(json.loads(t))
        new = json.dumps(d, ensure_ascii=False, indent=json_indent(raw), separators=sep(raw)) + ("\n" if raw.endswith("\n") else "")
        if new != raw: open(f, "w", encoding="utf-8").write(new); n += 1
    print(n, "files changed")
def json_indent(raw): m = re.match(r"\{\n( +)", raw); return len(m[1]) if m else None
def sep(raw): return (",", ": ") if raw.startswith("{\n") else ((", ", ": ") if '": ' in raw[:200] else (",", ":"))
if __name__ == "__main__": main()
