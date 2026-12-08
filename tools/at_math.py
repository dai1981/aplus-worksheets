# -*- coding: utf-8 -*-
"""
Österreich / Mathematik:  python3 tools/at_math.py [schulstufe-N …] [slug …]
Volksschule (Lehrplan 2023, Kompetenzbereiche Zahlen und Daten / Operationen / Größen / Ebene und Raum) ← Deutschland Klasse 1–4,
Sekundarstufe I (Lehrplan 2023: Zahlen und Maße / Variablen und Funktionen / Figuren und Körper / Daten und Zufall) ← Klasse 5–9,
AHS-Oberstufe (5.–8. Klasse; Grundkompetenzen der SRP: Algebra und Geometrie / Funktionale Abhängigkeiten / Analysis /
Wahrscheinlichkeit und Statistik) ← Klasse 9–10 und gymnasiale Oberstufe (de_ober).
seed: 800000 + 1000 × Schulstufe + Nummer
"""
import glob
import importlib
import json
import os
import random
import re
import sys
import at_common as A          # noqa: F401  (stellt de_common.mcq um, vor dem Import der Generatoren)
import de_common as D
import ws_common

ROOT = os.path.dirname(os.path.abspath(__file__))


def de_units(k):
    """[(sort, slug, modul)] von Deutschland Klasse k"""
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "gen_de_mathe_k%d_*.py" % k))):
        m = re.search(r'make_unit\([^,]*, *"([a-z0-9-]+)"', open(f).read())
        slug = m.group(1)
        sort = json.load(open(os.path.join(ROOT, "..", "content", "de", "mathe", "klasse-%d" % k, slug + ".json")))["sort"]
        out.append((sort, slug, os.path.basename(f)[:-3]))
    return [(sl, mo) for _, sl, mo in sorted(out)]


def plan():
    P = {}
    for s in range(1, 9):
        P[s] = [("de", s, sl, mo) for sl, mo in de_units(s)]
    py = [x for x in de_units(9) if x[0] == "satz-des-pythagoras"]
    P[7] += [("de", 9, sl, mo) for sl, mo in py]
    P[9] = [("de", 9, sl, mo) for sl, mo in de_units(9) if sl != "satz-des-pythagoras"]
    P[10] = [("de", 10, sl, mo) for sl, mo in de_units(10)] + [("ober", 11, s, None) for s in ("arithmetische-und-geometrische-folgen", "reihen-und-grenzwerte")]
    P[11] = [("ober", 11, s, None) for s in ("gleichungssysteme-mit-drei-unbekannten", "gebrochenrationale-funktionen-und-asymptoten",
                                            "ableitung-und-tangente", "ableitungsregeln")] + \
            [("ober", 12, s, None) for s in ("kurvendiskussion", "extremwertaufgaben", "vektoren", "skalarprodukt-und-winkel")] + \
            [("ober", 13, "geraden-und-ebenen-im-raum", None)]
    P[12] = [("ober", 12, s, None) for s in ("stammfunktionen", "bestimmtes-integral-und-flaechen")] + \
            [("ober", 13, s, None) for s in ("kombinatorik", "bedingte-wahrscheinlichkeit", "binomialverteilung", "statistische-kennzahlen")]
    return P


URL_VS = "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10009275"
URL_AHS = "https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10008568"
OPS = r"plus|minus|einmaleins|multipl|divid|geteilt|rechen|addition|subtraktion|verdoppeln|ergaenz|zerleg|sachaufgab|schriftlich|ueberschlag|mal-"
VAR = r"terme|gleichung|zuordnung|funktion|formel|binomisch|ausmultipl|ausklammer|bruchterm|variabl|muster"


