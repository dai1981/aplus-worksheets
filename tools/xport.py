# -*- coding: utf-8 -*-
"""
Port another country's maths generator into a new country (used for Ontario and B.C. high school maths).
port(cfg, modname, seed, grade, slug, sort, code, domain, std_text, title, short, meta, rep=(), swap=None, ...)
  runs the generator with a new seed and the country's names, money and number style, captures the unit
  (from make() of uk_ks3 / sg_sec / us_hs / au_hs, or from write_unit() of the US grade 6-8 generators),
  rewrites the text with cfg.text() and writes content/{country}/math/{grade}/{slug}.json.
Items that still mention another country (cfg.leaks) stop the build so they can be fixed with rep or swap.
"""
import importlib
import random
import re
import ws_common

UPDATED = "2026-12-08"
NBSP = " "


def comma_space(n):
    """4536 and 12 345 (no-break space): Ontario, B.C. and Australia."""
    n = int(n)
    return str(n) if abs(n) < 10000 else "{:,}".format(n).replace(",", NBSP)


class People:
    GIRLS, BOYS = [], []

    def __init__(self, rnd):
        self.pool = [(n, "she", "her") for n in self.GIRLS] + [(n, "he", "his") for n in self.BOYS]
        rnd.shuffle(self.pool)
        self.i = 0

    def next(self):
        p = self.pool[self.i % len(self.pool)]
        self.i += 1
        return p


def _source_names():
    import sg_sec
    import uk_ks3
    import au_hs
    import uk_gcse
    import ws_common as wc
    girls = list(uk_ks3.GIRLS) + list(sg_sec.GIRLS) + list(wc.GIRLS) + list(au_hs.GIRLS)
    boys = list(uk_ks3.BOYS) + list(sg_sec.BOYS) + list(wc.BOYS) + list(au_hs.BOYS)
    try:
        import us_hs
        girls += list(getattr(us_hs, "GIRLS", []))
        boys += list(getattr(us_hs, "BOYS", []))
    except ImportError:
        pass
    places = list(sg_sec.PLACES) + list(uk_gcse.UK_PLACES) + list(au_hs.CITIES)
    return girls, boys, places


class Country:
    """cc, GIRLS, BOYS, PLACES, money(v), comma(n), words [(a, b)], leaks (regex), url(grade), seo(grade, short), fix(text)"""

    def __init__(self, cc, girls, boys, places, money, comma, words, leaks, fix=None):
        self.cc, self.GIRLS, self.BOYS, self.PLACES = cc, girls, boys, places
        self.money, self.comma, self.words, self.leaks, self.fix = money, comma, words, re.compile(leaks), fix or (lambda s: s)
        g, b, p = _source_names()
        pairs = list(zip(g, (girls * 10)[:len(g)])) + list(zip(b, (boys * 10)[:len(b)])) + list(zip(p, (places * 10)[:len(p)]))
        seen, out = set(), []
        for a, c in sorted(pairs, key=lambda x: -len(x[0])):
            if a not in seen and a != c and a not in girls + boys + places:
                seen.add(a)
                out.append((a, c))
        self.names = out

        class P(People):
            GIRLS, BOYS = girls, boys
        self.People = P

    def group(self, p):
        return re.sub(r"(?<![\d.,])\d{1,3}(?:[,   ]\d{3})+(?![\d,])", lambda m: self.comma(int(re.sub(r"\D", "", m.group(0)))), p)

    def text(self, s, rep=()):
        if not isinstance(s, str):
            return s
        for a, b in rep:
            s = s.replace(a, b)
        s = re.sub(r"£(?=\s?[\d−-]|<i>)", "$", s)
        for a, b in self.words:
            s = re.sub(r"(?<!\w)%s(?!\w)" % re.escape(a), b, s)
        for a, b in self.names:
            s = re.sub(r"(?<![\w-])%s(?![\w-])" % re.escape(a), b, s)
        s = self.fix(s)
        parts = re.split(r"(<[^>]+>)", s)
        return "".join(p if p.startswith("<") else self.group(re.sub(r"(?<![\w.])(\d+)p\b", r"\1¢", p)) for p in parts)


