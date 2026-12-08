# -*- coding: utf-8 -*-
"""
Deutschland / Mathe / gymnasiale Oberstufe（Klasse 11 = Einführungsphase, 12 = Qualifikationsphase 1, 13 = Qualifikationsphase 2）。
KMK-Bildungsstandards für die Allgemeine Hochschulreife Mathematik (2012)：Leitideen Algorithmus und Zahl, Messen, Raum und Form,
Funktionaler Zusammenhang, Daten und Zufall。
問題は Schweiz Gymnasium の自前の単元（ch_gym_a・ch_gym_b・ch_gym_c の spec）を新しい seed で作り、スイス式（ss、Velo、Franken、
Schweizer Lotto 6 aus 42、Noten 1–6）をドイツ式（ß、Fahrrad、Euro、Lotto 6 aus 49、Punkte 0–15）に直す。
  python3 de_ober.py [klasse-11|slug …]      seed: 113000 + 1000 × (Klasse − 11) + sort
"""
import re
import sys
import random
from fractions import Fraction as Fr
import de_common as D

_SNAP = {k: (list(v) if isinstance(v, list) else v) for k, v in vars(D).items()}
import ch_gym as G      # noqa: E402  (ch_common はスイス式に de_common を書き換えるので、あとで戻す)
import ch_gym_a as A    # noqa: E402
import ch_gym_b as B    # noqa: E402
import ch_gym_c as N    # noqa: E402
for _k, _v in _SNAP.items():
    if isinstance(_v, list) and isinstance(getattr(D, _k, None), list):
        getattr(D, _k)[:] = _v
    else:
        setattr(D, _k, _v)

A.C.chf = lambda c: D.eur(c)
STD_URL_AHR = ("https://www.kmk.org/fileadmin/Dateien/veroeffentlichungen_beschluesse/2012/"
               "2012_10_18-Bildungsstandards-Mathe-Abi.pdf")
LEIT = {"Z": "Algorithmus und Zahl", "M": "Messen", "R": "Raum und Form", "F": "Funktionaler Zusammenhang", "D": "Daten und Zufall"}
PHASE = {"klasse-11": "Einführungsphase", "klasse-12": "Qualifikationsphase", "klasse-13": "Qualifikationsphase"}

# (grade, sort, slug, spec, Leitidee, Kompetenz)
UNITS = [
    ("klasse-11", 1, "gleichungssysteme-mit-drei-unbekannten", A.lgs3, "Z",
     "lösen lineare Gleichungssysteme mit drei Unbekannten mit dem Gauß-Verfahren und in Sachzusammenhängen"),
    ("klasse-11", 2, "arithmetische-und-geometrische-folgen", A.folgen, "F",
     "beschreiben arithmetische und geometrische Folgen explizit und rekursiv und berechnen einzelne Glieder"),
    ("klasse-11", 3, "reihen-und-grenzwerte", A.reihen, "Z",
     "berechnen Partialsummen arithmetischer und geometrischer Reihen, nutzen das Summenzeichen und bestimmen Grenzwerte"),
    ("klasse-11", 4, "gebrochenrationale-funktionen-und-asymptoten", A.gebrochen, "F",
     "bestimmen Definitionslücken, Polstellen und Asymptoten gebrochenrationaler Funktionen"),
    ("klasse-11", 5, "ableitung-und-tangente", N.tangente, "F",
     "deuten die Ableitung als lokale Änderungsrate und Tangentensteigung und stellen Tangentengleichungen auf"),
    ("klasse-11", 6, "ableitungsregeln", N.regeln, "F",
     "leiten Funktionen mit Potenz-, Summen-, Produkt-, Quotienten- und Kettenregel ab"),
    ("klasse-12", 1, "kurvendiskussion", N.kurven, "F",
     "untersuchen Funktionen auf Nullstellen, Symmetrie, Monotonie, Extrem- und Wendepunkte"),
    ("klasse-12", 2, "extremwertaufgaben", N.extrem, "F",
     "lösen Optimierungsprobleme mit einer Zielfunktion und einer Nebenbedingung"),
    ("klasse-12", 3, "stammfunktionen", N.stamm, "F",
     "bestimmen Stammfunktionen und Integrationskonstanten"),
    ("klasse-12", 4, "bestimmtes-integral-und-flaechen", N.integral, "M",
     "berechnen bestimmte Integrale mit dem Hauptsatz und deuten sie als Flächeninhalt und Bestand"),
    ("klasse-12", 5, "vektoren", B.vektoren, "R",
     "rechnen mit Vektoren im Raum, bestimmen Beträge, Mittelpunkte und Linearkombinationen"),
    ("klasse-12", 6, "skalarprodukt-und-winkel", B.skalar, "M",
     "berechnen Skalarprodukte, Winkel zwischen Vektoren und prüfen Orthogonalität"),
    ("klasse-13", 1, "geraden-und-ebenen-im-raum", B.raum, "R",
     "beschreiben Geraden und Ebenen mit Gleichungen und untersuchen Lagebeziehungen und Abstände"),
    ("klasse-13", 2, "kombinatorik", B.kombi, "D",
     "zählen mit Produktregel, Fakultät und Binomialkoeffizient"),
    ("klasse-13", 3, "bedingte-wahrscheinlichkeit", B.bedingt, "D",
     "berechnen bedingte Wahrscheinlichkeiten mit Baumdiagramm und Vierfeldertafel und prüfen stochastische Unabhängigkeit"),
    ("klasse-13", 4, "binomialverteilung", B.binom, "D",
     "nutzen die Binomialverteilung, Erwartungswert und Varianz in Sachzusammenhängen"),
    ("klasse-13", 5, "statistische-kennzahlen", N.statistik, "D",
     "beschreiben Daten mit Mittelwert, Median, Quartilen und Standardabweichung"),
]

