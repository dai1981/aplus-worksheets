# -*- coding: utf-8 -*-
"""
Ontario EQAO practice, 1000 questions per unit (50 sets × 20, easy → assessment level).
country `ca-on`, subject `eqao` (name "EQAO"), grade = the assessment:
  grade-3-reading, grade-3-writing, grade-3-mathematics, grade-6-reading, grade-6-writing,
  grade-6-mathematics, grade-9-mathematics, osslt

  python3 tools/ca_eqao.py grade-6-mathematics [slug|n …] [--dry]

Sources (tools/ca_eqao_units.py) are this site's Ontario units, regenerated with shifted seeds in the
uk_gcse_exam sandbox and pooled (duplicates removed, names hidden), then spread over 50 sets by level:
  ("caon-math", "grade-3", slug)   gen_caon_math_g3_*.py (found by the slug inside the file)
  ("caon-hsm", "grade-9", slug)    caon_hsm.py slug
  ("caon-lang", "grade-4", slug)   ca_ela.py on grade-4 slug  (language Grades 1–8, english Grades 9–12)
seed: 3400000 + 1000 × assessment + sort; variants k + 2000.
"""
import glob, json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import uk_gcse_exam as G
from ws_common import write_unit, balance
import ws_common, uk_ks3

UPDATED = "2026-12-18"
OFF = 2000
G.TIMEOUT = 120
G.LEAK = re.compile(r"\b(A[ -]level|GCSE|KS[1-5]\b|[Kk]ey [Ss]tage|SATs?\b|11\+|National Curriculum|programmes? of study|Year \d+|NCERT|CBSE|"
                    r"Common Core|CCSS|STAAR|TEKS|NAPLAN|HST\b|\bVAT\b|£|₹|\bpence\b|miles?\b|mph\b|°F\b|Fahrenheit|U\.S\.|\bUSA\b|Texas|British Columbia|B\.C\.|\bPST\b)")
_variant = G.variant
ROOT = os.path.abspath(os.path.join(HERE, ".."))


def content_variant(src):
    """this site's unit as it is (its 100 questions and the extra questions in "more"), as one variant"""
    path, slug = src[1], src[2]
    dst = os.path.join(G.VAR, "content", path, slug, "1.json")
    if not os.path.exists(dst):
        import ws_common as W
        u = json.load(open(os.path.join(ROOT, "content", path, slug + ".json")))
        sets = W.sets_full(u) if hasattr(W, "sets_full") else None
        if sets is None:
            sets = [dict(s, items=list(s["items"])) for s in u["sets"]]
            if u.get("more"):
                import base64, gzip
                more = json.loads(gzip.decompress(base64.b64decode(u["more"])))
                for s, m in zip(sets, more):
                    s["items"] += m
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        tmp = dst + ".tmp%d" % os.getpid()
        json.dump({"sets": sets, "body_html": u["body_html"], "faq": u["faq"]}, open(tmp, "w"), ensure_ascii=False)
        os.replace(tmp, dst)
    return dst


def variant(src, k):
    if src[0] == "content":
        return content_variant(src) if k == 1 else None
    return _variant(src, k + OFF)


G.variant = variant
_FILES = {}


def caon_file(grade, slug):
    n = grade.split("-")[1]
    if (n, slug) not in _FILES:
        hit = [f for f in sorted(glob.glob(os.path.join(HERE, "gen_caon_math_g%s_*.py" % n)))
               if re.search(r"[\"']%s[\"']" % re.escape(slug), open(f).read())]
        assert hit, ("no generator", grade, slug)
        _FILES[(n, slug)] = os.path.basename(hit[0])
    return _FILES[(n, slug)]


