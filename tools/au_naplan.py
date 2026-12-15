# -*- coding: utf-8 -*-
"""
NAPLAN (Australia's National Assessment Program - Literacy and Numeracy, Years 3, 5, 7 and 9) - country `au`, subject `naplan`,
grades = tests (numeracy, reading, conventions-of-language). Writing is an extended response and is not included.
One unit = one question type with 1000 questions (50 sets x 20, easy -> test level), built with the uk_11p Gen engine.
Most question makers are the KS2 SATs ones (uk_sats_*): every item is rewritten in Australian style ($ and c, 4536 / 12 345,
quotation marks, Standard Australian English) at the moment it is made; items about imperial units, 1c/2c coins or the UK are
thrown away and made again. Units only for NAPLAN (chance, money) are in au_naplan_nu.
Runner:  python3 au_naplan.py numeracy [slug|number ...] [--dry]     seed: 820000 + 10000 x test + sort
"""
import random as _rnd
from ws_common import balance as _bal
import importlib
import re
import sys
import uk_11p
from uk_11p import Gen, plain
from ws_common import write_unit
import au_port
import au_eng

UPDATED = "2026-12-14"
URL = "https://www.nap.edu.au/naplan"
SECT = {"numeracy": (1, "Numeracy", [("uk_sats_ar", None), ("uk_sats_mr", None), ("uk_sats_mr2", None), ("au_naplan_nu", None)]),
        "reading": (2, "Reading", [("uk_sats_rd", None)]),
        "conventions-of-language": (3, "Conventions of Language", [("uk_sats_gps", None), ("uk_sats_gps2", None)])}
RENAME = {"inverted-commas": "quotation-marks", "standard-english-and-formality": "standard-australian-english-and-formality"}
IMPERIAL = re.compile(r"\binch(es)?\b|\d+ ?(feet|foot|ft)\b|\d+ ?yards?\b|\d[\d,.]* ?miles?\b|miles? (an|per) hour|\bmph\b|\bpints?\b|\bgallons?\b|\bounces?\b|\boz\b|\blb\b|"
                      r"\d+ ?stones?\b|pounds? \(lb|\b[12]p coins?|\b[12]p\b|\bVAT\b", re.I)
PH = [("county final", "state final"), ("The reasoning papers test", "The numeracy test tests"), ("The arithmetic paper tests", "The numeracy test tests"), ("KS2 SATs", "NAPLAN"), ("the SATs", "NAPLAN"), ("The SATs", "NAPLAN"), ("SATs", "NAPLAN"), ("SATS", "NAPLAN"),
      ("the arithmetic paper", "the numeracy test"), ("The arithmetic paper", "The numeracy test"), ("arithmetic paper", "numeracy test"),
      ("the reasoning papers", "the numeracy test"), ("The reasoning papers", "The numeracy test"), ("reasoning papers", "numeracy test"),
      ("Paper 1", "the numeracy test"), ("Papers 2 and 3", "the numeracy test"),
      ("the GPS test", "the language conventions test"), ("The GPS test", "The language conventions test"),
      ("the grammar, punctuation and spelling test", "the language conventions test"),
      ("The grammar, punctuation and spelling test", "The language conventions test"),
      ("in Year 6", "in Years 5 to 9"), ("by the end of Year 6", "by Year 7"), ("Year 6", "Year 5"), ("key stage 2", "primary school"), ("Key stage 2", "Primary school"),
      ("KS2", "primary"), ("England", "Australia"), ("English schools", "Australian schools"), ("British", "Australian")]
LEAK = re.compile(au_port.LEAKS.pattern + "|" + au_eng.LEAKS.pattern + r"|\bpints?\b|\b[12]c coins?|\b[12]c\b(?! ?[×x÷])|\bRoman", re.I)
NAMES = None
POST = [("NAPLAN maths reasoning practice", "NAPLAN numeracy practice"), ("NAPLAN arithmetic practice", "NAPLAN numeracy practice"),
        ("NAPLAN Reasoning:", "NAPLAN Numeracy:"), ("NAPLAN Arithmetic:", "NAPLAN Numeracy:"), ("NAPLAN maths", "NAPLAN numeracy")]
