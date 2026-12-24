# -*- coding: utf-8 -*-
"""Grammatik A2-B1 (DTZ, Goethe-Zertifikat B1). Instructions in German. Uses the verb tables of fl_de."""
import fl_de as D
from de_b1_c import mc, FN, MN, CITY, gap

P_ICH, P_DU, P_ER, P_WIR, P_IHR, P_SIE = 0, 1, 2, 3, 4, 5
SUBJ = [(0, "ich"), (1, "du"), (2, "er"), (2, "sie"), (3, "wir"), (4, "ihr"), (5, "sie")]
REFL_A = ["mich", "dich", "sich", "uns", "euch", "sich"]
REFL_D = ["mir", "dir", "sich", "uns", "euch", "sich"]
POSS = ["mein", "dein", "sein", "unser", "euer", "ihr"]


def subj(R, allow_name=True):
    p, s = R.choice(SUBJ)
    if allow_name and p == 2 and R.random() < 0.5:
        s = R.choice(FN + MN)
    return p, s


def C(s):
    return s[:1].upper() + s[1:]


def fin(v, t, p):
    return D.form(v, t, p)


TIMEW = {"perf": ["gestern", "letzte Woche", "am Wochenende", "vorgestern", "letzten Sommer", "heute Morgen"],
         "prat": ["gestern", "letztes Jahr", "früher", "damals", "letzte Woche"],
         "pres": ["heute", "jeden Tag", "oft", "morgen", "am Wochenende", "manchmal"]}
OKV = [v for v in D.V if v not in ("sein", "haben", "werden", "wissen") and D.V[v].get("comp")]


def _verb(R, kinds=None):
    v = R.choice(OKV)
    return v, D.V[v]


# ---------------------------------------------------------------- Perfekt
def perfekt_aux(R, lv):
    v, d = _verb(R)
    if v in D.STATIVE:
        return None
    p, s = subj(R)
    t = R.choice(TIMEW["perf"])
    aux, pp = fin(v, "perf", p)
    other = "haben" if d["aux"] == "sein" else "sein"
    wrong = [D.form(other, "pres", p)[0], fin(v, "perf", (p + 2) % 6)[0], D.form(other, "pres", (p + 3) % 6)[0], D.form(d["aux"], "pres", (p + 1) % 6)[0]]
    sent = "%s ____ %s %s %s." % (C(s), t, d["comp"], pp)
    e = "„%s“ bildet das Perfekt mit „%s“: %s %s %s %s %s." % (v, d["aux"], C(s), aux, t, d["comp"], pp)
    return mc("Ergänzen Sie das Perfekt: " + gap(sent), aux, wrong, e)


def perfekt_pp(R, lv):
    v, d = _verb(R)
    if v in D.STATIVE:
        return None
    p, s = subj(R)
    t = R.choice(TIMEW["perf"])
    aux, pp = fin(v, "perf", p)
    wrong = [D.wrong_pp(v), v, fin(v, "prat", p)[0] + (fin(v, "prat", p)[1] and " " + fin(v, "prat", p)[1] or ""), "ge" + D.stem(v) + "en", "ge" + D.stem(v) + "t"]
    wrong = [w for w in wrong if w and w != pp]
    sent = "%s %s %s %s ____." % (C(s), aux, t, d["comp"])
    return mc("Welches Partizip passt? " + gap(sent), pp, wrong, "Das Partizip II von „%s“ ist „%s“." % (v, pp))


# ---------------------------------------------------------------- Präteritum
def praeteritum(R, lv):
    v, d = _verb(R)
    if not d["prat"] and R.random() < 0.5:
        return None
    p, s = subj(R)
    t = R.choice(TIMEW["prat"])
    f1, f2 = fin(v, "prat", p)
    good = f1
    pres = fin(v, "pres", p)[0]
    wr = [pres, fin(v, "prat", (p + 3) % 6)[0], D.stem(v) + "te" if d["prat"] else D.stem(v) + "t", fin(v, "perf", p)[1]]
    if d["prat"]:
        wr.append(D.stem(v) + "te" + {0: "", 1: "st", 2: "", 3: "n", 4: "t", 5: "n"}[p])
    sent = "%s ____ %s %s%s." % (C(t), s, d["comp"], " " + f2 if f2 else "")
    return mc("Ergänzen Sie das Präteritum: " + gap(sent), good, [w for w in wr if w != good], "Präteritum von „%s“: %s %s." % (v, s, f1))


MODAL_P = {"müssen": ["muss", "musst", "muss", "müssen", "müsst", "müssen"], "können": ["kann", "kannst", "kann", "können", "könnt", "können"],
           "dürfen": ["darf", "darfst", "darf", "dürfen", "dürft", "dürfen"], "wollen": ["will", "willst", "will", "wollen", "wollt", "wollen"],
           "sollen": ["soll", "sollst", "soll", "sollen", "sollt", "sollen"], "möchten": ["möchte", "möchtest", "möchte", "möchten", "möchtet", "möchten"]}
# context -> modal; {S} subject, the infinitive phrase follows
MODAL_CTX = [
    ("müssen", ["Morgen ist die Prüfung. {S} ____ heute noch viel lernen.", "Der Zug fährt um 6 Uhr. {S} ____ sehr früh aufstehen.",
                "Die Miete ist am Ersten fällig. {S} ____ sie bis Montag überweisen.", "Der Arzt hat gesagt: {S} ____ jeden Tag die Tabletten nehmen.",
                "Das Formular ist wichtig. {S} ____ es bis Freitag abgeben."]),
    ("können", ["{S} ____ sehr gut schwimmen, das hat {S2} als Kind gelernt.", "{S} ____ heute leider nicht kommen, ich bin krank.".replace("{S} ____", "{S} ____"),
                "Mit dem neuen Ticket ____ {s} in allen Bussen fahren.", "{S} ____ schon drei Sprachen sprechen."]),
    ("dürfen", ["Hier ist Rauchen verboten. {S} ____ hier nicht rauchen.", "Im Krankenhaus ____ {s} das Handy nicht benutzen.",
                "Mit 16 ____ {s} in Deutschland noch kein Auto fahren.", "Im Museum ____ {s} keine Fotos machen."]),
    ("wollen", ["{S} ____ nächstes Jahr nach Kanada reisen, das ist ein großer Traum.", "{S} ____ unbedingt den Führerschein machen.",
                "{S} ____ später Medizin studieren, das plant {S2} schon lange."]),
    ("sollen", ["Die Lehrerin sagt, {s} ____ die Hausaufgaben bis morgen machen.", "Der Chef hat gesagt, {s} ____ morgen um 8 Uhr da sein.",
                "Meine Mutter ruft an: {S} ____ auf dem Heimweg Brot kaufen."]),
]


def modal(R, lv):
    m, ctxs = R.choice(MODAL_CTX)
    c = R.choice(ctxs)
    if "ich bin krank" in c:
        p, s = 0, "ich"
    else:
        p, s = subj(R, allow_name=False)
        if p in (1, 4) and ("Chef" in c or "Lehrerin" in c or "Arzt" in c or "Mutter" in c):
            p, s = 2, R.choice(["er", "sie"])
    s2 = {0: "ich", 1: "du", 2: s if s in ("er", "sie") else "er", 3: "wir", 4: "ihr", 5: "sie"}[p]
    sent = c.replace("{S}", C(s)).replace("{s}", s).replace("{S2}", s2)
    good = MODAL_P[m][p]
    wr = [MODAL_P[x][p] for x in MODAL_P if x != m and x != "möchten"]
    return mc("Welches Modalverb passt? " + gap(sent), good, wr, "Die Bedeutung ist „%s“: %s" % (
        {"müssen": "Pflicht / Notwendigkeit", "können": "Fähigkeit / Möglichkeit", "dürfen": "Erlaubnis oder Verbot (mit nicht)", "wollen": "Wunsch / Plan",
         "sollen": "Auftrag von einer anderen Person"}[m], sent.replace("____", good)))


# ---------------------------------------------------------------- word order in subordinate clauses
MAINS = [("Ich glaube, dass", "dass"), ("Sie hat gesagt, dass", "dass"), ("Es ist schön, dass", "dass"), ("Ich hoffe, dass", "dass"),
         ("Ich weiß nicht, ob", "ob"), ("Er fragt, ob", "ob"), ("Weißt du, wann", "wann"), ("Ich frage mich, warum", "warum"),
         ("Kannst du mir sagen, wo", "wo"), ("Wir wissen nicht, wie oft", "wie oft")]
PLACE = {"wo": True, "wann": False, "warum": False, "wie oft": False}


def _clause(R, lv):
    v, d = _verb(R)
    p, s = subj(R)
    kind = R.choice(["pres", "perf", "modal"] if lv > 0.3 else ["pres", "perf"])
    if kind == "pres":
        f, pre = fin(v, "pres", p)
        t = R.choice(TIMEW["pres"])
        vf = (pre + f) if pre else f
        good = "%s %s %s %s" % (s, t, d["comp"], vf)
        wr = ["%s %s %s %s%s" % (s, f, t, d["comp"], " " + pre if pre else ""), "%s %s %s %s%s" % (f, s, t, d["comp"], " " + pre if pre else ""),
              "%s %s %s %s %s" % (s, t, vf, d["comp"], "") if not pre else "%s %s %s %s %s" % (s, t, d["comp"], pre, f)]
    elif kind == "perf":
        aux, pp = fin(v, "perf", p)
        t = R.choice(TIMEW["perf"])
        good = "%s %s %s %s %s" % (s, t, d["comp"], pp, aux)
        wr = ["%s %s %s %s %s" % (s, aux, t, d["comp"], pp), "%s %s %s %s %s" % (s, t, d["comp"], aux, pp), "%s %s %s %s %s" % (aux, s, t, d["comp"], pp)]
    else:
        m = R.choice(["müssen", "können", "wollen"])
        mf = MODAL_P[m][p]
        t = R.choice(TIMEW["pres"])
        good = "%s %s %s %s %s" % (s, t, d["comp"], v, mf)
        wr = ["%s %s %s %s %s" % (s, mf, t, d["comp"], v), "%s %s %s %s %s" % (s, t, d["comp"], mf, v), "%s %s %s %s %s" % (mf, s, t, d["comp"], v)]
    return " ".join(good.split()), [" ".join(w.split()) for w in wr]


def nebensatz(R, lv):
    main, conj = R.choice(MAINS)
    good, wr = _clause(R, lv)
    if conj in ("wo",):
        return None
    q = "Welcher Satz ist richtig?"
    end = "?" if main.startswith(("Weißt", "Kannst")) else "."
    G = "%s %s%s" % (main, good, end)
    W = ["%s %s%s" % (main, w, end) for w in wr]
    return mc(q, G, W, "Im Nebensatz nach „%s“ steht das konjugierte Verb am Ende: %s" % (conj, G))


