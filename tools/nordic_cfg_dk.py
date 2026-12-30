# -*- coding: utf-8 -*-
"""Danmark: konfiguration til nordic_port.py. De norske enheder (content/no) oversættes med Apertium nob-dan.
Norsk N. trinn → (N − 1). klasse (1. trinn = 0. klasse / børnehaveklassen), Vg1–Vg3 → 1.g–3.g (stx)."""

FP = "https://uvm.dk/media/"
URLS = {"matematik": FP + "115b23fj/260624-fagplan-for-matematik-juni-2026.pdf", "bhk": FP + "s0wnhhhj/260624-fagplan-for-boernehaveklassen-juni-2026.pdf",
        "natur": FP + "jleh0ny1/260624-fagplan-for-naturteknologi-juni-2026.pdf", "fysik": FP + "d1rpt0tp/260624-fagplan-for-fysikkemi-juni-2026.pdf",
        "biologi": FP + "x0lpnchp/260624-fagplan-for-biologi-juni-2026.pdf", "tek": FP + "n2vc3z2p/260624-fagplan-for-teknologiforstaaelse-valgfag-juni-2026.pdf",
        "stx": "https://www.uvm.dk/gymnasiale-uddannelser/fag-og-laereplaner/stx-laereplaner"}


def _kl(n):
    return ("%d-klasse" % (n - 1), "%d. klasse" % (n - 1), n - 1)


def _g(n):
    return ("%dg" % n, "%d.g" % n, 9 + n)


MATH_G = dict([("%d-trinn" % i, _kl(i)) for i in range(1, 11)] + [("vg%d" % i, _g(i)) for i in range(1, 4)])
SCI_G = dict([("%d-trinn" % i, _kl(i)) for i in range(2, 11)] + [("vg2", _g(2)), ("vg3", _g(3))])
PRG_G = dict([("%d-trinn" % i, _kl(i)) for i in range(8, 11)] + [("vg2", _g(2))])
FAG = {"matematik": "Matematik", "science": "Naturfag", "programmering": "Programmering"}
STX = {("matematik", 1): "Matematik B (stx)", ("matematik", 2): "Matematik A (stx)", ("matematik", 3): "Matematik A (stx)",
       ("science", 2): "Biologi, fysik og kemi B (stx)", ("science", 3): "Biologi, fysik og kemi A (stx)", ("programmering", 2): "Informatik C (stx)"}

DOMAIN = {
    "Tall og tallforståelse": "Tal og talforståelse", "Algebra": "Algebra", "Geometri": "Geometri og måling", "Statistikk og sannsynlighet": "Statistik og sandsynlighed",
    "Funksjoner og sammenhenger": "Funktioner og sammenhænge", "Problemløsning": "Problemløsning", "Aritmetikk, algebra og funksjoner": "Aritmetik, algebra og funktioner",
    "Derivasjon og integrasjon": "Differential- og integralregning", "Differensiallikninger": "Differentialligninger", "Diskret matematikk og bevis": "Diskret matematik og bevis",
    "Komplekse tall og polynomer": "Komplekse tal og polynomier", "Logikk og geometri": "Logik og geometri", "Problemløsning og anvendelser": "Problemløsning og anvendelser",
    "Trigonometri": "Trigonometri", "Trigonometri og vektorer": "Trigonometri og vektorer",
    "Biologi": "Biologi", "Fysikk": "Fysik", "Kjemi": "Kemi", "Cellebiologi og genetikk": "Cellebiologi og genetik", "Økologi og evolusjon": "Økologi og evolution",
    "Energi og elektromagnetisme": "Energi og elektromagnetisme", "Fysiologi, anatomi og helse": "Fysiologi, anatomi og sundhed", "Kjemisk analyse": "Kemisk analyse",
    "Kraft og bevegelse": "Kraft og bevægelse", "Kropp og helse": "Krop og sundhed", "Livets kjemi": "Livets kemi", "Materie og energi": "Stof og energi",
    "Materialer og stoffer": "Materialer og stoffer", "Reaksjoner og likevekt": "Reaktioner og ligevægt", "Bevegelse og krefter": "Bevægelse og kræfter",
    "Stråling og materie": "Stråling og stof", "Systematiske undersøkelser": "Undersøgelser", "Universet": "Universet", "Bølger og svingninger": "Bølger og svingninger",
    "Året rundt i naturen": "Året rundt i naturen",
    "Algoritmer og datastrukturer": "Algoritmer og datastrukturer", "Algoritmer og programmering": "Algoritmer og programmering", "Data og informasjon": "Data og information",
    "Digitale systemer og nettverk": "Digitale systemer og netværk", "Digitalisering og samfunn": "Digitalisering og samfund",
    "Feilsøking og unntakshåndtering": "Fejlfinding og undtagelseshåndtering", "Grunnleggende programmering": "Grundlæggende programmering", "Objektorientering": "Objektorientering",
    "Programmet og miljøet": "Programmet og miljøet",
}


