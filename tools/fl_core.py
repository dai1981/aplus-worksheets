# -*- coding: utf-8 -*-
"""
Shared engine for the foreign-language units for English speakers (Spanish, French, German …).
Instructions and explanations are in English; the target language is always inside <b>…</b> or <i>…</i>
(or in options of an item whose options are the target language). English text is written in US English
and converted to British English for the UK pages (to_uk), never touching target-language text.

A unit spec: dict(slug, title, short, dom, kb, ks, std, think, ex, mist, faq, sets=[(set title, [(maker, weight)]) × 5]).
A maker is maker(R) -> item or None. item(q, ans, wrongs, e, en=False): en=True when the options are English
(so they are converted for the UK as well).
"""
import json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ws_common import write_unit, balance, example

US2UK = [
    ("color", "colour"), ("colors", "colours"), ("favorite", "favourite"), ("favorites", "favourites"), ("behavior", "behaviour"),
    ("neighbor", "neighbour"), ("neighbors", "neighbours"), ("neighborhood", "neighbourhood"), ("center", "centre"), ("centers", "centres"),
    ("theater", "theatre"), ("movie theater", "cinema"), ("meter", "metre"), ("meters", "metres"), ("liter", "litre"), ("liters", "litres"),
    ("kilometer", "kilometre"), ("kilometers", "kilometres"), ("gray", "grey"),
    ("organize", "organise"), ("recognize", "recognise"), ("realize", "realise"), ("apologize", "apologise"),
    ("traveled", "travelled"), ("traveling", "travelling"), ("canceled", "cancelled"), ("jewelry", "jewellery"),
    ("mom", "mum"), ("moms", "mums"), ("math", "maths"), ("soccer", "football"), ("vacation", "holiday"), ("vacations", "holidays"),
    ("an apartment", "a flat"), ("apartment", "flat"), ("an eraser", "a rubber"), ("an elevator", "a lift"), ("apartments", "flats"), ("cell phone", "mobile phone"), ("cell phones", "mobile phones"),
    ("French fries", "chips"), ("potato chips", "crisps"), ("candy", "sweets"), ("cookie", "biscuit"), ("cookies", "biscuits"),
    ("eraser", "rubber"), ("sneakers", "trainers"), ("sweater", "jumper"), ("pants", "trousers"), ("store", "shop"), ("stores", "shops"),
    ("elevator", "lift"), ("subway", "underground"), ("trash", "rubbish"), ("garbage", "rubbish"), ("sidewalk", "pavement"),
    ("restroom", "toilet"), ("parking lot", "car park"),
    ("downtown", "town centre"), ("trash can", "bin"), ("mail carrier", "postman"), ("public transportation", "public transport"),
    ("round-trip ticket", "return ticket"), ("streetcar", "tram"), ("band-aid", "plaster"), ("résumé, CV", "CV"), ("résumé", "CV"), ("cozy", "cosy"),
    ("the check", "the bill"), ("The check", "The bill"), ("the movies", "the cinema"), ("movie", "film"), ("movies", "films"), ("movie theaters", "cinemas"), ("zip code", "postcode"), ("homework assignment", "piece of homework"),
]
_US2UK = sorted(US2UK, key=lambda x: -len(x[0]))
_SKIP = re.compile(r"(<(b|i)\b[^>]*>.*?</\2>|<span lang=[^>]*>.*?</span>|<[^>]+>)", re.S)
# words whose US meaning differs — only swap them when used as English nouns in glosses / text written for this engine
_NOSWAP_UK = set()


def _swap(text, pairs, only=None):
    for a, b in pairs:
        if only is not None and a not in only:
            continue
        def rep(m, b=b, a=a):
            w = m.group(0)
            if w[0].isupper() and not a[0].isupper():
                return b[0].upper() + b[1:]
            return b
        text = re.sub(r"(?<![\w’'-])" + re.escape(a) + r"(?![\w’'-])", rep, text)
        text = re.sub(r"(?<![\w’'-])" + re.escape(a[0].upper() + a[1:]) + r"(?![\w’'-])", rep, text)
    return text


def to_uk(text, full=True):
    """US English → British English outside <b>/<i> and tags. full=False skips the ambiguous swaps (fall, check …)."""
    pairs = [(a, b) for a, b in _US2UK if full or a not in _NOSWAP_UK]
    out, pos = [], 0
    for m in _SKIP.finditer(text):
        out.append(_swap(text[pos:m.start()], pairs))
        out.append(m.group(0))
        pos = m.end()
    out.append(_swap(text[pos:], pairs))
    return "".join(out)


def english_only(text):
    return _SKIP.sub(" ", text)


# ------------------------------------------------------------------ items
def item(q, ans, wrongs, e, en=False):
    seen, c = {ans.strip().lower()}, [ans]
    for w in wrongs:
        if w and w.strip().lower() not in seen:
            seen.add(w.strip().lower())
            c.append(w)
        if len(c) == 4:
            break
    if len(c) < 4:
        return None
    it = {"q": q, "c": c, "a": 0, "e": e}
    if en:
        it["en"] = True
    return it