def domain(s, slug, dedom):
    if s <= 4:
        if dedom == "Raum und Form":
            return "Ebene und Raum", "Lehrplan Volksschule · Kompetenzbereich Ebene und Raum"
        if dedom == "Größen und Messen":
            return "Größen", "Lehrplan Volksschule · Kompetenzbereich Größen"
        d = "Operationen" if (dedom == "Zahl und Operation" and re.search(OPS, slug)) else "Zahlen und Daten"
        return d, "Lehrplan Volksschule · Kompetenzbereich " + d
    if s <= 8:
        if re.search(VAR, slug) or dedom in ("Funktionaler Zusammenhang", "Muster, Strukturen und funktionaler Zusammenhang"):
            d = "Variablen und Funktionen"
        elif dedom == "Raum und Form":
            d = "Figuren und Körper"
        elif dedom == "Daten und Zufall":
            d = "Daten und Zufall"
        else:
            d = "Zahlen und Maße"
        return d, "Lehrplan Sekundarstufe I · " + d
    if re.search(r"ableit|kurven|extrem|stamm|integral|reihen|grenzwert", slug):
        d = "Analysis"
    elif re.search(r"kombin|wahrsch|binom|statist|erwartung|vierfeld|kennzahl", slug):
        d = "Wahrscheinlichkeit und Statistik"
    elif re.search(r"folgen|funktion|expon|logar|potenzfunk|polynom|sinus|wachstum|gebrochen|quadratisch|parabel|scheitel", slug):
        d = "Funktionale Abhängigkeiten"
    else:
        d = "Algebra und Geometrie"
    return d, "Lehrplan AHS-Oberstufe · " + d


def std_text(t, s, d):
    t = re.sub(r"\s*\([^()]*\)\.?\s*$", "", t.strip()).rstrip(".")
    t = A.at_text(t)
    if s <= 4:
        src = "Lehrplan der Volksschule 2023, Kompetenzbereich %s" % d
    elif s <= 8:
        src = "Lehrplan der Sekundarstufe I 2023 (Mittelschule und AHS-Unterstufe), %s" % d
    else:
        src = "Lehrplan der AHS-Oberstufe und Grundkompetenzen der standardisierten Reifeprüfung, %s" % d
    return "%s (Zusammenfassung; %s)." % (t, src)


def noten(R):
    """Österreich: Schularbeiten mit Noten 1 (Sehr gut) bis 5 (Nicht genügend)"""
    import de_ober as O

    def mk():
        nm = R.choice(D.GIRLS + D.BOYS)
        n = R.randint(2, 4)
        pts = [R.randint(1, 4) for _ in range(n)]
        target = R.choice([1.5, 2, 2.5, 3])
        tot = target * (n + 1)
        need = tot - sum(pts)
        if need != int(need) or not (1 <= need <= 5):
            return None
        need = int(need)
        wr = sorted({x for x in (need + 1, need - 1, need + 2, need - 2, round(sum(pts) / n)) if 1 <= x <= 5 and x != need})
        f = lambda x: ("%.1f" % x).replace(".", ",")
        return O.G.mcq("%s hat in den Schularbeiten die Noten %s. Welche Note braucht %s in der nächsten Schularbeit für einen Notendurchschnitt von %s?"
                       % (nm, ", ".join(str(x) for x in pts), nm, f(target)), "Note %d" % need, ["Note %d" % x for x in wr],
                       "Summe nachher: %s · %d = %s. Bisher: %d. Nötig: <b>Note %d</b>." % (f(target), n + 1, f(tot), sum(pts), need))
    return mk


