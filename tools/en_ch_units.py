# -*- coding: utf-8 -*-
"""
Schweiz / Englisch (Lehrplan 21, Fachbereich Fremdsprachen: Englisch als erste Fremdsprache ab der 3. Klasse;
Gymnasium: Rahmenlehrplan Gymnasiale Maturitätsschulen, EDK 2024). country `ch`, subject `english`（name「Englisch」）,
grade `klasse-3`〜`klasse-9`・`gymnasium-1`〜`gymnasium-4`.
  Einheiten = Deutschland Englisch (en_de_kN): Klasse 3–9 ← DE Klasse 3–9, Gymnasium 1–4 ← DE Klasse 10–13.
  Aufgaben werden mit en_de.P neu erzeugt (neuer Seed) und schweizerisch geschrieben (ss statt ß, «…», Matura, Primarschule, Tram, Velo …).
  python3 en_run.py ch klasse-7 [Nummer|slug …]     seed は 139000 + 100 × n + Nummer（n: klasse-N → N, gymnasium-N → 9 + N）
"""
import importlib
import re
from sci_common import Unit
from ws_common import write_unit, balance
from de_common import lesson, example
import en_core
import en_vocab
import en_read
import en_de
import en_de_units as DEU
import ch_common as C

UPDATED = "2026-11-30"
N = {"klasse-%d" % k: k for k in range(3, 10)}
N.update({"gymnasium-%d" % k: 9 + k for k in range(1, 5)})
DOM = DEU.DOM
LP21 = {"G": "FS1E.5 Sprache(n) im Fokus: Grammatik", "W": "FS1E.5 Sprache(n) im Fokus: Wortschatz",
        "L": "FS1E.2 Lesen", "K": "FS1E.3 Sprechen und FS1E.4 Schreiben"}
STD_URL = "https://www.lehrplan21.ch/"
SRC = "(Zusammenfassung; Lehrplan 21, Fachbereich Sprachen, Englisch als erste Fremdsprache ab der 3. Klasse, Kompetenzbereich %s)"
SRC_GYM = "(Zusammenfassung; Rahmenlehrplan für die Gymnasialen Maturitätsschulen, EDK 2024, Fach Englisch; Ziel an der Matura: Niveau B2, in Teilen C1 des Gemeinsamen europäischen Referenzrahmens)"

SWAP = [("A lot of cars", "A lot of watches"), ("cars are produced in Germany", "watches are produced in Germany"), ("the German school-leaving exam", "the Swiss school-leaving exam"), ("in Germany", "in Switzerland"), ("from Germany", "from Switzerland"), ("to Germany", "to Switzerland"), ("Germany", "Switzerland"),
        ("I lived in Bonn", "I lived in Bern"), ("Bonn", "Bern")]


def label(n):
    return "%d. Klasse" % n if n <= 9 else "Gymnasium %d. Klasse" % (n - 9)


def klasse(n, art=False):
    if n <= 9:
        return "%d. Klasse" % n
    return "%d. Klasse des Gymnasiums" % (n - 9)


def chx(s, n=None):
    if not isinstance(s, str):
        return s
    for a, b in SWAP:
        s = s.replace(a, b)
    s = s.replace("ß", "ss")
    s = re.sub(r"„([^“”]*)[“”]", "«\\1»", s)
    s = re.sub(r"‚([^‘’]*)‘", "‹\\1›", s)
    rules = [
        (r"\bAbiturient(inn)?en\b", lambda m: "Maturand" + (m.group(1) or "") + "en"),
        (r"\bim Abitur\b", "an der Matura"), (r"\bdas Abitur\b", "die Matura"), (r"\bDas Abitur\b", "Die Matura"), (r"\bfürs Abitur\b", "für die Matura"),
        (r"\bzum Abitur\b", "zur Matura"), (r"\bdes Abiturs\b", "der Matura"), (r"\bdem Abitur\b", "der Matura"), (r"\bAbitur", "Matura"),
        (r"\bgymnasiale[nr]? Oberstufe\b", "Gymnasium"), (r"\bin der Oberstufe\b", "am Gymnasium"), (r"\bder Oberstufe\b", "des Gymnasiums"), (r"\bOberstufe\b", "Gymnasium"),
        (r"\bMittlere[nr]? Schulabschluss(es)?\b", "Ende der obligatorischen Schulzeit"),
        (r"\bGrundschul", "Primarschul"), (r"\bdie Strassenbahn\b", "das Tram"), (r"\bStrassenbahn\b", "Tram"),
        (r"\bder Kassenbon\b", "der Kassenzettel"), (r"\bKassenbon\b", "Kassenzettel"), (r"\bFahrrad", "Velo"), (r"\bBrötchen\b", "Brötli"),
        (r"\bdie Süssigkeiten\b", "die Süssigkeiten"), (r"\bder Anspitzer\b", "der Spitzer"), (r"\bdie U-Bahn\b", "die U-Bahn"),
        (r"\bDeutschland\b", "der Schweiz"), (r"\bKöln\b", "Luzern"), (r"\bHamburg\b", "Basel"),
        (r"\bLieblings-AG\b", "Lieblingskurs"), (r"\bAG\b", "Kurs"),
    ]
    for a, b in rules:
        s = re.sub(a, b, s)
    if n is not None:
        s = re.sub(r"\b([Ii]n|[Aa]b|[Bb]is) Klasse (\d+)\b", lambda m: "%s der %s" % (m.group(1), klasse(N_DE[int(m.group(2))] if int(m.group(2)) in N_DE else n)), s)
        s = re.sub(r"\bKlasse (\d+)\b", lambda m: klasse(N_DE.get(int(m.group(1)), n)), s)
    return s


