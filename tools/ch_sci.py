# -*- coding: utf-8 -*-
"""
Schweiz, Naturwissenschaften (Lehrplan 21: NMG Natur, Mensch, Gesellschaft in der 1.–6. Klasse, NT Natur und Technik in der
7.–9. Klasse; Gymnasium: Biologie, Chemie, Physik nach dem Rahmenlehrplan Gymnasiale Maturitätsschulen, EDK 2024).
country `ch`, subject `science`.
  python3 tools/ch_sci.py                 alle Einheiten
  python3 tools/ch_sci.py klasse-4 [n …]  eine Klasse (n = Nummer in der Klasse)
Jede Einheit baut die deutsche Einheit (de_sci, Klasse 1–13) mit neuem Seed und schreibt sie schweizerisch (ch_common.ch_text:
ss statt ß, Dezimalpunkt, 1’000, × statt ·, Schweizer Namen, Velo …) plus SUB (Deutschland → Schweiz, Notruf 118 usw.).
Klasse 1–6 ← DE Klasse 1–6, 7–9 ← DE 7–9, Gymnasium 1–4 ← DE 10–13.
Seed: 140000 + 1000 × n + Nummer (n: klasse-N → N, gymnasium-N → 9 + N).
"""
import re
import sys
import ch_common as C
import de_sci as S

CH = {"klasse-%d" % n: ("klasse-%d" % n, n) for n in range(1, 10)}
CH.update({"gymnasium-%d" % n: ("klasse-%d" % (9 + n), 9 + n) for n in range(1, 5)})
CH["kindergarten"] = ("kindergarten", 0)
S.GRADES["kindergarten"] = 0
S.MODULE["kindergarten"] = "ch_s0"

NMG = {"NMG.1": ("Körper und Gesundheit", "Identität, Körper, Gesundheit – sich kennen und sich Sorge tragen"),
       "NMG.2": ("Tiere, Pflanzen und Lebensräume", "Tiere, Pflanzen und Lebensräume erkunden und erhalten"),
       "NMG.3": ("Stoffe, Energie und Bewegungen", "Stoffe, Energie und Bewegungen beschreiben, untersuchen und nutzen"),
       "NMG.4": ("Phänomene der Natur", "Phänomene der belebten und unbelebten Natur erforschen und erklären"),
       "NMG.5": ("Technik", "Technische Entwicklungen und Umsetzungen erschliessen, einschätzen und anwenden")}
NT = {"NT.2": ("Stoffe", "Stoffe untersuchen und gewinnen"),
      "NT.3": ("Chemische Reaktionen", "Chemische Reaktionen erforschen"),
      "NT.4": ("Energie", "Energieumwandlungen analysieren und reflektieren"),
      "NT.5": ("Mechanik und Elektrizität", "Mechanische und elektrische Phänomene untersuchen"),
      "NT.6": ("Sinne und Signale", "Sinne und Signale erforschen"),
      "NT.7": ("Körperfunktionen", "Körperfunktionen verstehen"),
      "NT.8": ("Fortpflanzung und Entwicklung", "Fortpflanzung und Entwicklung analysieren"),
      "NT.9": ("Ökosysteme", "Ökosysteme erkunden")}

