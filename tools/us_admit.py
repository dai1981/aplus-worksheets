# -*- coding: utf-8 -*-
"""
US admission and scholarship tests: PSAT/NMSQT, ISEE, SSAT and HSPT. 1000 questions per unit (50 sets × 20, easy → test level).
The drivers us_psat.py, us_isee.py, us_ssat.py and us_hspt.py set ADMIT_TEST and import this.

  python3 tools/us_isee.py middle-level-verbal-reasoning [slug|n …] [--dry]

Units in tools/us_admit_units.py. seed: SEED[test] + 1000 × section + sort.
"""
import os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ca_eqao as E
import uk_gcse_exam as G
import us_admit_own  # noqa: F401

SEED = {"psat": 9000000, "isee": 9100000, "ssat": 9200000, "hspt": 9300000}
TEST = os.environ["ADMIT_TEST"]
E.CONF.update(units="us_admit_units", country="us", seed=SEED[TEST], tag=TEST)
G.LEAK = re.compile(r"\b(A[ -]level|GCSE|KS[1-5]\b|[Kk]ey [Ss]tage|11\+|National Curriculum|programmes? of study|Year [1-9]\b|Year 1[0-3]\b|NCERT|CBSE|"
                    r"Common Core|CCSS|NGSS|NAPLAN|HST\b|\bVAT\b|£|₹|\bpence\b|Ontario|Alberta|British Columbia|College Board|AP exam|\bAP\b|TEKS|STAAR|Regents|New York State|NYS\b|Florida|B\.E\.S\.T\.|CAASPP|PSSA|Keystone|Georgia Milestones|NC EOG|Ohio.s State Test|Virginia SOL|Standards of Learning|M-STEP|NJSLA|IAR\b|Illinois Assessment|ISA\b|MCAS|TCAP|ILEARN|AASA|AzSCI|CMAS|WCAS|MCAP|MISA|Minnesota Comprehensive|MCA\b|SC READY|SCPASS|EOCEP|ACAP|LEAP 2025|LEAP\b|Missouri Assessment Program|Missouri MAP|Wisconsin Forward|Forward Exam|OSTP\b|Oklahoma School Testing|Nevada Science Assessment|ATLAS\b|MAAP\b|Mississippi Academic Assessment|Kentucky Summative|KSA\b|OSAS\b|Oregon Statewide|RISE\b|Utah Aspire|ISASP\b|Iowa Statewide Assessment|NDSA|North Dakota State Assessment|SD-SAA|South Dakota Smarter|WY-TOPP|Wyoming Test of|AK STAR|Alaska System of|DC CAPE|\bMEA\b|Maine Educational|VTCAP|Vermont Comprehensive|RICAS|Rhode Island Comprehensive|\bMAST\b|Montana Aligned|Smarter Balanced|Connecticut SBAC|Connecticut Next Generation|DeSSA|Delaware System|\bHSA\b|Hawaii Statewide|WVGSA|West Virginia General|NH SAS|New Hampshire Statewide|KAP\b|Kansas Assessment Program|NSCAS\b|NM-MSSA|NM-ASR|Measures of Student Success|ISAT\b|Idaho Standards Achievement|"
                    r"colour|favourite|metre|centre|litre|neighbour|behaviour|Grades 9[–-]10|Grades 11[–-]12)")
E.FAQ_BAD = re.compile(r"worksheet|Common Core|CCSS|NGSS|Grade \d|curriculum|AP exam|College Board|\bAP\b|Grades? \d|Texas|TEKS|STAAR|Regents|New York|Next Generation|Florida|California|CAASPP|Smarter Balanced|PSSA|Keystone|Georgia Milestones|NC EOG|Ohio.s State Test|Virginia|Standards of Learning|Michigan|New Jersey|Illinois|Massachusetts|Tennessee|Indiana|Arizona|Colorado|Washington State|Minnesota|South Carolina|Alabama|Louisiana|Maryland|Missouri|Wisconsin|Kentucky|Oklahoma|Nevada|Arkansas|Mississippi|North Dakota|South Dakota|Wyoming|Alaska|District of Columbia|Maine|Vermont|Rhode Island|Montana|Delaware|Hawaii|West Virginia|New Hampshire|Kansas|Connecticut|Nebraska|New Mexico|Idaho|Oregon|Utah|Iowa|English I+\b", re.I)


FIXC = {"Harper, because 8 is more than 6": "The runner whose fraction has more parts",
        "Eli, because 8 and 12 are bigger": "The one whose fraction has bigger numbers"}


