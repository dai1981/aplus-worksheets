# -*- coding: utf-8 -*-
"""
Australia (NSW): HSC practice, 1000 questions per unit (50 sets × 20, Year 11 basics → HSC exam level).
country `au`, subject `hsc` (name "HSC"), grade = the HSC course:
  mathematics-standard-2, mathematics-advanced, mathematics-extension-1, mathematics-extension-2,
  biology, chemistry, physics, earth-and-environmental-science

  python3 tools/au_hsc_exam.py mathematics-advanced [slug|n …] [--dry]

The engine is the GCSE one (uk_gcse_exam: sandbox, seed-shifted variants, pooling, 50 sets by level). Sources are this
site's senior units (Australia first; UK, India, Singapore, Canada and the US where the Australian units are not enough),
listed in tools/au_hsc_exam_units.py, plus own makers (au_hsc_exam_own: finance, networks). Variants are numbered from 801
so they differ from the GCSE (1–) and A level (501–) ones. Every item is turned into Australian wording: Australian names,
$ and c, mol L⁻¹, L and mL in chemistry and biology, British spelling, 12 345. Items about another country are dropped.
seed: 2900000 + 1000 × course + sort.
"""
import json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import uk_gcse_exam as G
from ws_common import write_unit, balance

UPDATED = "2026-12-18"
OFF = 800
SUBJ = [""]
G.LEAK = re.compile(r"\b(A[ -]level|AS level|GCSE|KS[1-5]\b|[Kk]ey [Ss]tage|SATs?\b|11\+|National Curriculum|programmes? of study|Year 13|NCERT|CBSE|O-Level|"
                    r"Class 1[12]\b|Grade \d|JC \d|Secondary [1-4]\b|AQA|OCR|Edexcel)")
_variant = G.variant


def variant(src, k):
    return _variant(src, k + OFF)


G.variant = variant
_cmd0 = G._cmd


def _cmd(src):
    subj, grade, slug = src
    T = os.path.join(G.SB, "tools")
    if subj == "gen":
        parts = grade.split()
        return [os.path.join(T, parts[0])] + parts[1:], os.path.join(G.SB, "content", *slug.split("/")) + ".json"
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
import au_hs, au_port, in_common, uk_ks3
from uk_sci import uk_text

_PAIRS = au_port._names() + [(a, b) for a, b in zip(in_common.GIRLS + in_common.BOYS, au_hs.GIRLS + au_hs.BOYS)
                             if a not in au_hs.GIRLS + au_hs.BOYS]
import za_common
_AUN = au_hs.GIRLS + au_hs.BOYS
_PAIRS += [(a, _AUN[i % len(_AUN)]) for i, a in enumerate(za_common.GIRLS + za_common.BOYS) if a not in _AUN]
_NMAP = {}
for a, b in _PAIRS:
    _NMAP.setdefault(a, b)
_NRE = re.compile(r"(?<![\w-])(%s)(?![\w-])" % "|".join(sorted(map(re.escape, _NMAP), key=len, reverse=True)))
G.NAMES = re.compile(r"\b(%s)\b" % "|".join(sorted(set(au_hs.GIRLS + au_hs.BOYS + uk_ks3.GIRLS + uk_ks3.BOYS), key=len, reverse=True)))
FOREIGN = re.compile(r"\b(India|Indian(?! Ocean| Plate| plate| ocean)|Delhi|Mumbai|Jaipur|Chennai|Kolkata|Pune|Lucknow|Bhopal|Kochi|Indore|Patna|Nagpur|Bengaluru|rupees?|paise|lakh|crore|"
                     r"Singapore|Singaporean|MRT|HDB|Sentosa|Jurong|Britain|British|England|English Channel|UK|NHS|VAT|Scotland|Wales|Thames|"
                     r"Canada|Canadian|Ontario|Toronto|Vancouver|Alberta|Quebec|U\.S\.|USA|Texas|California|Florida|"
                     r"Nigeria|South Africa|Johannesburg|Cape Town|rand|Philippines|"
                     r"miles?|mph|feet|foot|inch(?:es)?|gallons?|pounds?|ounces?|Fahrenheit|°F|RTP|STP)\b|\bU\.S\.|₹|£|\bpence\b|\b\d+p\b|22\.4|\b24 (?:dm³|L)\b")
NOT_HSC = re.compile(r"\b(Hofmann|PCC|Kjeldahl|Carius|Dumas|Werner|Gattermann|[EÉ]tard|Rosenmund|Stephen|Wolff|Clemmensen|Cannizzaro|Reimer|Kolbe|Wurtz|"
                     r"Fittig|Sandmeyer|Hell|normality|Lassaigne|lanthanoid|actinoid|metre bridge|potentiometer|integrating factor|H₀|H0|H₁|H1|hypothesis|significance level|critical region)\b")