def near(ans, cands, R, n=3, k=None):
    """n distractors from cands, preferring ones of similar length to ans (so the answer never stands out)."""
    cands = [c for c in dict.fromkeys(cands) if c and c.strip().lower() != ans.strip().lower()]
    R.shuffle(cands)
    L = len(ans)
    cands.sort(key=lambda c: abs(len(c) - L) / max(L, 4))
    pool = cands[:max(n + 3, k or 0)]
    R.shuffle(pool)
    pool.sort(key=lambda c: abs(len(c) - L) > max(6, L * 0.6))
    return pool[:n]


def bank_maker(rows, en=False):
    """rows: [(q, ans, [w…], e)] -> maker giving one random row"""
    def mk(R):
        q, a, w, e = R.choice(rows)
        w = list(w)
        R.shuffle(w)
        return item(q, a, w, e, en)
    mk.size = len(rows)
    return mk


def word_class(t, g=""):
    """noun / verb / phrase / other — so that the options of a vocabulary question are of one kind and the kind gives nothing away"""
    if re.match(r"(der|die|das|le|la|les|un|une|el|los|las|una) |l’|(du|des|de la) ", t):
        return "n"
    if re.match(r"to [a-z]", g):
        return "v"
    return "s" if re.search(r"[.?!]$", t) else "o"


# professions and people with one form for men and women: never ask for their gender
COMMON_GENDER = set("journaliste vétérinaire élève professeur médecin dentiste secrétaire architecte artiste collègue camarade touriste enfant chef athlète propriétaire "
                    "scientifique guide pilote juge prof auteur maire ministre photographe libraire bibliothécaire fonctionnaire interprète comptable garagiste fleuriste "
                    "réceptionniste locataire partenaire adulte vedette pompier policier ingénieur "
                    "periodista dentista artista estudiante recepcionista cantante futbolista deportista turista policía modelo testigo guía gerente atleta electricista taxista "
                    "conserje cliente piloto médico joven adolescente ayudante".split()) - {"vedette", "policier", "pompier", "ingénieur"}


# pairs that are both right answers to "How do you say …?"
NEAR_SYN = {frozenset(x) for x in [("Es tut mir leid.", "Entschuldigung!"), ("Tschüss!", "Auf Wiedersehen."), ("Tschüss!", "Bis später!"), ("Tschüss!", "Bis bald!"),
                                   ("Bis später!", "Bis bald!"), ("Guten Tag.", "Hallo!")]}


def pairs_maker(rows, q_fwd, q_back, e_fwd, e_back, en_fwd=True, en_back=False, tagged=False):
    """rows [(target, english[, tag])]; asks target→English (options English) and English→target."""
    def mk(R):
        r = R.choice(rows)
        t, g = r[0], r[1]
        tag = r[2] if tagged and len(r) > 2 else None
        same = [x for x in rows if (not tagged or (len(x) > 2 and x[2] == tag)) and x is not r]
        if len(same) < 3:
            same = [x for x in rows if x is not r]
        kind = [x for x in same if word_class(x[0], x[1]) == word_class(t, g)]
        if len(kind) >= 3:
            same = kind
        same = [x for x in same if frozenset((x[0], t)) not in NEAR_SYN]
        if R.random() < 0.5:
            w = near(g, [x[1] for x in same], R)
            return item(q_fwd.format(t=t, g=g), g, w, e_fwd.format(t=t, g=g), en_fwd)
        w = near(t, [x[0] for x in same], R)
        return item(q_back.format(t=t, g=g), t, w, e_back.format(t=t, g=g), en_back)
    mk.size = 2 * len(rows)
    return mk


# ------------------------------------------------------------------ unit building
def body(think, examples, mistakes):
    h = "<h2>How to think about it</h2>" + "".join("<p>%s</p>" % t for t in think)
    for q, steps, a in examples:
        h += example(q, steps, a)
    h += "<h2>Common mistakes</h2><ul>" + "".join("<li>%s</li>" % m for m in mistakes) + "</ul>"
    return h


def _key(it):
    q = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", it["q"])).strip().lower()
    return q + "|" + it["c"][it["a"]].strip().lower()


def build_sets(spec_sets, R, tries=6000):
    seen, sets = set(), []
    allm = [m for _, ms in spec_sets for m in ms]
    for title, ms in spec_sets:
        got, n = [], 0
        tot = sum(w for _, w in ms)
        while len(got) < 20:
            n += 1
            src = ms if n < tries else allm
            if n > tries * 3:
                raise SystemExit("not enough questions in set %r (%d)" % (title, len(got)))
            x = R.random() * sum(w for _, w in src)
            for mk, w in src:
                x -= w
                if x <= 0:
                    break
            try:
                it = mk(R)
            except (IndexError, ValueError, KeyError):
                it = None
            if not it:
                continue
            k = _key(it)
            if k in seen:
                continue
            seen.add(k)
            got.append(it)
        sets.append({"title": title, "items": got})
    return sets


