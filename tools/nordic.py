# -*- coding: utf-8 -*-
"""
スウェーデン語の文をノルウェー語（bokmål）・デンマーク語に訳す共通部品（no_port.py・dk_port.py が使う）。
Apertium（apt-get install apertium-swe-nor apertium-swe-dan）で訳す。
  ・数は訳す前に記号（Zq…）に置きかえて守る（Apertium は 56 を「56.」にするため）
  ・PHRASE：Apertium がまちがえる言い回しは、訳す前に訳した形の記号に置きかえる
  ・POST：訳したあとの直し（正規表現）
  ・aria-label の中も訳す。<span class='code'> の中は訳さない
  ・結果は SB/nordic_<pair>.json にためる（同じ文は 1 回だけ訳す）
"""
import json
import os
import re
import subprocess

CACHE_DIR = "/tmp/claude-0/ie_sb"
SEP = "\n<p>zzsep</p>\n"   # a word, so Apertium never moves words across it (an <hr> lets nob-dan join segments)
_NUM = re.compile(r"\d+(?:[  ]\d{3})*(?:,\d+)?")
# math tokens: letters mixed with digits or super/subscripts (a², 2ab, x³, f′(x), aⁿ)
_SUP = "²³¹⁰⁴⁵⁶⁷⁸⁹ⁿˣʸᵏᵐ⁻⁺′″₀₁₂₃₄₅₆₇₈₉"
_MATH = re.compile(r"(?<![\w%s])(?=[\w%s]*[%s\d])(?=[\w%s]*[A-Za-zα-ω%s])[\w%s]+(?![\w%s])" % ((_SUP,) * 7))
_CODE = re.compile(r"<span class='code'>.*?</span>(?!</span>)", re.S)


def _ph(i):
    s = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(97 + r) + s
    return "Zq" + s + "q"


_PH_RE = re.compile(r"Zq([a-z]+)q")


class Tr:
    def __init__(self, pair, phrase, post, words=None, protect_en=False):
        self.protect_en = protect_en
        self.pair = pair
        self.phrase = [(re.compile(a), b) for a, b in sorted(phrase, key=lambda x: -len(re.sub(r"\(\?<?[!=][^)]*\)|\\b|\\", "", x[0])))]       # (Swedish regex, target text)
        # one combined pre-check so that strings without any phrase skip the loop
        self._any = re.compile("|".join("(?:%s)" % a for a, _b in phrase))
        self.post = [(re.compile(a), b) for a, b in post]              # (regex, replacement) on target
        self.words = words or {}
        self.file = os.path.join(CACHE_DIR, "nordic_%s.json" % pair)
        self.cache = json.load(open(self.file)) if os.path.exists(self.file) else {}
        self.unknown = {}
        if self.words:
            self._wre = re.compile(r"(?<![\w-])(" + "|".join(sorted(map(re.escape, self.words), key=len, reverse=True)) + r")(?![\w-])", re.I)

    def save(self):
        json.dump(self.cache, open(self.file, "w"), ensure_ascii=False)

    # --- protect numbers, code and fixed phrases ---
    def _protect(self, s):
        keep = []

        def put(x):
            keep.append(x)
            return _ph(len(keep) - 1)
        s = _CODE.sub(lambda m: put(m.group(0)), s)
        s = re.sub(r"\{[^{}]*\}|%[sd]|%\.\d+f", lambda m: put(m.group(0)), s)
        for a, b in (self.phrase if self._any.search(s) else ()):
            s = a.sub(lambda m, b=b: put(b(m) if callable(b) else (m.expand(b) if "\\" in b else b)), s)
        parts = re.split(r"(<[^>]*>)", s)
        if self.protect_en:
            parts = [p if p.startswith("<") else english_runs(p, put) for p in parts]
        parts = [p if p.startswith("<") else _MATH.sub(lambda m: put(m.group(0)), p) for p in parts]
        s = "".join(p if p.startswith("<") else _NUM.sub(lambda m: put(m.group(0)), p) for p in parts)
        return s, keep

    def _one(self, chunk):
        r = subprocess.run(["apertium", "-f", "html", self.pair], input=SEP.join(chunk), capture_output=True, text=True)
        res = [x.strip("\n") for x in re.split(r"<p>\*?zzsep</p>", r.stdout)]
        if len(res) != len(chunk):
            res = [subprocess.run(["apertium", "-f", "html", self.pair], input=c, capture_output=True, text=True).stdout.strip("\n") for c in chunk]
        return res

    def _run(self, strs):
        from concurrent.futures import ThreadPoolExecutor
        chunks = [strs[i:i + 1000] for i in range(0, len(strs), 1000)]
        with ThreadPoolExecutor(os.cpu_count() or 4) as ex:
            res = list(ex.map(self._one, chunks))
        return [x for r in res for x in r]

    def translate(self, strings):
        todo = sorted({s for s in strings if s and s not in self.cache})
        if todo:
            prot = [self._protect(s) for s in todo]
            # aria-label values are translated separately
            labels = sorted({v for p, _k in prot for v in re.findall(r"aria-label='([^']*)'", p)})
            lab_t = {}
            if labels:
                lp = []
                for l in labels:
                    nums = []
                    lp.append((_NUM.sub(lambda m: (nums.append(m.group(0)), "Zw" + _ph(len(nums) - 1)[2:-1] + "w")[1], l), nums))
                for l, (p, nums), t in zip(labels, lp, self._run([p for p, _n in lp])):
                    lab_t[l] = re.sub(r"Zw([a-z]+)w", lambda m: nums[_idx(m.group(1))] if _idx(m.group(1)) < len(nums) else m.group(0), t)
            res = self._run([p for p, _k in prot])
            for s, (p, keep), t in zip(todo, prot, res):
                for w in re.findall(r"(?<![\w])\*(\w+)", t):
                    self.unknown[w] = self.unknown.get(w, 0) + 1
                t = "".join(x if x.startswith("<") else re.sub(r"(?<![\w])[*#@](?=\w)", "", x) for x in re.split(r"(<[^>]*>)", t))
                t = re.sub(r"(?<=[\s(>])[*@](?=\w)", "", t)
                t = re.sub(r"aria-label='([^']*)'", lambda m: "aria-label='%s'" % re.sub(r"(?<![\w])[*#@](?=\w)", "", lab_t.get(_unprot_label(m.group(1)), m.group(1))), t)
                t = _PH_RE.sub(lambda m: keep[_idx(m.group(1))] if _idx(m.group(1)) < len(keep) else m.group(0), t)
                t = _PH_RE.sub(lambda m: keep[_idx(m.group(1))] if _idx(m.group(1)) < len(keep) else m.group(0), t)
                self.cache[s] = t
        return {s: self.fix(self.cache[s]) if s in self.cache else s for s in strings}

    def fix(self, t):
        parts = re.split(r"(<span class='code'>.*?</span>(?!</span>)|<[^>]*>)", t, flags=re.S)
        out = []
        for p in parts:
            if p.startswith("<"):
                if "aria-label='" in p and self.words:
                    p = re.sub(r"aria-label='([^']*)'", lambda m: "aria-label='%s'" % self._wre.sub(lambda w: _case(w.group(0), self.words[w.group(0).lower()]), m.group(1)), p)
                out.append(p)
                continue
            for a, b in self.post:
                p = a.sub(b, p)
            if self.words:
                p = self._wre.sub(lambda m: _case(m.group(0), self.words[m.group(0).lower()]), p)
            out.append(p)
        return "".join(out)


