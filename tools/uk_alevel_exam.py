# -*- coding: utf-8 -*-
"""
UK: A level practice, 1000 questions per unit (50 sets × 20, easy → exam level).
country `uk`, subject `a-level` (name "A level"), grade = the A level subject:
  mathematics, biology, chemistry, physics, computer-science

  python3 tools/uk_alevel_exam.py mathematics [slug|n …] [--dry]

The engine is the GCSE one (uk_gcse_exam: sandbox, seed-shifted variants, pooling, 50 sets by level);
sources are this site's Year 12–13 units (and some Year 10–11 units for the basics), listed in
tools/uk_alevel_exam_units.py. Variants are numbered from 501 so they differ from the GCSE ones.
seed: 2800000 + 1000 × subject + sort.
"""
import json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import uk_gcse_exam as G
from ws_common import write_unit, balance

UPDATED = "2026-12-18"
OFF = 500
G.LEAK = re.compile(r"\b(Year (?:[1-9]|1[0-3])\b|KS[1-5]\b|[Kk]ey [Ss]tage|GCSE|SATs?\b|11\+|National Curriculum|programmes? of study)")
_variant = G.variant


def variant(src, k):
    return _variant(src, k + OFF)


G.variant = variant
_cmd0 = G._cmd


def _cmd(src):
    """also other countries' senior science units: ("au-science", "year-11", slug), ("in-science", "class-12", slug)"""
    subj, grade, slug = src
    T = os.path.join(G.SB, "tools")
    if subj == "au-science":
        return ([os.path.join(T, "gen_au_science_y%s_%s.py" % (grade.split("-")[1], slug.replace("-", "_")))],
                os.path.join(G.SB, "content", "au", "science", grade, slug + ".json"))
    if subj == "in-science":
        return ([os.path.join(T, "gen_in_science_c%s_%s.py" % (grade.split("-")[1], slug.replace("-", "_")))],
                os.path.join(G.SB, "content", "in", "science", grade, slug + ".json"))
    if subj == "au-maths":
        return [os.path.join(T, "au_senior.py"), slug], os.path.join(G.SB, "content", "au", "maths", grade, slug + ".json")
    if subj == "sg-maths":
        return [os.path.join(T, "sg_jc.py"), slug], os.path.join(G.SB, "content", "sg", "maths", grade, slug + ".json")
    if subj == "in-maths":
        return ([os.path.join(T, "gen_in_maths_c%s_%s.py" % (grade.split("-")[1], slug.replace("-", "_")))],
                os.path.join(G.SB, "content", "in", "maths", grade, slug + ".json"))
    return _cmd0(src)


G._cmd = _cmd
import au_hs, in_common, uk_ks3, sg_sec
_UKN = uk_ks3.GIRLS + uk_ks3.BOYS
_FOREIGN = sorted([n for n in dict.fromkeys(au_hs.GIRLS + au_hs.BOYS + in_common.GIRLS + in_common.BOYS + sg_sec.GIRLS + sg_sec.BOYS) if n not in _UKN], key=len, reverse=True)
_NMAP = {n: (uk_ks3.GIRLS if n in au_hs.GIRLS + in_common.GIRLS + sg_sec.GIRLS else uk_ks3.BOYS)[i % 12] for i, n in enumerate(_FOREIGN)}
_NRE = re.compile(r"\b(%s)\b" % "|".join(_FOREIGN))
FOREIGN = re.compile(r"\b(Australia|Australian|India|Indian|NCERT|CBSE|Delhi|Mumbai|Jaipur|Chennai|Kolkata|Pune|Lucknow|Bhopal|Kochi|Indore|Patna|Nagpur|"
                     r"Sydney|Melbourne|Brisbane|Perth|Adelaide|Darwin|Hobart|Canberra|Queensland|Victoria|Tasmania|Murray|Uluru|NSW|"
                     r"Singapore|Singaporean|MRT|HDB|Sentosa|Jurong|Great Barrier Reef|rupees?|paise|lakh|crore|Year 1[12] (?:Biology|Chemistry|Physics))\b|₹|\$")
UNITS = [(re.compile(r"mol ?/ ?L\b|mol L⁻¹"), "mol dm⁻³"), (re.compile(r"g ?/ ?L\b|g L⁻¹"), "g dm⁻³"),
         (re.compile(r"(\d) ?mL\b"), r"\1 cm³"), (re.compile(r"(\d) L\b"), r"\1 dm³"),
         (re.compile(r"\bL⁻¹"), "dm⁻³")]
_ok0 = G.ok_item