# ---------------------------------------------------------------- connectors
# clause "S|V|rest" (3rd person singular verb); "+an" in rest marks a separable prefix that joins the verb at the end.
# (effect, cause): "E, weil C." / "E, denn C." / "C, deshalb E."
CAUSE = [
    ("S|bleibt|heute zu Hause", "S|ist|krank"), ("S|geht|früh ins Bett", "S|ist|sehr müde"),
    ("S|kommt|zu spät zur Arbeit", "S|hat|den Bus verpasst"), ("S|lernt|jeden Abend Deutsch", "S|will|die B1-Prüfung bestehen"),
    ("S|kauft|heute keine neuen Schuhe", "S|hat|nicht genug Geld"), ("S|ruft|beim Arzt +an", "S|hat|seit Tagen Kopfschmerzen"),
    ("S|sucht|eine größere Wohnung", "S|bekommt|bald ein Baby"), ("S|fährt|mit dem Fahrrad zur Arbeit", "S|möchte|mehr Sport machen"),
    ("S|trinkt|abends keinen Kaffee mehr", "S|schläft|sonst schlecht"), ("S|macht|einen Computerkurs", "S|braucht|das für den neuen Job"),
    ("S|isst|heute in der Kantine", "S|hat|keine Zeit zum Kochen"), ("S|zieht|nach Hamburg", "S|hat|dort eine Stelle gefunden"),
    ("S|bleibt|länger im Büro", "S|muss|noch einen Bericht schreiben"), ("S|kauft|einen Blumenstrauß", "S|besucht|heute die Oma"),
    ("S|nimmt|einen Regenschirm +mit", "S|hat|den Wetterbericht gehört"), ("S|spart|jeden Monat Geld", "S|möchte|im Sommer nach Spanien fliegen"),
    ("S|geht|zum Bürgerbüro", "S|braucht|einen neuen Pass"), ("S|schreibt|eine E-Mail an die Vermieterin", "S|hat|ein Problem mit der Heizung"),
    ("S|steht|heute um fünf Uhr +auf", "S|hat|einen frühen Termin"), ("S|bestellt|das Essen beim Lieferdienst", "S|hat|keine Lust zu kochen"),
    ("S|übt|jeden Tag Gitarre", "S|spielt|bald auf einem Konzert"), ("S|meldet|sich beim Fitnessstudio +an", "S|will|fitter werden"),
    ("S|bringt|das Handy in die Werkstatt", "S|ist|das Display kaputt"), ("S|geht|heute nicht ins Kino", "S|muss|für die Prüfung lernen"),
    ("S|wechselt|die Stelle", "S|verdient|bei der neuen Firma mehr"), ("S|fährt|nicht mit dem Auto", "S|findet|in der Stadt nie einen Parkplatz"),
    ("S|ist|heute sehr glücklich", "S|hat|die Prüfung bestanden"), ("S|bleibt|im Bett", "S|hat|hohes Fieber"),
    ("S|kocht|heute für die ganze Familie", "S|feiert|Geburtstag"), ("S|liest|viele deutsche Bücher", "S|möchte|den Wortschatz verbessern"),
]
# (despite, situation): "R, obwohl S." / "S, trotzdem R." / "S, aber R."
CONCESS = [
    ("S|geht|zur Arbeit", "S|ist|krank"), ("S|macht|einen langen Spaziergang", "S|regnet|es"), ("S|kauft|das teure Handy", "S|hat|wenig Geld"),
    ("S|lernt|noch bis Mitternacht", "S|ist|sehr müde"), ("S|trinkt|noch einen Kaffee", "S|kann|abends schlecht schlafen"),
    ("S|geht|ohne Jacke nach draußen", "S|ist|es sehr kalt"), ("S|isst|ein großes Stück Kuchen", "S|macht|eine Diät"),
    ("S|fährt|mit dem Auto zum Bäcker", "S|ist|der Bäcker nur 200 Meter entfernt"), ("S|bleibt|bis zum Ende der Party", "S|muss|morgen früh arbeiten"),
    ("S|hat|die Prüfung nicht bestanden", "S|hat|viel gelernt"), ("S|wohnt|noch bei den Eltern", "S|verdient|genug Geld"),
    ("S|spricht|sehr gut Deutsch", "S|lebt|erst seit einem Jahr in Deutschland"), ("S|joggt|jeden Morgen", "S|hat|Schmerzen im Knie"),
    ("S|kommt|pünktlich", "S|stand|lange im Stau"), ("S|findet|keine Wohnung", "S|sucht|schon seit Monaten"),
    ("S|arbeitet|am Sonntag", "S|hat|eigentlich frei"), ("S|ist|nicht satt", "S|hat|schon zwei Teller Suppe gegessen"),
    ("S|geht|zu Fuß nach Hause", "S|fährt|ein Bus direkt bis vor die Tür"), ("S|ist|immer gut gelaunt", "S|hat|einen stressigen Job"),
    ("S|schläft|sofort ein", "S|ist|es draußen sehr laut"), ("S|ruft|die Freundin nicht +an", "S|hat|ihr das versprochen"),
    ("S|kauft|keine neuen Schuhe", "S|sind|die alten kaputt"), ("S|geht|ins Schwimmbad", "S|ist|das Wasser kalt"),
]
IMPERS = {"es", "der", "das", "die", "ein", "eine", "die alten"}


def _pron(n):
    return "sie" if n in FN else "er"


def _cl(c, subj_word, order):
    s, v, rest = c.split("|")
    rest_words = rest.split()
    # impersonal clauses: subject is part of rest ("es", "das Wasser", ...)
    if rest_words[0] in ("es",) or rest.startswith(("das ", "der ", "die ", "ein ")) and v in ("ist", "sind", "war", "regnet", "fährt"):
        if rest.startswith("es"):
            sj, rest = "es", rest[3:]
        else:
            w = rest.split()
            k = 2
            sj, rest = " ".join(w[:k]), " ".join(w[k:])
        if v == "regnet":
            sj, rest = "es", ""
    else:
        sj = subj_word
    pre = ""
    if "+" in rest:
        rest, pre = rest.split("+")
        rest = rest.strip()
    if v in ("muss", "will", "möchte", "kann") and rest:
        w = rest.split()
        inf = w[-1]
        rest = " ".join(w[:-1])
        tail = inf
    elif v in ("hat", "war") and rest.split()[-1].startswith("ge") and rest.split()[-1].endswith(("t", "en")) and len(rest.split()) > 1:
        w = rest.split()
        tail = w[-1]
        rest = " ".join(w[:-1])
    else:
        tail = pre
    parts = {"v2": [sj, v, rest, tail], "inv": [v, sj, rest, tail], "vl": [sj, rest, (pre + v) if pre else (tail + " " + v if tail else v)]}[order]
    return " ".join(x for x in parts if x).replace("  ", " ")


def _imp(c):
    return _cl(c, "XX", "v2").split()[0] != "XX"


def konnektor(R, lv):
    n0 = R.choice(FN + MN)
    pr0 = _pron(n0)
    if R.random() < 0.55:
        E, Cc = R.choice(CAUSE)
        k = R.choice(["weil", "denn", "deshalb"])
        a, b = (E, Cc) if k != "deshalb" else (Cc, E)
        n, pr = (n0, pr0) if not _imp(a) else (pr0, n0)
        if k == "weil":
            sent, wr = "%s, ____ %s." % (C(_cl(E, n, "v2")), _cl(Cc, pr, "vl")), ["denn", "deshalb", "obwohl"]
            e = "„weil“ nennt einen Grund; das Verb steht am Ende des Nebensatzes."
        elif k == "denn":
            sent, wr = "%s, ____ %s." % (C(_cl(E, n, "v2")), _cl(Cc, pr, "v2")), ["weil", "deshalb", "trotzdem"]
            e = "„denn“ nennt einen Grund; danach kommt die normale Wortstellung (Subjekt – Verb)."
        else:
            sent, wr = "%s, ____ %s." % (C(_cl(Cc, n, "v2")), _cl(E, pr, "inv")), ["trotzdem", "weil", "denn"]
            e = "„deshalb“ nennt eine Folge; danach steht zuerst das Verb."
    else:
        Rr, S = R.choice(CONCESS)
        k = R.choice(["obwohl", "trotzdem", "aber"])
        a = Rr if k == "obwohl" else S
        n, pr = (n0, pr0) if not _imp(a) else (pr0, n0)
        if k == "obwohl":
            sent, wr = "%s, ____ %s." % (C(_cl(Rr, n, "v2")), _cl(S, pr, "vl")), ["weil", "trotzdem", "aber"]
            e = "„obwohl“ nennt einen Gegengrund; das Verb steht am Ende."
        elif k == "trotzdem":
            sent, wr = "%s, ____ %s." % (C(_cl(S, n, "v2")), _cl(Rr, pr, "inv")), ["deshalb", "obwohl", "aber"]
            e = "„trotzdem“ zeigt einen Gegensatz; danach steht zuerst das Verb."
        else:
            sent, wr = "%s, ____ %s." % (C(_cl(S, n, "v2")), _cl(Rr, pr, "v2")), ["denn", "trotzdem", "obwohl"]
            e = "„aber“ zeigt einen Gegensatz; danach kommt die normale Wortstellung."
    return mc("Welches Wort passt? " + gap(sent), k, wr, e + " " + sent.replace("____", k))


# ---------------------------------------------------------------- relative clauses
RELP = {"nom": dict(m="der", f="die", n="das", pl="die"), "acc": dict(m="den", f="die", n="das", pl="die"),
        "dat": dict(m="dem", f="der", n="dem", pl="denen"), "gen": dict(m="dessen", f="deren", n="dessen", pl="deren")}
DEFA = {"nom": dict(m="der", f="die", n="das", pl="die"), "acc": dict(m="den", f="die", n="das", pl="die")}
PEOPLE = [("Mann", "m"), ("Frau", "f"), ("Kind", "n"), ("Nachbarin", "f"), ("Nachbar", "m"), ("Lehrerin", "f"), ("Arzt", "m"), ("Mädchen", "n"),
          ("Kollegin", "f"), ("Freund", "m"), ("Leute", "pl"), ("Kinder", "pl"), ("Verkäuferin", "f"), ("Studenten", "pl")]
THINGS = [("Handy", "n"), ("Buch", "n"), ("Fahrrad", "n"), ("Wohnung", "f"), ("Tasche", "f"), ("Lampe", "f"), ("Computer", "m"), ("Schrank", "m"),
          ("Film", "m"), ("Jacke", "f"), ("Kurs", "m"), ("Schuhe", "pl"), ("Bücher", "pl"), ("Restaurant", "n"), ("Uhr", "f")]