def _cmd(src):
    subj, grade, slug = src
    T = os.path.join(G.SB, "tools")
    C = os.path.join(G.SB, "content", "ca-on")
    if subj == "gen":
        parts = grade.split()
        return [os.path.join(T, parts[0])] + parts[1:], os.path.join(G.SB, "content", *slug.split("/")) + ".json"
    if subj == "caon-math":
        return [os.path.join(T, caon_file(grade, slug))], os.path.join(C, "math", grade, slug + ".json")
    if subj == "caon-hsm":
        return [os.path.join(T, "caon_hsm.py"), slug], os.path.join(C, "math", grade, slug + ".json")
    if subj == "cabc-lang":
        n = int(grade.split("-")[1])
        return ([os.path.join(T, "ca_ela.py"), "bc", grade, slug] if n <= 9 else [os.path.join(T, "cabc_ela_hs.py"), grade, slug],
                os.path.join(G.SB, "content", "ca-bc", "english-language-arts", grade, slug + ".json"))
    if subj == "cabc-hsm":
        return [os.path.join(T, "cabc_hsm.py"), slug], os.path.join(G.SB, "content", "ca-bc", "math", grade, slug + ".json")
    if subj == "caon-lang":
        sub = "english" if int(grade.split("-")[1]) >= 9 else "language"
        return [os.path.join(T, "ca_ela.py"), "on", grade, slug], os.path.join(C, sub, grade, slug + ".json")
    raise ValueError(src)


G._cmd = _cmd
NUM = re.compile(r"(?<![\d,.])(\d{1,3}(?:,\d{3})+)(?!\d|,\d)")
CENT = re.compile(r"(\d)c\b")
AU = [(re.compile(r"\b([Cc])olumn graph"), r"\1olumn graph"), (re.compile(r"\bcolumn graph"), "bar graph"), (re.compile(r"\bColumn graph"), "Bar graph"),
      (re.compile(r"\bmixed numeral"), "mixed number"), (re.compile(r"\bMixed numeral"), "Mixed number")]


def _num(m):
    n = m.group(1).replace(",", "")
    if len(n) <= 4:
        return n
    out = ""
    while len(n) > 3:
        out = "\u00a0" + n[-3:] + out
        n = n[:-3]
    return n + out


def canada(t):
    """US and Australian spelling and number style to the Ontario style (outside tags)"""
    import ca_ela
    parts = re.split(r"(<[^>]+>)", t or "")
    for i, p in enumerate(parts):
        if p.startswith("<"):
            continue
        for a, b in ca_ela._SP:
            p = a.sub(b, p)
        for a, b in AU[2:]:
            p = a.sub(b, p)
        p = NUM.sub(_num, p)
        p = CENT.sub(r"\1¢", p)
        p = re.sub(r"(\$\d+) note(s?)\b", r"\1 bill\2", p)
        p = re.sub(r"\b([Nn])otes and coins\b", lambda m: ("B" if m.group(1) == "N" else "b") + "ills and coins", p)
        parts[i] = p
    return "".join(parts)


_ok0 = G.ok_item
DROP = re.compile(r"\b(inch(?:es)?|feet|foot|yards?|pounds?|ounces?|gallons?|quarts?|pints?|penn(?:y|ies)|sales tax|GST|kookaburras?|koalas?|wombats?|kangaroos?|"
                  r"Fourth of July|Independence Day|Sydney|Melbourne|Brisbane|Perth|Adelaide|Canberra|Darwin|Hobart|Australian?|cricket|AFL|footy|Texas|Texan)\b", re.I)
MATH = [True]


def ok_item(it):
    if MATH[0] and DROP.search(G.plain(" ".join([it["q"], it.get("e", "")] + list(it["c"])))):
        return False
    it["q"], it["e"] = canada(it["q"]), canada(it.get("e", ""))
    it["c"] = [canada(c) for c in it["c"]]
    return _ok0(it)


G.ok_item = ok_item
PREFIX = {("ca-on", "math"): "gen_caon_math_", ("ca-bc", "math"): "gen_cabc_math_", ("us", "math"): "gen_us_math_",
          ("au", "maths"): "gen_au_maths_", ("us-tx", "math"): "gen_ustx_math_"}


def gen_file(path, slug):
    cc, subj, grade = path.split("/")
    pre = PREFIX.get((cc, subj))
    if not pre:
        return None
    code = {"algebra-1": "a1", "geometry": "ge", "algebra-2": "a2", "precalculus": "pc", "kindergarten": "k" if cc == "ca-bc" else "gk", "foundation": "f"}.get(grade) or (("y" if cc == "au" else "g") + grade.split("-")[1])
    for f in sorted(glob.glob(os.path.join(HERE, "%s%s_*.py" % (pre, code)))):
        if re.search(r"[\"']%s[\"']" % re.escape(slug), open(f).read()):
            return os.path.basename(f)
    return None


