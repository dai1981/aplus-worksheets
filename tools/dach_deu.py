# -*- coding: utf-8 -*-
"""
Österreich / Schweiz: Deutsch（国語）。Deutschland の Deutsch の単元（de_deu、de_dd*）を新しい seed で作り、
国の言い方に直して書く。語の問題（Silben・Wortarten など）の答えが変わらないよう、語彙は置き換えない。
  python3 tools/dach_deu.py at [schulstufe-N [n …]]
  python3 tools/dach_deu.py ch [klasse-N|gymnasium-N [n …]]
AT: Schulstufe 1–11 ← DE Klasse 1–11、Schulstufe 12 ← DE Klasse 12 + 13。seed 930000 + 1000 × Schulstufe + Nummer
CH: 1.–9. Klasse ← DE Klasse 1–9（s-laute は ß の単元なので除く）、Gymnasium 1–4 ← DE Klasse 10–13。
    ß → ss、„…“ → «…»。ß を含む Rechtschreibung・Silben の問題は作り直す。seed 950000 + 1000 × n + Nummer
"""
import re
import sys
import de_deu as S
from sci_common import Unit as _Unit
from ws_common import write_unit

UPDATED = "2026-12-14"

AT_GNAME = {1: "1. Klasse Volksschule", 2: "2. Klasse Volksschule", 3: "3. Klasse Volksschule", 4: "4. Klasse Volksschule",
            5: "1. Klasse Mittelschule/AHS", 6: "2. Klasse Mittelschule/AHS", 7: "3. Klasse Mittelschule/AHS", 8: "4. Klasse Mittelschule/AHS",
            9: "5. Klasse AHS", 10: "6. Klasse AHS", 11: "7. Klasse AHS", 12: "8. Klasse AHS"}
AT_URL = {"VS": "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10009275",
          "MS": "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20007850",
          "AHS": "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10008568"}
CH_URL = "https://www.lehrplan21.ch/"
CH_URL_GYM = "https://edudoc.ch/record/236136/files/A_PLE-2024-2_d_03_rlp-maturitaetsschulen.pdf"
LP21 = {"R": ("D.5", "Sprache(n) im Fokus"), "S": ("D.5", "Sprache(n) im Fokus"), "L": ("D.2", "Lesen"),
        "T": ("D.6", "Literatur im Fokus"), "W": ("D.4", "Schreiben"), "Z": ("D.3", "Sprechen")}

COMMON = [
    ("im Abitur", "bei der Matura"), ("Im Abitur", "Bei der Matura"), ("zum Abitur", "zur Matura"), ("fürs Abitur", "für die Matura"),
    ("für das Abitur", "für die Matura"), ("das Abitur", "die Matura"), ("Das Abitur", "Die Matura"), ("des Abiturs", "der Matura"),
    ("Abiturklausur", "Maturaprüfung"), ("Abiturprüfung", "Maturaprüfung"), ("Abituraufgabe", "Maturaaufgabe"), ("Abitur", "Matura"),
    ("in der Grundschule", "in der %VS%"), ("Grundschule", "%VS%"), ("Grundschul", "%VS%"),
    ("Qualifikationsphase", "Oberstufe"), ("Einführungsphase", "Oberstufe"), ("Klausur", "Prüfung"),
]
AT_SUB = COMMON + [
    ("Berlin, die Hauptstadt Deutschlands", "Wien, die Hauptstadt Österreichs"), ("Berlin die Hauptstadt Deutschlands", "Wien die Hauptstadt Österreichs"),
    ("Die Zugspitze", "Der Großglockner"), ("Deutschlands höchster Berg", "Österreichs höchster Berg"), ("fast 3000 Meter", "fast 3800 Meter"),
    ("BERLIN (dpa) – Am Montag ist in Berlin", "WIEN (APA) – Am Montag ist in Wien"),
    ("HAMBURG – Der Hamburger Hafen", "LINZ – Der Linzer Hafen"), ("Hamburg, eine Hafenstadt", "Linz, eine Hafenstadt"),
    ("Hamburg eine Hafenstadt", "Linz eine Hafenstadt"), ("an der Elbe", "an der Donau"), ("in Hamburg", "in Linz"),
    ("Der Zug nach München", "Der Zug nach Salzburg"), ("Ganz Deutschland jubelte", "Ganz Österreich jubelte"),
]
CH_SUB = COMMON + [
    ("Berlin, die Hauptstadt Deutschlands", "Bern, die Bundesstadt der Schweiz"), ("Berlin die Hauptstadt Deutschlands", "Bern die Bundesstadt der Schweiz"),
    ("Die Zugspitze", "Die Dufourspitze"), ("Deutschlands höchster Berg", "der höchste Berg der Schweiz"), ("fast 3000 Meter", "über 4600 Meter"),
    ("BERLIN (dpa) – Am Montag ist in Berlin", "BERN (SDA) – Am Montag ist in Bern"),
    ("HAMBURG – Der Hamburger Hafen", "BASEL – Der Basler Rheinhafen"), ("Hamburg, eine Hafenstadt", "Basel, eine Hafenstadt"),
    ("Hamburg eine Hafenstadt", "Basel eine Hafenstadt"), ("an der Elbe", "am Rhein"), ("in Hamburg", "in Basel"),
    ("Der Zug nach München", "Der Zug nach Zürich"), ("Ganz Deutschland jubelte", "Die ganze Schweiz jubelte"),
    ("5000 Euro", "5’000 Franken"), ("vier Euro", "vier Franken"), ("’nen Euro", "’nen Franken"), ("Euro", "Franken"),
]
CITY_AT = [("Berlin", "Wien"), ("Hamburger", "Linzer"), ("Hamburg", "Linz"), ("Münchner", "Salzburger"), ("München", "Salzburg"),
           ("Köln", "Graz"), ("Frankfurt", "Innsbruck")]
