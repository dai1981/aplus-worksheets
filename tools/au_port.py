# -*- coding: utf-8 -*-
"""
AU Years 9 and 10 (Australian Curriculum v9.0, Mathematics): run another country's generator with a new seed,
Australian names, $ and number style (4536, 10 000), capture the unit it builds, turn the text into Australian wording
(auify) and write content/au/maths/year-N/{slug}.json with the v9 content description code.
  uk(modname, ...)    a UK KS3 generator (gen_uk_maths_y9_*), or any generator with the uk_ks3 / sg_sec / us_hs make() shape
  ukport(ukgen, ...)  a UK GCSE generator that itself calls uk_gcse.port(): its source module and arguments are reused
Items that still mention the UK, GCSE, £, VAT, feet, miles and so on stop the build (LEAKS) so they can be fixed with rep or swap.
"""
import importlib
import random
import re
import ws_common
import au_hs
from au_hs import make, comma, aud

AU_PLACES = ["Ballarat", "Geelong", "Bendigo", "Cairns", "Townsville", "Wollongong", "Newcastle", "Launceston"]
WORDS = [("Year 7", "Year 9"), ("Secondary 1", "Year 7"), ("Secondary 2", "Year 8"), ("Secondary 3", "Year 9"), ("Secondary 4", "Year 10"),
         ("O-Level", "Year 10"), ("GCSE", "Year 10"), ("KS3", "Year 9"), ("KS4", "Year 10"), ("pupils", "students"), ("Pupils", "Students"), ("pupil", "student"),
         ("Algebra 1", "Year 9"), ("Algebra 2", "Year 10"), ("standard form", "scientific notation"), ("Standard form", "Scientific notation"),
         ("Standard Form", "Scientific Notation"), ("pence", "cents"), ("pounds", "dollars"), ("pound", "dollar"), ("Rationalize", "Rationalise"),
         ("rationalize", "rationalise"), ("rationalizing", "rationalising"), ("Mum", "Mum"), ("Grade 9", "Year 9"), ("Grade 10", "Year 10"), ("Grade 8", "Year 8")]
LEAKS = re.compile(r"Singapore|\bMRT\b|\bHDB\b|hawker|\bS\$|£|(?<![\w.])\d+p\b|\bpence\b|\bVAT\b|\bGCSE|\bKS[34]\b|National Curriculum|\bUK\b|Britain|British|England|London|"
                   r"\d\s?(?:feet|foot|ft)\b|\binch|\bmiles?\b|\bmph\b|\d\s?°F\b|\bgallons?\b|\blb\b|\bounces?\b|\bU\.S\.|\bAmerica|\bring?git\b|¢|Common Core|CCSS|\bOCR\b|\bAQA\b|Edexcel")


def _names():
    import sg_sec
    import uk_ks3
    import ws_common as wc
    pairs = list(zip(uk_ks3.GIRLS, au_hs.GIRLS)) + list(zip(uk_ks3.BOYS, au_hs.BOYS))
    pairs += list(zip(sg_sec.GIRLS, au_hs.GIRLS)) + list(zip(sg_sec.BOYS, au_hs.BOYS)) + list(zip(sg_sec.PLACES, AU_PLACES))
    pairs += list(zip(wc.GIRLS, au_hs.GIRLS)) + list(zip(wc.BOYS, au_hs.BOYS))
    import uk_gcse
    pairs += list(zip(uk_gcse.UK_PLACES, AU_PLACES))
    try:
        import us_hs
        pairs += list(zip(getattr(us_hs, "GIRLS", []), au_hs.GIRLS)) + list(zip(getattr(us_hs, "BOYS", []), au_hs.BOYS))
    except ImportError:
        pass
    seen, out = set(), []
    for a, b in sorted(pairs, key=lambda p: -len(p[0])):
        if a not in seen and a != b and a not in au_hs.GIRLS + au_hs.BOYS:
            seen.add(a)
            out.append((a, b))
    return out


def _group(p):
    """outside tags: 4,536 -> 4536 and 12,345 -> 12 345 (no-break space)"""
    def g(m):
        n = m.group(0).replace(",", "").replace(" ", "").replace(" ", "")
        return comma(int(n))
    return re.sub(r"(?<![\d.,])\d{1,3}(?:[, ]\d{3})+(?![\d,])", g, p)


def auify(s, names, rep=()):
    from uk_sci import uk_text
    if not isinstance(s, str):
        return s
    for a, b in rep:
        s = s.replace(a, b)
    s = re.sub(r"£(?=\s?[\d−-]|<i>)", "$", s)
    for a, b in WORDS:
        s = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, s)
    for a, b in names:
        s = re.sub(r"(?<![\w-])%s(?![\w-])" % re.escape(a), b, s)
    s = uk_text(s)
    parts = re.split(r"(<[^>]+>)", s)
    return "".join(p if p.startswith("<") else _group(re.sub(r"(?<![\w.])(\d+)p\b", r"\1c", p)) for p in parts)