def X(path, *slugs):
    """this site's unit (as it is) and new variants of it from its generator"""
    out = []
    for slug in slugs:
        assert os.path.exists(os.path.join(ROOT, "content", path, slug + ".json")), (path, slug)
        out.append(("content", path, slug))
        f = gen_file(path, slug)
        if f:
            out.append(("gen", f, path + "/" + slug))
    return out
G.NAMES = re.compile(r"\b(%s)\b" % "|".join(sorted(set(ws_common.GIRLS + ws_common.BOYS + uk_ks3.GIRLS + uk_ks3.BOYS), key=len, reverse=True)))
FAQ_BAD = re.compile(r"worksheet|Common Core|CCSS|Grade \d|Ontario Curriculum|ENG\dW|ENG\dD|MTH1W|strand|curriculum", re.I)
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
            if FAQ_BAD.search(f["q"] + " " + f["a"]) or f["q"] in [g["q"] for g in faq]:
                continue
            faq.append(f)
    return body, faq[:5]


CONF = {"units": "ca_eqao_units", "country": "ca-on", "seed": 3400000, "tag": "eqao"}


def make(sect, u, sort, dry):
    import importlib
    UN = importlib.import_module(CONF["units"])
    sname, url, std0 = UN.SECT[sect][:3]
    label = UN.label(sect)
    MATH[0] = sect.endswith("mathematics") or "numeracy" in sect
    R = random.Random(CONF["seed"] + 1000 * (UN.ORDER.index(sect) + 1) + sort)
    got, tot = G.pool(u["src"], 1150, kmax=u.get("kmax", 64), own=u.get("own"))
    sets, n = G.arrange(got, R)
    if not sets:
        BAD.append((u["slug"], "only %d sets (%d unique)" % (n, tot)))
        print("SHORT", u["slug"], n, tot, flush=True)
        return
    body, faq = texts(u)
    title = "%s: %s" % (label, u["title"])
    seo = "%s – 1000 Practice Questions with Answers" % title
    meta = ("Free %s practice: 1000 assessment-style questions on %s with answers and explanations, from warm-up sets to test level."
            % (label, u["short"].lower()))
    for t in (title, u["kb"], u["ks"], seo, meta):
        assert "<" not in t, t
    assert len(title) <= 90 and len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (title, len(u["kb"]), len(u["ks"]))
    unit = {"slug": u["slug"], "title": title, "seo_title": seo, "short_title": u["short"], "domain": u["dom"],
            "standard_code": "%s: %s" % (label, u["dom"]), "standard_url": url,
            "standard_text": u["std"] + " (" + std0 + ")",
            "meta_desc": meta, "key_big": u["kb"], "key_sub": u["ks"], "body_html": body,
            "faq": faq, "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    lk = G.LEAK.findall(G.plain(body + " " + " ".join(f["q"] + " " + f["a"] for f in faq)))
    if lk:
        BAD.append((u["slug"], lk[:5]))
    balance(unit["sets"], random.Random("pos:" + CONF["tag"] + sect + u["slug"]))
    print(u["slug"], "unique pool", tot, flush=True)
    if dry:
        if os.environ.get("EQDUMP"):
            json.dump(unit, open(os.path.join(os.environ["EQDUMP"], u["slug"] + ".json"), "w"), ensure_ascii=False, indent=0)
        return
    write_unit(CONF["country"], UN.subject(sect), sect, unit)


def main():
    import importlib
    UN = importlib.import_module(CONF["units"])
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    sect, want = args[0], args[1:]
    for i, u in enumerate(UN.units(sect), 1):
        if not want or u["slug"] in want or str(i) in want:
            make(sect, u, i, dry)
            print("ok", u["slug"], flush=True)
    for b in BAD:
        print("BAD", b)


if __name__ == "__main__":
    main()