NUM5 = re.compile(r"(?<![\d.,])(\d{1,3})(?:[\u00a0\u202f ](\d{3}))+(?![\d])")
NUM4 = re.compile(r"(?<![\d.,/:#$-])([1-9]\d)(\d{3})(?![\d.,%])")
WORDS = [(r"\bmetres?\b", lambda m: m.group(0).replace("metre", "meter")), (r"\bcentimetres?\b", lambda m: m.group(0).replace("metre", "meter")),
         (r"\bkilometres?\b", lambda m: m.group(0).replace("metre", "meter")), (r"\bmillimetres?\b", lambda m: m.group(0).replace("metre", "meter")),
         (r"\blitres?\b", lambda m: m.group(0).replace("litre", "liter")), (r"\bmillilitres?\b", lambda m: m.group(0).replace("litre", "liter")),
         (r"\bcolour", "color"), (r"\bfavourite", "favorite"), (r"\bcentre\b", "center"), (r"\bneighbour", "neighbor"), (r"\bbehaviour", "behavior"),
         (r"\bmaths\b", "math"), (r"\bmixed numerals?\b", lambda m: m.group(0).replace("numeral", "number")), (r"\bcolumn graph", "bar graph"),
         (r"\banticlockwise\b", "counterclockwise"), (r"D\.C\.\.", "D.C."), (r"\bMum\b", "Mom"), (r"\bmum\b", "mom"), (r"\blollies\b", "candies"), (r"\blolly\b", "candy"),
         (r"\bladybirds\b", "ladybugs"), (r"\bladybird\b", "ladybug"), (r"\bbiscuits\b", "cookies"), (r"\bbiscuit\b", "cookie"), (r"\bfootpath\b", "sidewalk"), (r"\bstudents\b", "students"), (r"\bmL\b", "mL")]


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
    t = re.sub(r"(?<=[a-z])etre(?=s?\b)", "eter", t)
    t = re.sub(r"\b(Cent|Mill|Kil)imetre", r"\1imeter", t)
    t = re.sub(r"([Cc])olour", r"\1olor", t)
    t = re.sub(r"([Ll])itre", r"\1iter", t)
    t = re.sub(r"\bgrey\b", "gray", t)
    t = re.sub(r"(?<![\d.,])\b1 (cup|liter|gallon|quart|pint|ounce|pound|minute|hour|gram|kilogram|milliliter|meter|centimeter|inch|day|week|year)s\b", r"1 \1", t)
    return t


# math units also use Australian, Canadian and UK units: drop their places and animals there
FOREIGN = re.compile(r"\b(Australi\w*|Aboriginal|koala|kangaroo|wombat|kookaburra|Sydney|Melbourne|Brisbane|Perth|Canad\w*|Ottawa|Toronto|Vancouver|"
                     r"Montreal|loonie|toonie|London|Manchester|Singapore|Texas|Houston|Dallas|San Antonio|Austin|El Paso|Fort Worth)\b")
SECT = sys.argv[1] if len(sys.argv) > 1 else ""
MATH = re.search(r"math|quantitative", SECT) is not None
HIST = SECT in ()
TX = re.compile(r"\b(Texas|Texans?|TEKS|STAAR)\b")


def ok_item(it):
    it["q"] = us_fix(it["q"])
    it["e"] = us_fix(it.get("e", ""))
    it["c"] = [us_fix(FIXC.get(c, c)) for c in it["c"]]
    G.sing(it)
    if len({G.plain(c) for c in it["c"]}) != 4:
        return False
    t = G.plain(" ".join([it["q"], it.get("e", "")] + list(it["c"])))
    return not ("£" in t or "€" in t or G.LEAK.search(t) or (MATH and FOREIGN.search(t)) or (not HIST and TX.search(t)))


G.ok_item = ok_item
E.ok_item = ok_item
_sandbox = G.sandbox


def sandbox():
    _sandbox()
    subprocess.call(["cp", "-rsn", E.HERE + "/.", os.path.join(G.SB, "tools")], stderr=subprocess.DEVNULL)   # tools added later


G.sandbox = sandbox

_texts = E.texts


def texts(u):
    """the body comes from the first source whose body has no Texas, Florida or New York wording"""
    import json
    body, faq = "", []
    for s in u["src"]:
        p = E.variant(s, 1)
        if not p:
            continue
        x = json.load(open(p))
        b = G.plain(x["body_html"])
        if not body and not (TX.search(b) and not HIST) and not G.LEAK.search(b):
            body = x["body_html"]
        for f in x["faq"]:
            if E.FAQ_BAD.search(f["q"] + " " + f["a"]) or f["q"] in [g["q"] for g in faq]:
                continue
            faq.append(f)
    if not body:
        return _texts(u)
    return body, faq[:5]


E.texts = texts
_balance = E.balance


def balance(sets, R):
    """the longer distractors are British: spell them the US way, and keep the item as it was when that repeats a choice"""
    import copy
    old = copy.deepcopy(sets)
    _balance(sets, R)
    for s, o in zip(sets, old):
        for i, it in enumerate(s["items"]):
            c = [us_fix(x) for x in it["c"]]
            seen, spare = set(), [us_fix(x) for x in o["items"][i]["c"]]
            for j, x in enumerate(c):
                k = G.plain(x).lower()
                if k in seen and j != it["a"]:
                    rest = [y for y in spare if G.plain(y).lower() not in seen and G.plain(y).lower() not in {G.plain(z).lower() for z in c}]
                    if rest:
                        c[j] = rest[0]
                        k = G.plain(c[j]).lower()
                seen.add(k)
            if len({G.plain(x).lower() for x in c}) == 4:
                it["c"] = c
            else:
                s["items"][i] = o["items"][i]


E.balance = balance

if __name__ == "__main__":
    E.main()
