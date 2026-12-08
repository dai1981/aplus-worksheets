# -*- coding: utf-8 -*-
"""
Österreich / Englisch (Lehrplan der Volksschule 2023: verbindliche Übung Lebende Fremdsprache; Lehrplan der Mittelschule und
AHS-Unterstufe 2023: Englisch; Lehrplan der AHS-Oberstufe: Englisch, standardisierte Reifeprüfung B2).
country `at`, subject `english`（name「Englisch」）, grade `schulstufe-3`〜`schulstufe-12`.
  Einheiten = Deutschland Englisch (en_de_kN): Schulstufe 3–10 ← DE Klasse 3–10, 11 ← DE 11 + 12, 12 ← DE 13 (Slugs „abitur“ → „matura“).
  Aufgaben werden mit en_de.P neu erzeugt (neuer Seed) und österreichisch geschrieben (at_common.at_text, Matura, Austria …).
  python3 en_run.py at schulstufe-7 [Nummer|slug …]     seed は 149000 + 100 × Schulstufe + Nummer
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
import at_common as A

UPDATED = A.UPDATED
DOM = DEU.DOM
URL_VS = "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10009275"
URL_MS = "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20007850"
URL_AHS = "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10008568"

SWAP = [("be 18 to vote in Germany", "be 16 to vote in Austria"), ("A lot of cars are produced in Germany", "A lot of skis are produced in Austria"), ("A lot of cars", "A lot of skis"),
        ("cars are produced in Germany", "skis are produced in Austria"),
        ("the German school-leaving exam", "the Austrian school-leaving exam"), ("in Germany", "in Austria"), ("from Germany", "from Austria"),
        ("to Germany", "to Austria"), ("Germany", "Austria"), ("I lived in Bonn", "I lived in Graz"), ("Bonn", "Graz")]


def plan():
    P = {n: [("en_de_k%d" % n, i) for i in range(1, len(importlib.import_module("en_de_k%d" % n).UNITS) + 1)] for n in range(3, 11)}
    P[11] = [("en_de_k11", i) for i in range(1, len(importlib.import_module("en_de_k11").UNITS) + 1)] + \
            [("en_de_k12", i) for i in range(1, len(importlib.import_module("en_de_k12").UNITS) + 1)]
    P[12] = [("en_de_k13", i) for i in range(1, len(importlib.import_module("en_de_k13").UNITS) + 1)]
    return P


RULES = [
    (r"\bdeutscher Abiturient(inn)?en und Abiturienten\b", "österreichischer Maturantinnen und Maturanten"),
    (r"\bAbiturient(inn)?en\b", lambda m: "Maturant" + (m.group(1) or "") + "en"),
    (r"\bim Abitur\b", "bei der Matura"), (r"\bdas Abitur\b", "die Matura"), (r"\bDas Abitur\b", "Die Matura"), (r"\bfürs Abitur\b", "für die Matura"),
    (r"\bzum Abitur\b", "zur Matura"), (r"\bdes Abiturs\b", "der Matura"), (r"\bdem Abitur\b", "der Matura"), (r"\bAbitur", "Matura"),
    (r"\bgymnasiale[nr]? Oberstufe\b", "AHS-Oberstufe"),
    (r"\bden Mittleren Schulabschluss\b", "das Ende der Sekundarstufe I"), (r"\bdem Mittleren Schulabschluss\b", "dem Ende der Sekundarstufe I"),
    (r"\bMittlere[nr]? Schulabschluss(es)?\b", "Ende der Sekundarstufe I"),
    (r"\bder Kassenbon\b", "die Rechnung"), (r"\bKassenbon\b", "Rechnung"), (r"\bdie Süßigkeiten\b", "die Süßigkeiten"),
    (r"\bder Anspitzer\b", "der Spitzer"), (r"\bdie Tüte\b", "das Sackerl"), (r"\bDeutschland\b", "Österreich"),
    (r"\bLieblings-AG\b", "Lieblingsfreifach"), (r"\bAG\b", "Freifach"),
]
LEAKS = ["Deutschland", "Abitur", "Grundschul", "KMK", "Bildungsstandards", "Schulabschluss", "Hochschulreife", "Germany", "Bonn"]


def atx(s, src, dst):
    if not isinstance(s, str):
        return s
    for a, b in SWAP:
        s = s.replace(a, b)
    for a, b in RULES:
        s = re.sub(a, b, s)
    return A.at_text(s, src, dst)


def leak(s):
    t = re.sub(r"<[^>]*>", " ", s)
    return [w for w in LEAKS + A.LEAKS if re.search(r"(?<![A-Za-zÄÖÜäöü])" + re.escape(w), t)]


def check(s, where):
    b = leak(s)
    assert not b, (where, b, re.sub(r"<[^>]*>", " ", s)[:300])
    return s


def _sets(u, src, dst, seed):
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
        out = []
        for x in its:
            x = dict(x)
            x["q"], x["e"] = atx(x["q"], src, dst), atx(x["e"], src, dst)
            x["c"] = [atx(c, src, dst) for c in x["c"]]
            check(x["q"] + " " + " ".join(x["c"]) + " " + x["e"], (u.slug, "item"))
            assert len({c.strip().lower() for c in x["c"]}) == len(x["c"]), (u.slug, x["c"])
            out.append(x)
        sets.append({"title": atx(title, src, dst), "items": out})
    return un, sets


def build(grade, only=None):
    s = int(grade.split("-")[1])
    P = plan()
    for pos, (modname, i) in enumerate(P[s], 1):
        mod = importlib.import_module(modname)
        u = mod.UNITS[i - 1]
        slug = u.slug.replace("-im-abitur", "-bei-der-matura").replace("fuer-das-abitur", "fuer-die-matura").replace("abitur", "matura")
        if only and pos not in only and str(pos) not in only and slug not in only:
            continue
        src = int(modname.split("_k")[1])
        for tryno in range(6):
            try:
                un, sets = _sets(u, src, s, 149000 + 100 * s + pos + 7 * tryno)
                break
            except AssertionError as e:
                if "not enough" not in str(e) or tryno == 5:
                    raise
        balance(sets, un.R)
        f = lambda t: atx(t, src, s)
        exs = [example(f(q), [f(x) for x in st], f(a)) for q, st, a in u.ex]
        body = lesson([f(t) for t in u.think], exs, [(f(a), f(b)) for a, b in u.mist])
        title, short, meta, kb, ks = f(u.title), f(u.short), f(u.meta), f(u.kb), f(u.ks)
        if u.slug == "sprachmittlung-und-textproduktion-im-abitur":   # die österreichische Englisch-Matura prüft Schreiben, nicht Sprachmittlung
            slug, title, short = "sprachmittlung-und-textproduktion", "Sprachmittlung und Textproduktion", "Sprachmittlung und Schreiben"
            meta = meta.replace("das Schreiben bei der Matura", "das Schreiben (Writing) für die Matura")
        faq = [{"q": f(q), "a": f(a)} for q, a in u.faq]
        std = re.sub(r"\s*\([^()]*\)\.?\s*$", "", f(u.std)).rstrip(".")
        for t in [title, short, meta, kb, ks, body, std] + [x["q"] + " " + x["a"] for x in faq]:
            check(t, slug)
        assert len(title) <= 60 and len(kb) <= 60 and len(ks) <= 150, (slug, len(title), len(kb), len(ks))
        if s <= 4:
            code = "Lehrplan Volksschule · Lebende Fremdsprache Englisch · " + DOM[u.dom]
            std += ". (Zusammenfassung; Lehrplan der Volksschule 2023, verbindliche Übung Lebende Fremdsprache Englisch; Ziel am Ende der Volksschule: Niveau A1)"
            url = URL_VS
        elif s <= 8:
            code = "Lehrplan Sekundarstufe I · Englisch · " + DOM[u.dom]
            std += ". (Zusammenfassung; Lehrplan der Mittelschule und der AHS-Unterstufe 2023, Englisch; Ziel am Ende der 4. Klasse: Niveau A2, in Teilen B1)"
            url = URL_MS
        else:
            code = "Lehrplan AHS-Oberstufe · Englisch · " + DOM[u.dom]
            std += ". (Zusammenfassung; Lehrplan der AHS-Oberstufe, Englisch; Ziel bei der standardisierten Reifeprüfung: Niveau B2)"
            url = URL_AHS
        write_unit("at", "english", grade, {
            "slug": slug, "title": DEU.plain(title),
            "seo_title": DEU.plain("%s – Englisch %s: Arbeitsblätter mit Lösungen" % (short, A.GNAME[s])),
            "short_title": DEU.plain(short), "domain": DOM[u.dom], "standard_code": code,
            "standard_url": url, "standard_text": std,
            "meta_desc": DEU.plain(meta), "key_big": DEU.plain(kb), "key_sub": DEU.plain(ks),
            "body_html": body, "faq": faq,
            "sets": sets, "pdf_url": "", "sort": pos, "updated": UPDATED,
        })
