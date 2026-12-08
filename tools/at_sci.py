# -*- coding: utf-8 -*-
"""
Österreich, Naturwissenschaften: Sachunterricht (Volksschule, Lehrplan 2023: naturwissenschaftlicher, technischer und
geografischer Kompetenzbereich), Biologie und Umweltbildung, Physik und Chemie (Sekundarstufe I, Lehrplan 2023;
AHS-Oberstufe). country `at`, subject `science`.
  python3 tools/at_sci.py                      alle
  python3 tools/at_sci.py schulstufe-4 [n …]   eine Schulstufe (n = Nummer)
Jede Einheit baut die deutsche Einheit (de_sci) mit neuem Seed und schreibt sie österreichisch (at_common.at_text + SUB/PATCH).
Schulstufe 1–10 ← DE Klasse 1–10, 11 ← DE 11 + DE 12 (ungerade Nummern), 12 ← DE 12 (gerade) + DE 13.
Seed: 810000 + 1000 × Schulstufe + Nummer.
"""
import re
import sys
import at_common as A
import de_sci as S

UPDATED = A.UPDATED
URL_VS = "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10009275"
URL_MS = "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20007850"
URL_AHS = "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10008568"
SUBJ = {"B": "Biologie und Umweltbildung", "C": "Chemie", "P": "Physik"}
KB = {"L": "Naturwissenschaftlicher Kompetenzbereich", "N": "Naturwissenschaftlicher Kompetenzbereich",
      "T": "Technischer Kompetenzbereich", "W": "Geografischer Kompetenzbereich"}


def plan():
    P = {}
    for s in range(1, 11):
        P[s] = [("klasse-%d" % s, i) for i in range(1, len(S.units("klasse-%d" % s)) + 1)]
    n12 = len(S.units("klasse-12"))
    P[11] = [("klasse-11", i) for i in range(1, len(S.units("klasse-11")) + 1)] + [("klasse-12", i) for i in range(1, n12 + 1, 2)]
    P[12] = [("klasse-12", i) for i in range(2, n12 + 1, 2)] + [("klasse-13", i) for i in range(1, len(S.units("klasse-13")) + 1)]
    return P


SUB = [
    (r"\bder Deutsche Wetterdienst\b", "GeoSphere Austria"), (r"\bdem Deutschen Wetterdienst\b", "GeoSphere Austria"),
    (r"\bDeutsche[nr]? Wetterdienst(es)?\b", "GeoSphere Austria"), (r"\bDWD\b", "GeoSphere Austria"),
    (r"\bIn Deutschland je nach Tarif etwa 30 bis 40 Cent\b", "In Österreich je nach Tarif etwa 25 bis 35 Cent"),
    (r"\bIn Deutschland\b", "In Österreich"), (r"\bin Deutschland\b", "in Österreich"), (r"\baus Deutschland\b", "aus Österreich"),
    (r"\bdeutschen Städten\b", "österreichischen Städten"), (r"\bdeutschen Wäldern\b", "österreichischen Wäldern"),
    (r"\bZugspitze\b", "Großglockner"), (r"\bNordsee\b", "Neusiedler See"), (r"\bElbe\b", "Donau"),
    (r"\bOberstufe\b", "Oberstufe"),
]
LEAKS = ["Deutschland", "deutsche", "Bundesrepublik", "Wetterdienst", "DWD", "Ostsee", "Abitur", "KMK", "Bildungsstandards",
         "Hochschulreife", "Kita", "Grundschul", "Qualifikationsphase", "Einführungsphase", "Leistungskurs"]

PATCH = {
    "feuer-und-brandschutz": [("Nummer 110", "Nummer 133"), ("Die 110 ist die Polizei", "Die 133 ist die Polizei"), ("die 110", "die 133"),
                              ("Notruf 112", "Feuerwehr-Notruf 122"), ("112", "122")],
    "kernenergie-und-energieversorgung": [
        ("Deutschland setzt bei der Energiewende auf Wind, Sonne, Biomasse und Wasserkraft, dazu braucht man Netze und Speicher.",
         "Österreich erzeugt den meisten Strom aus Wasserkraft und baut Wind- und Sonnenstrom aus; dafür braucht man Netze und Speicher."),
        (("Wann ging das letzte deutsche Kernkraftwerk vom Netz?", "Am 15. April 2023 wurden die letzten drei Kernkraftwerke abgeschaltet."),
         ("Gibt es in Österreich Kernkraftwerke?", "Nein. Das Kernkraftwerk Zwentendorf wurde fertig gebaut, ging aber nach der Volksabstimmung 1978 nie in Betrieb. Seit 1999 verbietet ein Verfassungsgesetz Kernkraftwerke in Österreich."))],
}