CITY_CH = [("Berlin", "Bern"), ("Hamburger", "Basler"), ("Hamburg", "Basel"), ("Münchner", "Zürcher"), ("München", "Zürich"),
           ("Köln", "Luzern"), ("Frankfurt", "St. Gallen")]
OK_DE = ["Deutschland. Ein Wintermärchen", "nach 1945 in Deutschland"]
LEAKS = ["Deutschland", "Abitur", "KMK", "Bildungsstandards", "Grundschul", "Qualifikationsphase", "Einführungsphase", "Klausur",
         "Bundesland", "Bundesländer", "Berlin", "Hamburg", "München"]
CH_LEAKS = ["ß", "„", "“", "Euro", "€"]


def klasse_at(s):
    return "%d. Klasse" % (s if s <= 4 else s - 4)


def fixer(cc, dst):
    sub = AT_SUB if cc == "at" else CH_SUB
    vs = "Volksschule" if cc == "at" else "Primarschule"

    def f(s):
        if not isinstance(s, str):
            return s
        for a, b in sub:
            s = s.replace(a, b.replace("%VS%", vs))
        for a, b in (CITY_AT if cc == "at" else CITY_CH):
            s = re.sub(r"\b%s\b" % a, b, s)
        s = s.replace("Volksschulee", "Volksschule").replace("Primarschulee", "Primarschule")
        if cc == "at":
            s = re.sub(r"\bin Klasse (\d+)\b", lambda m: "in der " + klasse_at(min(12, int(m.group(1)))), s)
            s = re.sub(r"\bKlasse (\d+)\b", lambda m: klasse_at(min(12, int(m.group(1)))), s)
        else:
            s = re.sub(r"\bin Klasse (\d+)\b", r"in der \1. Klasse", s)
            s = re.sub(r"\bKlasse (\d+)\b", r"\1. Klasse", s)
            s = s.replace("ß", "ss").replace("„", "«").replace("“", "»")
        return s
    return f


def leak(s, cc):
    t = re.sub(r"<[^>]*>", " ", s)
    for w in OK_DE:
        t = t.replace(w, "")
    return [w for w in LEAKS + (CH_LEAKS if cc == "ch" else []) if w in t]


class NoSZ(_Unit):
    """CH: Aufgaben, die nur mit ß funktionieren, werden neu gezogen (strict: jedes ß in den Antworten)"""
    strict = False

    def take(self, makers, n, **kw):
        def wrap(m):
            f, c = m if isinstance(m, tuple) else (m, None)

            def g():
                it = f()
                if not it:
                    return it
                it["c"] = [re.sub(r"\b([Dd])aß\b", r"\1as,", c).replace(",,", ",") for c in it["c"]]
                cs = [c.replace("ß", "ss") for c in it["c"]]
                if len(set(cs)) < len(cs) or re.search(r"(?<![A-Za-zäöüÄÖÜ])ß(?![a-zäöü])", it["q"] + " " + it.get("e", "")):
                    return None
                if self.strict and "ß" in "".join(it["c"]):
                    return None
                return it
            return (g, c) if c is not None else g
        return _Unit.take(self, [wrap(m) for m in makers], n, **kw)