# Schweizer ss → ß
SZ = [("grösst", "größt"), ("Grösst", "Größt"), ("grösser", "größer"), ("Grösse", "Größe"), ("grösse", "größe"), ("gross", "groß"), ("Gross", "Groß"),
      ("heisst", "heißt"), ("heissen", "heißen"), ("Heisst", "Heißt"), ("Gauss", "Gauß"), ("schliesslich", "schließlich"), ("Schliesslich", "Schließlich"),
      ("weiss", "weiß"), ("Weiss", "Weiß"), ("Fuss", "Fuß"), ("Strasse", "Straße"), ("strasse", "straße"), ("gemäss", "gemäß"), ("Gemäss", "Gemäß"),
      ("ausser", "außer"), ("Ausser", "Außer"), ("äusser", "äußer"), ("Massstab", "Maßstab"), ("massstab", "maßstab"), ("Massen", "Maßen"),
      ("Spass", "Spaß"), ("bloss", "bloß"), ("schiess", "schieß"), ("Schiess", "Schieß"), ("fliess", "fließ"), ("Fliess", "Fließ"), ("giess", "gieß"),
      ("stoss", "stoß"), ("Stoss", "Stoß"), ("Grüsse", "Grüße"), ("süss", "süß"), ("Süss", "Süß"), ("schliess", "schließ"), ("geniess", "genieß"),
      ("beschliess", "beschließ"), ("abschliess", "abschließ"), ("anschliess", "anschließ"), ("ausschliess", "ausschließ"), ("Ausschliess", "Ausschließ"),
      ("Mass ", "Maß "), ("Masse ", "Maße "), ("Kloss", "Kloß"), ("Schoss", "Schoß"), ("Gefäss", "Gefäß"), ("gefäss", "gefäß"),
      ("Ausreisser", "Ausreißer"), ("Lagemasse", "Lagemaße"), ("Streumasse", "Streumaße"), ("Äusser", "Äußer")]
WORDS = [("Milchbrötli", "Müsliriegel"), ("Schoggistängel", "Schokoriegel"), ("Nussgipfel", "Amerikaner"), ("Gipfeli", "Brötchen"), ("Brötli", "Berliner"),
         ("am Gymnasium", "in der Oberstufe"), ("Gymnasium", "Oberstufe"), ("Schweizer Lotto 6 aus 42", "Lotto 6 aus 49"),
         ("„42 über 6“ = 5 245 786", "„49 über 6“ = 13 983 816"), ("Velofahrer", "Radfahrer"), ("Velo", "Fahrrad"),
         ("Franken", "Euro"), ("Matura", "Abitur"), ("Schweiz", "Deutschland")]
LEAKS = re.compile(r"Velo|Franken|\bFr\.|Rp\.|Matura|Schweiz|Gymnasium|Kanton|Zürich|’|«|»")
_SZ_WORD = re.compile(r"[A-Za-zÄÖÜäöü]*ss[A-Za-zÄÖÜäöü]*")