UNITS = [(re.compile(r"mol ?/ ?L\b|mol dm⁻³|mol ?/ ?dm³|mol dm\^-3"), "mol L⁻¹"), (re.compile(r"g dm⁻³|g ?/ ?dm³"), "g L⁻¹"),
         (re.compile(r"\bdm³"), "L"), (re.compile(r"\bdm⁻³"), "L⁻¹")]
CM3 = re.compile(r"(\d) ?cm³")
ML = re.compile(r"(\d) ?ml\b")
HUGE = re.compile(r"\d{10,}")
_ok0 = G.ok_item


def _seg(t):
    """outside tags: Australian names, $ and number grouping"""
    parts = re.split(r"(<[^>]+>)", t)
    out = []
    for p in parts:
        if not p.startswith("<"):
            p = _NRE.sub(lambda m: _NMAP[m.group(1)], p)
            p = au_port._group(p)
            p = re.sub(r"(?<![\d.,−-])\d{5,}(?![\d.,])", lambda m: au_hs.comma(int(m.group(0))), p)
            p = re.sub(r"(?<![\d,.])(\d),(\d{3})(?!\d|,\d)", r"\1\2", p)
        out.append(p)
    return "".join(out)


def fix(t):
    if not t:
        return t
    t = _seg(t)
    for a, b in UNITS:
        t = a.sub(b, t)
    if SUBJ[0] in ("chemistry", "biology"):
        t = CM3.sub(r"\1 mL", t)
    t = ML.sub(r"\1 mL", t)
    t = t.replace("chlorophyll an ", "chlorophyll a ").replace("license plate", "number plate").replace("License plate", "Number plate")
    t = t.replace("standard form", "scientific notation").replace("Standard form", "Scientific notation")
    t = uk_text(t)
    parts = re.split(r"(<[^>]+>)", t)
    for i, p in enumerate(parts):
        if not p.startswith("<"):
            for a, b in (("counterclockwise", "anticlockwise"), ("Counterclockwise", "Anticlockwise"), ("centered", "centred"), ("center", "centre"), ("Center", "Centre")):
                p = re.sub(r"(?<![\w-])%s" % a, b, p)
            parts[i] = p
    t = "".join(parts)
    if "mathemat" in SUBJ[0]:
        t = re.sub(r"\bQuadrants (IV|III|II|I) and (IV|III|II|I)\b", lambda m: "the %s and %s quadrants" % tuple({"I": "first", "II": "second", "III": "third", "IV": "fourth"}[g] for g in m.groups()), t)
        t = re.sub(r"\b(?:p|P)upils\b", lambda m: "Students" if m.group(0)[0] == "P" else "students", t)
        t = re.sub(r"\b(?:in )?Quadrant (IV|III|II|I)\b", lambda m: ("in " if m.group(0).startswith("in ") else "") + "the " + {"I": "first", "II": "second", "III": "third", "IV": "fourth"}[m.group(1)] + " quadrant", t)
        t = re.sub(r"(?<![A-Za-z])csc(?![a-z])", "cosec", t)
        t = re.sub(r"(^|[.?!:]\s+|<p>|<li>)the (first|second|third|fourth)( and \w+)? quadrant", lambda m: m.group(1) + "The " + m.group(2) + (m.group(3) or "") + " quadrant", t)
    t = re.sub(r"\b(?:p|P)upils\b(?! (?:of|in) the eye)", lambda m: "Students" if m.group(0)[0] == "P" else "students", t) if not SUBJ[0] == "biology" else t
    return t


def ok_item(it):
    txt = G.plain(" ".join([it["q"], it.get("e", "")] + list(it["c"])))
    if not "mathemat" in SUBJ[0] and (re.search(r"\blearners?\b", txt) or re.search(r"(?<![\d,-])\d,\d(?![\d,-])", txt)):
        return False
    if FOREIGN.search(txt) or NOT_HSC.search(txt) or HUGE.search(txt) or (SUBJ[0] == "physics" and re.search(r"[Cc]apacit|[Mm]etre bridge|Young modulus|stress|strain", txt)):
        return False
    it["q"], it["e"] = fix(it["q"]), fix(it.get("e", ""))
    it["c"] = [fix(c) for c in it["c"]]
    return _ok0(it)