def adopt(mod, rnd, seen=None):
    seen = seen if seen is not None else set()
    if id(mod) in seen:
        return mod
    seen.add(id(mod))
    for name in ("gbp", "aud", "usd", "cad", "sgd"):
        if hasattr(mod, name) and callable(getattr(mod, name)):
            setattr(mod, name, aud)
    if hasattr(mod, "comma"):
        mod.comma = comma
    if hasattr(mod, "People") and isinstance(getattr(mod, "People"), type):
        mod.People = au_hs.People
    if hasattr(mod, "P") and hasattr(getattr(mod, "P"), "next"):
        mod.P = au_hs.People(rnd)
    for name in ("PLACES", "CITIES", "TOWNS"):
        if hasattr(mod, name) and isinstance(getattr(mod, name), list) and all(isinstance(x, str) for x in getattr(mod, name)):
            setattr(mod, name, list(AU_PLACES))
    for name in ("GIRLS", "BOYS"):
        if hasattr(mod, name):
            setattr(mod, name, list(au_hs.GIRLS if name == "GIRLS" else au_hs.BOYS))
    for v in list(vars(mod).values()):
        if hasattr(v, "__name__") and getattr(v, "__name__", "").startswith("gen_") and hasattr(v, "__file__"):
            adopt(v, rnd, seen)
    return mod


def _seo(year, short):
    small = {"and", "of", "in", "the", "a", "to", "or"}
    t = " ".join(w if (i and w in small) else w[0].upper() + w[1:] for i, w in enumerate(short.split()))
    return "Year %d Maths: %s Worksheets (Australian Curriculum)" % (year, t)


def _check(slug, sets, texts):
    for s in sets:
        for it in s["items"]:
            t = re.sub(r"<svg\b.*?</svg>", " ", it["q"] + " " + " ".join(it["c"]) + " " + it["e"], flags=re.S)
            m = LEAKS.search(re.sub(r"<[^>]+>", " ", t))
            assert not m, (slug, m.group(0), it["q"][:200])
            assert len(set(it["c"])) == 4, it
    for t in texts:
        m = LEAKS.search(re.sub(r"<svg\b.*?</svg>|<[^>]+>", " ", t))
        assert not m, (slug, m.group(0), t[:200])


def port(modname, seed, year, slug, sort, code, std_text, title, short, meta, rep=(), swap=None, body=None, faq=None, kb=None, ks=None, set_titles=None, fix=None):
    mod = importlib.import_module(modname)
    ws_common.comma = comma
    R = random.Random(seed)
    mod.R = R
    adopt(mod, R)
    got = {}

    def capture(*a, **k):
        a = list(a)
        i = next(j for j, x in enumerate(a) if isinstance(x, list) and x and isinstance(x[0], dict) and "items" in x[0])
        got.update(meta=a[i - 5], kb=a[i - 4], ks=a[i - 3], body=a[i - 2], faq=a[i - 1], sets=a[i])
    mod.make = capture
    for k, f in (swap or {}).items():
        setattr(mod, k, f)
    (getattr(mod, "build", None) or getattr(mod, "main"))()
    names = _names()
    u = lambda s: auify(s, names, rep)
    sets = got["sets"]
    for n, s in enumerate(sets):
        s["title"] = u(set_titles[n]) if set_titles else u(s["title"])
        for it in s["items"]:
            it["q"], it["e"] = u(it["q"]), u(it["e"])
            it["c"] = [u(c) for c in it["c"]]
            if fix:
                fix(it)
    body = u(body if body is not None else got["body"])
    kb = u(kb if kb is not None else got["kb"])
    ks = u(ks if ks is not None else got["ks"])
    faq = [(u(q), u(a)) for q, a in (faq if faq is not None else got["faq"])]
    _check(slug, sets, [body, kb, ks, meta] + [x for f in faq for x in f])
    make(year, slug, sort, code, title, _seo(year, short), short, std_text, meta, kb, ks, body, faq, sets, R)
    print("wrote", year, slug)


def ukport(ukgen, seed, year, slug, sort, code, std_text, title, short, meta, **kw):
    """Reuse the arguments of a UK GCSE generator that calls uk_gcse.port(source, ...)."""
    import uk_gcse
    args = {}
    real = uk_gcse.port

    def grab(modname, _seed, _year, _slug, _sort, _strand, _std, _title, _short, **k):
        args.update(k, modname=modname)
    uk_gcse.port = grab
    try:
        src = open(__import__("os").path.join(__import__("os").path.dirname(__file__), ukgen + ".py")).read()
        exec(compile(src.replace('if __name__ == "__main__":', "if True:"), ukgen, "exec"), {"__name__": "ukgen_" + ukgen})
    finally:
        uk_gcse.port = real
    modname = args.pop("modname")
    for k in ("meta", "set_titles", "body", "faq", "kb", "ks"):
        if k in kw:
            args[k] = kw.pop(k)
    rep = list(args.pop("rep", ())) + list(kw.pop("rep", ()))
    args.pop("meta", None)
    args.update(kw)
    port(modname, seed, year, slug, sort, code, std_text, title, short, meta, rep=rep, **args)