def plan(cc):
    if cc == "at":
        P = {"schulstufe-%d" % s: [("klasse-%d" % s, i) for i in range(1, len(S.units("klasse-%d" % s)) + 1)] for s in range(1, 12)}
        P["schulstufe-12"] = [("klasse-%d" % k, i) for k in (12, 13) for i in range(1, len(S.units("klasse-%d" % k)) + 1)]
        return P
    P = {}
    for n in range(1, 10):
        P["klasse-%d" % n] = [("klasse-%d" % n, i) for i, u in enumerate(S.units("klasse-%d" % n), 1) if u["slug"] != "s-laute"]
    for g in range(1, 5):
        P["gymnasium-%d" % g] = [("klasse-%d" % (9 + g), i) for i in range(1, len(S.units("klasse-%d" % (9 + g))) + 1)]
    return P


def gnum(cc, grade):
    k = int(grade.split("-")[1])
    return k if cc == "at" or grade.startswith("klasse") else 9 + k


def build(cc, grade, pos, src):
    de_grade, i = src
    dk = int(de_grade.split("-")[1])
    n = gnum(cc, grade)
    u = S.units(de_grade)[i - 1]
    slug = u["slug"]
    if slug.endswith("im-abitur"):
        slug = slug.replace("im-abitur", "bei-der-matura")
    got = {}
    S.write_unit = lambda country, subject, g, unit: got.update(unit)
    base = (930000 if cc == "at" else 950000) + 1000 * n + pos
    strict = slug in ("silben", "abc-und-woerterbuch")

    def mkU(seed):
        U = (NoSZ if cc == "ch" else _Unit)(base)
        U.strict = strict
        return U
    S.Unit = mkU
    S.build(de_grade, u, i)
    f = fixer(cc, n)
    for st in got["sets"]:
        st["title"] = f(st["title"])
        for x in st["items"]:
            x["q"], x["e"] = f(x["q"]), f(x["e"])
            x["c"] = [f(c) for c in x["c"]]
            assert len({c.strip() for c in x["c"]}) == 4, (slug, x["c"])
            b = leak(x["q"] + " " + " ".join(x["c"]) + " " + x["e"], cc)
            assert not b, (grade, slug, b, x["q"][:160], x["e"][:160])
    seen = set()
    for st in got["sets"]:
        for x in st["items"]:
            k = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x["q"])).strip().lower() + "|" + x["c"][x["a"]]
            assert k not in seen, (slug, "duplicate", x["q"][:80])
            seen.add(k)
    short, what = f(u["short"]), f(u["what"])
    dom = S.DOM[u["dom"]]
    std0 = f(u["std"])
    if cc == "at":
        lab = AT_GNAME[n]
        if n <= 4:
            scode, url, tail = "Lehrplan der Volksschule · Deutsch · " + dom, AT_URL["VS"], " (Zusammenfassung; Lehrplan der Volksschule 2023, Pflichtgegenstand Deutsch)"
        elif n <= 8:
            scode, url, tail = "Lehrplan Mittelschule/AHS-Unterstufe · Deutsch · " + dom, AT_URL["MS"], \
                " (Zusammenfassung; Lehrplan der Mittelschule und der AHS-Unterstufe 2023, Pflichtgegenstand Deutsch)"
        else:
            scode, url, tail = "Lehrplan AHS-Oberstufe · Deutsch · " + dom, AT_URL["AHS"], \
                " (Zusammenfassung; Lehrplan der AHS-Oberstufe, Pflichtgegenstand Deutsch, und standardisierte Reifeprüfung)"
        seo = "%s – Deutsch %s: Arbeitsblätter mit Lösungen" % (short, lab)
        meta = "Übungen zum Thema %s für Deutsch in der %s: %s. 100 Übungsaufgaben online mit Erklärungen und ein Arbeitsblatt zum Ausdrucken mit Lösungen." % (short, lab, what)
    else:
        if n <= 9:
            lab = "%d. Klasse" % n
            code, name = LP21[u["dom"]]
            dom = name
            scode, url = "Lehrplan 21 · Deutsch · %s %s" % (code, name), CH_URL
            tail = " (Zusammenfassung; Lehrplan 21, Fachbereich Deutsch, Kompetenzbereich %s %s)" % (code, name)
        else:
            lab = "Gymnasium %d. Klasse" % (n - 9)
            scode, url = "RLP Deutsch (Gymnasiale Maturitätsschulen) · " + dom, CH_URL_GYM
            tail = " (Zusammenfassung; Rahmenlehrplan für die Gymnasialen Maturitätsschulen, EDK 2024, Grundlagenfach Erstsprache Deutsch)"
        seo = "%s – Deutsch %s: Arbeitsblätter mit Lösungen" % (short, lab)
        meta = "Übungen zum Thema %s für Deutsch in der %s: %s. 100 Übungsaufgaben online mit Erklärungen und ein Arbeitsblatt zum Ausdrucken mit Lösungen." % (short, lab, what)
    unit = dict(got)
    unit.update({
        "slug": slug, "title": f(got["title"]), "seo_title": seo, "short_title": short, "domain": dom,
        "standard_code": scode, "standard_url": url, "standard_text": std0 + tail, "meta_desc": meta,
        "key_big": f(got["key_big"]), "key_sub": f(got["key_sub"]), "body_html": f(got["body_html"]),
        "faq": [{"q": f(x["q"]), "a": f(x["a"])} for x in got["faq"]], "sort": pos, "updated": UPDATED,
    })
    for k in ("title", "short_title", "key_big", "key_sub", "body_html", "meta_desc", "seo_title", "standard_text"):
        assert not leak(unit[k], cc), (grade, slug, k, leak(unit[k], cc), unit[k][:300])
    for x in unit["faq"]:
        assert not leak(x["q"] + x["a"], cc), (grade, slug, x)
    write_unit(cc, "deutsch", grade, unit)
    print("wrote %s/deutsch/%s/%s" % (cc, grade, slug), flush=True)