REL_FR = [
    ("nom", "p1", "{R} neben mir wohnt"), ("nom", "p1", "{R} immer so freundlich ist"), ("nom", "p1", "{R} gestern angerufen hat"), ("nom", "p1", "{R} Deutsch unterrichtet"),
    ("nom", "t1", "{R} auf dem Tisch liegt"), ("nom", "t1", "{R} kaputt ist"), ("nom", "t1", "{R} so viel kostet"), ("nom", "t1", "{R} mir am besten gefällt"),
    ("nom", "pp", "{R} neben mir wohnen"), ("nom", "tp", "{R} im Schaufenster stehen"),
    ("acc", "p", "{R} ich gestern im Supermarkt getroffen habe"), ("acc", "p", "{R} du mir vorgestellt hast"), ("acc", "p", "{R} ich schon lange kenne"),
    ("acc", "t", "{R} ich letzte Woche gekauft habe"), ("acc", "t", "{R} du mir empfohlen hast"), ("acc", "t", "{R} ich seit Tagen suche"),
    ("dat", "p", "{R} ich beim Umzug geholfen habe"), ("dat", "p", "{R} ich jeden Tag eine Nachricht schreibe"), ("dat", "p", "{R} ich die Bücher gegeben habe"),
    ("dat", "p", "{R} ich für das Geschenk danken möchte"),
    ("mit", "p", "mit {R} ich zusammenarbeite"), ("mit", "p", "mit {R} ich gestern telefoniert habe"), ("von", "p", "von {R} ich dir erzählt habe"),
    ("auf", "p", "auf {R} ich schon seit einer Stunde warte"), ("für", "t", "für {R} ich mich interessiere"), ("mit", "t", "mit {R} ich sehr zufrieden bin"),
    ("über", "t", "über {R} ich mich so ärgere"), ("von", "t", "von {R} ich dir erzählt habe"),
    ("gen", "p", "{R} Auto vor der Tür steht"), ("gen", "p", "{R} Hund immer so laut bellt"), ("gen", "t", "{R} Preis so hoch ist"),
]
PREPC = {"mit": "dat", "von": "dat", "auf": "acc", "für": "acc", "über": "acc"}
MAINR = ["Das ist {d}, ", "Wo ist {d}, ", "Ich mag {d} nicht, ", "Kennst du {d}, "]


def relativ(R, lv):
    case, kind, fr = R.choice(REL_FR)
    pool = PEOPLE if kind.startswith("p") else THINGS
    if kind.endswith("1"):
        pool = [x for x in pool if x[1] != "pl"]
    elif kind in ("pp", "tp"):
        pool = [x for x in pool if x[1] == "pl"]
    n, g = R.choice(pool)
    rc = PREPC.get(case, case)
    good = RELP[rc][g]
    main = R.choice(MAINR)
    mc_ = "acc" if main.startswith(("Ich mag", "Kennst")) else "nom"
    if g == "pl":
        main = main.replace("Das ist", "Das sind").replace("Wo ist", "Wo sind")
    d = DEFA[mc_][g] + " " + n
    end = "?" if main.startswith(("Wo", "Kennst")) else "."
    sent = (main.format(d=d) + fr.replace("{R}", "____") + end)
    allp = ["der", "die", "das", "den", "dem", "denen", "dessen", "deren"]
    near_ = [RELP[c][g] for c in RELP if RELP[c][g] != good] + [RELP[rc][x] for x in RELP[rc] if RELP[rc][x] != good]
    wr = list(dict.fromkeys(near_ + allp))
    why = {"nom": "Subjekt im Relativsatz → Nominativ", "acc": "Akkusativ-Objekt im Relativsatz", "dat": "Dativ (helfen, schreiben, geben, danken …)",
           "gen": "Besitz → Genitiv (dessen/deren)"}.get(case, "Präposition „%s“ + %s" % (case, "Dativ" if rc == "dat" else "Akkusativ"))
    return mc("Welches Relativpronomen passt? " + gap(C(sent)), good, wr, "Das Bezugswort ist „%s“ (%s). %s: %s." % (
        n, {"m": "maskulin", "f": "feminin", "n": "neutral", "pl": "Plural"}[g], why, good))


# ---------------------------------------------------------------- passive
PASS_B = [("Das Auto", "s", "repariert"), ("Die Fenster", "p", "geputzt"), ("Der Brief", "s", "abgeschickt"), ("Die Rechnung", "s", "bezahlt"),
          ("Die Briefe", "p", "geschrieben"), ("Das Essen", "s", "gekocht"), ("Die Wohnung", "s", "renoviert"), ("Der Rasen", "s", "gemäht"),
          ("Die Kinder", "p", "abgeholt"), ("Das Paket", "s", "zugestellt"), ("Die Formulare", "p", "ausgefüllt"), ("Der Müll", "s", "abgeholt"),
          ("Die Brücke", "s", "gebaut"), ("Die Gäste", "p", "eingeladen"), ("Das Zimmer", "s", "aufgeräumt"), ("Die Heizung", "s", "repariert"),
          ("Der Termin", "s", "verschoben"), ("Die Prüfungen", "p", "korrigiert"), ("Das Fest", "s", "geplant"), ("Die Waren", "p", "geliefert"),
          ("Das Fahrrad", "s", "gestohlen"), ("Die Häuser", "p", "verkauft"), ("Der Antrag", "s", "geprüft"), ("Die Patienten", "p", "untersucht"),
          ("Die Straße", "s", "gesperrt"), ("Das Geschirr", "s", "gespült"), ("Die Tickets", "p", "verkauft"), ("Der Vertrag", "s", "unterschrieben")]
PT = {"pres": (["heute", "gerade", "jeden Montag", "morgen früh"], {"s": "wird", "p": "werden"}),
      "prat": (["gestern", "letzte Woche", "vor zwei Tagen", "am Montag"], {"s": "wurde", "p": "wurden"})}


def passiv(R, lv):
    sj, num, pp = R.choice(PASS_B)
    k = R.choice(["pres", "prat", "perf", "modal"] if lv > 0.25 else ["pres", "prat"])
    if k in PT:
        t = R.choice(PT[k][0])
        good = PT[k][1][num]
        sent = "%s ____ %s %s." % (sj, t, pp)
        wr = [PT["pres" if k == "prat" else "prat"][1][num], PT[k][1]["p" if num == "s" else "s"], {"s": "hat", "p": "haben"}[num], {"s": "ist", "p": "sind"}[num]]
        e = "Passiv %s: %s + Partizip II." % ("Präsens" if k == "pres" else "Präteritum", good)
    elif k == "perf":
        aux = {"s": "ist", "p": "sind"}[num]
        sent = "%s %s schon %s ____." % (sj, aux, pp)
        good, wr = "worden", ["geworden", "werden", "gewesen", "wird"]
        e = "Passiv Perfekt: sein + Partizip II + „worden“ (nicht „geworden“)."
    else:
        m = R.choice([("muss", "müssen"), ("kann", "können"), ("soll", "sollen")])
        mf = m[0] if num == "s" else m[1]
        sent = "%s %s morgen %s ____." % (sj, mf, pp)
        good, wr = "werden", ["worden", "wird", "sein", "geworden"]
        e = "Passiv mit Modalverb: Modalverb + Partizip II + „werden“."
    return mc("Ergänzen Sie das Passiv: " + gap(sent), good, wr, e + " " + sent.replace("____", good).split(") ", 1)[-1])


# ---------------------------------------------------------------- Konjunktiv II
K2 = {"haben": ["hätte", "hättest", "hätte", "hätten", "hättet", "hätten"], "sein": ["wäre", "wärst", "wäre", "wären", "wärt", "wären"],
      "können": ["könnte", "könntest", "könnte", "könnten", "könntet", "könnten"], "werden": ["würde", "würdest", "würde", "würden", "würdet", "würden"],
      "sollen": ["sollte", "solltest", "sollte", "sollten", "solltet", "sollten"], "müssen": ["müsste", "müsstest", "müsste", "müssten", "müsstet", "müssten"]}
K2_FR = [
    ("haben", "Wunsch", "{S} ____ gern mehr Zeit für {poss}e Familie."), ("haben", "Wunsch", "{S} ____ gern ein eigenes Haus mit Garten."),
    ("sein", "Wunsch", "{S} ____ jetzt gern am Meer."), ("können", "Wunsch", "{S} ____ gern besser Deutsch sprechen."),
    ("haben", "Bedingung", "Wenn {s} mehr Geld ____, würde {s} eine Weltreise machen."), ("sein", "Bedingung", "Wenn {s} nicht so müde ____, würde {s} noch mitkommen."),
    ("haben", "Bedingung", "Wenn {s} ein Auto ____, müsste {s} nicht mit dem Bus fahren."), ("sein", "Bedingung", "Wenn das Wetter schöner ____, würde {s} spazieren gehen."),
    ("werden", "Folge", "Wenn {s} Zeit hätte, ____ {s} dir beim Umzug helfen."), ("werden", "Folge", "Wenn {s} reich wäre, ____ {s} nicht mehr arbeiten."),
    ("sollen", "Rat", "Ich gebe dir einen Tipp: {S} ____ mehr Wasser trinken."), ("sollen", "Rat", "Mein Rat: {S} ____ früher ins Bett gehen."),
    ("können", "Bitte", "____ {s} mir bitte kurz helfen?"), ("haben", "Vergangenheit", "Wenn {s} das gewusst ____, wäre {s} früher gekommen."),
    ("sein", "Vergangenheit", "Wenn {s} früher losgefahren ____, hätte {s} den Zug bekommen."), ("müssen", "Pflicht", "Eigentlich ____ {s} noch die Küche aufräumen, aber ich bin zu müde."),
]


def konj2(R, lv):
    v, kind, fr = R.choice(K2_FR)
    p, s = R.choice([(0, "ich"), (1, "du"), (2, "er"), (2, "sie"), (3, "wir"), (4, "ihr")])
    if kind == "Rat" and p not in (1, 4):
        p, s = R.choice([(1, "du"), (4, "ihr")])
    if "aber ich bin" in fr:
        p, s = 0, "ich"
    if kind == "Bitte" and p in (0, 3):
        p, s = 1, "du"
    poss = POSS[p if p < 5 else 5] if p != 2 else ("ihr" if s == "sie" else "sein")
    sent = fr.replace("{S}", C(s)).replace("{s}", s).replace("{poss}e", (poss + "e") if poss != "euer" else "eure")
    sent = sent.replace("Wenn ich das gewusst", "Wenn ich das gewusst") 
    # the second verb in the main clause must agree too
    for a, forms in (("würde", K2["werden"]), ("müsste", K2["müssen"]), ("wäre", K2["sein"]), ("hätte", K2["haben"])):
        sent = sent.replace(", %s %s " % (a, s), ", %s %s " % (forms[p], s))
    if "das Wetter" in fr:
        p = 2
    good = K2[v][p]
    wr = [K2[v][(p + 1) % 6], K2[v][3 if p != 3 else 0]] + [K2[x][p] for x in K2 if x != v]
    pres = {"haben": ["habe", "hast", "hat", "haben", "habt", "haben"], "sein": ["bin", "bist", "ist", "sind", "seid", "sind"]}
    if v in pres:
        wr.insert(1, pres[v][p])
    if kind == "Bitte":
        sent = C(sent)
    if sent.startswith("____"):
        good = C(good)
        wr = [C(w) for w in wr]
    return mc("Ergänzen Sie den Konjunktiv II (%s): " % kind + gap(sent), good, wr, "Konjunktiv II: " + sent.replace("____", good))