FIX = {"spelling": [(r" \(Paper 2 Practice\)", ""), (r"the Year 3–6 statutory spelling words", "commonly misspelt words"),
                    (r"The spelling paper has 20 words read aloud in sentences\. Learn the statutory word lists for Years 3–6 and the common patterns:",
                     "NAPLAN spelling questions ask you to spot and correct misspelt words in sentences. Learn commonly misspelt words and the common patterns:"),
                    (r"the Year 3–6 statutory word lists", "lists of commonly misspelt words"),
                    (r"The Year 3–4 and Year 5–6 statutory word lists in the National Curriculum, and the spelling patterns\.",
                     "Commonly misspelt words such as necessary, separate and accommodate, and the spelling patterns.")],
       "standard-english-and-formality": [(r"Standard English, Formal Language and the Subjunctive", "Standard English and Formal Language")],
       "place-value-rounding-and-negative-numbers": [
           (r", negative numbers and Roman numerals,", " and negative numbers,"),
           (r" Roman numerals subtract when small comes before big\.", " Compare numbers digit by digit from the left."),
           (r" For <b>Roman numerals</b>.*?CM = 900\.", ""),
           (r"<div class='sn-ex'><span class='sn-ex-t'>Example</span><p class='sn-ex-q'>MCMXCIV.*?</div>", ""),
           (r"<li>Reading XC as 110 instead of 90\.</li>", "<li>Lining up decimals by the last digit instead of the decimal point.</li>"),
           (r" and read Roman numerals to 1,000 \(M\)", ""),
           (r"Do I need to know Roman numerals\?", "How do I compare decimals?"),
           (r"Yes, up to M \(1,000\), and you should be able to read years such as MMXXVI \(2026\)\.",
            "Line up the decimal points and compare digit by digit from the left: 0.45 is greater than 0.405 because both have 4 tenths, but 5 hundredths is more than 0 hundredths.")],
       "measures-and-conversions": [
           (r", miles and kilometres, and time", " and time"), (r" 5 miles is about 8 km\.", ""), (r"; convert between miles and kilometres", ""),
           (r"Do I need to know imperial units\?", "Which units are used?"),
           (r"Yes, roughly: 5 miles .*? you need\.", "Metric units: mm, cm, m and km for length; g, kg and t for mass; mL, L and kL for capacity.")]}


AUW = [("pence", "cents"), ("pounds", "dollars"), ("pound", "dollar"), ("pupils", "students"), ("Pupils", "Students"), ("pupil", "student"),
       ("Standard English", "Standard Australian English"), ("inverted commas", "quotation marks"), ("Inverted commas", "Quotation marks"),
       ("Inverted Commas", "Quotation Marks"), ("inverted comma", "quotation mark"), ("lorry", "truck"), ("lorries", "trucks"),
       ("pavement", "footpath"), ("a rubber", "an eraser"), ("rubbers", "erasers"), ("crisps", "chips"), ("trainers", "runners"), ("coach", "bus"), ("Coach", "Bus"), ("coaches", "buses")]


def conv(s):
    if not isinstance(s, str):
        return s
    from uk_sci import uk_text
    for a, b in PH + au_eng.PH:
        s = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, s)
    parts = re.split(r"(<[^>]+>)", s)
    out = []
    for p in parts:
        if not p.startswith("<"):
            p = re.sub(r"£(?=\s?[\d−-]|<i>)", "$", p)
            p = re.sub(r"(?<![\d ])(\s)miles\b", r"\1kilometres", p)
            p = re.sub(r"(?<![\d ])(\s)mile\b", r"\1kilometre", p)
            for a, b in AUW:
                p = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, p)
            p = au_port._group(re.sub(r"(?<![\w.])(\d+)p\b", r"\1c", p))
            p = re.sub(r"(\d)[.:](\d\d) ?([ap])\.?m\.?(?!\w)", r"\1:\2 \3m", p)
            p = re.sub(r"(\d) ?([ap])\.?m\.?(?![\w.])", r"\1 \2m", p)
            p = re.sub(r"(\d)\s?ml\b", "\\1\u00a0mL", p)
            p = re.sub(r"\bml\b", "mL", p)
            p = re.sub(r"(\d)\s?l\b(?!')", "\\1\u00a0L", p)
            for a, b in POST:
                p = p.replace(a, b)
        out.append(p)
    return uk_text("".join(out))


def leak(t):
    t = re.sub(r"<svg\b.*?</svg>", " ", t, flags=re.S)
    return LEAK.search(re.sub(r"<[^>]+>", " ", t))


