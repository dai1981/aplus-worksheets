# -*- coding: utf-8 -*-
"""
UK 11+ (grammar school entrance tests) - country `uk`, subject `11-plus`, grades = sections
(verbal-reasoning, non-verbal-reasoning, maths, english). One unit = one question type with 1000
questions (50 sets x 20, easy -> hard). All questions are generated here and written for this site.
Runner:  python3 uk_11p.py verbal-reasoning [slug|number ...]   seed: 700000 + 10000 x section + sort
"""
import random as _rnd
from ws_common import balance as _bal
import importlib
import random
import re
import sys
from sci_common import item, lesson   # noqa: F401
from ws_common import write_unit

UPDATED = "2026-12-12"
SECT = {"verbal-reasoning": (1, "Verbal Reasoning", ["uk_11p_vr", "uk_11p_vr2"]),
        "non-verbal-reasoning": (2, "Non-verbal Reasoning", ["uk_11p_nvr", "uk_11p_nvr2"]),
        "maths": (3, "Maths", ["uk_11p_ma", "uk_11p_ma2"]),
        "english": (4, "English", ["uk_11p_en", "uk_11p_en2", "uk_11p_en3"])}
DOM = {"letter-series": "Sequences", "number-series": "Sequences", "letter-codes": "Codes", "number-codes": "Codes",
       "letter-analogies": "Letter patterns", "alphabet-positions": "Letter patterns",
       "number-connections": "Number logic", "letters-for-numbers": "Number logic", "complete-the-sum": "Number logic",
       "hidden-words": "Spelling and words", "missing-letter": "Spelling and words", "move-a-letter": "Spelling and words",
       "compound-words": "Spelling and words", "missing-three-letters": "Spelling and words", "word-ladders": "Spelling and words",
       "series": "Patterns and sequences", "complete-the-grid": "Patterns and sequences", "analogies": "Patterns and sequences",
       "odd-one-out": "Shared features", "similarities": "Shared features", "codes": "Shared features",
       "reflections": "Spatial reasoning", "rotations": "Spatial reasoning", "cube-nets": "Spatial reasoning", "fold-and-punch": "Spatial reasoning",
       "arithmetic": "Number", "place-value-and-rounding": "Number", "number-properties": "Number",
       "fractions": "Fractions, decimals and percentages", "decimals-and-percentages": "Fractions, decimals and percentages",
       "ratio-and-proportion": "Ratio and algebra", "algebra": "Ratio and algebra", "sequences": "Ratio and algebra",
       "word-problems": "Problem solving", "measures-and-time": "Measures and geometry", "area-perimeter-and-volume": "Measures and geometry",
       "angles-and-shapes": "Measures and geometry", "data-and-probability": "Statistics",
       "comprehension-fiction": "Comprehension", "comprehension-non-fiction": "Comprehension",
       "spelling": "Spelling and punctuation", "punctuation": "Spelling and punctuation",
       "grammar": "Grammar", "word-classes": "Grammar",
       "homophones": "Vocabulary", "prefixes-and-suffixes": "Vocabulary", "figurative-language": "Vocabulary",
       "synonyms": "Word meanings", "antonyms": "Word meanings", "odd-two-out": "Word meanings", "word-analogies": "Word meanings"}
TIERS = ["Starter", "Core", "Stretch", "Challenge", "Exam level"]
US = re.compile(r"\b(color|colors|favorite|behavior|center|liter|meter|gray|mom|math|program|organize|realize|recognize|theater|traveled|candy|cookie)\b", re.I)


BADW = re.compile(r"(ASS|SEX|FUK|FUC|FCK|CUM|TIT|DIK|DIC|COK|KKK|NAZI|FAG|NIG|PIS|CRAP|DAMN|HELL|SHIT|SLUT|RAPE|KILL|HOE|WTF|GAY|BUM|POO|PEE|WEE|NOB|TWAT|CNT|SUX|SUC|SUK|XXX)")


def rude(it):
    """random letter groups and codes must not spell rude words"""
    for t in [it["q"]] + [str(c) for c in it["c"]]:
        for tok in re.findall(r"[A-Z]{3,}", plain(t)):
            if BADW.search(tok):
                return True
    return False