# ---------------------------------------------------------------- infinitive with zu, um ... zu / damit
ACTS = [("ins Kino gehen", "ins Kino zu gehen"), ("früh aufstehen", "früh aufzustehen"), ("jeden Tag Deutsch lernen", "jeden Tag Deutsch zu lernen"),
        ("die Oma anrufen", "die Oma anzurufen"), ("eine neue Wohnung finden", "eine neue Wohnung zu finden"), ("am Samstag einkaufen", "am Samstag einzukaufen"),
        ("mehr Sport machen", "mehr Sport zu machen"), ("pünktlich ankommen", "pünktlich anzukommen"), ("die Küche aufräumen", "die Küche aufzuräumen"),
        ("einen Kuchen backen", "einen Kuchen zu backen"), ("das Formular ausfüllen", "das Formular auszufüllen"), ("mit dem Rauchen aufhören", "mit dem Rauchen aufzuhören"),
        ("die Rechnung bezahlen", "die Rechnung zu bezahlen"), ("das Fenster zumachen", "das Fenster zuzumachen"), ("die Kinder abholen", "die Kinder abzuholen"),
        ("einen Termin vereinbaren", "einen Termin zu vereinbaren"), ("das Paket abschicken", "das Paket abzuschicken"), ("Freunde einladen", "Freunde einzuladen")]
ZU_FR = ["Ich habe keine Lust, {x}.", "Es ist wichtig, {x}.", "Hast du Zeit, {x}?", "Ich versuche, {x}.", "Er hat vergessen, {x}.", "Sie hat vor, {x}.",
         "Es macht mir Spaß, {x}.", "Wir haben beschlossen, {x}.", "Vergiss nicht, {x}!", "Ich hoffe, morgen Zeit zu haben und {x}."]
NOZU_FR = ["Ich möchte heute {x}.", "Wir müssen morgen {x}.", "Kannst du bitte {x}?", "Er will am Wochenende {x}.", "Ich gehe jetzt {x}." ]


def zu_inf(R, lv):
    inf, zu = R.choice(ACTS)
    if R.random() < 0.7:
        fr = R.choice(ZU_FR[:-1])
        good = zu
        w = zu.split()
        pre_zu = " ".join(w[:-1])
        wr = [inf, (pre_zu + " zu " + w[-1].replace("zu", "", 1)) if w[-1].count("zu") and not w[-2] == "zu" and w[-1] != zu.split()[-1] else "zu " + inf, inf + " zu"]
        if zu.split()[-2] != "zu":                      # separable: aufzustehen
            last = w[-1]
            for pf in ("auf", "an", "aus", "ein", "ab", "zu"):
                if last.startswith(pf + "zu"):
                    wr.append(" ".join(w[:-1]) + " zu " + pf + last[len(pf) + 2:])
                    break
        else:
            wr.append("zu " + inf)
        e = "Nach „%s“ steht der Infinitiv mit „zu“%s." % (fr.split(",")[0], " (bei trennbaren Verben zwischen Präfix und Verb)" if zu.split()[-2] != "zu" else "")
    else:
        fr = R.choice(NOZU_FR)
        if fr.startswith("Ich gehe") and not inf.startswith(("ins Kino", "am Samstag einkaufen")):
            return None
        if fr.startswith("Ich gehe"):
            fr = "Ich gehe jetzt {x}."
        good = inf
        wr = [zu, "zu " + inf, inf + " zu"]
        e = "Nach Modalverben (und „gehen“) steht der Infinitiv ohne „zu“."
    sent = fr.replace("{x}", "____")
    return mc("Was passt in die Lücke? " + gap(sent), good, wr, e + " " + fr.replace("{x}", good))


UMZU = [("Ich lerne Deutsch, ____ in Deutschland zu studieren.", "um"), ("Wir sparen Geld, ____ im Sommer zu verreisen.", "um"),
        ("Sie geht in die Bibliothek, ____ in Ruhe zu lernen.", "um"), ("Er steht früh auf, ____ den ersten Bus zu bekommen.", "um"),
        ("Ich fahre mit dem Rad, ____ fit zu bleiben.", "um"), ("Wir brauchen ein Formular, ____ uns anzumelden.", "um"),
        ("Sie ruft beim Arzt an, ____ einen Termin zu vereinbaren.", "um"), ("Ich gehe zum Bürgerbüro, ____ meinen Pass abzuholen.", "um"),
        ("Er macht einen Kurs, ____ bessere Chancen im Beruf zu haben.", "um"), ("Ich nehme ein Taxi, ____ pünktlich zu sein.", "um"),
        ("Ich erkläre es dir langsam, ____ du es verstehst.", "damit"), ("Die Eltern sparen, ____ ihre Kinder studieren können.", "damit"),
        ("Sprich bitte lauter, ____ alle dich hören.", "damit"), ("Ich schreibe dir die Adresse auf, ____ du sie nicht vergisst.", "damit"),
        ("Die Lehrerin wiederholt die Regel, ____ die Schüler sie lernen.", "damit"), ("Wir machen das Licht an, ____ die Gäste den Weg finden.", "damit"),
        ("Er gibt seiner Tochter Geld, ____ sie ein Ticket kaufen kann.", "damit"), ("Ich lege den Schlüssel unter die Matte, ____ mein Bruder hineinkommt.", "damit"),
        ("Die Stadt baut Radwege, ____ mehr Menschen mit dem Rad fahren.", "damit"), ("Wir schicken die Einladung früh, ____ alle Zeit haben.", "damit")]


def umzu(R, lv):
    s, good = R.choice(UMZU)
    wr = ["damit" if good == "um" else "um", "dass", "weil", "ob"]
    e = ("Gleiches Subjekt in beiden Teilen → „um … zu“." if good == "um" else "Verschiedene Subjekte → „damit“ + Nebensatz.")
    return mc("Welches Wort passt? " + gap(s), good, wr, e + " " + s.replace("____", good))


# ---------------------------------------------------------------- verbs with prepositions
# (forms ich|er|wir, reflexive?, preposition, case, objects [(noun phrase in nominative-like form, gender)])
VPREP = [
    ("warte|wartet|warten", False, "auf", "acc", [("Bus", "m"), ("Antwort", "f"), ("Paket", "n"), ("Zug", "m"), ("Ergebnis", "n")]),
    ("freue|freut|freuen", True, "auf", "acc", [("Urlaub", "m"), ("Wochenende", "n"), ("Party", "f"), ("Ferien", "pl")]),
    ("freue|freut|freuen", True, "über", "acc", [("Geschenk", "n"), ("Nachricht", "f"), ("Blumen", "pl"), ("Brief", "m")]),
    ("interessiere|interessiert|interessieren", True, "für", "acc", [("Kurs", "m"), ("Wohnung", "f"), ("Angebot", "n"), ("Stelle", "f")]),
    ("kümmere|kümmert|kümmern", True, "um", "acc", [("Garten", "m"), ("Katze", "f"), ("Kind", "n"), ("Termine", "pl")]),
    ("nehme|nimmt|nehmen", False, "an", "dat", [("Kurs", "m"), ("Prüfung", "f"), ("Treffen", "n"), ("Sitzung", "f")]),
    ("beschwere|beschwert|beschweren", True, "über", "acc", [("Lärm", "m"), ("Heizung", "f"), ("Essen", "n"), ("Nachbarn", "pl")]),
    ("bewerbe|bewirbt|bewerben", True, "um", "acc", [("Stelle", "f"), ("Ausbildungsplatz", "m"), ("Praktikum", "n"), ("Job", "m")]),
    ("spreche|spricht|sprechen", False, "mit", "dat", [("Chef", "m"), ("Lehrerin", "f"), ("Kind", "n"), ("Nachbarn", "pl")]),
    ("habe|hat|haben", False, "Angst vor", "dat", [("Hund", "m"), ("Prüfung", "f"), ("Gewitter", "n"), ("Spinnen", "pl")]),
    ("erinnere|erinnert|erinnern", True, "an", "acc", [("Urlaub", "m"), ("Reise", "f"), ("Fest", "n"), ("Ferien", "pl")]),
    ("ärgere|ärgert|ärgern", True, "über", "acc", [("Fehler", "m"), ("Verspätung", "f"), ("Wetter", "n"), ("Preise", "pl")]),
    ("bereite|bereitet|bereiten", True, "auf", "acc", [("Test", "m"), ("Prüfung", "f"), ("Gespräch", "n"), ("Präsentation", "f")]),
    ("bedanke|bedankt|bedanken", True, "für", "acc", [("Hilfe", "f"), ("Geschenk", "n"), ("Einladung", "f"), ("Rat", "m")]),
    ("träume|träumt|träumen", False, "von", "dat", [("Haus", "n"), ("Reise", "f"), ("Garten", "m"), ("Ferien", "pl")]),
    ("verabschiede|verabschiedet|verabschieden", True, "von", "dat", [("Lehrer", "m"), ("Gastfamilie", "f"), ("Team", "n"), ("Kollegen", "pl")]),
    ("gewöhne|gewöhnt|gewöhnen", True, "an", "acc", [("Wetter", "n"), ("Arbeit", "f"), ("Alltag", "m"), ("Regeln", "pl")]),
    ("frage|fragt|fragen", False, "nach", "dat", [("Weg", "m"), ("Preis", "m"), ("Adresse", "f"), ("Uhrzeit", "f")]),
    ("telefoniere|telefoniert|telefonieren", False, "mit", "dat", [("Vermieter", "m"), ("Ärztin", "f"), ("Büro", "n"), ("Eltern", "pl")]),
    ("denke|denkt|denken", False, "an", "acc", [("Termin", "m"), ("Familie", "f"), ("Geburtstag", "m"), ("Kinder", "pl")]),
    ("bitte|bittet|bitten", False, "um", "acc", [("Hilfe", "f"), ("Rat", "m"), ("Termin", "m"), ("Auskunft", "f")]),
    ("achte|achtet|achten", False, "auf", "acc", [("Verkehr", "m"), ("Gesundheit", "f"), ("Gepäck", "n"), ("Kinder", "pl")]),
]
ART = {"acc": dict(m="den", f="die", n="das", pl="die"), "dat": dict(m="dem", f="der", n="dem", pl="den")}
WO = {"auf": "worauf", "über": "worüber", "für": "wofür", "um": "worum", "an": "woran", "mit": "womit", "von": "wovon", "nach": "wonach", "Angst vor": "wovor"}