G.ok_item = ok_item
import uk_gcse_own, uk_alevel_exam_own, au_hsc_exam_own
uk_gcse_own.MAKERS.update(uk_alevel_exam_own.MAKERS)
uk_gcse_own.MAKERS.update(au_hsc_exam_own.MAKERS)
BODY_FIX = [(r"\bA[ -]level\b", "HSC"), (r"\bAS level\b", "Year 11"), (r"\bYear 13\b", "Year 12"), (r"\bGCSE\b", "Year 10"),
            (r"\bKS[34]\b", "Years 7–10"), (r"\b[Kk]ey [Ss]tage [34]\b", "Years 7–10"), (r"\bClass 11\b", "Year 11"), (r"\bClass 12\b", "Year 12")]
FAQ_BAD = re.compile(r"worksheet|KS\d|[Kk]ey [Ss]tage|National Curriculum|programmes? of study|GCSE|A[ -]level|NCERT|CBSE|Class 1[12]|Grade \d|"
                     r"Australian Curriculum|v9|Senior Secondary")
BAD = []


def texts(u):
    body, faq = "", []
    for s in u["src"]:
        p = variant(s, 1)
        if not p:
            continue
        x = json.load(open(p))
        b = x["body_html"]
        if not body and not FOREIGN.search(G.plain(b)) and not NOT_HSC.search(G.plain(b)):
            body = b
        for f in x["faq"]:
            t = f["q"] + " " + f["a"]
            if FAQ_BAD.search(t) or FOREIGN.search(G.plain(t)) or f["q"] in [g["q"] for g in faq]:
                continue
            faq.append({"q": fix(f["q"]), "a": fix(f["a"])})
    if not body:
        x = json.load(open(variant(u["src"][0], 1)))
        body = x["body_html"]
    for a, b in BODY_FIX:
        body = re.sub(a, b, body)
    return fix(body), faq[:5]


def make(sect, u, sort, dry):
    import au_hsc_exam_units as UN
    SUBJ[0] = sect
    sname, url, std0 = UN.SECT[sect]
    R = random.Random(2900000 + 1000 * (UN.ORDER.index(sect) + 1) + sort)
    if u["src"]:
        got, tot = G.pool(u["src"], 1150, own=u.get("own"))
    else:
        got = {"own": G.own_items(u["own"], set(), n=int(u["own"].split(":")[1]) if ":" in u["own"] else 900, tries=60000)}
        tot = len(got["own"])
    sets, n = G.arrange(got, R)
    if not sets:
        BAD.append((u["slug"], "only %d sets (%d unique)" % (n, tot)))
        print("SHORT", u["slug"], n, tot, flush=True)
        return
    if u["src"]:
        body, faq = texts(u)
    else:
        body, faq = u["body"], u["faq"]
    title = "HSC %s: %s" % (sname, u["title"])
    seo = "HSC %s: %s – 1000 Exam Practice Questions with Answers" % (sname, u["title"])
    meta = ("Free HSC %s practice: 1000 exam-style questions on %s with answers and explanations, from Year 11 basics to HSC exam standard."
            % (sname, re.sub(r"^Module \d: ", "", u["short"]).lower()))
    for t in (title, u["kb"], u["ks"], seo, meta):
        assert "<" not in t, t
    assert len(title) <= 100 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, len(u["kb"]), len(u["ks"]))
    unit = {"slug": u["slug"], "title": title, "seo_title": seo, "short_title": re.sub(r"^Module \d: ", "", u["short"]), "domain": u["dom"],
            "standard_code": "HSC %s: %s" % (sname, u["std"].split(",")[0].rstrip(".")), "standard_url": url,
            "standard_text": u["std"] + " (" + std0 + ")",
            "meta_desc": meta, "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": faq, "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    lk = G.LEAK.findall(G.plain(body + " " + " ".join(f["q"] + " " + f["a"] for f in faq)))
    if lk:
        BAD.append((u["slug"], lk[:5]))
    balance(unit["sets"], random.Random("pos:hsc" + u["slug"]))
    print(u["slug"], "unique pool", tot, flush=True)
    if dry:
        if os.environ.get("HSCDUMP"):
            json.dump(unit, open(os.path.join(os.environ["HSCDUMP"], u["slug"] + ".json"), "w"), ensure_ascii=False, indent=0)
        return
    write_unit("au", "hsc", sect, unit)


if __name__ == "__main__":
    import au_hsc_exam_units as UN
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    sect, want = args[0], args[1:]
    for i, u in enumerate(UN.units(sect), 1):
        if not want or u["slug"] in want or str(i) in want:
            make(sect, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)
