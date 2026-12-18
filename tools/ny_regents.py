# -*- coding: utf-8 -*-
"""
New York State Regents practice, 1000 questions per unit (50 sets × 20, easy → test level).
country `us`, subject `regents` (name "Regents"), grade = the exam:
  algebra-i, geometry, algebra-ii, life-science-biology, earth-and-space-sciences, chemistry, physics,
  us-history-and-government, global-history-and-geography-ii, english-language-arts

  python3 tools/ny_regents.py geometry [slug|n …] [--dry]

Same engine as tools/ca_eqao.py and tools/tx_staar.py (units in tools/ny_regents_units.py): this site's US and Texas math,
science, ELA and social studies units, new variants of them, AP units and AP history question makers.
seed: 3800000 + 1000 × exam + sort.
"""
import os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ca_eqao as E
import uk_gcse_exam as G

E.CONF.update(units="ny_regents_units", country="us", seed=3800000, tag="regents")
G.LEAK = re.compile(r"\b(A[ -]level|GCSE|KS[1-5]\b|[Kk]ey [Ss]tage|11\+|National Curriculum|programmes? of study|Year [1-9]\b|Year 1[0-3]\b|NCERT|CBSE|"
                    r"Common Core|CCSS|NGSS|NAPLAN|HST\b|\bVAT\b|£|₹|\bpence\b|Ontario|Alberta|British Columbia|College Board|AP exam|\bAP\b|TEKS|STAAR|"
                    r"colour|favourite|metre|centre|litre|neighbour|behaviour|Grades 9[–-]10|Grades 11[–-]12)")
E.FAQ_BAD = re.compile(r"worksheet|Common Core|CCSS|NGSS|Grade \d|curriculum|AP exam|College Board|\bAP\b|Grades? \d|Texas|TEKS|STAAR|English I+\b", re.I)


FIXC = {"Harper, because 8 is more than 6": "The runner whose fraction has more parts",
        "Eli, because 8 and 12 are bigger": "The one whose fraction has bigger numbers"}


NUM5 = re.compile(r"(?<![\d.,])(\d{1,3})(?:[\u00a0\u202f ](\d{3}))+(?![\d])")
NUM4 = re.compile(r"(?<![\d.,/:#$-])([1-9]\d)(\d{3})(?![\d.,%])")
WORDS = [(r"\bmetres?\b", lambda m: m.group(0).replace("metre", "meter")), (r"\bcentimetres?\b", lambda m: m.group(0).replace("metre", "meter")),
         (r"\bkilometres?\b", lambda m: m.group(0).replace("metre", "meter")), (r"\bmillimetres?\b", lambda m: m.group(0).replace("metre", "meter")),
         (r"\blitres?\b", lambda m: m.group(0).replace("litre", "liter")), (r"\bmillilitres?\b", lambda m: m.group(0).replace("litre", "liter")),
         (r"\bcolour", "color"), (r"\bfavourite", "favorite"), (r"\bcentre\b", "center"), (r"\bneighbour", "neighbor"), (r"\bbehaviour", "behavior"),
         (r"\bmaths\b", "math"), (r"\bmixed numerals?\b", lambda m: m.group(0).replace("numeral", "number")), (r"\bcolumn graph", "bar graph"),
         (r"\banticlockwise\b", "counterclockwise"), (r"D\.C\.\.", "D.C."), (r"\bstudents\b", "students"), (r"\bmL\b", "mL")]


def _num(t):
    if "<svg" in t:
        return t
    t = NUM5.sub(lambda m: m.group(0).replace("\u00a0", ",").replace("\u202f", ",").replace(" ", ","), t)
    return t


def us_fix(t):
    if not t:
        return t
    t = _num(t)
    for a, b in WORDS:
        t = re.sub(a, b, t)
    return t


# math units also use Australian, Canadian and UK units: drop their places and animals there
FOREIGN = re.compile(r"\b(Australi\w*|Aboriginal|koala|kangaroo|wombat|kookaburra|Sydney|Melbourne|Brisbane|Perth|Canad\w*|Ottawa|Toronto|Vancouver|"
                     r"Montreal|loonie|toonie|London|Manchester|Singapore|Texas|Houston|Dallas|San Antonio|Austin|El Paso|Fort Worth)\b")
MATH = len(sys.argv) > 1 and sys.argv[1] in ("algebra-i", "geometry", "algebra-ii")


def ok_item(it):
    it["q"] = us_fix(it["q"])
    it["e"] = us_fix(it.get("e", ""))
    it["c"] = [us_fix(FIXC.get(c, c)) for c in it["c"]]
    G.sing(it)
    if len({G.plain(c) for c in it["c"]}) != 4:
        return False
    t = G.plain(" ".join([it["q"], it.get("e", "")] + list(it["c"])))
    return not (G.LEAK.search(t) or (MATH and FOREIGN.search(t)))


G.ok_item = ok_item
E.ok_item = ok_item
_sandbox = G.sandbox


def sandbox():
    _sandbox()
    subprocess.call(["cp", "-rsn", E.HERE + "/.", os.path.join(G.SB, "tools")], stderr=subprocess.DEVNULL)   # tools added later


G.sandbox = sandbox

if __name__ == "__main__":
    E.main()