def verbprep(R, lv):
    forms, refl, prep, case, objs = R.choice(VPREP)
    o, g = R.choice(objs)
    pi = R.choice([0, 1, 2])
    s = ["Ich", R.choice(FN + MN), "Wir"][pi]
    p = [0, 2, 3][pi]
    v = forms.split("|")[pi]
    r = " " + ["mich", "sich", "uns"][pi] if refl else ""
    on = o + ("n" if g == "pl" and case == "dat" and not o.endswith(("n", "s")) else "")
    art = ART[case][g]
    if R.random() < 0.55:
        pr = prep.split()[-1]
        pre_ = prep[:-len(pr)]
        sent = "%s %s%s %s____ %s %s%s." % (s, v, r, pre_, art, on, " teil" if forms.startswith("nehme") else "")
        good = pr
        wr = [x for x in ["auf", "für", "über", "an", "mit", "um", "von", "nach", "vor", "zu", "bei"] if x != pr]
        R.shuffle(wr)
        e = "Die feste Verbindung ist „%s%s %s + %s“." % ("sich " if refl else "", "teilnehmen" if forms.startswith("nehme") else forms.split("|")[2], prep, "Akkusativ" if case == "acc" else "Dativ")
    else:
        sent = "%s %s%s %s ____ %s%s." % (s, v, r, prep, on, " teil" if forms.startswith("nehme") else "")
        good = art
        wr = [x for x in ["den", "dem", "der", "die", "das", "des"] if x != art]
        e = "„%s“ steht hier mit %s: %s %s." % (prep, "Akkusativ" if case == "acc" else "Dativ", prep, art + " " + on)
    return mc("Was passt? " + gap(sent), good, wr, e)


PERSONS = {"Chef", "Lehrerin", "Kind", "Nachbarn", "Lehrer", "Gastfamilie", "Team", "Kollegen", "Vermieter", "Ärztin", "Büro", "Eltern", "Familie", "Kinder",
           "Katze", "Hund", "Garten" if False else "-"}
DA_CL = {("warte", "auf"): "dass der Bus endlich kommt", ("freue", "auf"): "dass du mich bald besuchst", ("freue", "über"): "dass du gekommen bist",
         ("interessiere", "für"): "wie das Programm funktioniert", ("kümmere", "um"): "dass alles pünktlich fertig ist", ("beschwere", "über"): "dass es nachts so laut ist",
         ("erinnere", "an"): "dass wir zusammen am Meer waren", ("ärgere", "über"): "dass der Zug schon wieder zu spät ist",
         ("bereite", "auf"): "dass im Test viele Fragen kommen", ("bedanke", "für"): "dass du mir beim Umzug geholfen hast",
         ("träume", "von"): "dass ich einmal ein eigenes Haus habe", ("gewöhne", "an"): "dass es hier oft regnet", ("denke", "an"): "dass morgen der Termin ist",
         ("bitte", "um"): "dass Sie nach 22 Uhr leise sind", ("achte", "auf"): "dass die Kinder nicht auf die Straße laufen"}


def woda(R, lv):
    forms, refl, prep, case, objs = R.choice(VPREP)
    if prep == "Angst vor" or prep not in WO or forms.startswith("nehme"):
        return None
    objs = [x for x in objs if x[0] not in PERSONS]
    if not objs:
        return None
    o, g = R.choice(objs)
    pr = prep
    da = "dar" + pr if pr[0] in "aeiouäöü" else "da" + pr
    if R.random() < 0.5:
        v = forms.split("|")[1]
        sent = "____ %s %s%s? – %s %s %s." % (v, "du" if False else "er", " sich" if refl else "", C(pr), ART[case][g], o)
        good = C(WO[pr])
        wr = [C(WO[x]) for x in WO if x != pr]
        R.shuffle(wr)
        e = "Frage nach einer Sache mit „%s“ → „%s“." % (pr, WO[pr])
    else:
        v = forms.split("|")[0]
        cl = DA_CL.get((v, pr))
        if not cl:
            return None
        sent = "Ich %s%s ____, %s." % (v, " mich" if refl else "", cl)
        good = da
        wr = [("dar" + x if x[0] in "aeiouäöü" else "da" + x) for x in WO if x != pr and " " not in x]
        R.shuffle(wr)
        e = "„%s“ verweist auf den dass-Satz → „%s“." % (pr, da)
    return mc("Was passt? " + gap(sent), good, wr, e)


# ---------------------------------------------------------------- adjective endings
ADJS = ["neu", "alt", "groß", "klein", "schön", "teuer", "billig", "rot", "schwarz", "modern", "bequem", "praktisch", "hell", "laut", "warm"]
ADJN = [("Tisch", "m"), ("Stuhl", "m"), ("Mantel", "m"), ("Computer", "m"), ("Schrank", "m"), ("Lampe", "f"), ("Jacke", "f"), ("Tasche", "f"), ("Wohnung", "f"),
        ("Küche", "f"), ("Auto", "n"), ("Fahrrad", "n"), ("Sofa", "n"), ("Kleid", "n"), ("Handy", "n"), ("Zimmer", "n")]
INDEF = {"nom": dict(m="ein", f="eine", n="ein"), "acc": dict(m="einen", f="eine", n="ein"), "dat": dict(m="einem", f="einer", n="einem")}
DEF = {"nom": dict(m="der", f="die", n="das"), "acc": dict(m="den", f="die", n="das"), "dat": dict(m="dem", f="der", n="dem")}
AFR = {"nom": ["{A} ____ {N} gefällt mir sehr gut.", "{A} ____ {N} war nicht teuer."], "acc": ["Ich suche {a} ____ {N}.", "Wir kaufen {a} ____ {N}.", "Hast du {a} ____ {N} gesehen?"],
       "dat": ["Was machst du mit {a} ____ {N}?", "Ich bin mit {a} ____ {N} sehr zufrieden."]}


def adj_form(a, e):
    if a == "teuer":
        return "teur" + e
    if a == "dunkel":
        return "dunkl" + e
    return a + e


def adjektiv(R, lv):
    a = R.choice(ADJS)
    if a in ("laut",):
        return None
    n, g = R.choice(ADJN)
    c = R.choice(["nom", "acc", "dat"] if lv > 0.3 else ["nom", "acc"])
    art = R.choice(["def", "indef"])
    det = (DEF if art == "def" else INDEF)[c][g]
    fr = R.choice(AFR[c])
    sent = fr.replace("{A}", C(det)).replace("{a}", det).replace("{N}", n)
    good = adj_form(a, D.adj_end(art, c, g))
    wr = [adj_form(a, e) for e in ("e", "en", "er", "es", "em") if adj_form(a, e) != good]
    return mc("Welche Endung ist richtig? (%s) " % a + gap(sent), good, wr, "%s, %s, %s: „%s %s %s“." % (
        "bestimmter Artikel" if art == "def" else "unbestimmter Artikel", {"nom": "Nominativ", "acc": "Akkusativ", "dat": "Dativ"}[c],
        {"m": "maskulin", "f": "feminin", "n": "neutral"}[g], det, good, n))


# ---------------------------------------------------------------- prepositions with cases, two-way prepositions
PLACES = [("Tisch", "m"), ("Sofa", "n"), ("Regal", "n"), ("Schrank", "m"), ("Bett", "n"), ("Wand", "f"), ("Boden", "m"), ("Kühlschrank", "m"),
          ("Stuhl", "m"), ("Fensterbank", "f"), ("Schreibtisch", "m"), ("Tür", "f"), ("Kommode", "f"), ("Fenster", "n")]
OBJS = [("das Buch", "liegt", "lege"), ("die Tasche", "steht", "stelle"), ("die Vase", "steht", "stelle"), ("das Bild", "hängt", "hänge"),
        ("der Schlüssel", "liegt", "lege"), ("das Handy", "liegt", "lege"), ("die Lampe", "steht", "stelle"), ("der Kalender", "hängt", "hänge"),
        ("die Flasche", "steht", "stelle"), ("die Zeitung", "liegt", "lege")]
WPREP = {"auf": ["Tisch", "Sofa", "Regal", "Schrank", "Bett", "Boden", "Kühlschrank", "Stuhl", "Fensterbank", "Schreibtisch", "Kommode"],
         "unter": ["Tisch", "Sofa", "Bett", "Stuhl", "Schreibtisch"], "neben": [p[0] for p in PLACES], "an": ["Wand", "Tür", "Schrank", "Fenster"],
         "hinter": ["Tür", "Sofa", "Schrank", "Kommode"], "in": ["Schrank", "Regal", "Kühlschrank", "Kommode"]}
CONTR = {("an", "dem"): "am", ("in", "dem"): "im", ("an", "das"): "ans", ("in", "das"): "ins"}


def wechsel(R, lv):
    prep = R.choice(list(WPREP))
    nm = R.choice(WPREP[prep])
    pl, g = [p for p in PLACES if p[0] == nm][0]
    obj, stat, mov = R.choice(OBJS)
    if (stat == "hängt") != (prep == "an"):
        return None
    if stat != "hängt" and prep == "an":
        return None
    wo = R.random() < 0.5
    case = "dat" if wo else "acc"
    art = ART[case][g]
    shown = CONTR.get((prep, art))
    if wo:
        sent = "%s %s %s ____ %s." % (C(obj), stat, prep, pl) if not shown else "%s %s ____ %s." % (C(obj), stat, pl)
    else:
        o2 = obj.replace("der ", "den ")
        sent = "Ich %s %s %s ____ %s." % (mov, o2, prep, pl) if not shown else "Ich %s %s ____ %s." % (mov, o2, pl)
    if shown:
        good = shown
        wr = [x for x in ["am", "ans", "im", "ins", "an dem", "in den", "an die", "in der"] if x != shown and not x.startswith(prep + " d" + ("em" if wo else "as"))]
    else:
        good = art
        wr = [x for x in ["dem", "den", "der", "die", "das"] if x != art]
    e = "%s → %s. „%s“ ist %s: %s %s." % ("Wo? (Position)" if wo else "Wohin? (Richtung)", "Dativ" if wo else "Akkusativ", pl,
                                           {"m": "maskulin", "f": "feminin", "n": "neutral"}[g], prep, ART[case][g]) + (" Zusammengezogen: „%s“." % shown if shown else "")
    return mc("Was passt? " + gap(sent), good, wr, e)


