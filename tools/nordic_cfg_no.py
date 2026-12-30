# -*- coding: utf-8 -*-
"""Norge (LK20): konfigurasjon for nordic_port.py. Svenske enheter → norske trinn (svensk årskurs N → N + 1. trinn, förskoleklass → 1. trinn)."""

U = "https://www.udir.no/lk20/"


def _tr(n):
    return ("%d-trinn" % n, "%d. trinn" % n, n)


MATH_G = dict([("forskoleklass", _tr(1))] + [("arskurs-%d" % i, _tr(i + 1)) for i in range(1, 10)] +
              [("matematik-1c", ("vg1", "Vg1", 11)), ("matematik-2c", ("vg2", "Vg2", 12)), ("matematik-3c", ("vg2", "Vg2", 12)),
               ("matematik-4", ("vg3", "Vg3", 13)), ("matematik-5", ("vg3", "Vg3", 13))])
SCI_G = dict([("arskurs-%d" % i, _tr(i + 1)) for i in range(1, 10)] +
             [(g, ("vg2", "Vg2", 12)) for g in ("biologi-1", "fysik-1b", "kemi-1")] + [(g, ("vg3", "Vg3", 13)) for g in ("biologi-2", "fysik-2", "kemi-2")])
PRG_G = dict([("arskurs-%d" % i, _tr(i + 1)) for i in range(7, 10)] + [("programmering-1", ("vg2", "Vg2", 12))])
COURSE = {"matematik-1c": "Matematikk 1T", "matematik-2c": "Matematikk R1", "matematik-3c": "Matematikk R1", "matematik-4": "Matematikk R2", "matematik-5": "Matematikk R2",
          "biologi-1": "Biologi 1", "fysik-1b": "Fysikk 1", "kemi-1": "Kjemi 1", "biologi-2": "Biologi 2", "fysik-2": "Fysikk 2", "kemi-2": "Kjemi 2",
          "programmering-1": "Programmering og modellering X"}
URLS = {"Matematikk 1T": U + "mat09-02", "Matematikk R1": U + "mat03-02", "Matematikk R2": U + "mat03-02", "Biologi 1": U + "bio01-02", "Biologi 2": U + "bio01-02",
        "Fysikk 1": U + "fys01-02", "Fysikk 2": U + "fys01-02", "Kjemi 1": U + "kje01-02", "Kjemi 2": U + "kje01-02", "Programmering og modellering X": U + "prm01-02"}
FAG = {"matematikk": "Matematikk", "science": "Naturfag", "programmering": "Programmering"}
FAG_L = {"matematikk": "matematikk", "science": "naturfag", "programmering": "programmering"}

DOMAIN = {
    "Taluppfattning och tals användning": "Tall og tallforståelse", "Algebra": "Algebra", "Geometri": "Geometri", "Sannolikhet och statistik": "Statistikk og sannsynlighet",
    "Samband och förändring": "Funksjoner og sammenhenger", "Problemlösning": "Problemløsning", "Aritmetik, algebra och funktioner": "Aritmetikk, algebra og funksjoner",
    "Differential- och integralkalkyl": "Derivasjon og integrasjon", "Differentialekvationer": "Differensiallikninger", "Diskret matematik och bevis": "Diskret matematikk og bevis",
    "Komplexa tal och polynom": "Komplekse tall og polynomer", "Logik och geometri": "Logikk og geometri", "Problemlösning och tillämpningar": "Problemløsning og anvendelser",
    "Trigonometri": "Trigonometri", "Trigonometri och vektorer": "Trigonometri og vektorer",
    "Biologi": "Biologi", "Fysik": "Fysikk", "Kemi": "Kjemi", "Cellbiologi och genetik": "Cellebiologi og genetikk", "Ekologi och evolution": "Økologi og evolusjon",
    "Energi och elektromagnetism": "Energi og elektromagnetisme", "Fysiologi, anatomi och hälsa": "Fysiologi, anatomi og helse", "Kemisk analys": "Kjemisk analyse",
    "Kraft och rörelse": "Kraft og bevegelse", "Kropp och hälsa": "Kropp og helse", "Livets kemi": "Livets kjemi", "Materia och energi": "Materie og energi",
    "Material och ämnen": "Materialer og stoffer", "Reaktioner och jämvikt": "Reaksjoner og likevekt", "Rörelse och krafter": "Bevegelse og krefter",
    "Strålning och materia": "Stråling og materie", "Systematiska undersökningar": "Systematiske undersøkelser", "Universum": "Universet",
    "Vågor och svängningar": "Bølger og svingninger", "Året runt i naturen": "Året rundt i naturen",
    "Algoritmer och datastrukturer": "Algoritmer og datastrukturer", "Algoritmer och programmering": "Algoritmer og programmering", "Data och information": "Data og informasjon",
    "Digitala system och nätverk": "Digitale systemer og nettverk", "Digitalisering och samhälle": "Digitalisering og samfunn",
    "Felsökning och undantagshantering": "Feilsøking og unntakshåndtering", "Grundläggande programmering": "Grunnleggende programmering", "Objektorientering": "Objektorientering",
    "Programmet och dess miljö": "Programmet og miljøet",
}


def course(subj, g, ng):
    if g in COURSE:
        return COURSE[g]
    if subj == "programmering":
        return "Valgfag programmering"
    return {"matematikk": "Matematikk 1.–10. trinn", "science": "Naturfag 1.–10. trinn"}[subj]


def SEO(short, subj, g, ng, gname, dom):
    if g in COURSE:
        return "%s – %s (%s): oppgaver med fasit" % (short, COURSE[g], gname)
    return "%s – %s %s: arbeidsark med fasit" % (short, FAG_L[subj], gname)


def CODE(subj, g, ng, gname, dom):
    c = course(subj, g, ng)
    if g in COURSE:
        return "LK20 %s · %s" % (c, dom)
    return "LK20 %s · %s · %s" % (FAG[subj], gname, dom)


def URL(subj, g, ng, dom):
    c = course(subj, g, ng)
    if c in URLS:
        return URLS[c]
    return U + {"matematikk": "mat01-06", "science": "nat01-05", "programmering": "prg01-02"}[subj]


def SRC(subj, g, ng, gname, dom):
    return "(sammendrag; LK20, læreplan i %s, %s)" % (course(subj, g, ng)[0].lower() + course(subj, g, ng)[1:], gname)


CFG = {
    "ENGINE": "nordic_sv_no", "PAIR": "swe-nob", "LANG": "nordic_nob", "UPDATED": "2026-12-30",
    "SUBJ": {"matematik": ("matematikk", "Matematikk"), "science": ("science", "Naturfag"), "programmering": ("programmering", "Programmering")},
    "GRADES": {"matematik": MATH_G, "science": SCI_G, "programmering": PRG_G},
    "DOMAIN": DOMAIN, "SEO": SEO, "CODE": CODE, "URL": URL, "SRC": SRC,
    "OK_RE": r"\b(?:Schrödinger\w*|Möbius|Gödel|Björn|Göran|Jönsson|Händel|Röntgen\w*|Fröbel|Hölder)\b",
}