US_BAD = re.compile(r"\b(colour|favourite|behaviour|neighbour|centre|metre|litre|organise|realise|grey|mum|maths|theatre|travelled|jewellery)\b", re.I)
UK_BAD = re.compile(r"\b(color|colors|favorite|behavior|neighbor|center|liter|organize|realize|recognize|gray|mom|math|theater|traveled|"
                    r"jewelry|vacation|cookie|candy|sidewalk|soccer|apartment|cell phone|sneakers|eraser|elevator|subway)\b", re.I)


def localize(unit, country):
    """US → UK English in all English parts of a unit (in place). Checks for leftovers."""
    if country != "uk":
        f = lambda s: s
        bad = US_BAD
    else:
        f = to_uk
        bad = UK_BAD
    for k in ("title", "seo_title", "short_title", "domain", "standard_text", "meta_desc", "key_big", "key_sub", "body_html"):
        unit[k] = f(unit[k])
    for x in unit["faq"]:
        x["q"], x["a"] = f(x["q"]), f(x["a"])
    for s in unit["sets"]:
        s["title"] = f(s["title"])
        for it in s["items"]:
            it["q"], it["e"] = f(it["q"]), f(it["e"])
            if it.pop("en", False):
                it["c"] = [f(c) for c in it["c"]]
                if len({c.strip().lower() for c in it["c"]}) < 4:
                    raise SystemExit("UK options collapse: %r" % it["c"])
    blob = " ".join([unit[k] for k in ("title", "meta_desc", "key_big", "key_sub")] + [english_only(unit["body_html"])]
                    + [english_only(x["q"] + " " + x["a"]) for x in unit["faq"]]
                    + [english_only(it["q"] + " " + it["e"]) for s in unit["sets"] for it in s["items"]])
    m = bad.search(blob)
    if m:
        i = m.start()
        raise SystemExit("%s spelling in %s: …%s…" % (country.upper(), unit["slug"], blob[max(0, i - 60): i + 40]))
    return unit


def tidy(t):
    t = re.sub(r"([.?!…])(</b>|</i>|”)?\.", r"\1\2", t)
    t = re.sub(r"([?!])(</b>|</i>)\?", r"\1\2", t)
    return t


# natural American English, Latin-American nouns on the US Spanish pages, and lower-case usted in the middle of a sentence
_US_FIX = [(r"\bdo sport\b(?!s)", "play sports"), (r"\bdoes sport\b(?!s)", "plays sports"), (r"\bdid sport\b(?!s)", "played sports"), (r"\bdoing sport\b(?!s)", "playing sports"),
           (r"\bat university\b", "in college"), (r"\b([Pp])ublic transport\b", r"\1ublic transportation")]
_LA_FIX = [(r"\bcoche(s?)\b", r"carro\1"), (r"\bCoche(s?)\b", r"Carro\1"), (r"\bbillete(s?)\b", r"boleto\1"), (r"\bUso el móvil\b", "Uso el celular")]
_USTED = (r"(?<=[a-záéíóúñ,] )Usted(es)?\b", r"usted\1")


def finetune_text(s, country, subject):
    pairs = (_US_FIX if country == "us" else []) + (_LA_FIX if country == "us" and subject == "spanish" else []) + ([_USTED] if subject == "spanish" else [])
    for a, b_ in pairs:
        s = re.sub(a, b_, s)
    return s


def finetune(x, country, subject):
    if isinstance(x, str):
        return finetune_text(x, country, subject)
    if isinstance(x, list):
        return [finetune(y, country, subject) for y in x]
    if isinstance(x, dict):
        return {k: (v if k in ("slug", "standard_url", "pdf_url") else finetune(v, country, subject)) for k, v in x.items()}
    return x


def finish(u, sets, country, subject, grade, sort, std_code, std_url, std_text, seo, meta, R, dry=False, updated="2026-12-17"):
    unit = {"slug": u["slug"], "title": u["title"], "seo_title": seo, "short_title": u["short"], "domain": u["dom"],
            "standard_code": std_code, "standard_url": std_url, "standard_text": std_text, "meta_desc": meta,
            "key_big": u["kb"], "key_sub": u["ks"], "body_html": body(u["think"], u["ex"], u["mist"]),
            "faq": [{"q": q, "a": a} for q, a in u["faq"]], "sets": sets, "pdf_url": "", "sort": sort, "updated": updated}
    for st in sets:
        for it in st["items"]:
            it["q"], it["e"] = tidy(it["q"]), tidy(it["e"])
    assert len(unit["title"]) <= 70 and len(unit["key_big"]) <= 60 and len(unit["key_sub"]) <= 160, (u["slug"], len(unit["key_sub"]))
    localize(unit, country)
    unit = finetune(unit, country, subject)
    balance(unit["sets"], random.Random("pos:" + country + subject + grade + u["slug"]))
    if dry:
        d = os.environ.get("FLDUMP")
        if d:
            json.dump(unit, open(os.path.join(d, "%s-%s-%s.json" % (country, grade, u["slug"])), "w"), ensure_ascii=False, indent=0)
        print("dry", country, grade, u["slug"])
        return unit
    write_unit(country, subject, grade, unit)
    return unit