def _fix(t):
    t = _NRE.sub(lambda m: _NMAP[m.group(1)], t)
    for a, b in UNITS:
        t = a.sub(b, t)
    return t


def ok_item(it):
    if FOREIGN.search(G.plain(" ".join([it["q"], it.get("e", "")] + list(it["c"])))):
        return False
    it["q"], it["e"] = _fix(it["q"]), _fix(it.get("e", ""))
    it["c"] = [_fix(c) for c in it["c"]]
    return _ok0(it)


G.ok_item = ok_item
NOT_AL = re.compile(r"\b(Hofmann|PCC|Kjeldahl|Carius|Dumas|Werner|Gattermann|[EÉ]tard|Rosenmund|Stephen|Wolff|Clemmensen|Cannizzaro|Reimer|Kolbe|Wurtz|Fittig|Sandmeyer|Hell|normality|Lassaigne|lanthanoid|actinoid)\b")
_ok1 = G.ok_item


def ok_item2(it):
    if NOT_AL.search(G.plain(" ".join([it["q"], it.get("e", "")] + list(it["c"])))):
        return False
    return _ok1(it)


G.ok_item = ok_item2
import uk_gcse_own, uk_alevel_exam_own
uk_gcse_own.MAKERS.update(uk_alevel_exam_own.MAKERS)
BODY_FIX = [(r"\bYear 1[23]\b", "A level"), (r"\bYear (?:7|8|9|1[01])\b", "GCSE"), (r"\bKS[34]\b", "GCSE"),
            (r"\b[Kk]ey [Ss]tage (?:3|4)\b", "GCSE")]
FAQ_BAD = re.compile(r"worksheet|Year \d|KS\d|[Kk]ey [Ss]tage|National Curriculum|programmes? of study|GCSE")
BAD = []


def texts(u):
    body, faq = "", []
    for s in u["src"]:
        p = variant(s, 1)
        if not p:
            continue
        x = json.load(open(p))
        if not body:
            body = x["body_html"]
        for f in x["faq"]:
            if not FAQ_BAD.search(f["q"] + f["a"]) and f["q"] not in [g["q"] for g in faq]:
                faq.append(f)
    return body, faq[:5]


def make(sect, u, sort, dry):
    import uk_alevel_exam_units as UN
    sname, url, std0 = UN.SECT[sect]
    R = random.Random(2800000 + 1000 * (UN.ORDER.index(sect) + 1) + sort)
    got, tot = G.pool(u["src"], 1150, own=u.get("own"))
    sets, n = G.arrange(got, R)
    if not sets:
        BAD.append((u["slug"], "only %d sets (%d unique)" % (n, tot)))
        print("SHORT", u["slug"], n, tot, flush=True)
        return
    body, faq = texts(u)
    for a, b in BODY_FIX:
        body = re.sub(a, b, body)
    title = "A Level %s: %s" % (sname, u["title"])
    seo = "A Level %s: %s – 1000 Exam Practice Questions with Answers" % (sname, u["title"])
    meta = ("Free A level %s revision: 1000 exam-style questions on %s with answers and explanations, from AS basics to full A level standard."
            % (sname, u["short"].lower()))
    for t in (title, u["kb"], u["ks"], seo, meta):
        assert "<" not in t, t
    assert len(title) <= 80 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, u["kb"], u["ks"])
    unit = {"slug": u["slug"], "title": title, "seo_title": seo, "short_title": u["short"], "domain": u["dom"],
            "standard_code": "A level %s: %s" % (sname, u["dom"]), "standard_url": url,
            "standard_text": u["std"] + " (" + std0 + ")",
            "meta_desc": meta, "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": faq, "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    if G.LEAK.search(G.plain(body + " " + " ".join(f["q"] + " " + f["a"] for f in faq))):
        BAD.append((u["slug"], G.LEAK.findall(G.plain(body))[:5]))
    balance(unit["sets"], random.Random("pos:alevel" + u["slug"]))
    print(u["slug"], "unique pool", tot, flush=True)
    if dry:
        if os.environ.get("ALDUMP"):
            json.dump(unit, open(os.path.join(os.environ["ALDUMP"], u["slug"] + ".json"), "w"), ensure_ascii=False, indent=0)
        return
    write_unit("uk", "a-level", sect, unit)


if __name__ == "__main__":
    import uk_alevel_exam_units as UN
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    sect, want = args[0], args[1:]
    for i, u in enumerate(UN.units(sect), 1):
        if not want or u["slug"] in want or str(i) in want:
            make(sect, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