DATP = [("mit", ["dem Bus", "der Straßenbahn", "dem Fahrrad", "meiner Schwester", "meinem Kollegen", "den Kindern"]),
        ("bei", ["dem Arzt", "meiner Tante", "der Firma Schmidt", "meinen Eltern"]), ("aus", ["dem Haus", "der Türkei", "dem Büro", "der Küche"]),
        ("seit", ["einem Jahr", "drei Wochen", "dem Sommer", "zwei Monaten"]), ("von", ["meinem Bruder", "der Arbeit", "dem Bahnhof", "meiner Freundin"])]
AKKP = [("für", ["meinen Vater", "die Familie", "das Geschenk", "meine Kinder"]), ("ohne", ["meinen Schirm", "die Kinder", "das Handy", "meine Brille"]),
        ("durch", ["den Park", "die Stadt", "das Fenster", "den Wald"]), ("gegen", ["den Baum", "die Wand", "das Auto", "den Plan"]), ("um", ["den Tisch", "die Ecke", "das Haus", "den See"])]
PFR = {"mit": "Ich fahre ____ {x} zur Arbeit.", "bei": "Ich war gestern ____ {x}.", "aus": "Sie kommt gerade ____ {x}.", "seit": "Ich wohne ____ {x} hier.",
       "von": "Das ist ein Geschenk ____ {x}.", "für": "Ich kaufe ein Geschenk ____ {x}.", "ohne": "Er geht nie ____ {x} aus dem Haus.",
       "durch": "Wir gehen ____ {x}.", "gegen": "Das Fahrrad steht ____ {x}." , "um": "Die Kinder laufen ____ {x}."}


def praepos(R, lv):
    lst = R.choice([DATP, AKKP])
    prep, xs = R.choice(lst)
    x = R.choice(xs)
    if prep == "gegen" and x == "den Plan":
        sent = "Viele Nachbarn sind ____ den Plan."
    elif prep == "aus" and x == "der Türkei":
        sent = "Sie kommt ____ der Türkei."
    else:
        sent = PFR[prep].replace("{x}", x)
    good = prep
    same = [p for p, _ in lst if p != prep]
    other = [p for p, _ in (AKKP if lst is DATP else DATP)]
    R.shuffle(same)
    R.shuffle(other)
    wr = other[:3] + same
    e = "„%s“ steht immer mit %s: %s %s." % (prep, "Dativ" if lst is DATP else "Akkusativ", prep, x)
    return mc("Welche Präposition passt? " + gap(sent), good, wr, e)


# ---------------------------------------------------------------- genitive
GEN_S = [
    ("Wegen ____ Regens bleiben wir heute zu Hause.", "des"), ("Wegen ____ Staus kommt der Bus später.", "des"), ("Wegen ____ Krankheit kann sie nicht kommen.", "der"),
    ("Wegen ____ Streiks fahren heute keine Züge.", "des"), ("Wegen ____ Baustelle ist die Straße gesperrt.", "der"), ("Wegen ____ Unfalls gab es einen langen Stau.", "des"),
    ("Wegen ____ Gewitters fällt das Konzert aus.", "des"), ("Wegen ____ Feiertags ist die Bank geschlossen.", "des"), ("Wegen ____ hohen Miete sucht er eine neue Wohnung.", "der"),
    ("Trotz ____ Regens gehen wir spazieren.", "des"), ("Trotz ____ Kälte fährt er mit dem Fahrrad.", "der"), ("Trotz ____ Verspätung hat sie den Anschlusszug bekommen.", "der"),
    ("Trotz ____ schlechten Wetters findet das Fest statt.", "des"), ("Trotz ____ Schmerzen geht er zur Arbeit.", "der"), ("Trotz ____ hohen Preise kaufen viele Leute das Handy.", "der"),
    ("Trotz ____ Lärms konnte ich gut schlafen.", "des"), ("Während ____ Unterrichts darf man nicht telefonieren.", "des"), ("Während ____ Pause trinke ich einen Kaffee.", "der"),
    ("Während ____ Fahrt hat er geschlafen.", "der"), ("Während ____ Urlaubs hat sie viele Fotos gemacht.", "des"), ("Während ____ Films hat das Handy geklingelt.", "des"),
    ("Während ____ Ferien arbeitet er in einem Café.", "der"), ("Innerhalb ____ nächsten Woche bekommen Sie eine Antwort.", "der"),
    ("Außerhalb ____ Öffnungszeiten ist das Büro geschlossen.", "der"), ("Innerhalb ____ Stadt fährt man höchstens 50 km/h.", "der"),
    ("Statt ____ Kuchens essen wir heute Obst.", "des"), ("Wegen ____ Glatteises sind viele Unfälle passiert.", "des"), ("Trotz ____ Gewitters spielten die Kinder draußen.", "des"),
]


def genitiv(R, lv):
    if R.random() < 0.6:
        s_, good = R.choice(GEN_S)
        wr = [w for w in ["des", "der", "dem", "den", "die"] if w != good]
        prep = s_.split()[0].lower()
        return mc("Was passt? " + gap(s_), good, wr, "„%s“ steht mit Genitiv: %s" % (prep, s_.replace("____", good)))
    owners = [("meines Bruders", "mein Bruder"), ("meiner Schwester", "meine Schwester"), ("des Nachbarn", "der Nachbar"), ("der Lehrerin", "die Lehrerin"),
              ("meines Vaters", "mein Vater"), ("unserer Tante", "unsere Tante"), ("des Kindes", "das Kind"), ("meiner Freundin", "meine Freundin"),
              ("des Chefs", "der Chef"), ("unseres Kollegen", "unser Kollege")]
    thing = R.choice(["das Auto", "die Wohnung", "der Hund", "das Fahrrad", "die Tasche", "der Garten", "das Handy"])
    o, base = R.choice(owners)
    good = o
    wr = [base, "von " + base, o.replace("es ", "em ").replace("er ", "em ", 1) if "es " in o else o.split()[0][:-1] + "m " + o.split()[1]]
    wr = list(dict.fromkeys([w for w in wr if w != good] + ["den " + base.split()[-1], "dem " + base.split()[-1]]))
    sent = "Das ist %s ____." % thing
    return mc("Ergänzen Sie den Genitiv (Besitzer: %s): " % base + gap(sent), good, wr, "Genitiv: %s %s." % (thing, good))


# ---------------------------------------------------------------- comparison
CMP = {"groß": ("größer", "am größten"), "alt": ("älter", "am ältesten"), "jung": ("jünger", "am jüngsten"), "gut": ("besser", "am besten"),
       "hoch": ("höher", "am höchsten"), "warm": ("wärmer", "am wärmsten"), "kalt": ("kälter", "am kältesten"), "teuer": ("teurer", "am teuersten"),
       "billig": ("billiger", "am billigsten"), "schnell": ("schneller", "am schnellsten"), "lang": ("länger", "am längsten"), "kurz": ("kürzer", "am kürzesten"),
       "schwer": ("schwerer", "am schwersten"), "laut": ("lauter", "am lautesten"), "nah": ("näher", "am nächsten"), "viel": ("mehr", "am meisten"),
       "gern": ("lieber", "am liebsten"), "klein": ("kleiner", "am kleinsten"), "leicht": ("leichter", "am leichtesten"), "weit": ("weiter", "am weitesten")}
CMP_P = [("Ein Flugzeug ist", "ein Zug", "schnell"), ("Der Sommer ist", "der Winter", "warm"), ("Ein Elefant ist", "ein Hund", "schwer"),
         ("Die Zugspitze ist", "der Brocken", "hoch"), ("Ein Auto ist", "ein Fahrrad", "teuer"), ("Meine Oma ist", "meine Mutter", "alt"),
         ("Mein Bruder ist", "ich", "jung"), ("Der Januar ist", "der April", "kalt"), ("Der Rhein ist", "die Spree", "lang"), ("Der Februar ist", "der März", "kurz"),
         ("Ein Kilo Federn ist nicht", "ein Kilo Steine", "schwer"), ("Ein Motorrad ist", "ein Fahrrad", "laut"), ("Mit dem Bus bin ich", "zu Fuß", "schnell"),
         ("Eine Fahrt nach Rom ist", "eine Fahrt nach Köln", "weit"), ("Die Bäckerei ist", "der Supermarkt", "nah"), ("Ein Pullover ist", "ein T-Shirt", "warm"),
         ("Eine Feder ist", "ein Buch", "leicht"), ("Gebrauchte Möbel sind", "neue Möbel", "billig")]


EQ = ["Mein Bruder ist genauso groß ____ mein Vater.", "Die neue Wohnung ist so teuer ____ die alte.", "Heute ist es so warm ____ gestern.",
      "Sie spricht so gut Deutsch ____ ihre Lehrerin.", "Das Hemd ist genauso teuer ____ die Hose.", "Lena ist so alt ____ Jonas.",
      "Der Test war nicht so schwer ____ der letzte.", "Mein Weg zur Arbeit ist so lang ____ deiner.", "Das Essen hier ist so gut ____ bei meiner Mutter.",
      "Er läuft genauso schnell ____ sein großer Bruder.", "Unser Garten ist nicht so groß ____ eurer.", "Der Film war so spannend ____ das Buch."]


def komparativ(R, lv):
    a, b, adj = R.choice(CMP_P)
    if "nicht" in a:
        sent = "%s ____ als %s – beide wiegen gleich viel." % (a, b)
        return None
    k = R.random()
    if k < 0.6:
        sent = "(%s) %s ____ als %s." % (adj, a, b)
        good = CMP[adj][0]
        wr = [adj, CMP[adj][1], "mehr " + adj, adj + "er" if adj + "er" != good else adj + "e"]
        e = "Vergleich mit „als“ → Komparativ: %s." % good
    elif k < 0.8:
        sent = "%s mehr ____ %s." % (a.replace(" ist", " kostet").replace(" sind", " kosten"), b) if adj == "teuer" else "%s %s ____ %s." % (a, CMP[adj][0], b)
        good, wr = "als", ["wie", "dann", "wenn", "so"]
        e = "Nach dem Komparativ steht „als“."
    else:
        sent = R.choice(EQ)
        good, wr = "wie", ["als", "dass", "wenn", "so"]
        e = "„so … wie“ / „genauso … wie“ zeigt Gleichheit."
    return mc("Was passt? " + gap(sent), good, wr, e + " " + sent.replace("____", good).split(") ", 1)[-1])