CODE = {
    # Kindergarten (NMG)
    "tierkinder": "NMG.2", "wo-tiere-wohnen": "NMG.2", "mein-koerper": "NMG.1", "tag-und-nacht": "NMG.4", "das-wetter": "NMG.4", "schwimmen-oder-sinken": "NMG.3",
    # 1.–6. Klasse (NMG)
    "unser-koerper-und-die-sinne": "NMG.1, NMG.4", "tiere-um-uns-herum": "NMG.2", "pflanzen-und-ihre-teile": "NMG.2", "jahreszeiten-und-wetter": "NMG.4",
    "stoffe-und-ihre-eigenschaften@1": "NMG.3", "haustiere-und-ihre-pflege": "NMG.2", "vom-samen-zur-pflanze": "NMG.2", "wasser-eis-und-dampf": "NMG.3",
    "magnete": "NMG.5", "gesunde-ernaehrung-und-zaehne": "NMG.1", "tiere-im-wald": "NMG.2", "baeume-und-fruehblueher": "NMG.2", "luft-und-wind": "NMG.3, NMG.4",
    "licht-und-schatten": "NMG.4", "schwimmen-und-sinken": "NMG.3", "stabile-bauwerke-und-bruecken": "NMG.5", "wetter-beobachten-und-messen": "NMG.4",
    "der-menschliche-koerper": "NMG.1", "lebensraum-wiese-und-teich": "NMG.2", "strom-und-stromkreis": "NMG.5", "schall-und-hoeren": "NMG.4",
    "feuer-und-brandschutz": "NMG.3", "hebel-und-einfache-maschinen": "NMG.5", "sonne-erde-und-mond": "NMG.4", "wasserkreislauf-und-wasser-sparen": "NMG.4, NMG.2",
    "kennzeichen-des-lebendigen": "NMG.2", "wirbeltierklassen": "NMG.2", "saeugetiere-und-gebisse": "NMG.2", "bluetenpflanzen": "NMG.2", "tiere-im-winter": "NMG.2",
    "temperatur-und-thermometer": "NMG.3", "waerme-und-ihre-ausbreitung": "NMG.3", "magnetismus": "NMG.5",
    "zellen-und-mikroskop": "NMG.2", "ernaehrung-und-verdauung": "NMG.1", "atmung-und-blutkreislauf": "NMG.1", "skelett-und-muskeln": "NMG.1",
    "pubertaet-und-entwicklung": "NMG.1", "licht-und-sehen": "NMG.4", "schall": "NMG.4", "elektrischer-stromkreis": "NMG.5",
    # 7.–9. Klasse (NT)
    "oekosystem-wald": "NT.9", "fotosynthese-und-zellatmung": "NT.9, NT.4", "oekosystem-see": "NT.9", "wirbellose-tiere": "NT.9",
    "stoffe-und-ihre-eigenschaften@7": "NT.2", "teilchenmodell-und-aggregatzustaende": "NT.2", "gemische-und-trennverfahren": "NT.2", "chemische-reaktionen": "NT.3",
    "verbrennung-und-sauerstoff": "NT.3", "reflexion-und-brechung": "NT.6", "linsen-und-optische-geraete": "NT.6", "geschwindigkeit-und-bewegung": "NT.5", "kraefte": "NT.5",
    "vom-einzeller-zum-vielzeller": "NT.8", "sinnesorgane": "NT.6", "nervensystem-und-gehirn": "NT.7", "infektionen-und-immunsystem": "NT.7",
    "atombau-und-periodensystem": "NT.2", "metalle-und-redoxreaktionen": "NT.3", "salze-und-ionenbindung": "NT.2", "dichte-und-masse": "NT.2",
    "druck-und-auftrieb": "NT.5", "arbeit-energie-und-leistung": "NT.4", "einfache-maschinen-und-hebelgesetz": "NT.5",
    "hormone-und-regelung": "NT.7", "genetik-dna-und-zellteilung": "NT.8", "vererbung-und-mendel": "NT.8", "oekologie-und-stoffkreislaeufe": "NT.9",
    "saeuren-und-laugen": "NT.3", "neutralisation-und-stoffmenge": "NT.3", "molekuele-und-elektronenpaarbindung": "NT.2",
    "elektrischer-widerstand-und-ohmsches-gesetz": "NT.5", "elektrische-energie-und-leistung": "NT.4", "elektromagnetismus": "NT.5",
}

# Deutschland → Schweiz (vor ch_text)
SUB = [
    (r"\bIn Deutschland\b", "In der Schweiz"), (r"\bin Deutschland\b", "in der Schweiz"), (r"\bDeutschland hat\b", "Die Schweiz hat"),
    (r"\baus Deutschland\b", "aus der Schweiz"), (r"\bfür Deutschland\b", "für die Schweiz"), (r"\bDeutschlands\b", "der Schweiz"),
    (r"\bDeutschland mit\b", "der Schweiz mit"), (r"\bDeutschland\b", "die Schweiz"),
    (r"\bder Deutsche Wetterdienst\b", "MeteoSchweiz"), (r"\bdem Deutschen Wetterdienst\b", "MeteoSchweiz"), (r"\bDeutsche[nr]? Wetterdienst(es)?\b", "MeteoSchweiz"), (r"\bDWD\b", "MeteoSchweiz"),
    (r"\bdeutschen Städten\b", "Schweizer Städten"), (r"\bdeutsche[nr]? Wälder", "Schweizer Wälder"), (r"\bdeutschen Wäldern\b", "Schweizer Wäldern"),
    (r"\bdeutschen\b", "schweizerischen"), (r"\bdeutsche\b", "schweizerische"),
    (r"\bGrundschule\b", "Primarschule"), (r"\bAbitur\b", "Matura"), (r"\bOberstufe\b", "Gymnasium"),
    (r"\bNordsee\b", "Bodensee"), (r"\bOstsee\b", "Genfersee"), (r"\bZugspitze\b", "Dufourspitze"), (r"\bBrocken\b", "Säntis"), (r"\bElbe\b", "Aare"), (r"\bHarz\b", "Jura"),
    (r"\bgelben Sack\b", "Plastiksammelsack"), (r"\bgelbe Sack\b", "Plastiksammelsack"), (r"\bgelber Sack\b", "Plastiksammelsack"),
    (r"\bBiotonne\b", "Grüngutsammlung"), (r"\bPfandflasche", "PET-Flasche"),
    (r"\bje nach Tarif etwa 30 bis 40 Cent\b", "je nach Tarif etwa 25 bis 35 Rappen"),
]
LEAKS = ["Deutschland", "deutsch", "Deutsch", "Bundesland", "Bundesrepublik", "Wetterdienst", "DWD", "Nordsee", "Ostsee", "Zugspitze", "Elbe",
         "Kita", "Abitur", "Gymnasiale Oberstufe", "Klasse 1", "Pfand", "Euro", "€", "ß", "KMK", "Bildungsstandards", "MSA", "Hochschulreife"]