N_DE = {k: k for k in range(3, 14)}     # DE Klasse k → CH n（Gymnasium = 9 + Klasse）
LEAKS = ["ß", "Deutschland", "Abitur", "Oberstufe", "Grundschul", "Bundesland", "KMK", "Bildungsstandards", "Schulabschluss", "Hochschulreife",
         "Euro", "€", "Germany", "Bonn", "Klasse 1", "Klasse 3", "Klasse 4", "Klasse 5", "Klasse 6", "Klasse 7", "Klasse 8", "Klasse 9", "Strassenbahn", "„"]


def leak(s):
    t = re.sub(r"<[^>]*>", " ", s)
    return [w for w in LEAKS if re.search(r"(?<![A-Za-zÄÖÜäöü])" + re.escape(w) + (r"\b" if w[-1].isalnum() else ""), t)]


def check(s, where):
    b = leak(s)
    assert not b, (where, b, re.sub(r"<[^>]*>", " ", s)[:300])
    return s


def _item(it, n):
    it = dict(it)
    for k in ("q", "e"):
        for a, b in SWAP:
            it[k] = it[k].replace(a, b)
        it[k] = chx(it[k], n)
    cs = []
    for c in it["c"]:
        for a, b in SWAP:
            c = c.replace(a, b)
        cs.append(chx(c, n))
    it["c"] = cs
    return it


def _sets(u, n, seed):
    un = Unit(seed)
    R = un.R
    E = en_core.En(R, en_de.P)
    V = en_vocab.Vocab(R, en_de.P)
    X = en_read.Read(R, en_de.P)
    spec = u.sets(E, V, X)
    assert len(spec) == 5, u.slug
    sets = []
    for title, makers in spec:
        try:
            its = un.take(makers, 20)
        except AssertionError as e:
            raise AssertionError("%s / %s: %s" % (u.slug, title, e))
        its = [_item(x, n) for x in its]
        for x in its:
            check(x["q"] + " " + " ".join(x["c"]) + " " + x["e"], (u.slug, "item"))
            assert len({c.strip().lower() for c in x["c"]}) == len(x["c"]), (u.slug, x["c"])
        sets.append({"title": chx(title, n), "items": its})
    return un, sets


def build(grade, only=None):
    n = N[grade]
    gym = n >= 10
    mod = importlib.import_module("en_de_k%d" % n)
    for i, u in enumerate(mod.UNITS, 1):
        if only and i not in only and u.slug not in only:
            continue
        for tryno in range(6):
            try:
                un, sets = _sets(u, n, 139000 + 100 * n + i + 7 * tryno)
                break
            except AssertionError as e:
                if "not enough" not in str(e) or tryno == 5:
                    raise
        R = un.R
        balance(sets, R)
        f = lambda s: chx(s, n)
        exs = [example(f(q), [f(x) for x in st], f(a)) for q, st, a in u.ex]
        body = lesson([f(t) for t in u.think], exs, [(f(a), f(b)) for a, b in u.mist])
        title, short, meta, kb, ks = f(u.title), f(u.short), f(u.meta), f(u.kb), f(u.ks)
        faq = [{"q": f(q), "a": f(a)} for q, a in u.faq]
        std = f(u.std)
        for s in [title, short, meta, kb, ks, body, std] + [x["q"] + " " + x["a"] for x in faq]:
            check(s, u.slug)
        assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (u.slug, len(title), len(kb), len(ks))
        if gym:
            code = "RLP Englisch (Gymnasiale Maturitätsschulen) · " + DOM[u.dom]
            std = std + " " + SRC_GYM
            url = C.STD_URL_GYM
        else:
            code = "Lehrplan 21 Englisch · " + LP21[u.dom]
            std = std + " " + SRC % LP21[u.dom]
            url = STD_URL
        write_unit("ch", "english", grade, {
            "slug": u.slug, "title": DEU.plain(title),
            "seo_title": DEU.plain("%s – Englisch %s: Arbeitsblätter mit Lösungen" % (short, label(n))),
            "short_title": DEU.plain(short), "domain": DOM[u.dom], "standard_code": code,
            "standard_url": url, "standard_text": std,
            "meta_desc": DEU.plain(meta), "key_big": DEU.plain(kb), "key_sub": DEU.plain(ks),
            "body_html": body, "faq": faq,
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