def adopt(cfg, mod, rnd, seen=None):
    seen = seen if seen is not None else set()
    if id(mod) in seen:
        return mod
    seen.add(id(mod))
    for name in ("gbp", "aud", "usd", "cad", "sgd", "dollars", "money_fmt"):
        if hasattr(mod, name) and callable(getattr(mod, name)):
            setattr(mod, name, cfg.money)
    if hasattr(mod, "comma"):
        mod.comma = cfg.comma
    if hasattr(mod, "People") and isinstance(getattr(mod, "People"), type):
        mod.People = cfg.People
    if hasattr(mod, "P") and hasattr(getattr(mod, "P"), "next"):
        mod.P = cfg.People(rnd)
    for name in ("PLACES", "CITIES", "TOWNS"):
        if hasattr(mod, name) and isinstance(getattr(mod, name), list) and all(isinstance(x, str) for x in getattr(mod, name)):
            setattr(mod, name, list(cfg.PLACES))
    for name in ("GIRLS", "BOYS"):
        if hasattr(mod, name) and isinstance(getattr(mod, name), list):
            setattr(mod, name, list(cfg.GIRLS if name == "GIRLS" else cfg.BOYS))
    for v in list(vars(mod).values()):
        if hasattr(v, "__name__") and getattr(v, "__name__", "").startswith(("gen_", "g8_common", "g7_common")) and hasattr(v, "__file__"):
            adopt(cfg, v, rnd, seen)
    return mod


def check(cfg, slug, sets, texts):
    for s in sets:
        assert len(s["items"]) == 20, (slug, s["title"])
        for it in s["items"]:
            t = re.sub(r"<svg\b.*?</svg>", " ", it["q"] + " " + " ".join(it["c"]) + " " + it["e"], flags=re.S)
            m = cfg.leaks.search(re.sub(r"<[^>]+>", " ", t))
            assert not m, (slug, m.group(0), re.sub(r"<[^>]+>", " ", t)[:240])
            assert len(set(it["c"])) == 4, it
    for t in texts:
        m = cfg.leaks.search(re.sub(r"<svg\b.*?</svg>|<[^>]+>", " ", t))
        assert not m, (slug, m.group(0), re.sub(r"<[^>]+>", " ", t)[:240])


def _dropper(f, rx):
    rx = re.compile(rx)

    def g(*a, **k):
        for _ in range(200):
            it = f(*a, **k)
            if it is None or not rx.search(it["q"] + " " + " ".join(it["c"]) + " " + it["e"]):
                return it
        return None
    return g


def run(cfg, modname, seed, swap=None, drop=None):
    """Run the generator and return the captured unit fields."""
    mod = importlib.import_module(modname)
    ws_common.comma = cfg.comma
    R = random.Random(seed)
    mod.R = R
    adopt(cfg, mod, R)
    got = {}

    def capture(*a, **k):
        a = list(a)
        i = next(j for j, x in enumerate(a) if isinstance(x, list) and x and isinstance(x[0], dict) and "items" in x[0])
        got.update(meta=a[i - 5], kb=a[i - 4], ks=a[i - 3], body=a[i - 2], faq=a[i - 1], sets=a[i])

    def capture_unit(country, subject, grade, unit):
        got.update(meta=unit["meta_desc"], kb=unit["key_big"], ks=unit["key_sub"], body=unit["body_html"],
                   faq=[(f["q"], f["a"]) for f in unit["faq"]], sets=unit["sets"])
    mod.make = capture
    mod.write_unit = capture_unit
    for k, f in (swap or {}).items():
        setattr(mod, k, f)
    for k, rx in (drop or {}).items():
        setattr(mod, k, _dropper(getattr(mod, k), rx))
    (getattr(mod, "build", None) or getattr(mod, "main"))()
    return got, R


def port(cfg, modname, seed, grade, slug, sort, code, domain, std_text, title, seo, short, meta, url,
         rep=(), swap=None, body=None, faq=None, kb=None, ks=None, set_titles=None, fix=None, subject="math", drop=None, irep=()):
    got, R = run(cfg, modname, seed, swap, drop)
    for s in got["sets"]:
        for it in s["items"]:
            for trig, pairs in irep:
                if trig in it["q"]:
                    for a, b in pairs:
                        it["q"], it["e"] = it["q"].replace(a, b), it["e"].replace(a, b)
                        it["c"] = [c.replace(a, b) for c in it["c"]]
    u = lambda s: cfg.text(s, rep)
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
    check(cfg, slug, sets, [body, kb, ks, meta] + [x for f in faq for x in f])
    ws_common.balance(sets, R)
    unit = {"slug": slug, "title": title, "seo_title": seo, "short_title": short, "domain": domain,
            "standard_code": code, "standard_url": url, "standard_text": std_text, "meta_desc": meta,
            "key_big": kb, "key_sub": ks, "body_html": body, "faq": [{"q": q, "a": a} for q, a in faq],
            "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    ws_common.write_unit(cfg.cc, subject, grade, unit)
    print("wrote", cfg.cc, grade, slug)
