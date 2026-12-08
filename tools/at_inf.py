# -*- coding: utf-8 -*-
"""
Österreich / Informatik: Digitale Grundbildung (Pflichtgegenstand der Mittelschule und AHS-Unterstufe, Lehrplan 2022, 1.–4. Klasse)
und Informatik (AHS-Oberstufe, 5. Klasse). country `at`, subject `informatik`.
  python3 tools/at_inf.py                    alle
  python3 tools/at_inf.py schulstufe-7 [n …] eine Schulstufe
Jede Einheit baut die deutsche Informatik-Einheit (de_inf) mit neuem Seed und schreibt sie österreichisch
(at_common.at_text außerhalb von Code; Kinder unter 14 Jahren für die Einwilligung nach DSGVO/DSG).
Schulstufe 5–8 ← DE Klasse 5–8, 9 ← DE Klasse 9 und 10.  Seed: 820000 + 1000 × Schulstufe + Nummer.
"""
import re
import sys
import at_common as A
import de_inf as S
from sci_common import Unit as _Unit
from ws_common import write_unit

UPDATED = A.UPDATED
URL_MS = "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20007850"
URL_AHS = "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10008568"
SUB = [("Bei Kindern unter 16 Jahren müssen meist die Eltern der Datennutzung zustimmen.",
        "Bei Kindern unter 14 Jahren müssen in Österreich die Eltern der Datennutzung zustimmen."),
       ("in deutschen Texten", "in deutschsprachigen Texten")]
LEAKS = ["Deutschland", "unter 16 Jahren", "KMK", "Bildungsstandards", "Gesellschaft für Informatik", "Grundschul", "Abitur"]
CODE_RE = re.compile(r"(<span class='code'>.*?</span>)", re.S)


def plan():
    P = {s: [("klasse-%d" % s, i) for i in range(1, len(S.units("klasse-%d" % s)) + 1)] for s in range(5, 9)}
    P[9] = [("klasse-%d" % k, i) for k in (9, 10) for i in range(1, len(S.units("klasse-%d" % k)) + 1)]
    return P


def fix(s, src, dst):
    if not isinstance(s, str):
        return s
    for a, b in SUB:
        s = s.replace(a, b)
    return "".join(p if p.startswith("<span class='code'>") else A.at_text(p, src, dst) for p in CODE_RE.split(s))


def leak(s):
    t = CODE_RE.sub(" ", s)
    t = re.sub(r"<[^>]*>", " ", t)
    return [w for w in LEAKS + A.LEAKS if w in t]


def build(s, pos, src):
    de_grade, i = src
    dk = int(de_grade.split("-")[1])
    u = S.units(de_grade)[i - 1]
    slug = u["slug"]
    got = {}
    S.write_unit = lambda country, subject, g, unit: got.update(unit)
    S.Unit = lambda seed: _Unit(820000 + 1000 * s + pos)
    S.build(de_grade, u, pos)
    f = lambda t: fix(t, dk, s)
    for st in got["sets"]:
        st["title"] = f(st["title"])
        for x in st["items"]:
            x["q"], x["e"] = f(x["q"]), f(x["e"])
            x["c"] = [f(c) for c in x["c"]]
            assert len({c.strip().lower() for c in x["c"]}) == 4, (slug, x["c"])
            b = leak(x["q"] + " " + " ".join(x["c"]) + " " + x["e"])
            assert not b, (slug, b, x["q"][:120])
    lab = A.GNAME[s]
    short, what = f(got["short_title"]), f(u["what"])
    dom = S.DOM[u["dom"]]
    std0 = re.sub(r"\s*\([^()]*\)\s*$", "", f(got["standard_text"]))
    if s <= 8:
        sj = "Digitale Grundbildung"
        scode = "Lehrplan Sekundarstufe I · Digitale Grundbildung · " + dom
        std = std0 + " (Zusammenfassung; Lehrplan der Mittelschule und der AHS-Unterstufe, Pflichtgegenstand Digitale Grundbildung)"
        url = URL_MS
    else:
        sj = "Informatik"
        scode = "Lehrplan AHS-Oberstufe · Informatik · " + dom
        std = std0 + " (Zusammenfassung; Lehrplan der AHS-Oberstufe, Pflichtgegenstand Informatik in der 5. Klasse)"
        url = URL_AHS
    unit = dict(got)
    unit.update({
        "title": f(got["title"]), "seo_title": "%s – %s %s: Arbeitsblätter mit Lösungen" % (short, sj, lab), "short_title": short, "domain": dom,
        "standard_code": scode, "standard_url": url, "standard_text": std,
        "meta_desc": "Übungen zum Thema %s für %s in der %s: %s. 100 Übungsaufgaben online mit Erklärungen und ein Arbeitsblatt zum Ausdrucken mit Lösungen." % (short, sj, lab, what),
        "key_big": f(got["key_big"]), "key_sub": f(got["key_sub"]), "body_html": f(got["body_html"]),
        "faq": [{"q": f(x["q"]), "a": f(x["a"])} for x in got["faq"]], "sort": pos, "updated": UPDATED,
    })
    for k in ("title", "short_title", "key_big", "key_sub", "body_html", "meta_desc", "seo_title", "standard_text"):
        assert not leak(unit[k]), (slug, k, leak(unit[k]), unit[k][:200])
    for x in unit["faq"]:
        assert not leak(x["q"] + x["a"]), (slug, x)
    write_unit("at", "informatik", "schulstufe-%d" % s, unit)
    print("wrote at/informatik/schulstufe-%d/%s" % (s, slug), flush=True)


def main(argv):
    P = plan()
    grades = [int(argv[0].split("-")[1])] if argv else sorted(P)
    for s in grades:
        for pos, src in enumerate(P[s], 1):
            if argv[1:] and str(pos) not in argv[1:]:
                continue
            build(s, pos, src)


if __name__ == "__main__":
    main(sys.argv[1:])