def mwst_at(mod):
    """Österreich: Umsatzsteuer (Mehrwertsteuer) 20 %, Lebensmittel 10 %"""
    R, Fr, P, eur, mcq, MAL, G = mod.R, mod.Fr, mod.P, mod.eur, mod.mcq, mod.MAL, mod.G

    def mwst():
        kind = R.choice(["netto", "brutto", "zehn"])
        if kind == "netto":
            n = R.choice([20, 50, 80, 100, 150, 200, 300, 400, 500])
            return mcq("Ein Gerät kostet ohne Mehrwertsteuer %d €. Wie viel kostet es mit 20%s Mehrwertsteuer?" % (n, P), eur(Fr(n * 120, 100)),
                       [eur(Fr(n * 20, 100)), eur(n + 20), eur(Fr(n * 80, 100))], "%d € %s 1,2 = <b>%s</b>." % (n, MAL, eur(Fr(n * 120, 100))))
        if kind == "brutto":
            n = R.choice([100, 200, 300, 400, 500, 1000])
            b = Fr(n * 120, 100)
            return mcq("Ein Preis mit 20%s Mehrwertsteuer ist %s. Wie hoch ist der Preis ohne Mehrwertsteuer?" % (P, eur(b)), eur(n),
                       [eur(b * Fr(80, 100)), eur(b - 20), eur(b / Fr(20, 100))],
                       "%s %s 1,2 = <b>%s</b>. (Nicht 20%s vom Endpreis abziehen.)" % (eur(b), G, eur(n), P))
        n = R.choice([2, 3, 4, 5, 10, 20, 30])
        return mcq("Lebensmittel haben 10%s Mehrwertsteuer. Ein Einkauf kostet ohne Steuer %d €. Wie viel kostet er mit Steuer?" % (P, n),
                   eur(Fr(n * 110, 100)), [eur(Fr(n * 120, 100)), eur(Fr(n * 10, 100)), eur(n + 10)], "%d € %s 1,1 = <b>%s</b>." % (n, MAL, eur(Fr(n * 110, 100))))
    mod.mwst = mwst


def sinn_at(mod):
    mod.SINN = [(("Österreich hat etwa 9 197 000 Einwohner. Wie viele Millionen sind das gerundet?", 9197000, 10 ** 6)
                 if "Deutschland" in x[0] else x) for x in mod.SINN]


PRE = {"gen_de_mathe_k7_prozentuale_veraenderung": mwst_at, "gen_de_mathe_k5_runden_und_schaetzen": sinn_at}
CAP = []


def _cap(country, subject, grade, d):
    CAP.append(d)


def run(s, i, src):
    kind, dk, slug, modname = src
    seed = 800000 + 1000 * s + i
    A.SRC, A.DST = dk, s
    CAP[:] = []
    D.write_unit = _cap
    ws_common.write_unit = _cap
    if kind == "de":
        mod = importlib.import_module(modname)
        mod.R = random.Random(seed)
        for k in ("K", "KIDS"):
            if isinstance(getattr(mod, k, None), D.Kids):
                setattr(mod, k, D.Kids(mod.R))
        if modname in PRE:
            PRE[modname](mod)
        mod.main()
    else:
        import de_ober as O
        O.punkte = noten
        O.build(slug, seed0=seed - 1000 * (dk - 11) - [u[1] for u in O.UNITS if u[2] == slug][0])
    assert len(CAP) == 1, (slug, len(CAP))
    u = A.deep(CAP[0])
    dom, code = domain(s, slug, CAP[0]["domain"])
    u.update(domain=dom, standard_code=code, standard_url=URL_VS if s <= 4 else URL_AHS,
             standard_text=std_text(CAP[0]["standard_text"], s, dom), sort=i, updated=A.UPDATED,
             seo_title="%s – Mathematik %s: Arbeitsblätter mit Lösungen" % (u["short_title"], A.GNAME[s]))
    A.check_unit(u)
    _real_write("at", "mathematik", "schulstufe-%d" % s, u)
    print(s, i, slug, flush=True)


_real_write = ws_common.write_unit

if __name__ == "__main__":
    args = sys.argv[1:]
    grades = [int(a.split("-")[1]) for a in args if a.startswith("schulstufe-")]
    want = [a for a in args if not a.startswith("schulstufe-")]
    P = plan()
    for s in grades or range(1, 13):
        for i, src in enumerate(P[s], 1):
            if want and src[2] not in want and str(i) not in want:
                continue
            run(s, i, src)