_W = re.compile(r"[A-Za-zÀ-ÿ’']+")
SRC_LANG = ["sv"]


def _lab(w):
    from wordfreq import zipf_frequency as z
    lw = w.lower().replace("’", "'")
    e, v = z(lw, "en"), z(lw, SRC_LANG[0])
    if lw in ("i", "a") and w in ("I", "a"):
        return "A"
    if e - v > 0.8 or (e >= 2.5 and v == 0):
        return "E"
    if v - e > 0.4 or (v >= 2.5 and e == 0):
        return "S"
    return "A"


def english_runs(text, put):
    """protect runs of English words (with the spaces and punctuation between them)"""
    toks = list(_W.finditer(text))
    if not toks:
        return text
    lab = [_lab(m.group(0)) for m in toks]
    runs, i = [], 0
    while i < len(toks):
        if lab[i] == "S":
            i += 1
            continue
        j = i
        while j + 1 < len(toks) and lab[j + 1] != "S" and re.fullmatch(r"[\s,!?.’'()\-–—]*", text[toks[j].end():toks[j + 1].start()]):
            j += 1
        if "E" in lab[i:j + 1]:
            runs.append((toks[i].start(), toks[j].end()))
        i = j + 1
    out, last = [], 0
    for a, b in runs:
        out.append(text[last:a])
        out.append(put(text[a:b]))
        last = b
    out.append(text[last:])
    return "".join(out)


def _case(src, dst):
    return dst[:1].upper() + dst[1:] if src[:1].isupper() else dst


def _idx(s):
    n = 0
    for ch in s:
        n = n * 26 + (ord(ch) - 96)
    return n - 1


def _unprot_label(s):
    return s


def walk_strings(u):
    """all text strings of a unit"""
    out = [u.get(k, "") for k in ("title", "short_title", "seo_title", "domain", "standard_text", "meta_desc", "key_big", "key_sub", "body_html")]
    for f in u.get("faq", []):
        out += [f["q"], f["a"]]
    for st in u.get("sets", []):
        out.append(st["title"])
        for it in st["items"]:
            out += [it["q"], it["e"]] + list(it["c"])
    return [s for s in out if isinstance(s, str) and s]


def apply(u, m):
    g = lambda s: m.get(s, s) if isinstance(s, str) else s
    v = dict(u)
    for k in ("title", "short_title", "seo_title", "domain", "standard_text", "meta_desc", "key_big", "key_sub", "body_html"):
        if k in v:
            v[k] = g(v[k])
    v["faq"] = [{"q": g(f["q"]), "a": g(f["a"])} for f in u.get("faq", [])]
    v["sets"] = [{"title": g(st["title"]), "items": [dict(it, q=g(it["q"]), e=g(it["e"]), c=[g(c) for c in it["c"]]) for it in st["items"]]} for st in u["sets"]]
    return v