def wrap(fn):
    def f(R, lv):
        it = fn(R, lv)
        if not it:
            return None
        raw = plain(it["q"] + " " + " ".join(str(c) for c in it["c"]) + " " + it["e"])
        if IMPERIAL.search(raw):
            return None
        it = dict(it)
        it["q"], it["e"] = conv(it["q"]), conv(it["e"])
        it["c"] = [conv(str(c)) for c in it["c"]]
        if len(set(it["c"])) != len(it["c"]):
            return None
        if leak(it["q"] + " " + " ".join(it["c"]) + " " + it["e"]):
            return None
        return it
    return f


class NGen(Gen):
    def sets(self, makers):
        return Gen.sets(self, [(w, wrap(fn)) for w, fn in makers])


BAD = []


def make(sect, slug, sort, d, dom, dry):
    n, sname, _ = SECT[sect]
    short = conv(d["short"])
    title = conv(d["title"])
    seo = "NAPLAN %s: %s – 1000 Practice Questions" % (sname, short)
    meta, kb, ks, std, body = (conv(d[k]) for k in ("meta", "kb", "ks", "std", "body"))
    faq = [(conv(a), conv(b)) for a, b in d["faq"]]
    std = re.sub(r"\s*\((?:practice|in the style)[^)]*\)\s*$", "", std).rstrip(".")
    dom_rx = r"\s*\((?:content domain )?2[a-h]\)| for content domain 2[a-h]| \(?content domain 2[a-h]\)?"
    title, meta, std, short = (re.sub(dom_rx, "", x) for x in (title, meta, std, short))
    title = re.sub(r"^NAPLAN [^:]+: ", "NAPLAN %s: " % sname, title)
    if len(title) > 70:
        title = re.sub(r"^NAPLAN [^:]+: ", "NAPLAN: ", title)
    for k in (title, seo, short, meta, kb, ks):
        assert "<" not in k, k
    nb = len(BAD)
    for t in [title, meta, kb, ks, body, std, short] + [x for f in faq for x in f]:
        m = leak(t)
        if m:
            BAD.append((slug, m.group(0), plain(t)[:160]))
    if len(BAD) > nb:
        return
    assert len(title) <= 70 and len(kb) <= 60 and len(ks) <= 150, (title, kb, ks)
    if dry:
        return
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": dom,
            "standard_code": "NAPLAN %s: %s" % (sname, short), "standard_url": URL + "/" + ("numeracy" if n == 1 else "reading" if n == 2 else "conventions-of-language"),
            "standard_text": std + ". (Practice in the style of NAPLAN, the national tests taken in Years 3, 5, 7 and 9.)",
            "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": d["sets"], "pdf_url": "", "sort": sort, "updated": UPDATED}
    _bal(unit["sets"], _rnd.Random("pos:" + unit["slug"]))  # spread the correct answers over A-D
    write_unit("au", "naplan", sect, unit)


def units(sect):
    out = []
    for f, _ in SECT[sect][2]:
        for slug, sort, fn, dom in importlib.import_module(f).UNITS:
            out.append((RENAME.get(slug, slug), slug, fn, dom))
    return [(s, i + 1, o, fn, dom) for i, (s, o, fn, dom) in enumerate(out)]


CAPPED = {"sentence-types", "clauses-and-conjunctions", "figurative-language", "spelling"}   # 同じ問いと正解が何度も出ないように


def build(sect, slug, sort, fn, dom, dry=False, old=None):
    G = NGen(820000 + 10000 * SECT[sect][0] + sort)
    if slug in CAPPED:
        G.cap = 3
    d = fn(G)
    for a, b in FIX.get(old or slug, []):
        for k in ("meta", "kb", "ks", "body", "std", "title", "short"):
            d[k] = re.sub(a, b, d[k], flags=re.S)
        d["faq"] = [(re.sub(a, b, x, flags=re.S), re.sub(a, b, y, flags=re.S)) for x, y in d["faq"]]
    make(sect, slug, sort, d, dom, dry)


if __name__ == "__main__":
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    s, want = args[0], args[1:]
    if s == "reading":
        import au_naplan_rd
        au_naplan_rd.patch()
    for slug, sort, old, fn, dom in units(s):
        if not want or slug in want or str(sort) in want:
            build(s, slug, sort, fn, dom, dry, old)
            print("ok", slug)
    for b in BAD:
        print("BAD", b)
