# -*- coding: utf-8 -*-
"""
Schweiz / Informatik（Lehrplan 21, Modullehrplan Medien und Informatik: MI.1 Medien, MI.2 Informatik, 5.–9. Klasse;
Gymnasium: Rahmenlehrplan Gymnasiale Maturitätsschulen, EDK 2024, Fach Informatik）。country `ch`、subject `informatik`。
  python3 tools/ch_inf.py                 alle Einheiten
  python3 tools/ch_inf.py klasse-7 [n …]  eine Klasse (n = Nummer in der Klasse)
Jede Einheit baut die deutsche Informatik-Einheit (de_inf, Klasse 5–10) mit neuem Seed und schreibt sie schweizerisch:
ss statt ß, «…», 12’000, × statt ·, Schweizer Namen; Datenschutzgesetz (DSG) statt DSGVO.
5.–9. Klasse ← DE Klasse 5–9, Gymnasium 1. Klasse ← DE Klasse 10.
Seed: 300000 + 1000 × n + Nummer (n: klasse-N → N, gymnasium-1 → 10).
"""
import re
import sys
import ch_common as C
import de_inf as S
from sci_common import Unit as _Unit
from ws_common import write_unit

CH = {"klasse-%d" % n: ("klasse-%d" % n, n) for n in range(5, 10)}
CH["gymnasium-1"] = ("klasse-10", 10)

MI = {"I": ("MI.2.1", "Datenstrukturen", "können Daten aus ihrer Umwelt darstellen, strukturieren und auswerten"),
      "A": ("MI.2.2", "Algorithmen", "können einfache Problemstellungen analysieren, mögliche Lösungsverfahren beschreiben und in Programmen umsetzen"),
      "S": ("MI.2.2", "Algorithmen", "können einfache Problemstellungen analysieren, mögliche Lösungsverfahren beschreiben und in Programmen umsetzen"),
      "IS": ("MI.2.3", "Informatiksysteme", "verstehen Aufbau und Funktionsweise von informationsverarbeitenden Systemen und können Konzepte der sicheren Datenverarbeitung anwenden"),
      "G": ("MI.1.1", "Leben in der Mediengesellschaft", "können sich in der physischen Umwelt sowie in medialen und virtuellen Lebensräumen orientieren und sich darin entsprechend den Gesetzen, Regeln und Wertesystemen verhalten")}
STD_URL = "https://www.lehrplan21.ch/"
UPDATED = "2026-12-07"

# Deutschland → Schweiz (vor dem Umschreiben)
SUB = [
    ("Datenschutz-Grundverordnung (DSGVO)", "Datenschutzgesetz (DSG)"),
    ("regelt in der EU, wie mit persönlichen Daten umgegangen wird", "regelt in der Schweiz, wie mit Personendaten umgegangen wird"),
    ("EU-Gesetz zum Schutz personenbezogener Daten", "Schweizer Gesetz zum Schutz von Personendaten"),
    ("Bei Kindern unter 16 Jahren müssen meist die Eltern der Datennutzung zustimmen.", "Bei Kindern, die noch nicht urteilsfähig sind, müssen die Eltern der Datennutzung zustimmen."),
    ("Die DSGVO gilt nur für Erwachsene.", "Das DSG gilt nur für Erwachsene."),
    ("Sie schützt alle Menschen in der EU, auch Kinder.", "Es schützt alle Menschen, auch Kinder."),
    ("Die DSGVO gilt nur für Behörden.", "Das DSG gilt nur für Behörden."),
    ("Sie gilt auch für Unternehmen und Vereine.", "Es gilt auch für Unternehmen und Vereine."),
    ("durch die <b>DSGVO</b> geschützt", "durch das <b>Datenschutzgesetz (DSG)</b> geschützt"),
    ("Die <b>DSGVO</b> schützt", "Das <b>Datenschutzgesetz (DSG)</b> schützt"),
    ("Welche Rechte gibt mir die DSGVO?", "Welche Rechte gibt mir das Datenschutzgesetz?"),
    ("Datenschutz-Grundverordnung,", "Datenschutzgesetz (DSG),"),
    ("und DSGVO", "und Datenschutzgesetz (DSG)"),
    ("in deutschen Texten", "in deutschsprachigen Texten"),
    ("personenbezogener Daten", "von Personendaten"),
    ("personenbezogenen Daten", "Personendaten"), ("personenbezogene Daten", "Personendaten"), ("Personenbezogene Daten", "Personendaten"),
]
SUB_RE = [(r"\bder DSGVO\b", "dem DSG"), (r"\bdie DSGVO\b", "das DSG"), (r"\bDie DSGVO\b", "Das DSG"), (r"\bDSGVO\b", "DSG")]
LEAKS = ["Deutschland", "DSGVO", "Grundverordnung", " EU", "EU-", "Euro", "€", "ß", "„", "“", "Bundesland", "Abitur", "Oberstufe", "Klasse 1", "Kommazahl",
         "Grundschul", "Fahrrad", "KMK", "Bildungsstandards", "Gesellschaft für Informatik"]
CODE_RE = re.compile(r"(<span class='code'>.*?</span>)", re.S)
WORDS = [(a, b) for a, b in C.WORDS if "Komma" not in a and "Mathe" not in a]
WORDS.append((r"\bKommazahl", "Dezimalzahl"))


def _group(m):
    return m.group(0).replace(" ", C.AP).replace(" ", C.AP)