# ---------------------------------------------------------------- reflexive verbs
REFL = [("freue|freust|freut|freuen|freut|freuen", "acc", "auf das Wochenende"), ("wasche|wäschst|wäscht|waschen|wascht|waschen", "dat", "die Hände"),
        ("kaufe|kaufst|kauft|kaufen|kauft|kaufen", "dat", "ein neues Fahrrad"), ("beeile|beeilst|beeilt|beeilen|beeilt|beeilen", "acc", "heute sehr"),
        ("ruhe|ruhst|ruht|ruhen|ruht|ruhen", "acc", "am Wochenende aus"), ("ziehe|ziehst|zieht|ziehen|zieht|ziehen", "acc", "schnell an"),
        ("stelle|stellst|stellt|stellen|stellt|stellen", "acc", "kurz vor"), ("putze|putzt|putzt|putzen|putzt|putzen", "dat", "die Zähne"),
        ("wünsche|wünschst|wünscht|wünschen|wünscht|wünschen", "dat", "einen Hund"), ("verletze|verletzt|verletzt|verletzen|verletzt|verletzen", "acc", "beim Fußball"),
        ("ärgere|ärgerst|ärgert|ärgern|ärgert|ärgern", "acc", "über den Lärm"), ("erkälte|erkältest|erkältet|erkälten|erkältet|erkälten", "acc", "im Winter oft"),
        ("interessiere|interessierst|interessiert|interessieren|interessiert|interessieren", "acc", "für Musik"),
        ("sehe|siehst|sieht|sehen|seht|sehen", "dat", "heute einen Film an"), ("merke|merkst|merkt|merken|merkt|merken", "dat", "die Telefonnummer"),
        ("fühle|fühlst|fühlt|fühlen|fühlt|fühlen", "acc", "heute nicht gut"), ("kämme|kämmst|kämmt|kämmen|kämmt|kämmen", "dat", "die Haare"),
        ("melde|meldest|meldet|melden|meldet|melden", "acc", "für den Kurs an"), ("leiste|leistest|leistet|leisten|leistet|leisten", "dat", "ein neues Sofa")]


def reflexiv(R, lv):
    forms, case, rest = R.choice(REFL)
    p, s = R.choice([(0, "Ich"), (1, "Du"), (2, "Er"), (2, "Sie"), (3, "Wir"), (4, "Ihr")])
    v = forms.split("|")[p]
    good = (REFL_A if case == "acc" else REFL_D)[p]
    wr = [x for x in ["mich", "mir", "dich", "dir", "sich", "uns", "euch"] if x != good]
    wr.sort(key=lambda x: 0 if x in (REFL_A[p], REFL_D[p]) else 1)
    sent = "%s %s ____ %s." % (s, v, rest)
    e = "Reflexivpronomen im %s: %s." % ("Akkusativ" if case == "acc" else "Dativ (es gibt schon ein Akkusativ-Objekt)" if case == "dat" else "", good)
    return mc("Welches Reflexivpronomen passt? " + gap(sent), good, wr, e)


# ---------------------------------------------------------------- n-declension
NDK = [("Kollege", "Kollegen"), ("Kunde", "Kunden"), ("Nachbar", "Nachbarn"), ("Student", "Studenten"), ("Herr", "Herrn"), ("Mensch", "Menschen"),
       ("Junge", "Jungen"), ("Praktikant", "Praktikanten"), ("Polizist", "Polizisten"), ("Patient", "Patienten"), ("Journalist", "Journalisten"), ("Präsident", "Präsidenten")]
NDFR = [("acc", "Ich frage den ____ nach dem Weg."), ("dat", "Ich helfe dem ____ beim Tragen."), ("dat", "Wir sprechen mit dem neuen ____."),
        ("acc", "Kennst du den ____ aus dem dritten Stock?"), ("nom", "Der ____ ist heute sehr freundlich."), ("dat", "Das Handy gehört dem ____."),
        ("acc", "Sie hat den ____ gestern angerufen.")]


def ndekl(R, lv):
    (n, nn), (c, fr) = R.choice(NDK), R.choice(NDFR)
    if n == "Herr" and c != "nom":
        fr = fr.replace("dem neuen ____", "dem ____")
    good = n if c == "nom" else nn
    wr = [n if c != "nom" else nn, n + "s", nn + "s", n + "e" if not n.endswith("e") else n + "n"]
    if n == "Herr":
        wr = ["Herren" if c != "nom" else "Herrn", "Herrs", "Herre", "Herr" if c != "nom" else "Herrns"]
    return mc("Welche Form passt? (%s) " % n + gap(fr), good, wr, ("Im Nominativ: der %s." % n) if c == "nom" else
              "„%s“ gehört zur n-Deklination: im Akkusativ und Dativ „%s“." % (n, nn))


# ---------------------------------------------------------------- articles and cases (A2)
ACCV = [("kaufe|kauft|kaufen", "heute"), ("brauche|braucht|brauchen", "dringend"), ("suche|sucht|suchen", "schon lange"), ("finde|findet|finden", "sehr schön"),
        ("bestelle|bestellt|bestellen", "online"), ("repariere|repariert|reparieren", "selbst"), ("verkaufe|verkauft|verkaufen", "günstig")]
DATV = [("helfe|hilft|helfen", "jeden Tag", ["Nachbarin", "f"], ["Nachbarn", "m"], ["Kind", "n"]), ("danke|dankt|danken", "für die Hilfe", ["Lehrerin", "f"], ["Arzt", "m"], ["Team", "n"]),
        ("antworte|antwortet|antworten", "sofort", ["Kollegin", "f"], ["Chef", "m"], ["Mädchen", "n"]), ("schreibe|schreibt|schreiben", "eine E-Mail", ["Vermieterin", "f"], ["Vermieter", "m"], ["Büro", "n"]),
        ("gebe|gibt|geben", "das Geld zurück", ["Freundin", "f"], ["Bruder", "m"], ["Kind", "n"])]
ACCN = [("Kühlschrank", "m"), ("Waschmaschine", "f"), ("Sofa", "n"), ("Schreibtisch", "m"), ("Lampe", "f"), ("Fahrrad", "n"), ("Teppich", "m"),
        ("Jacke", "f"), ("Regal", "n"), ("Koffer", "m"), ("Uhr", "f"), ("Handy", "n")]
KASUS_I = {"acc": dict(m="einen", f="eine", n="ein"), "dat": dict(m="einem", f="einer", n="einem")}
KASUS_D = {"acc": dict(m="den", f="die", n="das"), "dat": dict(m="dem", f="der", n="dem")}


def artikel(R, lv):
    pi = R.choice([0, 1, 2])
    s = ["Ich", R.choice(FN + MN), "Wir"][pi]
    if R.random() < 0.5:
        forms, adv = R.choice(ACCV)
        n, g = R.choice(ACCN)
        tab = R.choice([KASUS_I, KASUS_D])
        good = tab["acc"][g]
        sent = "%s %s ____ %s%s." % (s, forms.split("|")[pi], n, "" if adv in ("sehr schön",) else " " + adv) if adv != "sehr schön" else "%s %s ____ %s sehr schön." % (s, forms.split("|")[pi], n)
        e = "„%s“ hat ein Akkusativ-Objekt. „%s“ ist %s → %s." % (forms.split("|")[2], n, {"m": "maskulin", "f": "feminin", "n": "neutral"}[g], good)
        wr = [x for x in (["einen", "eine", "ein", "einem", "einer"] if tab is KASUS_I else ["den", "die", "das", "dem", "der"]) if x != good]
    else:
        forms, rest, *ns = R.choice(DATV)
        n, g = R.choice(ns)
        good = KASUS_D["dat"][g]
        on = n + ("n" if n in ("Nachbar",) and False else "")
        sent = "%s %s ____ %s %s." % (s, forms.split("|")[pi], on, rest)
        e = "„%s“ steht mit Dativ: %s %s." % (forms.split("|")[2], good, on)
        wr = [x for x in ["den", "die", "das", "dem", "der", "des"] if x != good]
    return mc("Welcher Artikel passt? " + gap(sent), good, wr, e)


# ---------------------------------------------------------------- main clause word order (A2)
FRONT = ["Heute", "Morgen", "Am Montag", "Am Wochenende", "Jeden Tag", "Nach der Arbeit", "Um acht Uhr", "Zuerst", "Dann", "Leider"]


def satzbau(R, lv):
    v, d = _verb(R)
    if v in D.STATIVE:
        return None
    p, s = subj(R)
    f, pre = fin(v, "pres", p)
    fr = R.choice(FRONT)
    rest = d["comp"]
    if s == "ich":
        S = "ich"
    else:
        S = s
    good = "%s %s %s %s%s." % (fr, f, S, rest, " " + pre if pre else "")
    wr = ["%s %s %s %s%s." % (fr, S, f, rest, " " + pre if pre else ""), "%s %s %s %s%s." % (fr, S, rest, (pre + f) if pre else f, ""),
          "%s %s %s %s%s." % (f.capitalize(), fr[0].lower() + fr[1:], S, rest, " " + pre if pre else "")]
    if pre:
        wr.append("%s %s %s %s %s." % (fr, pre + f, S, rest, ""))
    wr = [" ".join(w.split()).replace(" .", ".") for w in wr]
    good = " ".join(good.split()).replace(" .", ".")
    return mc("Welcher Satz ist richtig?", good, wr, "Im Hauptsatz steht das Verb an Position 2. Steht „%s“ am Anfang, kommt das Subjekt nach dem Verb%s." % (
        fr, "; das Präfix „%s“ steht am Ende" % pre if pre else ""))


# ---------------------------------------------------------------- question words (A2)
QW = [("Woher", "kommt {n}?", "Aus Polen."), ("Woher", "kommst du?", "Aus der Türkei."), ("Wo", "wohnt {n}?", "In Leipzig."), ("Wohin", "fährst du im Sommer?", "Nach Italien."),
      ("Wann", "beginnt der Kurs?", "Um 9 Uhr."), ("Wie lange", "dauert der Film?", "Zwei Stunden."), ("Wie oft", "gehst du ins Fitnessstudio?", "Dreimal pro Woche."),
      ("Wie viel", "kostet das Ticket?", "12 Euro."), ("Wie viele", "Kinder hat {n}?", "Zwei."), ("Warum", "kommt {n} nicht?", "Weil er krank ist."),
      ("Wer", "hat angerufen?", "Deine Mutter."), ("Wen", "besuchst du am Wochenende?", "Meine Oma."), ("Wem", "gehört die Tasche?", "Meiner Kollegin."),
      ("Was", "machst du am Wochenende?", "Ich gehe wandern."), ("Welche", "Farbe magst du am liebsten?", "Blau."), ("Wie", "geht es dir?", "Gut, danke."),
      ("Seit wann", "lernst du Deutsch?", "Seit einem Jahr."), ("Bis wann", "ist die Bibliothek geöffnet?", "Bis 20 Uhr."), ("Wie alt", "ist deine Tochter?", "Sieben."),
      ("Was für ein", "Auto hat {n}?", "Ein kleines rotes."), ("Wo", "ist der Bahnhof?", "Gleich um die Ecke."), ("Wohin", "gehst du?", "Zum Arzt."),
      ("Woher", "weißt du das?", "Aus der Zeitung."), ("Wann", "hast du Geburtstag?", "Im Mai."), ("Wie weit", "ist es bis zum Bahnhof?", "Etwa zwei Kilometer."),
      ("Womit", "fährst du zur Arbeit?", "Mit dem Bus."), ("Mit wem", "gehst du ins Kino?", "Mit meiner Schwester."), ("Worauf", "wartest du?", "Auf den Bus.")]