def _n(ng):
    return int(ng.split("-")[0]) if ng.endswith("klasse") else 9 + int(ng[0])


CUR = {}
_SCI = {"Biologi": "Biologi", "Fysikk": "Fysik", "Kjemi": "Kemi"}


def course(subj, ng):
    n = _n(ng)
    if subj == "science" and n >= 10:
        k = CUR.get("standard_code", "").split(" · ")[0].replace("LK20 ", "")
        f, lvl = k.rsplit(" ", 1)
        return "%s %s (stx)" % (_SCI[f], "B" if lvl == "1" else "A")
    if n >= 10:
        return STX[(subj, n - 9)]
    if subj == "programmering":
        return "Teknologiforståelse (valgfag)"
    if subj == "science":
        return "Natur/teknologi" if n <= 6 else "Fysik/kemi, biologi og geografi"
    return "Matematik"


def SEO(short, subj, g, ng, gname, dom):
    n = _n(ng)
    if n >= 10:
        return "%s – %s, %s: opgaver med facit" % (short, course(subj, ng).replace(" (stx)", ""), gname)
    return "%s – %s %s: arbejdsark med facit" % (short, course(subj, ng).lower() if subj != "science" else ("natur/teknologi" if n <= 6 else "naturfag"), gname)


def cfg_dom(dom):
    return DOMAIN.get(CUR.get("domain"), CUR.get("domain", dom)) if dom.endswith((" A", " B")) else dom


def CODE(subj, g, ng, gname, dom):
    n = _n(ng)
    if n >= 10:
        return "Læreplan %s · %s" % (course(subj, ng), cfg_dom(dom))
    return "Fagplan for %s · %s · %s" % (course(subj, ng).lower(), gname, dom)


def URL(subj, g, ng, dom):
    n = _n(ng)
    if n >= 10:
        return URLS["stx"]
    if subj == "matematik":
        return URLS["bhk"] if n == 0 else URLS["matematik"]
    if subj == "programmering":
        return URLS["tek"]
    if n <= 6:
        return URLS["natur"]
    return URLS["biologi"] if dom in ("Biologi",) else URLS["fysik"]


def SRC(subj, g, ng, gname, dom):
    n = _n(ng)
    if n >= 10:
        return "(resumé; læreplan for %s, %s)" % (course(subj, ng).replace(" (stx)", ", stx"), gname)
    return "(resumé; folkeskolens fagplan for %s, %s)" % (course(subj, ng).lower(), gname)


CFG = {
    "ENGINE": "nordic_no_da", "PAIR": "nob-dan", "LANG": "nordic_dan", "UPDATED": "2026-12-31", "FROM": "no", "SRC_LANG": "nb",
    "SUBJ": {"matematikk": ("matematik", "Matematik"), "science": ("science", "Naturfag"), "programmering": ("programmering", "Programmering")},
    "GRADES": {"matematikk": MATH_G, "science": SCI_G, "programmering": PRG_G},
    "DOMAIN": DOMAIN, "DOM_FN": lambda u, dom, ng: course("science", ng).replace(" (stx)", "") if u["standard_code"].startswith(("LK20 Biologi", "LK20 Fysikk", "LK20 Kjemi")) else dom,
    "SEO": SEO, "CODE": CODE, "URL": URL, "SRC": SRC,
    "OK_RE": r"\b(?:Schrödinger\w*|Möbius|Gödel|Björn|Göran|Jönsson|Händel|Röntgen\w*|Fröbel|Hölder)\b",
    "LEFT_RE": r"\b(?:hvor mye|mye|sånn|fram|kjøre|ei|uke|ukedag|tall|grunnform|oppgave\w*|setning\w*|fylke\w*|trinn|ble)\b",
}