# Einzelne Zeilen der deutschen Einheiten für die Schweiz (Abfalltrennung, Notrufnummern, Energie)
PATCH = {
    "stoffe-und-ihre-eigenschaften@1": [("Plastikflasche ohne Pfand", "PET-Getränkeflasche"), (("Joghurtbecher", "gelbe Tonne"), ("Joghurtbecher", "Kehrichtsammlung")),
                                         (("PET-Getränkeflasche", "gelbe Tonne"), ("PET-Getränkeflasche", "PET-Sammlung")),
                                         ("Papiertonne", "Altpapiersammlung"), ("Biotonne", "Grüngutsammlung"), ("Glascontainer", "Glassammelstelle")],
    "feuer-und-brandschutz": [("Nummer 110", "Nummer 117"), ("Die 110 ist die Polizei", "Die 117 ist die Polizei"), ("112", "118")],
    "kernenergie-und-energieversorgung": [
        ("Deutschland setzt bei der Energiewende auf Wind, Sonne, Biomasse und Wasserkraft, dazu braucht man Netze und Speicher.",
         "Die Schweiz setzt mit der Energiestrategie 2050 vor allem auf Wasserkraft und Sonne, dazu auf Wind und Biomasse; dafür braucht man Netze und Speicher."),
        (("Wann ging das letzte deutsche Kernkraftwerk vom Netz?", "Am 15. April 2023 wurden die letzten drei Kernkraftwerke abgeschaltet."),
         ("Gibt es in der Schweiz noch Kernkraftwerke?", "Ja. Beznau, Gösgen und Leibstadt liefern noch Strom; Mühleberg wurde im Dezember 2019 abgeschaltet. Neue Kernkraftwerke dürfen seit 2018 nicht mehr bewilligt werden."))],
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


def patch(u, key):
    rules = PATCH.get(key)
    if not rules:
        return u
    for c in (u["sets"].__closure__ or ()):
        v = c.cell_contents
        if isinstance(v, (list, tuple, dict, str)):
            c.cell_contents = _deep(v, rules)
    for k in ("faq", "think", "ex", "mist", "std", "what", "kb", "ks"):
        u[k] = _deep(u[k], rules)
    return u


def fix(s, slug):
    if not isinstance(s, str):
        return s
    for a, b in SUB:
        s = re.sub(a, b, s)
    s = C.ch_text(s)
    return s


def leak(s):
    t = re.sub(r"<[^>]*>", " ", s)
    return [w for w in LEAKS if re.search(r"(?<![A-Za-zÄÖÜäöü])" + re.escape(w) + (r"\b" if w[-1].isalnum() else ""), t)]


def seed_of(grade, sort):
    return 140000 + 1000 * CH[grade][1] + sort


def label(grade):
    n = CH[grade][1]
    if n == 0:
        return "Kindergarten"
    return "%d. Klasse" % n if n <= 9 else "Gymnasium %d. Klasse" % (n - 9)


def subject_of(grade, dom):
    n = CH[grade][1]
    if n <= 6:
        return "NMG"
    if n <= 9:
        return "Natur und Technik"
    return S.DOM[dom]


def build(grade, pos):
    de_grade, n = CH[grade]
    units = S.units(de_grade)
    u = units[pos - 1]
    slug = u["slug"]
    pkey = slug + ("@%d" % (1 if n <= 6 else 7) if slug == "stoffe-und-ihre-eigenschaften" else "")
    u = patch(u, pkey)
    got = {}
    S.write_unit = lambda country, subject, g, unit: got.update(unit)
    S.seed_of = lambda n_, s_: seed_of(grade, pos)
    C.KEEP_DOT = n >= 10
    S.build(de_grade, u, pos)
    f = lambda s: fix(s, slug)
    for st in got["sets"]:
        st["title"] = f(st["title"])
        for x in st["items"]:
            x["q"], x["e"] = f(x["q"]), f(x["e"])
            x["c"] = [f(c) for c in x["c"]]
            assert len({c.strip().lower() for c in x["c"]}) == 4, (slug, x["c"])
            b = leak(x["q"] + " " + " ".join(x["c"]) + " " + x["e"])
            assert not b, (slug, b, x["q"][:120])
    seen = set()
    for st in got["sets"]:
        for x in st["items"]:
            k = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x["q"])).strip().lower() + "|" + x["c"][x["a"]].lower()
            assert k not in seen, (slug, "duplicate", x["q"][:80])
            seen.add(k)
    sj = subject_of(grade, u["dom"])
    lab = label(grade)
    if n <= 9:
        codes = [c.strip() for c in CODE[pkey].split(",")]
        table = NMG if n <= 6 else NT
        dom = table[codes[0]][0]
        std = u["std"] + " (Zusammenfassung; Lehrplan 21, Fachbereich %s, %s)" % (
            "Natur, Mensch, Gesellschaft" if n <= 6 else "Natur und Technik",
            "; ".join("%s %s" % (c, table[c][1]) for c in codes))
        code = ", ".join(codes)
        url = C_URL_NMG if n <= 6 else C_URL_NT
    else:
        dom = S.DOM[u["dom"]]
        code = "RLP %s (Gymnasiale Maturitätsschulen)" % dom
        std = u["std"] + " (Zusammenfassung; Rahmenlehrplan für die Gymnasialen Maturitätsschulen, EDK 2024, Fach %s)" % dom
        url = C.STD_URL_GYM
    seo = "%s – %s %s: Arbeitsblätter mit Lösungen" % (f(u["short"]), sj, lab)
    if n >= 10:
        seo = "%s – %s %s: Arbeitsblätter mit Lösungen" % (f(u["short"]), dom, lab)
    meta = "Übungen zum Thema %s für %s in der %s: %s. 100 Übungsaufgaben online mit Erklärungen und ein Arbeitsblatt zum Ausdrucken mit Lösungen." % (
        f(u["short"]), sj if n <= 9 else dom, lab if n <= 9 else lab.replace("Gymnasium ", "") + " des Gymnasiums", f(u["what"]))
    if n == 0:
        meta = meta.replace("in der Kindergarten", "im Kindergarten")
    unit = dict(got)
    unit.update({
        "title": f(got["title"]), "seo_title": seo, "short_title": f(got["short_title"]), "domain": dom,
        "standard_code": code, "standard_url": url, "standard_text": f(std), "meta_desc": meta,
        "key_big": f(got["key_big"]), "key_sub": f(got["key_sub"]), "body_html": f(got["body_html"]),
        "faq": [{"q": f(x["q"]), "a": f(x["a"])} for x in got["faq"]], "sort": pos,
    })
    for k in ("title", "short_title", "key_big", "key_sub", "body_html", "meta_desc", "seo_title"):
        assert not leak(unit[k]), (slug, k, leak(unit[k]), unit[k][:200])
    for x in unit["faq"]:
        assert not leak(x["q"] + x["a"]), (slug, x)
    assert len(seo) <= 95, seo
    S_write(grade, unit)
    print("wrote ch/science/%s/%s" % (grade, slug))


C_URL_NMG = "https://ag.lehrplan.ch/container/AG_DE_Fachbereich_NMG.pdf"
C_URL_NT = "https://www.lehrplan21.ch/"


def S_write(grade, unit):
    from sci_common import write_unit
    write_unit("ch", "science", grade, unit)


def main(argv):
    grades = [argv[0]] if argv else list(CH)
    for g in grades:
        n = len(S.units(CH[g][0]))
        pos = [int(a) for a in argv[1:]] if argv[1:] else range(1, n + 1)
        for p in pos:
            build(g, p)


if __name__ == "__main__":
    main(sys.argv[1:])