QFAM = [["Wo", "Woher", "Wohin", "Wann"], ["Wann", "Wie lange", "Wie oft", "Seit wann", "Bis wann"], ["Wie viel", "Wie viele", "Wie alt", "Wie weit"],
        ["Wer", "Wen", "Wem", "Was"], ["Warum", "Wie", "Was", "Welche"], ["Womit", "Mit wem", "Worauf", "Wohin"], ["Was für ein", "Welche", "Wie viele", "Wer"]]


def fragewort(R, lv):
    w, rest, ans = R.choice(QW)
    n = R.choice(FN + MN)
    if "{n}" in rest and "Weil er" in ans and n in FN:
        ans = ans.replace("er", "sie")
    q = "____ %s – %s" % (rest.replace("{n}", n), ans)
    fam = [f for f in QFAM if w in f]
    pool = []
    for f in fam:
        pool += [x for x in f if x != w]
    pool += [x for f in QFAM for x in f if x != w]
    return mc("Welches Fragewort passt? " + gap(q), w, list(dict.fromkeys(pool)), "Die Antwort „%s“ passt zu „%s“." % (ans, w))


# ---------------------------------------------------------------- imperative (A2)
IMP = [("ausfüllen", "das Formular", "Füllen", "Füll", "aus"), ("kommen", "bitte pünktlich", "Kommen", "Komm", ""), ("warten", "bitte hier", "Warten", "Warte", ""),
       ("mitbringen", "Ihren Ausweis", "Bringen", "Bring", "mit"), ("unterschreiben", "hier unten", "Unterschreiben", "Unterschreib", ""),
       ("anrufen", "mich morgen", "Rufen", "Ruf", "an"), ("nehmen", "Platz", "Nehmen", "Nimm", ""), ("geben", "mir bitte den Zettel", "Geben", "Gib", ""),
       ("sprechen", "bitte langsamer", "Sprechen", "Sprich", ""), ("lesen", "den Text", "Lesen", "Lies", ""), ("helfen", "mir bitte", "Helfen", "Hilf", ""),
       ("aufräumen", "dein Zimmer", None, "Räum", "auf"), ("zumachen", "bitte das Fenster", "Machen", "Mach", "zu"), ("essen", "nicht so schnell", "Essen", "Iss", ""),
       ("vergessen", "den Termin nicht", "Vergessen", "Vergiss", ""), ("anfangen", "bitte jetzt", "Fangen", "Fang", "an"), ("einsteigen", "schnell", "Steigen", "Steig", "ein"),
       ("fahren", "vorsichtig", "Fahren", "Fahr", ""), ("schlafen", "gut", None, "Schlaf", ""), ("sehen", "mal", "Sehen", "Sieh", "")]


def imperativ(R, lv):
    v, rest, sie, du, pre = R.choice(IMP)
    if sie and R.random() < 0.5:
        sent = "____ Sie %s%s!" % (rest, " " + pre if pre else "")
        good = sie
        wr = [du, du + "t", du + "st", sie.lower() if False else du + "e" if not du.endswith("e") else du + "n"]
        e = "Sie-Imperativ: Infinitiv + Sie: %s Sie …" % sie
    else:
        rest2 = rest.replace("Ihren", "deinen").replace("mich", "mich")
        sent = "____ %s%s!" % (rest2, " " + pre if pre else "")
        good = du
        stem = du
        wr = [du + "st", du + "t", (sie or (du + "en")), (du[:-1] + "e" + du[-1] if False else du + "e")]
        if du in ("Nimm", "Gib", "Sprich", "Lies", "Hilf", "Iss", "Vergiss", "Sieh"):
            wr.append({"Nimm": "Nehm", "Gib": "Geb", "Sprich": "Sprech", "Lies": "Les", "Hilf": "Helf", "Iss": "Ess", "Vergiss": "Vergess", "Sieh": "Seh"}[du])
        e = "du-Imperativ: ohne „du“ und ohne Endung -st: %s" % sent.replace("____", du)
    wr = [w for w in wr if w and w != good]
    return mc("Welche Form passt? " + gap(sent), good, wr, e)


# ---------------------------------------------------------------- temporal connectors and two-part connectors (bank)
TEMP = [("____ ich klein war, wohnte ich in Ankara.", "Als", ["Wenn", "Wann", "Ob"]), ("____ ich in den Ferien bin, schlafe ich lange.", "Wenn", ["Als", "Wann", "Ob"]),
        ("____ {n} nach Hause kommt, kocht {p} zuerst einen Tee.", "Wenn", ["Als", "Wann", "Bis"]), ("____ {n} das Ergebnis hörte, war {p} sehr froh.", "Als", ["Wenn", "Wann", "Seit"]),
        ("Ich weiß nicht, ____ der Zug ankommt.", "wann", ["wenn", "als", "bis"]), ("____ du gehst, mach bitte das Licht aus.", "Bevor", ["Nachdem", "Seit", "Während"]),
        ("____ {n} gegessen hatte, ging {p} spazieren.", "Nachdem", ["Bevor", "Während", "Seit"]), ("____ ich koche, höre ich Radio.", "Während", ["Bevor", "Nachdem", "Seit"]),
        ("____ {n} in Deutschland lebt, lernt {p} Deutsch.", "Seit", ["Bis", "Bevor", "Als"]), ("Warte bitte, ____ ich zurückkomme.", "bis", ["seit", "während", "als"]),
        ("____ wir losfahren, tanken wir noch.", "Bevor", ["Nachdem", "Seit", "Bis"]), ("____ der Film zu Ende war, gingen wir nach Hause.", "Nachdem", ["Bevor", "Seit", "Bis"]),
        ("____ die Kinder schlafen, räumen die Eltern auf.", "Während", ["Nachdem", "Seitdem", "Bevor"]), ("Ich bleibe im Büro, ____ die Arbeit fertig ist.", "bis", ["seit", "während", "als"]),
        ("____ {n} umgezogen ist, hat {p} viel weniger Stress.", "Seit", ["Bis", "Bevor", "Als"]), ("Jedes Mal, ____ es regnet, nehme ich den Bus.", "wenn", ["als", "wann", "ob"]),
        ("____ ich gestern nach Hause kam, war niemand da.", "Als", ["Wenn", "Wann", "Seit"]), ("Ruf mich bitte an, ____ du angekommen bist.", "sobald", ["bevor", "seit", "während"]),
        ("____ {n} 18 war, machte {p} den Führerschein.", "Als", ["Wenn", "Seit", "Bis"]), ("Wasch dir die Hände, ____ du isst.", "bevor", ["nachdem", "seit", "bis"])]
TWO = [("Wir fahren ____ mit dem Zug ____ mit dem Auto – das entscheiden wir morgen.", ("entweder", "oder"), [("sowohl", "als auch"), ("weder", "noch"), ("nicht nur", "sondern auch")]),
       ("{n} spricht ____ Englisch ____ Französisch – also zwei Sprachen.", ("sowohl", "als auch"), [("weder", "noch"), ("entweder", "oder"), ("zwar", "aber")]),
       ("Ich habe ____ Zeit ____ Geld, deshalb bleibe ich zu Hause.", ("weder", "noch"), [("sowohl", "als auch"), ("entweder", "oder"), ("nicht nur", "sondern auch")]),
       ("Das Hotel ist ____ günstig, ____ auch sehr schön.", ("nicht nur", "sondern"), [("weder", "noch"), ("entweder", "oder"), ("sowohl", "noch")]),
       ("Die Wohnung ist ____ klein, ____ sie liegt sehr zentral.", ("zwar", "aber"), [("weder", "noch"), ("entweder", "oder"), ("sowohl", "als auch")]),
       ("____ mehr ich übe, ____ besser spreche ich.", ("Je", "desto"), [("Wenn", "dann"), ("Als", "so"), ("Je", "als")]),
       ("{n} trinkt ____ Kaffee ____ Tee, nur Wasser.", ("weder", "noch"), [("sowohl", "als auch"), ("entweder", "oder"), ("zwar", "aber")]),
       ("Du kannst mich ____ anrufen ____ mir eine Nachricht schicken.", ("entweder", "oder"), [("weder", "noch"), ("zwar", "aber"), ("je", "desto")]),
       ("Der Kurs ist ____ für Anfänger ____ für Fortgeschrittene geeignet.", ("sowohl", "als auch"), [("weder", "noch"), ("zwar", "aber"), ("je", "desto")]),
       ("Das Essen war ____ teuer, ____ es hat sehr gut geschmeckt.", ("zwar", "aber"), [("weder", "noch"), ("sowohl", "als auch"), ("entweder", "oder")]),
       ("____ länger der Film dauert, ____ müder werden die Kinder.", ("Je", "desto"), [("Wenn", "dann"), ("Als", "so"), ("So", "wie")]),
       ("{n} hat ____ die Prüfung bestanden, ____ auch die beste Note bekommen.", ("nicht nur", "sondern"), [("weder", "noch"), ("entweder", "oder"), ("zwar", "aber")])]


def temporal(R, lv):
    s_, good, wr = R.choice(TEMP)
    n = R.choice(FN + MN)
    s_ = s_.replace("{n}", n).replace("{p}", _pron(n))
    return mc("Welches Wort passt? " + gap(s_), good, wr, s_.replace("____", good))


def zweiteilig(R, lv):
    s_, good, wr = R.choice(TWO)
    n = R.choice(FN + MN)
    s_ = s_.replace("{n}", n)
    f = lambda pr: "%s … %s" % pr
    return mc("Welche Wörter passen in die Lücken? " + gap(s_), f(good), [f(x) for x in wr], "Richtig: " + s_.replace("____", good[0], 1).replace("____", good[1], 1))


MAKERS = dict(perfekt_aux=perfekt_aux, perfekt_pp=perfekt_pp, praeteritum=praeteritum, modal=modal, nebensatz=nebensatz, konnektor=konnektor,
              relativ=relativ, passiv=passiv, konj2=konj2, zu_inf=zu_inf, umzu=umzu, verbprep=verbprep, woda=woda, adjektiv=adjektiv,
              wechsel=wechsel, praepos=praepos, genitiv=genitiv, komparativ=komparativ, reflexiv=reflexiv, ndekl=ndekl, artikel=artikel,
              satzbau=satzbau, fragewort=fragewort, imperativ=imperativ, temporal=temporal, zweiteilig=zweiteilig)