def main(argv):
    cc = argv[0]
    P = plan(cc)
    grades = [argv[1]] if argv[1:] else list(P)
    for g in grades:
        for pos, src in enumerate(P[g], 1):
            if argv[2:] and str(pos) not in argv[2:]:
                continue
            build(cc, g, pos, src)




CH_SUBJ = {"country": "ch", "slug": "deutsch", "name": "Deutsch", "sort": 0,
           "intro": "Kurze Erklärung, 100 Aufgaben mit sofortiger Rückmeldung und Arbeitsblatt zum Drucken – von der 1. Klasse bis zur Matura.\n"
                    "Deutsch-Arbeitsblätter mit Lösungen für die Primarschule, die Sekundarstufe I und das Gymnasium: Rechtschreibung, Grammatik, "
                    "Zeichensetzung, Wortschatz, Lesen und Literatur, Schreiben sowie Sprechen und Zuhören. Zu jedem Thema eine kurze Erklärung, "
                    "100 Übungsaufgaben mit sofortiger Rückmeldung und ein Arbeitsblatt zum Ausdrucken (A4). Passend zum Lehrplan 21 (Fachbereich Deutsch) "
                    "und zum Rahmenlehrplan für die Gymnasialen Maturitätsschulen."}


def ch_catalog():
    import json
    import os
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    p = os.path.join(root, "content", "catalog.json")
    c = json.load(open(p, encoding="utf-8"))
    c["subjects"] = [s for s in c["subjects"] if not (s["country"] == "ch" and s["slug"] == "deutsch")] + [CH_SUBJ]
    c["grades"] = [g for g in c["grades"] if not (g["country"] == "ch" and g["subject"] == "deutsch")]
    for g in plan("ch"):
        d = os.path.join(root, "content", "ch", "deutsch", g)
        if not os.path.isdir(d):
            continue
        us = sorted((json.load(open(os.path.join(d, f))) for f in os.listdir(d)), key=lambda u: u["sort"])
        n = gnum("ch", g)
        name = "%d. Klasse" % n if n <= 9 else "Gymnasium %d. Klasse" % (n - 9)
        stage = "Lehrplan 21" if n <= 9 else "Rahmenlehrplan für die Gymnasialen Maturitätsschulen"
        intro = "Deutsch %s nach dem %s: %s. Zu jedem Thema 100 Übungsaufgaben mit Lösungen zum Ausdrucken.%s" % (
            name, stage, ", ".join(u["short_title"] for u in us), " Mit Vorbereitung auf die Matura." if n == 13 else "")
        c["grades"].append({"country": "ch", "subject": "deutsch", "slug": g, "name": name, "intro": intro, "sort": n})
    with open(p, "w", encoding="utf-8") as f:
        f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
    print("ch/deutsch catalog ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["catalog"]:
        ch_catalog()
    else:
        main(sys.argv[1:])