def fix(s):
    if not isinstance(s, str):
        return s
    for a, b in WORDS:
        s = s.replace(a, b)
    parts = re.split(r"(<[^>]+>)", s)
    out = []
    for p in parts:
        if not p.startswith("<"):
            for a, b in SZ:
                p = p.replace(a, b)
        out.append(p)
    return "".join(out)


def deep(x):
    if isinstance(x, str):
        return fix(x)
    if isinstance(x, list):
        return [deep(i) for i in x]
    if isinstance(x, tuple):
        return tuple(deep(i) for i in x)
    if isinstance(x, dict):
        return {k: deep(v) for k, v in x.items()}
    return x


def punkte(R):
    """Oberstufe: Notenpunkte 0–15 statt Schweizer Noten 1–6"""
    def mk():
        nm = R.choice(D.GIRLS + D.BOYS)
        n = R.randint(3, 6)
        pts = [R.randint(5, 14) for _ in range(n)]
        target = R.randint(8, 13)
        need = target * (n + 1) - sum(pts)
        if not (0 <= need <= 15):
            return None
        wr = [x for x in (target, need + 1, need - 1, need + 2, need - 2, round(Fr(sum(pts), n))) if 0 <= x <= 15 and x != need]
        return G.mcq("%s hat in den Klausuren %s Punkte. Wie viele Punkte braucht %s in der nächsten Klausur für einen Durchschnitt von %d Punkten?"
                     % (nm, ", ".join(str(x) for x in pts), nm, target), "%d Punkte" % need, ["%d Punkte" % x for x in wr],
                     "Summe nachher: %d · %d = %d Punkte. Bisher %d Punkte. Nötig: <b>%d Punkte</b>." % (target, n + 1, target * (n + 1), sum(pts), need))
    return mk


def check(slug, x):
    for s in G_strings(x):
        t = re.sub(r"<svg\b.*?</svg>|<[^>]+>", " ", s, flags=re.S)
        m = LEAKS.search(t)
        assert not m, (slug, m.group(0), t[:160])


def G_strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, (list, tuple)):
        for i in x:
            yield from G_strings(i)
    elif isinstance(x, dict):
        for v in x.values():
            yield from G_strings(v)


SS_SEEN = set()


def build(slug, seed0=113000):
    for (g, sort, s, spec, dom, komp) in UNITS:
        if s != slug:
            continue
        n = int(g.split("-")[1])
        seed = seed0 + 1000 * (n - 11) + sort
        R = random.Random(seed)
        u = spec(R)
        sets_spec = []
        for t, parts in u["sets"]:
            if t == "Notendurchschnitt":
                t, parts = "Notendurchschnitt in Punkten", [(punkte(R), 20)]
            sets_spec.append((fix(t), parts))
        seen = set()
        sets = [(t, deep(D.mix(R, seen, parts))) for t, parts in sets_spec]
        body = D.lesson(u["think"], [D.example(*x) for x in u["ex"]], u["mist"])
        body, faq = fix(body), deep(u["faq"])
        title, short, meta, kb, ks = (fix(u[k]) for k in ("title", "short", "meta", "kb", "ks"))
        check(slug, [sets, body, faq, title, short, meta, kb, ks])
        for x in G_strings([sets, body, faq, title, meta, kb, ks]):
            for w in _SZ_WORD.findall(re.sub(r"<[^>]+>", " ", x)):
                SS_SEEN.add(w)
        std = "Die Schülerinnen und Schüler %s (Zusammenfassung; KMK-Bildungsstandards Mathematik für die Allgemeine Hochschulreife, Leitidee %s)." % (komp, LEIT[dom])
        orig = D.write_unit

        def w(country, subject, grade, d):
            d.update(domain=LEIT[dom], standard_code="Bildungsstandards Mathematik (Abitur) · Leitidee %s" % LEIT[dom], standard_url=STD_URL_AHR)
            orig(country, subject, grade, d)
        D.write_unit = w
        D.make_unit(random.Random(seed + 7), slug, "F", std, title,
                    "%s Klasse %d – Mathe Oberstufe, Arbeitsblätter mit Lösungen" % (short, n), short, meta, kb, ks, body, faq, sets, sort, grade=g)
        D.write_unit = orig
        print("wrote de mathe", g, slug)
        return
    raise KeyError(slug)


if __name__ == "__main__":
    for u in UNITS:
        if len(sys.argv) < 2 or u[0] in sys.argv[1:] or u[2] in sys.argv[1:]:
            build(u[2])
    print("ss-Wörter:", " ".join(sorted(SS_SEEN)))