def _deep(o, rules):
    if isinstance(o, str):
        for a, b in rules:
            if isinstance(a, str):
                o = o.replace(a, b)
        return o
    if isinstance(o, tuple):
        for a, b in rules:
            if isinstance(a, tuple) and o == a:
                return b
        o = tuple(_deep(x, rules) for x in o)
        for a, b in rules:
            if isinstance(a, tuple) and o == a:
                return b
        return o
    if isinstance(o, list):
        return [_deep(x, rules) for x in o]
    if isinstance(o, dict):
        return {k: _deep(v, rules) for k, v in o.items()}
    return o


def patch(u):
    rules = PATCH.get(u["slug"])
    if not rules:
        return u
    for c in (u["sets"].__closure__ or ()):
        v = c.cell_contents
        if isinstance(v, (list, tuple, dict, str)):
            c.cell_contents = _deep(v, rules)
    for k in ("faq", "think", "ex", "mist", "std", "what", "kb", "ks"):
        u[k] = _deep(u[k], rules)
    return u


def fix(s):
    if not isinstance(s, str):
        return s
    for a, b in SUB:
        s = re.sub(a, b, s)
    return A.at_text(s)


def leak(s):
    t = re.sub(r"<[^>]*>", " ", s)
    return [w for w in LEAKS + A.LEAKS if re.search(r"(?<![A-Za-zÄÖÜäöü])" + re.escape(w), t)]


def build(s, pos, src):
    de_grade, i = src
    dk = S.GRADES[de_grade]
    A.SRC, A.DST = dk, s
    u = S.units(de_grade)[i - 1]
    slug = u["slug"]
    u = patch(u)
    got = {}
    S.write_unit = lambda country, subject, g, unit: got.update(unit)
    S.seed_of = lambda n_, s_: 810000 + 1000 * s + pos
    S.build(de_grade, u, pos)
    for st in got["sets"]:
        st["title"] = fix(st["title"])
        for x in st["items"]:
            x["q"], x["e"] = fix(x["q"]), fix(x["e"])
            x["c"] = [fix(c) for c in x["c"]]
            assert len({c.strip().lower() for c in x["c"]}) == 4, (slug, x["c"])
            b = leak(x["q"] + " " + " ".join(x["c"]) + " " + x["e"])
            assert not b, (slug, b, re.sub(r"<[^>]*>", " ", x["q"])[:140])
    d = u["dom"]
    lab = A.GNAME[s]
    if s <= 4:
        sj, dom = "Sachunterricht", KB[d]
        code = "Lehrplan Volksschule · Sachunterricht · " + KB[d]
        std = fix(u["std"]) + " (Zusammenfassung; Lehrplan der Volksschule 2023, Sachunterricht, %s)" % KB[d]
        url = URL_VS
    elif s <= 8:
        sj = dom = SUBJ.get(d, "Biologie und Umweltbildung")
        code = "Lehrplan Sekundarstufe I · " + sj
        std = fix(u["std"]) + " (Zusammenfassung; Lehrplan der Mittelschule und der AHS-Unterstufe 2023, %s)" % sj
        url = URL_MS
    else:
        sj = dom = SUBJ[d]
        code = "Lehrplan AHS-Oberstufe · " + sj
        std = fix(u["std"]) + " (Zusammenfassung; Lehrplan der AHS-Oberstufe, %s)" % sj
        url = URL_AHS
    seo = "%s – %s %s: Arbeitsblätter mit Lösungen" % (fix(u["short"]), sj, lab)
    meta = "Übungen zum Thema %s für %s in der %s: %s. 100 Übungsaufgaben online mit Erklärungen und ein Arbeitsblatt zum Ausdrucken mit Lösungen." % (
        fix(u["short"]), sj, lab, fix(u["what"]))
    unit = dict(got)
    unit.update({
        "title": fix(got["title"]), "seo_title": seo, "short_title": fix(got["short_title"]), "domain": dom,
        "standard_code": code, "standard_url": url, "standard_text": std, "meta_desc": meta,
        "key_big": fix(got["key_big"]), "key_sub": fix(got["key_sub"]), "body_html": fix(got["body_html"]),
        "faq": [{"q": fix(x["q"]), "a": fix(x["a"])} for x in got["faq"]], "sort": pos, "updated": UPDATED,
    })
    for k in ("title", "short_title", "key_big", "key_sub", "body_html", "meta_desc", "seo_title", "standard_text"):
        assert not leak(unit[k]), (slug, k, leak(unit[k]), re.sub(r"<[^>]*>", " ", unit[k])[:300])
    for x in unit["faq"]:
        assert not leak(x["q"] + x["a"]), (slug, x)
    from sci_common import write_unit
    write_unit("at", "science", "schulstufe-%d" % s, unit)
    print("wrote at/science/schulstufe-%d/%s" % (s, slug), flush=True)


def main(argv):
    P = plan()
    grades = [int(argv[0].split("-")[1])] if argv else range(1, 13)
    for s in grades:
        for pos, src in enumerate(P[s], 1):
            if argv[1:] and str(pos) not in argv[1:]:
                continue
            build(s, pos, src)


if __name__ == "__main__":
    main(sys.argv[1:])