def plain(t):
    return re.sub(r"<[^>]+>", " ", t)


class Gen:
    """Makes 1000 different questions: maker(R, level) -> item or None. level runs 0..1 over the 50 sets."""

    def __init__(self, seed):
        self.R = random.Random(seed)
        self.seen = set()
        self.cap = None          # 同じ問題文と正解の組を何回まで出すか（図の問題は数えない）。None は制限なし
        self.rep = {}

    def sets(self, makers):
        """makers: [(weight, fn)] - each set mixes them; fn(R, lv) returns an item (or None to try again)."""
        out = []
        tot = sum(w for w, _ in makers)
        for si in range(50):
            lv = si / 49.0
            items, tries = [], 0
            while len(items) < 20:
                tries += 1
                assert tries < 20000, ("not enough questions", si, len(items))
                r = self.R.random() * tot
                for w, fn in makers:
                    r -= w
                    if r <= 0:
                        break
                it = fn(self.R, lv)
                if not it or rude(it):
                    continue
                k = plain(it["q"]).strip() + "|" + it.pop("key", "") + "|" + str(it["c"][0])
                k = re.sub(r"\s+", " ", k)
                if k in self.seen:
                    continue
                if self.cap and "<svg" not in it["q"]:
                    rk = re.sub(r"\s+", " ", plain(it["q"]).strip() + "|" + plain(str(it["c"][0])))
                    if self.rep.get(rk, 0) >= self.cap + tries // 3000:
                        continue
                    self.rep[rk] = self.rep.get(rk, 0) + 1
                self.seen.add(k)
                items.append(it)
            out.append({"title": "%s %d" % (TIERS[si // 10], si % 10 + 1), "items": items})
        return out


def make(sect, slug, sort, short, title, meta, kb, ks, std, body, faq, sets, dom):
    n, sname, _ = SECT[sect]
    seo = "11+ %s: %s – 1000 Practice Questions" % (sname, short)
    for k in (title, seo, short, meta, kb, ks):
        assert "<" not in k, k
    assert len(title) <= 70 and len(kb) <= 60 and len(ks) <= 150, (title, kb, ks)
    texts = [title, meta, kb, ks, body, std] + [x for f in faq for x in f]
    for s in sets:
        for it in s["items"]:
            texts += [it["q"], it["e"]] + [str(c) for c in it["c"]]
    for t in texts:
        m = US.search(re.sub(r"\b[A-Z]{2,}\b", " ", plain(t)))
        assert not m, (slug, m.group(0), t[:100])
        assert "\\" not in t, t[:80]
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": dom,
            "standard_code": "11+ %s: %s" % (sname, short), "standard_url": "",
            "standard_text": std + " (practice in the style of the 11+ tests used for grammar school entry in England)",
            "meta_desc": meta, "key_big": kb, "key_sub": ks, "body_html": body,
            "faq": [{"q": a, "a": b} for a, b in faq], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    _bal(unit["sets"], _rnd.Random("pos:" + unit["slug"]))  # spread the correct answers over A-D
    write_unit("uk", "11-plus", sect, unit)


def units(sect):
    out = []
    for f in SECT[sect][2]:
        out += importlib.import_module(f).UNITS
    return out


CAPPED = {"sentence-types", "clauses-and-conjunctions", "figurative-language", "spelling"}   # 同じ問いと正解が何度も出ないように


def build(sect, slug, sort, fn):
    G = Gen(700000 + 10000 * SECT[sect][0] + sort)
    if slug in CAPPED:
        G.cap = 3
    d = fn(G)
    make(sect, slug, sort, d["short"], d["title"], d["meta"], d["kb"], d["ks"], d["std"], d["body"], d["faq"], d["sets"], DOM[slug])


if __name__ == "__main__":
    s = sys.argv[1]
    want = sys.argv[2:]
    for slug, sort, fn in units(s):
        if not want or slug in want or str(sort) in want:
            build(s, slug, sort, fn)