def _text(p):
    """Text ausserhalb von Code und Tags"""
    p = re.sub(r"(?<!\d)\d{1,3}(?:[  ]\d{3})+(?!\d)", _group, p)          # 12 000 → 12’000 (Binärzahlen bleiben ohne ’)
    p = C._money(p)
    p = re.sub(r"(?<=\S)([  ])·([  ])(?=\S)", r"\1×\2", p)
    for a, b in WORDS:
        p = re.sub(a, b, p)
    return p


def fix(s):
    if not isinstance(s, str):
        return s
    for a, b in SUB:
        s = s.replace(a, b)
    for a, b in SUB_RE:
        s = re.sub(a, b, s)
    s = s.replace("ß", "ss").replace("„", "«").replace("“", "»")
    out = []
    for part in CODE_RE.split(s):
        if part.startswith("<span class='code'>"):
            out.append(C._DE_NAME_RE.sub(lambda m: C.DE_NAMES[m.group(1)] + m.group(2), part))
            continue
        for q in re.split(r"(<[^>]*>)", part):
            out.append(q if q.startswith("<") else C._DE_NAME_RE.sub(lambda m: C.DE_NAMES[m.group(1)] + m.group(2), _text(q)))
    return "".join(out)


def leak(s):
    t = re.sub(r"<[^>]*>", " ", s)
    return [w for w in LEAKS if w in t]


def label(grade):
    n = CH[grade][1]
    return "%d. Klasse" % n if n <= 9 else "Gymnasium 1. Klasse"


def build(grade, pos):
    de_grade, n = CH[grade]
    u = S.units(de_grade)[pos - 1]
    slug = u["slug"]
    got = {}
    S.write_unit = lambda country, subject, g, unit: got.update(unit)
    S.Unit = lambda seed: _Unit(300000 + 1000 * n + pos)
    S.build(de_grade, u, pos)
    for st in got["sets"]:
        st["title"] = fix(st["title"])
        for x in st["items"]:
            x["q"], x["e"] = fix(x["q"]), fix(x["e"])
            x["c"] = [fix(c) for c in x["c"]]
            assert len({c.strip().lower() for c in x["c"]}) == 4, (slug, x["c"])
            b = leak(x["q"] + " " + " ".join(x["c"]) + " " + x["e"])
            assert not b, (slug, b, x["q"][:120])
    seen = set()
    for st in got["sets"]:
        for x in st["items"]:
            k = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x["q"])).strip().lower() + "|" + x["c"][x["a"]].lower()
            assert k not in seen, (slug, "duplicate", x["q"][:80])
            seen.add(k)
    lab = label(grade)
    short = fix(got["short_title"])
    what = fix(u["what"])
    if n <= 9:
        code, name, komp = MI[u["dom"]]
        dom = name
        std = fix(u["std"]) + " (Zusammenfassung; Lehrplan 21, Modullehrplan Medien und Informatik, %s %s: Die Schülerinnen und Schüler %s)" % (code, name, komp)
        scode = "Lehrplan 21 · " + code
        url = STD_URL
        seo = "%s – Medien und Informatik %s: Arbeitsblätter mit Lösungen" % (short, lab)
        meta = "Übungen zum Thema %s für Medien und Informatik in der %s: %s. 100 Übungsaufgaben online mit Erklärungen und ein Arbeitsblatt zum Ausdrucken mit Lösungen." % (short, lab, what)
    else:
        dom = S.DOM[u["dom"]]
        scode = "RLP Informatik (Gymnasiale Maturitätsschulen) · " + dom
        std = fix(u["std"]) + " (Zusammenfassung; Rahmenlehrplan für die Gymnasialen Maturitätsschulen, EDK 2024, Grundlagenfach Informatik)"
        url = C.STD_URL_GYM
        seo = "%s – Informatik %s: Arbeitsblätter mit Lösungen" % (short, lab)
        meta = "Übungen zum Thema %s für Informatik in der 1. Klasse des Gymnasiums: %s. 100 Übungsaufgaben online mit Erklärungen und ein Arbeitsblatt zum Ausdrucken mit Lösungen." % (short, what)
    unit = dict(got)
    unit.update({
        "title": fix(got["title"]), "seo_title": seo, "short_title": short, "domain": dom,
        "standard_code": scode, "standard_url": url, "standard_text": std, "meta_desc": meta,
        "key_big": fix(got["key_big"]), "key_sub": fix(got["key_sub"]), "body_html": fix(got["body_html"]),
        "faq": [{"q": fix(x["q"]), "a": fix(x["a"])} for x in got["faq"]], "sort": pos, "updated": UPDATED,
    })
    for k in ("title", "short_title", "key_big", "key_sub", "body_html", "meta_desc", "seo_title", "standard_text"):
        assert not leak(unit[k]), (slug, k, leak(unit[k]), unit[k][:200])
    for x in unit["faq"]:
        assert not leak(x["q"] + x["a"]), (slug, x)
    assert len(seo) <= 95, seo
    write_unit("ch", "informatik", grade, unit)
    print("wrote ch/informatik/%s/%s" % (grade, slug))


def main(argv):
    grades = [argv[0]] if argv else list(CH)
    for g in grades:
        n = len(S.units(CH[g][0]))
        pos = [int(a) for a in argv[1:]] if argv[1:] else range(1, n + 1)
        for p in pos:
            build(g, p)


if __name__ == "__main__":
    main(sys.argv[1:])
