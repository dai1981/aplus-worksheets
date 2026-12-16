# -*- coding: utf-8 -*-
"""Deutsch: Aufgabengeneratoren. Jede Funktion bekommt R (random.Random) und gibt ein Item (oder None) zurück.
Das Zielwort steht immer im Fragetext (die Doppelprüfung vergleicht den Text ohne Tags)."""
import re
from de_sci import it
from ela_common import item_cs
from de_deu_lex import (NOMEN, ART, KASUS_ART, UNBEST, VERBEN, ADJ, NAMES, GIRLS, BOYS, NOM_D, WEAK,
                        prat_pl, aux, aux_prat, umlaut, GEN_WORT, STARK)

VOK = set("aeiouäöüAEIOUÄÖÜ")
ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def b(w):
    return "<b>%s</b>" % w


def u(w):
    return "<u>%s</u>" % w


def pron(name):
    return "sie" if name in GIRLS else "er"


def sample_other(R, pool, avoid, k):
    xs = [x for x in pool if x not in avoid]
    xs = sorted(set(xs))
    if len(xs) < k:
        return None
    return R.sample(xs, k)


# ================================================================ Buchstaben und Laute (Klasse 1)
def anlaut(R):
    n = R.choice(NOMEN)[0]
    a = n[0]
    w = sample_other(R, list(ALPHA), {a}, 3)
    if R.random() < 0.5:
        return it("Mit welchem Buchstaben beginnt das Wort %s?" % b(n), a, w, "%s beginnt mit %s." % (n, a))
    last = n[-1]
    w = sample_other(R, list("abcdefghiklmnoprstuz"), {last}, 3)
    return it("Mit welchem Buchstaben endet das Wort %s?" % b(n), last, w, "%s endet mit %s." % (n, last))


def vokal(R):
    if R.random() < 0.4:
        v = R.choice("AEIOU")
        w = R.sample([c for c in "BDFGHKLMNPRSTWZ"], 3)
        return it("Welcher Buchstabe ist ein Selbstlaut (Vokal)?" + " (%s)" % "".join(sorted([v] + w)), v, w,
                  "Die Selbstlaute sind A, E, I, O und U. %s ist ein Selbstlaut." % v)
    n = R.choice(NOMEN)[0]
    c = sum(1 for ch in n if ch in VOK)
    ws = [str(x) for x in range(1, 6) if x != c][:5]
    w = R.sample(ws, 3)
    return it("Wie viele Selbstlaute (a, e, i, o, u, ä, ö, ü) hat das Wort %s?" % b(n), str(c), w,
              "%s hat %d Selbstlaut%s: %s." % (n, c, "e" if c != 1 else "", ", ".join(ch for ch in n.lower() if ch in VOK)))


def mitlaut(R):
    n = R.choice(NOMEN)[0]
    c = sum(1 for ch in n.lower() if ch.isalpha() and ch not in VOK)
    w = [str(x) for x in range(1, 9) if x != c]
    return it("Wie viele Buchstaben im Wort %s sind Mitlaute (Konsonanten)?" % b(n), str(c), R.sample(w, 3),
              "%s hat %d Mitlaut%s: %s." % (n, c, "e" if c != 1 else "", ", ".join(ch for ch in n.lower() if ch.isalpha() and ch not in VOK)))


def silben_zahl(R):
    n = R.choice(NOMEN)
    s = n[4].count("-") + 1
    w = [str(x) for x in (1, 2, 3, 4, 5) if x != s]
    return it("Wie viele Silben hat das Wort %s?" % b(n[0]), str(s), R.sample(w, 3),
              "%s hat %d Silbe%s: %s." % (n[0], s, "n" if s != 1 else "", n[4]))


def silben_trenn(R):
    n = R.choice([x for x in NOMEN if "-" in x[4]])
    word, right = n[0], n[4]
    cuts = {i for i in range(1, len(word))}
    good = []
    p = 0
    for part in right.split("-")[:-1]:
        p += len(part)
        good.append(p)
    wrong = set()
    for _ in range(40):
        k = len(good)
        cs = sorted(R.sample(sorted(cuts), k))
        if cs != good:
            s = ""
            last = 0
            for c in cs:
                s += word[last:c] + "-"
                last = c
            s += word[last:]
            if "-" not in (s[0], s[-1]):
                wrong.add(s)
        if len(wrong) >= 3:
            break
    if len(wrong) < 3:
        return None
    return it("Wie trennt man das Wort %s richtig nach Silben?" % b(word), right, R.sample(sorted(wrong), 3),
              "Richtig ist %s. Sprich das Wort langsam und klatsche bei jeder Silbe." % right)


def _abc_key(w):
    return w.lower().replace("ä", "a").replace("ö", "o").replace("ü", "u").replace("ß", "ss")


def abc_first(R):
    hard = R.random() < 0.4
    if hard:
        l = R.choice(sorted({n[0][0] for n in NOMEN}))
        pool = [n[0] for n in NOMEN if n[0][0] == l]
        if len(pool) < 4:
            return None
        ws = R.sample(pool, 4)
    else:
        by = {}
        for n in NOMEN:
            by.setdefault(n[0][0], []).append(n[0])
        ls = R.sample(sorted(by), 4)
        ws = [R.choice(by[l]) for l in ls]
    keys = [_abc_key(w) for w in ws]
    if len(set(keys)) < 4:
        return None
    first = min(ws, key=_abc_key)
    q = "Welches Wort steht im ABC (im Wörterbuch) zuerst? %s" % ", ".join(sorted(ws, key=lambda x: R.random()))
    e = "Die Reihenfolge ist: %s." % ", ".join(sorted(ws, key=_abc_key))
    if hard:
        e += " Wenn der erste Buchstabe gleich ist, entscheidet der zweite (oder dritte) Buchstabe."
    return it(q, first, [w for w in ws if w != first], e)


def abc_next(R):
    i = R.randrange(0, 25)
    a, nx = ALPHA[i], ALPHA[i + 1]
    if R.random() < 0.5 and i > 0:
        pv = ALPHA[i - 1]
        return it("Welcher Buchstabe kommt im ABC direkt vor %s?" % b(a), pv, sample_other(R, list(ALPHA), {pv, a}, 3),
                  "Im ABC heißt es: %s, %s." % (pv, a))
    return it("Welcher Buchstabe kommt im ABC direkt nach %s?" % b(a), nx, sample_other(R, list(ALPHA), {nx, a}, 3),
              "Im ABC heißt es: %s, %s." % (a, nx))


# ================================================================ Nomen und Artikel
def artikel(R):
    g = R.choice("mfn")
    a = ART[g]
    mine = [n for n in NOMEN if n[1] == g]
    other = [n for n in NOMEN if n[1] != g]
    right = R.choice(mine)
    w = R.sample(other, 3)
    if R.random() < 0.5:
        return it("Zu welchem Nomen gehört der Begleiter (Artikel) %s?" % b(a), right[0], [x[0] for x in w],
                  "Es heißt %s %s. %s" % (a, right[0], " ".join("Es heißt %s %s." % (ART[x[1]], x[0]) for x in w)))
    w2 = R.sample(mine, 3)
    odd = R.choice(other)
    return it("Welches Nomen hat einen anderen Begleiter als die anderen? %s" % ", ".join(sorted([x[0] for x in w2] + [odd[0]], key=lambda x: R.random())),
              odd[0], [x[0] for x in w2], "Es heißt %s %s, aber %s." % (ART[odd[1]], odd[0], ", ".join("%s %s" % (a, x[0]) for x in w2)))


def genus(R):
    n = R.choice(NOMEN)
    right = GEN_WORT[n[1]]
    return it("Welches Geschlecht (Genus) hat das Nomen %s?" % b(n[0]), right,
              [x for x in ("männlich", "weiblich", "sächlich", "Mehrzahl") if x != right],
              "Es heißt %s %s, also %s." % (ART[n[1]], n[0], right))


def _bad_plurals(n):
    w, g, pl = n[0], n[1], n[2]
    c = []
    if w.endswith("e"):
        c += [w + "s", w[:-1] + "er", w, w[:-1] + "ens"]
    else:
        if not w.endswith("s"):
            c.append(w + "s")
        c.append(w + "e")
        c.append(w + "n" if w.endswith(("el", "er")) else w + "en")
        if not w.endswith("er"):
            c.append(w + "er")
        if umlaut(w) != w:
            c.append(umlaut(w) + ("" if w.endswith(("el", "er", "en")) else "e"))
            if not w.endswith(("el", "er", "en")):
                c.append(umlaut(w) + "er")
        if pl != w:
            c.append(w)
    out = []
    for x in c:
        if x != pl and x not in out:
            out.append(x)
    return out


def mehrzahl(R):
    n = R.choice(NOMEN)
    if n[2] == n[0] and R.random() < 0.5:
        n = R.choice(NOMEN)
    bad = _bad_plurals(n)
    if len(bad) < 3:
        return None
    w = R.sample(bad, 3)
    if R.random() < 0.65:
        return it("Wie heißt die Mehrzahl von %s?" % b("%s %s" % (ART[n[1]], n[0])), "die " + n[2], ["die " + x for x in w],
                  "Einzahl: %s %s – Mehrzahl: die %s.%s" % (ART[n[1]], n[0], n[2], " Hier ändert sich nur der Begleiter." if n[2] == n[0] else ""))
    arts = [a for a in ("der", "die", "das") if a != ART[n[1]]]
    wr = ["%s %s" % (arts[0], n[0]), "%s %s" % (arts[1], n[0])]
    if n[2] != n[0]:
        wr.append("%s %s" % (ART[n[1]], n[2]))
    else:
        wr.append("%s %ss" % (ART[n[1]], n[0]))
    return it("Wie heißt die Einzahl von %s?" % b("die " + n[2]), "%s %s" % (ART[n[1]], n[0]), wr[:3],
              "Mehrzahl: die %s – Einzahl: %s %s." % (n[2], ART[n[1]], n[0]))


# Komposita: (Bestimmungswort, Grundwort-Index in NOMEN oder (Grundwort, Genus), Ergebnis)
KOMP = [("Haus", ("Tür", "f"), "Haustür"), ("Apfel", ("Baum", "m"), "Apfelbaum"), ("Schule", ("Tasche", "f"), "Schultasche"),
        ("Hand", ("Schuh", "m"), "Handschuh"), ("Fuß", ("Ball", "m"), "Fußball"), ("Sonne", ("Blume", "f"), "Sonnenblume"),
        ("Kinder", ("Zimmer", "n"), "Kinderzimmer"), ("Tisch", ("Lampe", "f"), "Tischlampe"), ("Vogel", ("Nest", "n"), "Vogelnest"),
        ("Brot", ("Messer", "n"), "Brotmesser"), ("Wasser", ("Glas", "n"), "Wasserglas"), ("Schnee", ("Mann", "m"), "Schneemann"),
        ("Regen", ("Schirm", "m"), "Regenschirm"), ("Zahn", ("Bürste", "f"), "Zahnbürste"), ("Garten", ("Haus", "n"), "Gartenhaus"),
        ("Fenster", ("Bank", "f"), "Fensterbank"), ("Bett", ("Decke", "f"), "Bettdecke"), ("Tier", ("Arzt", "m"), "Tierarzt"),
        ("Fahrrad", ("Helm", "m"), "Fahrradhelm"), ("Erdbeer", ("Kuchen", "m"), "Erdbeerkuchen"), ("Blumen", ("Topf", "m"), "Blumentopf"),
        ("Hunde", ("Hütte", "f"), "Hundehütte"), ("Kinder", ("Garten", "m"), "Kindergarten"), ("Schul", ("Hof", "m"), "Schulhof"),
        ("Bilder", ("Buch", "n"), "Bilderbuch"), ("Spiel", ("Platz", "m"), "Spielplatz"), ("Feuer", ("Wehr", "f"), "Feuerwehr"),
        ("Tomaten", ("Suppe", "f"), "Tomatensuppe"), ("Wolken", ("Kratzer", "m"), "Wolkenkratzer"), ("Kopf", ("Kissen", "n"), "Kopfkissen"),
        ("Sand", ("Kasten", "m"), "Sandkasten"), ("Post", ("Karte", "f"), "Postkarte"), ("Auto", ("Bahn", "f"), "Autobahn"),
        ("Mittag", ("Essen", "n"), "Mittagessen"), ("Bade", ("Hose", "f"), "Badehose"), ("Tasche", ("Geld", "n"), "Taschengeld")]
KOMP_SHOW = {"Erdbeer": "Erdbeere", "Schul": "Schule", "Blumen": "Blume", "Hunde": "Hund", "Kinder": "Kind", "Tomaten": "Tomate",
             "Wolken": "Wolke", "Bade": "baden", "Tasche": "Tasche"}


def kompositum(R):
    bw, (gw, g), res = R.choice(KOMP)
    a = ART[g]
    first = KOMP_SHOW.get(bw, bw)
    if res == "Taschengeld":
        first = "Tasche"
    r = R.random()
    if r < 0.5:
        return it("Welcher Begleiter passt zu %s?" % b(res), "%s %s" % (a, res), ["%s %s" % (x, res) for x in ("der", "die", "das") if x != a] + ["des " + res],
                  "Bei zusammengesetzten Nomen bestimmt das letzte Wort den Begleiter: %s %s → %s %s." % (a, gw, a, res))
    if r < 0.75:
        return it("Was ist das Grundwort in %s?" % b(res), gw, [first, res, R.choice([k[1][0] for k in KOMP if k[1][0] != gw])],
                  "Das Grundwort steht am Ende: %s. Es bestimmt den Begleiter (%s %s). Das Bestimmungswort %s sagt genauer, was gemeint ist." % (gw, a, res, first))
    wrong = [gw + bw.lower(), "%s%s" % (first, gw.lower()) if first + gw.lower() != res else bw + "-" + gw, bw + " " + gw]
    wrong = [w for w in wrong if w != res]
    if len(set(wrong)) < 3:
        return None
    return it("Welches zusammengesetzte Nomen entsteht aus %s und %s?" % (b(first), b(gw)), res, wrong,
              "%s + %s = %s. Zusammengesetzte Nomen schreibt man zusammen und groß." % (first, gw, res))


# ================================================================ Wortarten
# Sätze mit Wortarten: Wort/Tag. Tags: Art N V Adj Pron Präp Konj Adv Num
TAGGED = [
    "Der/Art kleine/Adj Hund/N bellt/V.", "Die/Art bunte/Adj Katze/N schläft/V im/Präp Korb/N.", "Das/Art kluge/Adj Kind/N liest/V ein/Art Buch/N.",
    "Mia/N malt/V ein/Art buntes/Adj Bild/N.", "Wir/Pron spielen/V heute/Adv im/Präp Garten/N.", "Der/Art alte/Adj Mann/N füttert/V die/Art Enten/N.",
    "Ben/N und/Konj Lena/N bauen/V eine/Art hohe/Adj Burg/N.", "Sie/Pron trinkt/V warmen/Adj Tee/N.", "Ich/Pron gehe/V morgen/Adv zum/Präp Arzt/N.",
    "Der/Art Vogel/N singt/V ein/Art fröhliches/Adj Lied/N.", "Paul/N schreibt/V einen/Art langen/Adj Brief/N.", "Das/Art Pferd/N läuft/V über/Präp die/Art Wiese/N.",
    "Er/Pron isst/V gern/Adv süße/Adj Kirschen/N.", "Die/Art Sonne/N scheint/V hell/Adj.", "Emma/N wartet/V an/Präp der/Art Haltestelle/N.",
    "Unser/Pron Lehrer/N erklärt/V die/Art schwierige/Adj Aufgabe/N.", "Der/Art Zug/N fährt/V schnell/Adj durch/Präp den/Art Tunnel/N.",
    "Du/Pron hast/V einen/Art neuen/Adj Ranzen/N.", "Die/Art Kinder/N lachen/V laut/Adj, weil/Konj der/Art Clown/N stolpert/V.",
    "Oma/N backt/V einen/Art leckeren/Adj Kuchen/N.", "Wir/Pron fahren/V oft/Adv mit/Präp dem/Art Fahrrad/N.", "Die/Art Maus/N versteckt/V sich/Pron unter/Präp dem/Art Schrank/N.",
    "Jonas/N trägt/V eine/Art rote/Adj Mütze/N, denn/Konj es/Pron ist/V kalt/Adj.", "Der/Art Bäcker/N verkauft/V frische/Adj Brötchen/N.",
    "Ihr/Pron singt/V heute/Adv im/Präp Chor/N.", "Das/Art Eis/N schmilzt/V in/Präp der/Art Sonne/N.", "Hannah/N findet/V den/Art verlorenen/Adj Schlüssel/N.",
    "Die/Art Feuerwehr/N kommt/V sofort/Adv.", "Er/Pron liest/V abends/Adv ein/Art spannendes/Adj Buch/N.", "Mein/Pron Bruder/N spielt/V oder/Konj schläft/V.",
    "Der/Art Igel/N sucht/V nachts/Adv nach/Präp Futter/N.", "Felix/N kauft/V drei/Num Äpfel/N.", "Die/Art Lehrerin/N lobt/V die/Art fleißigen/Adj Schüler/N.",
    "Wir/Pron gehen/V nach/Präp der/Art Schule/N oft/Adv schwimmen/V.", "Der/Art Wind/N weht/V stark/Adj, aber/Konj es/Pron bleibt/V trocken/Adj.",
]
WA_NAME = {"Art": "Artikel (Begleiter)", "N": "Nomen", "V": "Verb", "Adj": "Adjektiv", "Pron": "Pronomen", "Präp": "Präposition",
           "Konj": "Konjunktion", "Adv": "Adverb", "Num": "Numerale (Zahlwort)"}
WA_EIN = {"Art": "ein Artikel", "N": "ein Nomen", "V": "ein Verb", "Adj": "ein Adjektiv", "Pron": "ein Pronomen", "Präp": "eine Präposition",
          "Konj": "eine Konjunktion", "Adv": "ein Adverb", "Num": "ein Zahlwort"}
WA_ERKL = {"Art": "Der Artikel begleitet ein Nomen.", "N": "Nomen bezeichnen Lebewesen, Dinge oder Gedanken und werden großgeschrieben.",
           "V": "Verben sagen, was jemand tut oder was geschieht.", "Adj": "Adjektive sagen, wie etwas ist.",
           "Pron": "Pronomen stehen für ein Nomen oder begleiten es (ich, du, er, mein, sich …).", "Präp": "Präpositionen zeigen Verhältnisse an (in, auf, mit, nach …).",
           "Konj": "Konjunktionen verbinden Wörter oder Sätze (und, oder, aber, weil …).", "Adv": "Adverbien sagen, wann, wo, wie oder wie oft etwas geschieht.",
           "Num": "Zahlwörter geben eine Anzahl an."}
TAGGED_P = []
for s in TAGGED:
    toks = []
    for t in s.split(" "):
        m = re.match(r"^(.*)/(\w+)([.,!?]?)$", t)
        toks.append((m.group(1), m.group(2), m.group(3)))
    TAGGED_P.append(toks)


def _plain(toks, mark=None):
    out = []
    for i, (w, t, p) in enumerate(toks):
        out.append((u(w) if i == mark else w) + p)
    return " ".join(out)


def wortart(R, tags=("Art", "N", "V", "Adj")):
    toks = R.choice(TAGGED_P)
    cand = [i for i, x in enumerate(toks) if x[1] in tags]
    i = R.choice(cand)
    w, t, _ = toks[i]
    opts = [x for x in tags if x != t]
    if len(opts) < 3:
        return None
    return it("%s<br>Zu welcher Wortart gehört %s in diesem Satz?" % (_plain(toks, i), b(w)), WA_NAME[t], [WA_NAME[x] for x in R.sample(opts, 3)],
              "%s ist %s. %s" % (w, WA_EIN[t], WA_ERKL[t]))


def wortart_find(R, tags=("N", "V", "Adj")):
    toks = R.choice(TAGGED_P)
    t = R.choice(tags)
    mine = [x[0] for x in toks if x[1] == t]
    other = sorted({x[0] for x in toks if x[1] != t and x[1] in ("N", "V", "Adj", "Art", "Adv", "Präp", "Pron", "Konj")})
    if not mine or len(other) < 3:
        return None
    a = R.choice(mine)
    w = R.sample(other, 3)
    return it("%s<br>Welches Wort ist %s?" % (_plain(toks), WA_EIN[t]), a, w, "%s ist %s. %s" % (a, WA_EIN[t], WA_ERKL[t]))


def wortart_any(R):
    return wortart(R, ("Art", "N", "V", "Adj", "Pron", "Präp", "Konj", "Adv"))


# ================================================================ Verben
PERS = {"ich": 1, "du": 2, "er": 3, "sie": 3, "es": 3, "wir": 4}


def verb_form(v, p):
    if p == "ich":
        return v[1]
    if p == "du":
        return v[2]
    if p in ("er", "sie", "es") or p in NAMES:
        return v[3]
    return v[0]


def konj_praesens(R):
    v = R.choice(VERBEN)
    p = R.choice(["ich", "du", "er", "wir"] + NAMES)
    right = verb_form(v, p)
    forms = sorted({v[0], v[1], v[2], v[3], v[0][:-2] + ("st" if not v[0][:-2].endswith(("s", "ß", "z")) else "t"), v[0][:-2] + "t"} - {right})
    if len(forms) < 3:
        forms += [v[0][:-1] + "st"]
    forms = [f for f in forms if f != right]
    if len(forms) < 3:
        return None
    subj = p
    tail = v[7]
    return it("Welche Form passt? %s ___ %s. (%s)" % (subj[0].upper() + subj[1:] if subj in ("ich", "du", "er", "sie", "wir") else subj, tail, v[0]),
              right, R.sample(forms, 3), "%s %s %s. Die Verbform richtet sich nach der Person." % (subj[0].upper() + subj[1:], right, tail))


def grundform(R):
    v = R.choice(VERBEN)
    f = R.choice([v[2], v[3], v[4], v[5]])
    if f == v[0]:
        return None
    w = [x[0] for x in R.sample([x for x in VERBEN if x[0] != v[0]], 3)]
    return it("Wie heißt die Grundform (der Infinitiv) von %s?" % b(f), v[0], w, "%s kommt von %s." % (f, v[0]))


def _wrong_prat(v):
    st = v[0][:-2] if not v[0].endswith("ern") else v[0][:-1]
    c = [st + "te", st + "ete", v[5], v[3], v[0]]
    if v[0] in ("gehen",):
        c.append("gang")
    return [x for x in dict.fromkeys(c) if x != v[4]]


def praeteritum(R):
    v = R.choice(VERBEN)
    p = R.choice(["ich", "er"] + NAMES)
    w = _wrong_prat(v)
    if len(w) < 3:
        return None
    subj = {"ich": "Ich", "er": "Er"}.get(p, p)
    return it("Gestern: %s ___ %s. (%s) Welche Form im Präteritum passt?" % (subj, v[7], v[0]), v[4], R.sample(w, 3),
              "Präteritum: %s %s %s.%s" % (subj, v[4], v[7], " %s ist ein unregelmäßiges (starkes) Verb." % v[0] if v[0] in STARK else ""))


def partizip(R):
    v = R.choice(VERBEN)
    st = v[0][:-2] if not v[0].endswith("ern") else v[0][:-1]
    c = ["ge" + st + "t", "ge" + v[0], v[4], "ge" + v[4], "ge" + st + "en"]
    w = [x for x in dict.fromkeys(c) if x != v[5]]
    if len(w) < 3:
        return None
    return it("Wie heißt das Partizip II von %s (wir haben/sind …)?" % b(v[0]), v[5], R.sample(w, 3),
              "%s – %s – %s %s." % (v[0], v[4], "ist" if v[6] == "sein" else "hat", v[5]))


def hilfsverb(R):
    v = R.choice(VERBEN)
    n = R.choice(NAMES)
    right = "ist" if v[6] == "sein" else "hat"
    return it("Welches Hilfsverb passt? %s ___ %s %s." % (n, v[7], v[5]), right, [x for x in ("ist", "hat", "sind", "haben") if x != right],
              "%s %s %s %s. %s" % (n, right, v[7], v[5], "Verben der Bewegung bilden das Perfekt meist mit sein." if v[6] == "sein" else "Die meisten Verben bilden das Perfekt mit haben."))


TENSES = ["Präsens", "Präteritum", "Perfekt", "Plusquamperfekt", "Futur I", "Futur II"]


def tense_sent(v, name, t):
    a = v[7]
    if t == "Präsens":
        return "%s %s %s." % (name, v[3], a)
    if t == "Präteritum":
        return "%s %s %s." % (name, v[4], a)
    if t == "Perfekt":
        return "%s %s %s %s." % (name, aux(v, "er"), a, v[5])
    if t == "Plusquamperfekt":
        return "%s %s %s %s." % (name, aux_prat(v), a, v[5])
    if t == "Futur I":
        return "%s wird %s %s." % (name, a, v[0])
    return "%s wird %s %s %s." % (name, a, v[5], v[6])


def zeitform(R, tenses=TENSES):
    v = R.choice(VERBEN)
    n = R.choice(NAMES)
    t = R.choice(tenses)
    w = [x for x in tenses if x != t]
    if len(w) < 3:
        w += [x for x in TENSES if x not in tenses and x != t]
    return it("In welcher Zeitform steht der Satz? %s" % tense_sent(v, n, t), t, R.sample(w, 3),
              "„%s“ steht im %s." % (tense_sent(v, n, t), t))


def zeitform4(R):
    return zeitform(R, ["Präsens", "Präteritum", "Perfekt", "Futur I"])


def zeit_umformen(R, tenses=TENSES):
    v = R.choice(VERBEN)
    n = R.choice(NAMES)
    t = R.choice([x for x in tenses if x != "Präsens"])
    right = tense_sent(v, n, t)
    w = [tense_sent(v, n, x) for x in TENSES if x != t]
    if t == "Perfekt":
        other = "ist" if v[6] == "haben" else "hat"
        w.append("%s %s %s %s." % (n, other, v[7], v[5]))
    w = R.sample(w, 3)
    return it("Setze ins %s: %s" % (t, tense_sent(v, n, "Präsens")), right, w, "%s: %s" % (t, right))


# ================================================================ Adjektive
def steigerung(R):
    a = R.choice(ADJ)
    pos, komp, sup = a
    if R.random() < 0.5:
        c = ([] if pos.endswith(("er", "el")) else [pos + "er"]) + ([umlaut(pos) + "er"] if "eu" not in pos and "ei" not in pos else []) + ["mehr " + pos, komp + "er", "am " + sup]
        w = [x for x in dict.fromkeys(c) if x != komp]
        return it("Wie heißt die erste Steigerungsstufe (Komparativ) von %s?" % b(pos), komp, R.sample(w, 3),
                  "%s – %s – am %s." % (pos, komp, sup))
    c = ["am " + pos + "sten", "am " + pos + "esten", "am " + komp + "sten", "am meisten " + pos, "am " + umlaut(pos) + "sten"]
    w = [x for x in dict.fromkeys(c) if x != "am " + sup]
    return it("%s – %s – ? Wie heißt die zweite Steigerungsstufe (Superlativ)?" % (pos, komp), "am " + sup, R.sample(w, 3),
              "%s – %s – am %s." % (pos, komp, sup))


def steig_satz(R):
    a = R.choice([x for x in ADJ if x[0] in ("groß", "klein", "alt", "jung", "schnell", "langsam", "stark", "klug", "laut", "leise")])
    n1, n2 = R.sample(NAMES, 2)
    right = "%s ist %s als %s." % (n1, a[1], n2)
    w = ["%s ist %s wie %s." % (n1, a[1], n2), "%s ist %s als %s." % (n1, a[0], n2), "%s ist mehr %s als %s." % (n1, a[0], n2)]
    return it("Welcher Satz ist richtig?" + " (%s, %s, %s)" % (n1, a[1], n2), right, w,
              "Nach dem Komparativ steht als: %s Bei gleichen Eigenschaften sagt man so … wie." % right)


# ================================================================ Kasus
KASUS = ["Nominativ", "Genitiv", "Dativ", "Akkusativ"]
KFRAGE = {"Nominativ": "Wer oder was?", "Genitiv": "Wessen?", "Dativ": "Wem?", "Akkusativ": "Wen oder was?"}


def _kasus_np(n, k):
    a = KASUS_ART[k][n[1]]
    w = n[0]
    if k == "Genitiv" and n[1] != "f":
        w = n[3]
    if n[0] in WEAK and k != "Nominativ":
        w = n[0] + "en"
    return "%s %s" % (a, w)


def kasus_satz(n, k):
    np = _kasus_np(n, k)
    if k == "Nominativ":
        return "Hier ist %s." % np
    if k == "Akkusativ":
        return "Ich sehe %s." % np
    if k == "Dativ":
        return "Ich spreche von %s." % np
    return "Ich mag die Farbe %s." % np


def kasus_bestimmen(R):
    n = R.choice([x for x in NOMEN if x[0] not in WEAK and x[0] != "Nacht"])
    k = R.choice(KASUS)
    s = kasus_satz(n, k)
    np = _kasus_np(n, k)
    s2 = s.replace(np, u(np), 1) if np in s else s.replace(np[0].upper() + np[1:], u(np[0].upper() + np[1:]), 1)
    return it("%s<br>In welchem Fall (Kasus) steht %s?" % (s2, b(np)), k, [x for x in KASUS if x != k],
              "Frage: %s – %s. Das ist der %s." % (KFRAGE[k], np, k))


def kasus_artikel(R):
    n = R.choice([x for x in NOMEN if x[0] not in WEAK])
    k = R.choice(["Akkusativ", "Dativ", "Genitiv"])
    s = kasus_satz(n, k)
    a = KASUS_ART[k][n[1]]
    gap = re.sub(r"\b%s\b" % a, "___", s, count=1)
    if gap == s:
        return None
    w = [x for x in ("der", "die", "das", "den", "dem", "des") if x != a]
    return it("Welcher Artikel passt? %s" % gap, a, R.sample(w, 3), "%s (%s: %s)" % (s, k, KFRAGE[k]))


PRAEP = {"Akkusativ": ["durch", "für", "gegen", "ohne", "um"], "Dativ": ["aus", "bei", "mit", "nach", "seit", "von", "zu"],
         "Genitiv": ["wegen", "trotz", "während", "statt"]}


def praep_kasus(R):
    k = R.choice(["Akkusativ", "Dativ", "Genitiv"])
    p = R.choice(PRAEP[k])
    others = [x for kk, xs in PRAEP.items() if kk != k for x in xs]
    if R.random() < 0.5:
        return it("Nach welcher Präposition steht immer der %s?" % k, p, R.sample(others, 3),
                  "%s steht mit dem %s. Weitere: %s." % (p, k, ", ".join(x for x in PRAEP[k] if x != p)))
    return it("Welchen Fall verlangt die Präposition %s?" % b(p), k, [x for x in KASUS if x != k],
              "%s + %s. Andere Präpositionen mit dem %s: %s." % (p, k, k, ", ".join(x for x in PRAEP[k] if x != p)))


# ================================================================ Rechtschreibung
# Wort: drei typische Falschschreibungen
RS = {
    "ck": "Rock:Rok,Rokk,Rogg|Sack:Sak,Sakk,Sagg|dick:dik,dikk,digg|Blick:Blik,Blikk,Bligg|packen:paken,pakken,paggen|backen:baken,bakken,baggen|Brücke:Brüke,Brükke,Brügke|Zucker:Zuker,Zukker,Zugger|Decke:Deke,Dekke,Degge|Socke:Soke,Sokke,Sogge|Jacke:Jake,Jakke,Jagge|"
          "Schnecke:Schneke,Schnekke,Schnegge|Ecke:Eke,Ekke,Ehke|Stück:Stük,Stükk,Stüg|Glück:Glük,Glükk,Glüg|Rücken:Rüken,Rükken,Rüggen|"
          "lecker:leker,lekker,legger|Bäcker:Bäker,Bäkker,Bägger|Glocke:Gloke,Glokke,Glogge|wecken:weken,wekken,weggen",
    "tz": "Spatz:Spaz,Spazz,Spats|Glatze:Glaze,Glazze,Glatse|kratzen:krazen,krazzen,kratsen|schwitzen:schwizen,schwizzen,schwitsen|Matratze:Matraze,Matrazze,Matratse|Katze:Kaze,Kazze,Katse|Mütze:Müze,Müzze,Mütse|Platz:Plaz,Plazz,Plats|Witz:Wiz,Wizz,Wits|Hitze:Hize,Hizze,Hitse|"
          "Pfütze:Pfüze,Pfüzze,Pfütse|Spitze:Spize,Spizze,Spitse|Blitz:Bliz,Blizz,Blits|Schatz:Schaz,Schazz,Schats|Netz:Nez,Nezz,Nets|"
          "putzen:puzen,puzzen,putsen|sitzen:sizen,sizzen,sitsen|Tatze:Taze,Tazze,Tatse|Satz:Saz,Sazz,Sats",
    "dk": "Mappe:Mape,Mahpe,Mapppe|Ball:Bal,Bahl,Balll|Brille:Brile,Brihle,Brillle|Bett:Bet,Beht,Bettt|Affe:Afe,Ahfe,Afffe|Pfanne:Pfane,Pfahne,Pfannne|Sonne:Sone,Sohne,Sonnne|Mutter:Muter,Muhter,Muttter|Teller:Teler,Tehler,Tellerr|Himmel:Himel,Hihmel,Himmell|Puppe:Pupe,Puhpe,Pupppe|"
          "Suppe:Supe,Suhpe,Supppe|Treppe:Trepe,Trehpe,Treppee|Schiff:Schif,Schihf,Schifff|Zimmer:Zimer,Zihmer,Zimmerr|Tanne:Tane,Tahne,Tannne|"
          "Hammer:Hamer,Hahmer,Hammmer|Koffer:Kofer,Kohfer,Kofffer|Wolle:Wole,Wolhe,Wollle|kommen:komen,kohmen,kommmen|schwimmen:schwimen,schwiemen,schwimmmen",
    "ie": "Liebe:Libe,Lihbe,Liebbe|Ziel:Zil,Zihl,Ziil|Knie:Kni,Knih,Kniee|Fliege:Flige,Flihge,Fliige|schieben:schiben,schihben,schiiben|Sieb:Sib,Sihb,Siep|Wiege:Wige,Wihge,Wiige|Riegel:Rigel,Rihgel,Riigel|Biene:Bine,Bihne,Bieene|Ziege:Zige,Zihge,Ziige|Spiegel:Spigel,Spihgel,Spiigel|Wiese:Wise,Wihse,Wiise|fliegen:fligen,flihgen,fliigen|"
          "Brief:Brif,Brihf,Briif|Riese:Rise,Rihse,Riise|Tier:Tir,Tihr,Tiir|Papier:Papir,Papihr,Papiir|Fieber:Fiber,Fihber,Fiiber|"
          "Spiel:Spil,Spihl,Spiil|tief:tif,tihf,tiif|frieren:friren,frihren,friiren|Lied:Lihd,Liid,Liet",
    "h": "Mühle:Müle,Müüle,Mühhle|Höhle:Höle,Hööle,Höhhle|Hahn:Han,Haan,Hhan|kühl:kül,küül,khül|Lohn:Lon,Loon,Lhon|Fohlen:Folen,Foolen,Fhohlen|Draht:Drat,Draat,Dhrat|zählen:zälen,zäälen,zhälen|wählen:wälen,wäälen,whälen|Kuh:Ku,Kuu,Khu|Uhr:Ur,Uur,Uhrr|Zahl:Zal,Zaal,Zhal|fahren:faren,faaren,fharen|Huhn:Hun,Huun,Hhun|Stuhl:Stul,Stuul,Sthul|"
         "Zahn:Zan,Zaan,Zhan|wohnen:wonen,woonen,whonen|Fehler:Feler,Feeler,Fhehler|Bahn:Ban,Baan,Bhan|Ohr:Or,Oor,Hor|Sohn:Son,Soon,Shon|"
         "Mehl:Mel,Meel,Mhel|Jahr:Jar,Jaar,Jhar|Bohne:Bone,Boone,Bhone",
    "ß": "bloß:bloss,blos,blohs|Grüße:Grüsse,Grüse,Grühse|außen:aussen,ausen,auhsen|schließen:schliessen,schliesen,schlihsen|Füße:Füsse,Füse,Fühse|Straße:Strasse,Strase,Strahse|Fuß:Fuss,Fus,Fuhs|groß:gross,gros,grohs|heiß:heiss,heis,heihs|Spaß:Spass,Spas,Spahs|süß:süss,süs,sühs|"
         "Gruß:Gruss,Grus,Gruhs|fleißig:fleissig,fleisig,fleihsig|Soße:Sosse,Sose,Sohse|Strauß:Strauss,Straus,Strauhs|beißen:beissen,beisen,beihsen|"
         "draußen:draussen,drausen,drauhsen|gießen:giessen,giesen,gihsen|Kloß:Kloss,Klos,Klohs",
    "ss": "Rüssel:Rüsel,Rüßel,Rühsel|Schüssel:Schüsel,Schüßel,Schühsel|Flüsse:Flüße,Flüse,Flühse|vergessen:vergesen,vergeßen,vergehsen|fressen:fresen,freßen,frehsen|Wasser:Waser,Waßer,Wahser|Fluss:Fluß,Flus,Fluhs|Schloss:Schloß,Schlos,Schlohs|Tasse:Tase,Taße,Tahse|Kuss:Kuß,Kus,Kuhs|"
          "Messer:Meser,Meßer,Mehser|Klasse:Klase,Klaße,Klahse|Nuss:Nuß,Nus,Nuhs|Schlüssel:Schlüsel,Schlüßel,Schlühsel|"
          "besser:beser,beßer,behser|Kissen:Kisen,Kißen,Kihsen|nass:naß,nas,nahs|Schluss:Schluß,Schlus,Schluhs|essen:esen,eßen,ehsen",
    "ä": "Bänke:Benke,Bänkke,Bennke|Säfte:Sefte,Säfde,Seffte|Kämme:Kemme,Kämmme,Käme|Säcke:Secke,Säke,Säkke|Länder:Lender,Länter,Lennder|Bäuche:Beuche,Boiche,Bäuhe|Mäntel:Mentel,Mändel,Mänttel|Bäume:Beume,Boime,Bäme|Häuser:Heuser,Hoiser,Häser|Mäuse:Meuße,Moise,Mäse|träumen:treumen,troimen,trämen|Hände:Hende,Hänte,Hennde|"
         "Wälder:Welder,Wälter,Wellder|Gläser:Gleser,Gläßer,Glehser|Äpfel:Epfel,Äpfl,Ebfel|kälter:kelter,kälder,kellter|Gärten:Gerten,Gärden,Gehrten|"
         "Läufer:Leufer,Loifer,Läfer|Kräuter:Kreuter,Kroiter,Kräter|Zähne:Zehne,Zähnne,Zene|Blätter:Bletter,Blätta,Bleter",
    "eu": "Kreuz:Kräuz,Kroiz,Kreuts|Beule:Bäule,Boile,Beulle|Zeug:Zäug,Zoig,Zeuk|Steuer:Stäuer,Stoier,Steuher|deutlich:däutlich,doitlich,deudlich|Freund:Fräund,Froind,Freunt|Leute:Läude,Loite,Leuthe|Eule:Äule,Oile,Eulle|Feuer:Fäuer,Foier,Feuehr|heute:hoite,heite,heude|Freude:Fräude,Froide,Freide|"
          "Beutel:Bäutel,Boitel,Beudel|neu:näu,noi,nai|teuer:täuer,toier,teier",
    "dt": "Burg:Burk,Burgk,Burck|Sand:Sant,Sandt,Sannd|Pferd:Pfert,Pferdt,Pfehrd|Kleid:Kleit,Kleidt,Kleidd|Mund:Munt,Mundt,Munnd|Bad:Bat,Badt,Badd|Feld:Felt,Feldt,Felld|gelb:gelp,gelbp,gellb|Staub:Staup,Staubp,Stauhb|Hund:Hunt,Hundt,Hunnd|Wald:Walt,Waldt,Walld|Kind:Kint,Kindt,Kinnd|Korb:Korp,Korbp,Korrb|Zug:Zuk,Zugk,Zuck|Berg:Berk,Bergk,Berck|"
          "Rad:Radt,Radd,Rahd|Bild:Bilt,Bildt,Billd|Tag:Tak,Tagk,Tack|Zwerg:Zwerk,Zwergk,Zwerck|Dieb:Diep,Diebp,Dib|Weg:Wek,Wegk,Wäg|"
          "Hand:Hant,Handt,Hannd|Brot:Brod,Brodt,Brott|Lob:Lop,Lobp,Lohb",
}
RS_RULE = {"ck": "Nach einem kurzen, betonten Selbstlaut schreibt man ck statt kk.",
           "tz": "Nach einem kurzen, betonten Selbstlaut schreibt man tz statt zz.",
           "dk": "Nach einem kurzen, betonten Selbstlaut wird der Mitlaut verdoppelt.",
           "ie": "Ein langes i schreibt man meistens ie.",
           "h": "Hier zeigt ein Dehnungs-h, dass der Selbstlaut lang ist. Das muss man sich merken.",
           "ß": "Nach einem langen Selbstlaut oder ei/au/eu schreibt man ß.",
           "ss": "Nach einem kurzen Selbstlaut schreibt man ss.",
           "ä": "Gibt es ein verwandtes Wort mit a oder au, schreibt man ä oder äu.",
           "eu": "Gibt es kein verwandtes Wort mit au, schreibt man eu.",
           "dt": "Verlängere das Wort: Am Ende hört man dann, ob b/d/g oder p/t/k richtig ist."}
RS_HINT = {"ä": {"Bäume": "Baum", "Häuser": "Haus", "Mäuse": "Maus", "träumen": "Traum", "Hände": "Hand", "Wälder": "Wald", "Gläser": "Glas",
                 "Äpfel": "Apfel", "kälter": "kalt", "Gärten": "Garten", "Läufer": "laufen", "Kräuter": "Kraut", "Zähne": "Zahn", "Blätter": "Blatt",
                 "Bänke": "Bank", "Säfte": "Saft", "Kämme": "Kamm", "Säcke": "Sack", "Länder": "Land", "Bäuche": "Bauch", "Mäntel": "Mantel"},
           "dt": {"Hund": "Hunde", "Wald": "Wälder", "Kind": "Kinder", "Korb": "Körbe", "Zug": "Züge", "Berg": "Berge", "Rad": "Räder", "Bild": "Bilder",
                  "Tag": "Tage", "Zwerg": "Zwerge", "Dieb": "Diebe", "Weg": "Wege", "Hand": "Hände", "Brot": "Brote", "Lob": "loben",
                  "Burg": "Burgen", "Sand": "sandig", "Pferd": "Pferde", "Kleid": "Kleider", "Mund": "Münder", "Bad": "baden", "Feld": "Felder", "gelb": "gelbe", "Staub": "staubig"}}
GAP = {"ck": ("ck", ["k", "kk", "gg"]), "tz": ("tz", ["z", "zz", "ts"]), "ie": ("ie", ["i", "ih", "ii"]),
       "ß": ("ß", ["ss", "s", "z"]), "ss": ("ss", ["ß", "s", "z"])}


def _gap(c, w):
    if c in GAP:
        pat, opts = GAP[c]
        i = w.find(pat)
        return (w[:i] + "__" + w[i + len(pat):], pat, opts) if i >= 0 else None
    if c == "dk":
        m = re.search(r"([bdfgklmnprst])\1", w)
        if not m:
            return None
        x = m.group(1)
        return (w[:m.start()] + "__" + w[m.end():], x + x, [x, "h" + x, x + x + x])
    if c == "h":
        m = re.search(r"([aeiouäöüAEIOUÄÖÜ])h", w)
        if not m:
            return None
        v = m.group(1)
        return (w[:m.start()] + "__" + w[m.end():], v + "h", [v, v + v, "h" + v])
    if c == "ä":
        if "äu" in w:
            i = w.find("äu")
            return (w[:i] + "__" + w[i + 2:], "äu", ["eu", "oi", "ei"])
        i = w.lower().find("ä")
        if i < 0:
            return None
        A = w[i] == "Ä"
        return (w[:i] + "__" + w[i + 1:], "Ä" if A else "ä", ["E", "Ö", "Eh"] if A else ["e", "ö", "eh"])
    if c == "eu":
        i = w.lower().find("eu")
        if i < 0:
            return None
        A = w[i] == "E"
        return (w[:i] + "__" + w[i + 2:], "Eu" if A else "eu", ["Äu", "Oi", "Eü"] if A else ["äu", "oi", "eü"])
    if c == "dt":
        last = w[-1]
        alt = {"d": ["t", "dt", "tt"], "b": ["p", "bp", "pp"], "g": ["k", "ck", "gk"], "t": ["d", "dt", "tt"]}.get(last)
        return (w[:-1] + "__", last, alt) if alt else None
    return None


def rs_gap(cats):
    def mk(R):
        c = R.choice(cats)
        w, _ = R.choice(RS_W[c])
        g = _gap(c, w)
        if not g:
            return None
        gw, a, opts = g
        e = "Richtig: %s. %s" % (w, RS_RULE[c])
        h = RS_HINT.get(c, {}).get(w)
        if h:
            e += " (%s → %s)" % (h, w)
        return it("Was fehlt in der Lücke? %s" % b(gw), a, opts, e)
    return mk


RS_W = {}
for k, s in RS.items():
    RS_W[k] = []
    for part in s.split("|"):
        w, bad = part.split(":")
        bad = [x for x in dict.fromkeys(bad.split(",")) if x != w]
        RS_W[k].append((w, bad))


def rs(cats):
    def mk(R):
        c = R.choice(cats)
        w, bad = R.choice(RS_W[c])
        if len(bad) < 3:
            return None
        e = RS_RULE[c]
        h = RS_HINT.get(c, {}).get(w)
        if h:
            e += " Verwandtes Wort: %s → %s." % (h, w)
        if R.random() < 0.5:
            return it("Wie schreibt man das Wort richtig? %s" % " · ".join(sorted([w] + bad[:3], key=lambda x: x.lower())), w, bad[:3], e)
        return it("Welches Wort ist richtig geschrieben: %s, %s, %s oder %s?" % tuple(sorted([w] + bad[:3], key=lambda x: x[::-1])), w, bad[:3], e)
    return mk


# s / ss / ß im Lückenwort
SSS = [("Stra_e", "ß", "Straße"), ("Fu_", "ß", "Fuß"), ("gro_", "ß", "groß"), ("hei_", "ß", "heiß"), ("Spa_", "ß", "Spaß"), ("sü_", "ß", "süß"),
       ("drau_en", "ß", "draußen"), ("flei_ig", "ß", "fleißig"), ("So_e", "ß", "Soße"), ("Gru_", "ß", "Gruß"), ("bei_en", "ß", "beißen"), ("Klö_e", "ß", "Klöße"),
       ("Wa_er", "ss", "Wasser"), ("Flu_", "ss", "Fluss"), ("Schlo_", "ss", "Schloss"), ("Ta_e", "ss", "Tasse"), ("Ku_", "ss", "Kuss"), ("Me_er", "ss", "Messer"),
       ("Kla_e", "ss", "Klasse"), ("Nu_", "ss", "Nuss"), ("be_er", "ss", "besser"), ("Ki_en", "ss", "Kissen"), ("na_", "ss", "nass"), ("Schlü_el", "ss", "Schlüssel"),
       ("e_en", "ss", "essen"), ("wi_en", "ss", "wissen"), ("mü_en", "ss", "müssen"), ("Ho_e", "s", "Hose"), ("Do_e", "s", "Dose"),
       ("le_en", "s", "lesen"), ("Mu_ik", "s", "Musik"), ("Gra_", "s", "Gras"), ("Prei_", "s", "Preis"), ("Krei_", "s", "Kreis"),
       ("Bu_", "s", "Bus"), ("Ei_", "s", "Eis"), ("Glä_er", "s", "Gläser"), ("Wie_e", "s", "Wiese")]
SSS_WHY = {"ß": "Der Selbstlaut davor ist lang (oder es ist ei/au/eu), und man hört ein stimmloses s: also ß.",
           "ss": "Der Selbstlaut davor ist kurz: also ss.",
           "s": "Man hört ein weiches (stimmhaftes) s oder kann es durch Verlängern hören: also s."}


def s_laut(R):
    g, a, w = R.choice(SSS)
    return it("Welcher s-Laut fehlt? %s" % b(g.replace("_", "__")), a, [x for x in ("s", "ss", "ß", "z") if x != a],
              "Richtig ist %s. %s" % (w, SSS_WHY[a]))


# das / dass
DASS_S = ["es morgen regnet", "der Bus heute später kommt", "du mir hilfst", "wir gewinnen", "das Museum am Montag geschlossen ist",
          "Tim krank ist", "die Ferien bald beginnen", "der Hund Hunger hat", "die Aufgabe schwierig ist", "ihr pünktlich kommt",
          "das Wetter besser wird", "Lena Geburtstag hat", "der Film spannend ist", "die Schule morgen ausfällt", "der Zug Verspätung hat"]
DASS_M = ["Ich glaube, ", "Wir hoffen, ", "Mama sagt, ", "Ich weiß, ", "Es ist schön, ", "Paul hat gehört, ", "Ich finde es gut, ", "Die Lehrerin meint, "]
DAS_REL = [("Buch", "ich gerade lese", "ist spannend"), ("Fahrrad", "im Hof steht", "gehört mir"), ("Kind", "dort spielt", "ist mein Bruder"),
           ("Bild", "du gemalt hast", "hängt im Flur"), ("Haus", "an der Ecke steht", "ist sehr alt"), ("Lied", "wir gesungen haben", "war lustig"),
           ("Spiel", "wir gestern gespielt haben", "war toll"), ("Pferd", "auf der Wiese grast", "heißt Blitz"), ("Heft", "auf dem Tisch liegt", "ist neu"),
           ("Fenster", "offen steht", "klappert im Wind"), ("Brot", "Oma gebacken hat", "schmeckt lecker"), ("Auto", "vor der Tür parkt", "ist rot")]


def das_dass(R):
    if R.random() < 0.5:
        m = R.choice(DASS_M)
        s = R.choice(DASS_S)
        right = "%sdass %s." % (m, s)
        w = ["%sdas %s." % (m, s), "%sdaß %s." % (m, s), "%s dass %s." % (m.rstrip(", "), s)]
        why = "Nach Verben wie glauben, hoffen, sagen oder wissen leitet dass einen Nebensatz ein. Man kann es nicht durch dieses, jenes oder welches ersetzen."
    else:
        n, rel, rest = R.choice(DAS_REL)
        right = "Das %s, das %s, %s." % (n, rel, rest)
        w = ["Das %s, dass %s, %s." % (n, rel, rest), "Das %s das %s %s." % (n, rel, rest), "Das %s, daß %s, %s." % (n, rel, rest)]
        why = "Hier ist das ein Relativpronomen: Man kann es durch welches ersetzen (das Buch, welches …)."
    return it("Welcher Satz ist richtig geschrieben?", right, w, "%s %s" % (right, why))


def das_dass_luecke(R):
    if R.random() < 0.5:
        m = R.choice(DASS_M)
        s = R.choice(DASS_S)
        return it("%s___ %s. Was passt in die Lücke?" % (m, s), "dass", ["das", "daß", "dass,"], "%sdass %s. Man kann dass nicht durch welches ersetzen." % (m, s))
    n, rel, rest = R.choice(DAS_REL)
    if R.random() < 0.5:
        return it("Das %s, ___ %s, %s. Was passt in die Lücke?" % (n, rel, rest), "das", ["dass", "daß", "was"], "Das %s, das (= welches) %s, %s." % (n, rel, rest))
    return it("___ %s %s. Was passt in die Lücke?" % (n, rest), "Das", ["Dass", "Daß", "Des"], "Das %s %s. Hier ist das der Artikel." % (n, rest))


# Großschreibung: (richtig, [Wörter, die man prüft])
GROSS = [
    "Beim Laufen bekomme ich Seitenstechen.", "Wir wünschen dir alles Gute zum Geburtstag.", "Am Abend gehen wir zum Schwimmen.",
    "Das Lesen macht mir großen Spaß.", "Ich habe heute etwas Neues gelernt.", "Zum Frühstück gibt es nichts Süßes.",
    "Beim Essen spricht man nicht mit vollem Mund.", "Das Rauchen ist hier verboten.", "Wir treffen uns am Montag beim Bäcker.",
    "Im Dunkeln sieht man die Sterne besser.", "Viel Glück beim Rechnen!", "Ich wünsche dir viel Erfolg beim Lernen.",
    "Sie erzählt etwas Lustiges.", "Das Schreiben mit dem Füller ist schwer.", "Nach dem Spielen räumen wir auf.",
    "Wir haben viel Schönes erlebt.", "Er sucht etwas Passendes zum Anziehen.", "Am besten fragst du die Lehrerin.",
    "Heute Abend kommt meine Oma.", "Das Blau des Himmels ist wunderschön.", "Ich habe nichts Besonderes vor.",
    "Zum Basteln brauchen wir Schere und Kleber.", "Das Warten auf den Bus dauert lange.", "Wir fahren am Dienstag in die Stadt.",
]
GROSS_T = {"Beim Laufen": ["Laufen"], "alles Gute": ["Gute"], "zum Schwimmen": ["Schwimmen", "Abend"], "Das Lesen": ["Lesen"],
           "etwas Neues": ["Neues"], "nichts Süßes": ["Süßes", "Frühstück"], "Beim Essen": ["Essen"], "Das Rauchen": ["Rauchen"],
           "am Montag": ["Montag", "Bäcker"], "Im Dunkeln": ["Dunkeln"], "beim Rechnen": ["Rechnen"], "beim Lernen": ["Lernen", "Erfolg"],
           "etwas Lustiges": ["Lustiges"], "Das Schreiben": ["Schreiben"], "dem Spielen": ["Spielen"], "viel Schönes": ["Schönes"],
           "etwas Passendes": ["Passendes", "Anziehen"], "Am besten": ["besten"], "Heute Abend": ["Abend"], "Das Blau": ["Blau"],
           "nichts Besonderes": ["Besonderes"], "Zum Basteln": ["Basteln"], "Das Warten": ["Warten"], "am Dienstag": ["Dienstag"]}


def gross_klein(R):
    s = R.choice(GROSS)
    words = []
    for k, ws in GROSS_T.items():
        if k in s:
            words += ws
    if not words:
        return None
    variants = set()
    for wd in words:
        if wd[0].isupper():
            variants.add(re.sub(r"\b%s\b" % wd, wd[0].lower() + wd[1:], s, count=1))
        else:
            variants.add(re.sub(r"\b%s\b" % wd, wd[0].upper() + wd[1:], s, count=1))
    if len(words) >= 2:
        t = s
        for wd in words:
            t = re.sub(r"\b%s\b" % wd, (wd[0].lower() if wd[0].isupper() else wd[0].upper()) + wd[1:], t, count=1)
        variants.add(t)
    extra = [w for w in re.findall(r"\b[a-zäöü]{3,}\b", s) if w not in ("und", "mit", "der", "die", "das", "den", "dem", "zum", "beim", "nicht", "viel", "etwas", "nichts", "alles", "hier", "uns", "dir", "mir", "ich", "wir")]
    for w in extra:
        if len(variants) >= 3:
            break
        variants.add(re.sub(r"\b%s\b" % w, w[0].upper() + w[1:], s, count=1))
    variants.discard(s)
    if len(variants) < 3:
        return None
    w = R.sample(sorted(variants), 3)
    tgt = [x for x in words if x[0].isupper()]
    why = "Richtig ist: %s" % s
    if tgt:
        why += " %s: Hier ist %s ein Nomen (Begleiter oder Signalwort davor wie beim, das, etwas, nichts, viel, alles)." % (", ".join(tgt), "es" if len(tgt) == 1 else "jedes Wort")
    if "besten" in words:
        why += " Am besten (wie?) ist ein Adjektiv in der höchsten Stufe und wird kleingeschrieben."
    return item_cs("Welcher Satz ist richtig geschrieben?", s, w, why)


# ================================================================ Satzzeichen und Satzarten
SATZARTEN = [
    ("Heute scheint die Sonne", ".", "Aussagesatz"), ("Wir gehen in den Zoo", ".", "Aussagesatz"), ("Mein Bruder heißt Tim", ".", "Aussagesatz"),
    ("Der Bus kommt um acht Uhr", ".", "Aussagesatz"), ("Im Garten blühen Tulpen", ".", "Aussagesatz"), ("Oma backt einen Kuchen", ".", "Aussagesatz"),
    ("Lena spielt Fußball", ".", "Aussagesatz"), ("Die Katze schläft auf dem Sofa", ".", "Aussagesatz"), ("Morgen haben wir Sport", ".", "Aussagesatz"),
    ("Wie spät ist es", "?", "Fragesatz"), ("Kommst du mit", "?", "Fragesatz"), ("Wo wohnst du", "?", "Fragesatz"), ("Hast du Hunger", "?", "Fragesatz"),
    ("Wann beginnt der Film", "?", "Fragesatz"), ("Warum weinst du", "?", "Fragesatz"), ("Wer hat das gemacht", "?", "Fragesatz"), ("Magst du Eis", "?", "Fragesatz"),
    ("Kannst du mir helfen", "?", "Fragesatz"),
    ("Komm sofort her", "!", "Aufforderungssatz"), ("Mach die Tür zu", "!", "Aufforderungssatz"), ("Räum dein Zimmer auf", "!", "Aufforderungssatz"),
    ("Hör mir bitte zu", "!", "Aufforderungssatz"), ("Pass auf", "!", "Aufforderungssatz"), ("Gib mir bitte den Stift", "!", "Aufforderungssatz"),
    ("Sei leise", "!", "Aufforderungssatz"), ("Schreib das Datum an", "!", "Aufforderungssatz"),
    ("Was für ein schöner Tag", "!", "Ausrufesatz"), ("Wie groß du geworden bist", "!", "Ausrufesatz"), ("Hurra, wir haben gewonnen", "!", "Ausrufesatz"),
    ("Das ist ja toll", "!", "Ausrufesatz"), ("Au, das tut weh", "!", "Ausrufesatz"), ("So ein Pech", "!", "Ausrufesatz"),
    ("Der Igel schläft im Winter", ".", "Aussagesatz"), ("Wir haben eine neue Lehrerin", ".", "Aussagesatz"), ("Am Himmel ziehen Wolken", ".", "Aussagesatz"),
    ("Paul kauft Brötchen beim Bäcker", ".", "Aussagesatz"), ("Im Sommer gehen wir oft baden", ".", "Aussagesatz"), ("Unsere Klasse fährt nach Berlin", ".", "Aussagesatz"),
    ("Das Pferd steht im Stall", ".", "Aussagesatz"), ("Ich lese gern Comics", ".", "Aussagesatz"), ("Mein Opa hat einen Garten", ".", "Aussagesatz"),
    ("Welche Farbe hat dein Fahrrad", "?", "Fragesatz"), ("Gehst du morgen zum Training", "?", "Fragesatz"), ("Wie heißt deine Katze", "?", "Fragesatz"),
    ("Wo liegt mein Turnbeutel", "?", "Fragesatz"), ("Was gibt es heute zum Essen", "?", "Fragesatz"), ("Spielst du mit mir", "?", "Fragesatz"),
    ("Wie viele Kinder sind in deiner Klasse", "?", "Fragesatz"), ("Regnet es draußen", "?", "Fragesatz"), ("Wann hast du Geburtstag", "?", "Fragesatz"),
    ("Wasch dir die Hände", "!", "Aufforderungssatz"), ("Bleib stehen", "!", "Aufforderungssatz"), ("Hol bitte die Zeitung", "!", "Aufforderungssatz"),
    ("Schalte das Licht aus", "!", "Aufforderungssatz"), ("Lies den Text noch einmal", "!", "Aufforderungssatz"), ("Zieh deine Jacke an", "!", "Aufforderungssatz"),
    ("Was für ein großer Hund", "!", "Ausrufesatz"), ("Wie schön die Blumen blühen", "!", "Ausrufesatz"), ("Endlich sind Ferien", "!", "Ausrufesatz"),
    ("Oh, wie lecker", "!", "Ausrufesatz"), ("Das war knapp", "!", "Ausrufesatz"),
]


def pron_ersetzen(R):
    if R.random() < 0.3:
        nm = R.choice(NAMES)
        p = pron(nm)
        s, s2 = "%s ist krank." % nm, "___ ist krank."
        right = p
    else:
        n = R.choice(NOMEN)
        if R.random() < 0.35:
            s = "Die %s gefallen mir." % n[2]
            s2 = "___ gefallen mir."
            right = "sie (Mehrzahl)"
        else:
            s = "%s %s gefällt mir." % (ART[n[1]].capitalize(), n[0])
            s2 = "___ gefällt mir."
            right = {"m": "er", "f": "sie", "n": "es"}[n[1]]
    opts = ["er", "sie", "es", "ihr"] if right != "sie (Mehrzahl)" else ["sie (Mehrzahl)", "er", "es", "wir"]
    if right == "sie (Mehrzahl)":
        w = ["er", "es", "wir"]
    else:
        w = [x for x in opts if x != right]
    return it("Ersetze durch ein Pronomen: %s → %s" % (s, s2), right, w, "%s → %s%s" % (s, right.split(" ")[0].capitalize(), s2[3:]))


def satzzeichen(R):
    s, p, art = R.choice(SATZARTEN)
    return it("Welches Satzzeichen gehört ans Ende? %s ___" % s, p, [x for x in (".", "?", "!", ",") if x != p],
              "%s%s – das ist ein %s." % (s, p, art))


def satzart(R, arts=("Aussagesatz", "Fragesatz", "Aufforderungssatz", "Ausrufesatz")):
    s, p, art = R.choice([x for x in SATZARTEN if x[2] in arts])
    w = [x for x in ("Aussagesatz", "Fragesatz", "Aufforderungssatz", "Ausrufesatz") if x != art]
    return it("Welche Satzart ist das? %s%s" % (s, p), art, w, "„%s%s“ ist ein %s." % (s, p, art))


# Wörtliche Rede: (Satz, Zeichen)
REDE = [("Ich komme morgen", "."), ("Das ist toll", "!"), ("Hast du Hunger", "?"), ("Wir spielen im Garten", "."), ("Wo ist mein Stift", "?"),
        ("Das Essen ist fertig", "!"), ("Heute schreiben wir ein Diktat", "."), ("Kommst du mit ins Kino", "?"), ("Pass auf", "!"),
        ("Ich war am Meer", "."), ("Wann beginnt die Pause", "?"), ("Steh auf", "!"), ("Ich habe ein Geheimnis", "."), ("Darf ich mitspielen", "?"),
        ("Lauf schneller", "!"), ("Mein Hund heißt Bello", "."), ("Wie spät ist es", "?"), ("Morgen regnet es", "."), ("Hilfe", "!"),
        ("Ich habe meinen Schlüssel verloren", "."), ("Wer hat mein Fahrrad genommen", "?"), ("Hör auf damit", "!"), ("Der Film war spannend", "."),
        ("Wo wohnst du", "?"), ("Das schaffen wir", "!"), ("Ich lese gern Comics", ".")]
REDE_V = {".": ["sagt", "erzählt", "meint", "flüstert", "erklärt"], "?": ["fragt", "will wissen"], "!": ["ruft", "schreit", "jubelt"]}


def woertl_rede(R, hinten=True):
    s, z = R.choice(REDE)
    sp = R.choice(NAMES)
    vb = R.choice(REDE_V[z])
    if vb == "will wissen":
        vb = "fragt"
    pos = R.choice(["vorn", "hinten"] if hinten else ["vorn"])
    if pos == "vorn":
        right = "%s %s: „%s%s“" % (sp, vb, s, z)
        w = ["%s %s „%s%s“" % (sp, vb, s, z), "%s %s: „%s“%s" % (sp, vb, s, z), "%s %s, „%s%s“" % (sp, vb, s, z)]
        why = "Steht der Begleitsatz vorn, folgt ein Doppelpunkt. Das Satzzeichen der Rede steht vor dem schließenden Anführungszeichen."
    else:
        v = vb
        sp2 = sp if sp[0].isupper() and sp.split(" ")[0] not in ("Die", "Der", "Das") else sp[0].lower() + sp[1:]
        if z == ".":
            right = "„%s“, %s %s." % (s, v, sp2)
            w = ["„%s.“, %s %s." % (s, v, sp2), "„%s“ %s %s." % (s, v, sp2), "„%s“, %s %s" % (s, v, sp2)]
            why = "Steht der Begleitsatz hinten, fällt der Punkt der Rede weg. Nach dem schließenden Anführungszeichen folgt ein Komma."
        else:
            right = "„%s%s“, %s %s." % (s, z, v, sp2)
            w = ["„%s“%s %s %s." % (s, z, v, sp2), "„%s%s“ %s %s." % (s, z, v, sp2), "„%s%s“, %s %s" % (s, z, v, sp2)]
            why = "Frage- und Ausrufezeichen bleiben in der Rede stehen. Danach folgen das Anführungszeichen und ein Komma."
    return it("Welcher Satz ist richtig geschrieben?", right, w, "Richtig: %s %s" % (right, why))


def woertl_rede_vorn(R):
    return woertl_rede(R, False)


# ================================================================ Satzglieder
DAT_V = [("gibt", "gegeben"), ("schenkt", "geschenkt"), ("zeigt", "gezeigt"), ("bringt", "gebracht"), ("schickt", "geschickt"), ("leiht", "geliehen")]
DAT_P = [("m", "Bruder"), ("f", "Oma"), ("f", "Lehrerin"), ("m", "Freund"), ("n", "Kind"), ("f", "Schwester"), ("m", "Nachbarn"), ("f", "Tante")]
AKK_O = [("n", "Buch"), ("m", "Brief"), ("n", "Bild"), ("f", "Karte"), ("m", "Ball"), ("n", "Foto"), ("m", "Kuchen"), ("f", "Blume"), ("n", "Heft")]
ZEIT = ["heute", "am Morgen", "nach der Schule", "am Sonntag", "am Abend"]
ORT = ["im Garten", "in der Schule", "auf dem Spielplatz", "zu Hause", "im Park"]
SG = {"S": "Subjekt", "P": "Prädikat", "D": "Dativobjekt", "A": "Akkusativobjekt", "Z": "Adverbiale der Zeit", "O": "Adverbiale des Ortes"}
SG_Q = {"S": "Wer oder was?", "P": "Was tut jemand?", "D": "Wem?", "A": "Wen oder was?", "Z": "Wann?", "O": "Wo?"}
DATA = {"m": "dem", "f": "der", "n": "dem"}
AKKA = {"m": "den", "f": "die", "n": "das"}


def satzglied(R, kinds=("S", "P", "D", "A", "Z", "O")):
    n = R.choice(NAMES)
    v, _ = R.choice(DAT_V)
    g, p = R.choice(DAT_P)
    g2, o = R.choice(AKK_O)
    z = R.choice(ZEIT)
    ort = R.choice(ORT)
    parts = {"S": n, "P": v, "D": "%s %s" % (DATA[g], p), "A": "%s %s" % (AKKA[g2], o), "Z": z, "O": ort}
    order = ["S", "P", "Z", "D", "A", "O"]
    if R.random() < 0.4:
        order = ["Z", "P", "S", "D", "A", "O"]
    sent = " ".join(parts[k] for k in order) + "."
    sent = sent[0].upper() + sent[1:]
    k = R.choice([x for x in kinds if x in parts])
    tgt = parts[k]
    shown = sent.replace(tgt, u(tgt), 1) if tgt in sent else sent.replace(tgt[0].upper() + tgt[1:], u(tgt[0].upper() + tgt[1:]), 1)
    w = [SG[x] for x in kinds if x != k]
    if len(w) < 3:
        w += [SG[x] for x in SG if x not in kinds and x != k]
    return it("%s<br>Welches Satzglied ist %s?" % (shown, b(tgt)), SG[k], R.sample(w, 3), "Frage: %s – %s. Das ist das %s." % (SG_Q[k], tgt, SG[k]) if k != "Z" and k != "O" else "Frage: %s – %s. Das ist die %s." % (SG_Q[k], tgt, SG[k]))


def satzglied_sp(R):
    return satzglied(R, ("S", "P", "A", "D"))


def subjekt_finden(R):
    toks = R.choice(TAGGED_P)
    s = _plain(toks)
    vi = next(i for i, x in enumerate(toks) if x[1] == "V")
    if vi == 0 or toks[0][1] not in ("Art", "N", "Pron"):
        return None
    subj = " ".join(x[0] for x in toks[:vi])
    verb = toks[vi][0]
    rest = [x[0] for x in toks[vi + 1:] if x[1] in ("N", "Adj", "Adv", "V", "Pron")]
    if R.random() < 0.5:
        w = sample_other(R, rest + [x[0] for x in toks[:vi] if x[1] == "N"], {verb}, 3)
        if not w:
            return None
        return it("%s<br>Welches Wort ist das Prädikat (das gebeugte Verb)?" % s, verb, w, "Frage: Was tut jemand? – %s. Das Prädikat ist das gebeugte Verb." % verb)
    w = sample_other(R, rest + [verb], {subj}, 3)
    if not w:
        return None
    return it("%s<br>Was ist das Subjekt?" % s, subj, w, "Frage: Wer oder was %s? – %s. Das ist das Subjekt." % (verb, subj))


# ================================================================ Reime
REIME = [("Haus", "Maus"), ("Baum", "Traum"), ("Hand", "Sand"), ("Tisch", "Fisch"), ("Sonne", "Wonne"), ("Nacht", "Pracht"), ("Licht", "Gesicht"),
         ("Wind", "Kind"), ("Stein", "klein"), ("Herz", "Schmerz"), ("Bein", "Wein"), ("Hut", "Mut"), ("Kuh", "Schuh"), ("Bett", "nett"),
         ("Rose", "Hose"), ("Katze", "Tatze"), ("Mond", "wohnt"), ("Tag", "mag"), ("Feld", "Welt"), ("Meer", "schwer"), ("Wald", "bald"),
         ("Brot", "rot"), ("Nase", "Hase"), ("Kanne", "Tanne"), ("Glück", "Stück"), ("Schnee", "See"), ("Lied", "Schmied"), ("Sterne", "Ferne"),
         ("Ball", "Stall"), ("Fisch", "frisch"), ("Kuchen", "suchen"), ("Garten", "warten"), ("Fuß", "Gruß"), ("Hose", "Dose"), ("Zahn", "Bahn"),
         ("Igel", "Spiegel"), ("Eis", "heiß"), ("Bild", "wild"), ("Uhr", "Spur"), ("Topf", "Kopf"), ("Wagen", "fragen"),
         ("Sack", "Lack"), ("Nest", "Fest"), ("Kerze", "Scherze"), ("Rabe", "Gabe")]
RFAM = [["Haus", "Maus", "Laus", "raus", "Klaus"], ["Hand", "Sand", "Band", "Land", "Wand"], ["Bein", "Stein", "klein", "Wein", "Schwein"],
        ["Kuh", "Schuh", "Ruh", "zu", "du"], ["Hase", "Nase", "Vase", "Blase"], ["Katze", "Tatze", "Matratze", "Glatze"], ["Tisch", "Fisch", "frisch", "Gemisch"],
        ["Nacht", "Pracht", "lacht", "acht"], ["Ball", "Stall", "Knall", "Fall"], ["Kopf", "Topf", "Zopf", "Knopf"], ["Sonne", "Tonne", "Wonne", "Nonne"],
        ["Hut", "Mut", "gut", "Glut"], ["Bett", "nett", "fett", "Brett"], ["Rose", "Hose", "Dose", "lose"], ["Wald", "bald", "kalt", "alt"]]


def reim_odd(R):
    f = R.choice(RFAM)
    good = R.sample(f, 3)
    other = R.choice([w for g in RFAM if g is not f for w in g if rkey(w) != rkey(f[0])])
    return it("Welches Wort reimt sich nicht? %s" % ", ".join(sorted(good + [other])), other, good,
              "%s reimen sich. %s klingt am Ende anders." % (", ".join(good), other))


def reim_back(R):
    a, b_ = R.choice(REIME)
    others = [x for p in REIME if p[1] != b_ for x in p if rkey(x) != rkey(b_)]
    w = R.sample(sorted(set(others) - {a}), 3)
    return it("Welches Wort reimt sich auf %s?" % b(b_), a, w, "%s und %s reimen sich." % (b_, a))


def rkey(w):
    w = w.lower()
    for a, b_ in (("ieh", "i"), ("ie", "i"), ("ee", "e"), ("eh", "e"), ("ah", "a"), ("oh", "o"), ("uh", "u"), ("ä", "e"), ("ß", "s"), ("ss", "s"), ("dt", "t")):
        w = w.replace(a, b_)
    if w.endswith("d"):
        w = w[:-1] + "t"
    ms = list(re.finditer(r"[aeiouöüy]+", w))
    if not ms:
        return w
    m = ms[-1]
    if len(ms) > 1 and re.search(r"e[lnr]?$", w) and m.group() == "e":
        m = ms[-2]
    return w[m.start():]


def reim(R):
    a, b_ = R.choice(REIME)
    others = [x for p in REIME if p[0] != a for x in p if rkey(x) != rkey(a)]
    w = R.sample(sorted(set(others) - {b_}), 3)
    return it("Welches Wort reimt sich auf %s?" % b(a), b_, w, "%s und %s reimen sich: Sie klingen am Ende gleich." % (a, b_))


def reimschema(R):
    p = R.sample(REIME, 2)
    if rkey(p[0][0]) == rkey(p[1][0]):
        return None
    kind = R.choice(["Paarreim", "Kreuzreim", "umarmender Reim"])
    A, Bp = p
    if kind == "Paarreim":
        ends = [A[0], A[1], Bp[0], Bp[1]]
        code = "aabb"
    elif kind == "Kreuzreim":
        ends = [A[0], Bp[0], A[1], Bp[1]]
        code = "abab"
    else:
        ends = [A[0], Bp[0], Bp[1], A[1]]
        code = "abba"
    w = [x for x in ("Paarreim", "Kreuzreim", "umarmender Reim", "Schweifreim") if x != kind]
    return it("Die vier Verse eines Gedichts enden auf: %s. Welches Reimschema liegt vor?" % " – ".join(ends), kind, w,
              "Die Endungen reimen sich nach dem Muster %s: Das ist ein %s." % (code, kind))


def cap1(x):
    return x[:1].upper() + x[1:]


# ================================================================ Kommasetzung (Klasse 5–8)
# (Hauptsatz normal, Hauptsatz nach Nebensatz, Konjunktion, Nebensatz)
NS = [("Wir bleiben zu Hause", "bleiben wir zu Hause", "weil", "es stark regnet"), ("Ich gehe ins Bett", "gehe ich ins Bett", "weil", "ich müde bin"),
      ("Lena freut sich", "freut sich Lena", "weil", "sie ein Tor geschossen hat"), ("Wir gehen schwimmen", "gehen wir schwimmen", "wenn", "die Sonne scheint"),
      ("Paul ruft an", "ruft Paul an", "sobald", "er zu Hause ist"), ("Ich lese ein Buch", "lese ich ein Buch", "während", "der Kuchen backt"),
      ("Mia kam nach Hause", "kam Mia nach Hause", "als", "es dunkel wurde"), ("Er spielt Fußball", "spielt er Fußball", "obwohl", "er erkältet ist"),
      ("Wir essen zu Abend", "essen wir zu Abend", "nachdem", "Papa gekocht hat"), ("Du musst die Hände waschen", "musst du die Hände waschen", "bevor", "du isst"),
      ("Ich nehme einen Schirm mit", "nehme ich einen Schirm mit", "falls", "es regnet"), ("Der Hund bellt", "bellt der Hund", "wenn", "es klingelt"),
      ("Wir sprechen leise", "sprechen wir leise", "damit", "das Baby nicht aufwacht"), ("Ben übt jeden Tag", "übt Ben jeden Tag", "damit", "er besser wird"),
      ("Sie lachte laut", "lachte sie laut", "als", "der Clown stolperte"), ("Die Straße ist nass", "ist die Straße nass", "weil", "es geregnet hat"),
      ("Ich komme mit", "komme ich mit", "wenn", "du mich abholst"), ("Wir warten im Auto", "warten wir im Auto", "bis", "der Regen aufhört"),
      ("Tim lernt Vokabeln", "lernt Tim Vokabeln", "da", "morgen ein Test ist"), ("Die Kinder spielen draußen", "spielen die Kinder draußen", "obwohl", "es kalt ist"),
      ("Oma strickt einen Schal", "strickt Oma einen Schal", "während", "sie Radio hört"), ("Der Zug fährt los", "fährt der Zug los", "sobald", "alle eingestiegen sind"),
      ("Ich sage Bescheid", "sage ich Bescheid", "wenn", "ich fertig bin"), ("Er rannte zum Bus", "rannte er zum Bus", "weil", "er spät dran war"),
      ("Wir machen eine Pause", "machen wir eine Pause", "nachdem", "wir zwei Stunden gewandert sind"), ("Das Licht geht an", "geht das Licht an", "wenn", "jemand vorbeigeht")]
DASS2 = [("Ich hoffe", "du kommst morgen", "du morgen kommst"), ("Mama sagt", "das Essen ist fertig", "das Essen fertig ist"),
         ("Wir wissen", "die Prüfung ist schwer", "die Prüfung schwer ist"), ("Lena glaubt", "der Film ist spannend", "der Film spannend ist"),
         ("Es ist wichtig", "alle helfen mit", "alle mithelfen"), ("Ich finde", "das Wetter ist schön", "das Wetter schön ist")]
AUFZ = [("Im Korb liegen", ["Äpfel", "Birnen", "Bananen", "Kirschen", "Pflaumen", "Trauben"]),
        ("Auf dem Tisch stehen", ["Teller", "Tassen", "Gläser", "Schüsseln", "Kannen"]),
        ("Im Zoo sehen wir", ["Löwen", "Affen", "Giraffen", "Zebras", "Pinguine", "Elefanten"]),
        ("In meiner Tasche sind", ["Hefte", "Stifte", "Bücher", "ein Lineal", "ein Radiergummi"]),
        ("Zum Geburtstag kommen", ["Lena", "Paul", "Mia", "Ben", "Emma", "Jonas"]),
        ("Im Garten blühen", ["Rosen", "Tulpen", "Nelken", "Lilien", "Dahlien"]),
        ("Wir brauchen noch", ["Milch", "Eier", "Mehl", "Zucker", "Butter"]),
        ("Am Strand sammeln wir", ["Muscheln", "Steine", "Federn", "Schneckenhäuser"])]
ANREDE = ["kommst du mit", "hast du meinen Stift gesehen", "hilf mir bitte", "das hast du toll gemacht", "räum bitte dein Zimmer auf",
          "kannst du mir die Butter geben", "wir warten auf dich", "pass gut auf dich auf"]
UMZU = [("Wir gehen in den Laden", "um Brot zu kaufen"), ("Sie lernt fleißig", "um die Prüfung zu bestehen"), ("Er steht früh auf", "um den Bus nicht zu verpassen"),
        ("Ich spare Geld", "um ein Fahrrad zu kaufen"), ("Paul ruft seine Oma an", "um ihr zu gratulieren"), ("Wir fahren ans Meer", "um uns zu erholen"),
        ("Mia geht in die Bibliothek", "um ein Buch auszuleihen"), ("Sie trainieren jeden Tag", "um das Spiel zu gewinnen"),
        ("Er öffnet das Fenster", "um frische Luft hereinzulassen"), ("Wir gehen früh los", "um pünktlich zu sein"), ("Sie schreibt eine Liste", "um nichts zu vergessen"),
        ("Tom fährt in die Stadt", "um seine Tante zu besuchen"), ("Ich trinke viel Wasser", "um gesund zu bleiben"), ("Sie nimmt den Schirm mit", "um nicht nass zu werden"),
        ("Wir üben das Lied", "um es beim Fest vorzutragen"), ("Er leiht sich ein Wörterbuch", "um die Vokabeln nachzuschlagen")]
OHNE = [("Er ging aus dem Haus", "ohne sich zu verabschieden"), ("Sie löste die Aufgabe", "ohne lange nachzudenken"), ("Tim aß den Kuchen", "ohne zu fragen"),
        ("Wir fuhren los", "ohne auf die Karte zu schauen"), ("Er half uns", "ohne lange zu zögern"), ("Sie verließ den Raum", "ohne ein Wort zu sagen"),
        ("Er spielte weiter", "statt seine Hausaufgaben zu machen"), ("Sie las ein Buch", "anstatt fernzusehen"), ("Wir gingen zu Fuß", "statt mit dem Bus zu fahren"),
        ("Er kaufte das Rad", "ohne es vorher auszuprobieren"), ("Sie lachte nur", "anstatt zu antworten"), ("Tim schlief ein", "ohne das Licht auszuschalten")]
APPO = [("Herr Meier", "unser Nachbar", "hat einen großen Hund"), ("Berlin", "die Hauptstadt Deutschlands", "hat viele Museen"),
        ("Frau Schulz", "meine Deutschlehrerin", "liest gern Krimis"), ("Bello", "unser Hund", "bellt jeden Morgen"),
        ("Der Rhein", "ein großer Fluss", "fließt durch Köln"), ("Goethe", "ein berühmter Dichter", "schrieb den Faust"),
        ("Hamburg", "eine Hafenstadt", "liegt an der Elbe"), ("Frau Krause", "unsere Klassenlehrerin", "fährt mit dem Rad zur Schule"),
        ("Der Brocken", "der höchste Berg im Harz", "ist oft im Nebel"), ("Paul", "mein bester Freund", "wohnt nebenan"),
        ("Die Zugspitze", "Deutschlands höchster Berg", "ist fast 3000 Meter hoch"), ("Mozart", "ein berühmter Komponist", "wurde in Salzburg geboren")]


def _komma_wrongs(R, right, cands):
    out = []
    for w in cands:
        if w != right and w not in out:
            out.append(w)
    return out if len(out) >= 3 else None


def komma(R, kinds=("ns", "aufz", "anrede", "umzu", "appo")):
    k = R.choice(kinds)
    if k == "ns":
        hs, hs2, kj, ns = R.choice(NS)
        if R.random() < 0.5:
            right = "%s, %s %s." % (hs, kj, ns)
            ws = ["%s %s %s." % (hs, kj, ns), "%s %s, %s." % (hs, kj, ns), "%s, %s, %s." % (hs, kj, ns)]
            why = "Vor der Konjunktion %s beginnt ein Nebensatz. Haupt- und Nebensatz trennt man durch ein Komma." % kj
        else:
            right = "%s %s, %s." % (cap1(kj), ns, hs2)
            ws = ["%s %s %s." % (cap1(kj), ns, hs2), "%s, %s %s." % (cap1(kj), ns, hs2), "%s %s %s, ." % (cap1(kj), ns, hs2)]
            ws[2] = "%s, %s, %s." % (cap1(kj), ns, hs2)
            why = "Steht der Nebensatz vorn, setzt man das Komma nach dem Nebensatz (nach dem Verb am Ende)."
    elif k == "dass":
        hs, ns_hs, ns = R.choice(DASS2)
        right = "%s, dass %s." % (hs, ns)
        ws = ["%s dass %s." % (hs, ns), "%s dass, %s." % (hs, ns), "%s, dass, %s." % (hs, ns)]
        why = "Vor dass steht ein Komma, weil dass einen Nebensatz einleitet."
    elif k == "aufz":
        fr, items = R.choice(AUFZ)
        xs = R.sample(items, R.choice([3, 4]))
        right = "%s %s und %s." % (fr, ", ".join(xs[:-1]), xs[-1])
        ws = ["%s %s, und %s." % (fr, ", ".join(xs[:-1]), xs[-1]), "%s %s und %s." % (fr, " ".join(xs[:-1]), xs[-1]), "%s, %s und %s." % (fr, ", ".join(xs[:-1]), xs[-1])]
        why = "Bei Aufzählungen trennt man die Glieder durch Kommas. Vor und steht kein Komma."
    elif k == "anrede":
        n = R.choice(NAMES)
        s = R.choice(ANREDE)
        end = "?" if s.startswith(("kommst", "hast", "kannst")) else "!"
        if R.random() < 0.5:
            right = "%s, %s%s" % (n, s, end)
            ws = ["%s %s%s" % (n, s, end), "%s, %s,%s" % (n, s, end), "%s %s, %s" % (n, s.split(" ")[0], " ".join(s.split(" ")[1:]) + end)]
        else:
            right = "%s, %s%s" % (cap1(s), n, end)
            ws = ["%s %s%s" % (cap1(s), n, end), "%s %s, %s%s" % (cap1(s.split(" ")[0]), " ".join(s.split(" ")[1:]), n, end), "%s,, %s%s" % (cap1(s), n, end)]
            ws[2] = "%s, %s, %s%s" % (cap1(s.split(" ")[0]), " ".join(s.split(" ")[1:]), n, end)
        why = "Die Anrede (%s) wird durch ein Komma vom übrigen Satz getrennt." % n
    elif k == "umzu":
        hs, iz = R.choice(UMZU + OHNE)
        right = "%s, %s." % (hs, iz)
        ws = ["%s %s." % (hs, iz), "%s, %s, %s." % (hs, iz.split(" ")[0], " ".join(iz.split(" ")[1:])), "%s %s, %s." % (hs, iz.split(" ")[0], " ".join(iz.split(" ")[1:]))]
        why = "Infinitivgruppen mit um zu, ohne zu oder statt zu trennt man durch ein Komma ab."
    else:
        a, ap, rest = R.choice(APPO)
        right = "%s, %s, %s." % (a, ap, rest)
        ws = ["%s %s %s." % (a, ap, rest), "%s, %s %s." % (a, ap, rest), "%s %s, %s." % (a, ap, rest)]
        why = "Eine Apposition (ein nachgestellter Zusatz zum Nomen) steht zwischen zwei Kommas."
    w = _komma_wrongs(R, right, ws)
    if not w:
        return None
    return it("Welcher Satz ist richtig geschrieben (Kommas)?", right, R.sample(w, 3), "Richtig: %s %s" % (right, why))


def komma_grund(R):
    k = R.choice(["ns", "aufz", "anrede", "umzu", "appo"])
    x = komma(R, (k,))
    if not x:
        return None
    right = x["c"][0]
    name = {"ns": "Haupt- und Nebensatz", "aufz": "Aufzählung", "anrede": "Anrede", "umzu": "Infinitivgruppe", "appo": "Apposition (Beisatz)"}[k]
    w = [v for kk, v in {"ns": "Haupt- und Nebensatz", "aufz": "Aufzählung", "anrede": "Anrede", "umzu": "Infinitivgruppe", "appo": "Apposition (Beisatz)"}.items() if kk != k]
    return it("Warum steht in diesem Satz ein Komma? %s" % right, name, R.sample(w, 3), x["e"])


# ================================================================ Groß- und Kleinschreibung (Klasse 5–6)
GROSS += [
    "Wir wünschen euch frohe Weihnachten und ein gutes neues Jahr.", "Beim Fußballspielen hat er sich das Knie verletzt.", "Das Gute an dem Plan ist die Zeit.",
    "Sie hat beim Wandern viel Neues entdeckt.", "Er erzählte mir etwas Spannendes.", "Ich gehe heute Nachmittag zum Training.",
    "Wir treffen uns am Freitagabend.", "Zum Lesen braucht er eine Brille.", "Vom vielen Laufen ist sie müde.",
    "Das Wichtigste ist, dass du pünktlich bist.", "Er hat nichts Falsches gesagt.", "Sie macht immer das Richtige.",
    "Am Morgen ist es noch kühl.", "Wir gehen morgen früh einkaufen.", "Beim Zuhören fällt mir das Lernen leichter.",
    "Er ist der Schnellste in der Klasse.", "Mit Lachen und Singen verging die Zeit.", "Wir haben allerlei Leckeres gegessen.",
    "Am Abend spielen wir Karten.", "Das Schwimmen im See ist verboten.", "Ich wünsche dir alles Liebe.", "Sie hat wenig Neues erfahren.",
    "Beim Kochen hilft mir mein Bruder.", "Das Turnen macht allen Kindern Spaß.", "Er hat etwas Wichtiges vergessen.", "Wir haben nichts Gutes gehört.",
    "Zum Malen brauchst du einen Pinsel.", "Am Sonntag gehen wir wandern.", "Sie freut sich auf das Wiedersehen.", "Vom Zuschauen allein lernt man nicht schwimmen.",
    "Er hat viel Interessantes erzählt.", "Wir sehen uns heute Morgen am Bahnhof.", "Das Beste kommt zum Schluss.", "Beim Aufräumen fand ich meinen Schlüssel.",
    "Das Singen im Chor tut gut.", "Sie wünscht sich etwas Kleines zum Geburtstag.", "Im Großen und Ganzen war der Tag schön.", "Am Mittwoch haben wir Sport.",
    "Nach dem Essen putzen wir die Zähne.", "Wir lachen über alles Mögliche.", "Ins Schwitzen kommt er schnell.", "Ich habe gestern Abend lange gelesen.",
    "Das Gelbe vom Ei ist der Dotter.", "Er bemüht sich um das Richtige.", "Beim Basteln entstehen tolle Sachen.", "Das Fahren ohne Licht ist gefährlich.",
]
GROSS_T.update({"frohe Weihnachten": ["Weihnachten"], "Beim Fußballspielen": ["Fußballspielen"], "Das Gute": ["Gute"], "viel Neues": ["Neues", "Wandern"],
                "etwas Spannendes": ["Spannendes"], "heute Nachmittag": ["Nachmittag"], "am Freitagabend": ["Freitagabend"], "Zum Lesen": ["Lesen"],
                "vielen Laufen": ["Laufen"], "Das Wichtigste": ["Wichtigste"], "nichts Falsches": ["Falsches"], "das Richtige": ["Richtige"],
                "Am Morgen": ["Morgen"], "morgen früh": ["morgen"], "Beim Zuhören": ["Zuhören", "Lernen"], "der Schnellste": ["Schnellste"],
                "Mit Lachen": ["Lachen", "Singen"], "allerlei Leckeres": ["Leckeres"], "Am Abend spielen": ["Abend"], "Das Schwimmen": ["Schwimmen"],
                "alles Liebe": ["Liebe"], "wenig Neues": ["Neues"], "Beim Kochen": ["Kochen"], "Das Turnen": ["Turnen"], "etwas Wichtiges": ["Wichtiges"],
                "nichts Gutes": ["Gutes"], "Zum Malen": ["Malen"], "Am Sonntag": ["Sonntag"], "das Wiedersehen": ["Wiedersehen"], "Vom Zuschauen": ["Zuschauen"],
                "viel Interessantes": ["Interessantes"], "heute Morgen": ["Morgen"], "Das Beste": ["Beste", "Schluss"], "Beim Aufräumen": ["Aufräumen"],
                "Das Singen": ["Singen"], "etwas Kleines": ["Kleines"], "Im Großen und Ganzen": ["Großen", "Ganzen"], "Am Mittwoch": ["Mittwoch"],
                "dem Essen": ["Essen"], "alles Mögliche": ["Mögliche"], "Ins Schwitzen": ["Schwitzen"], "gestern Abend": ["Abend"], "Das Gelbe": ["Gelbe"],
                "das Richtige.": ["Richtige"], "Beim Basteln": ["Basteln"], "Das Fahren": ["Fahren"]})


def gross_wort(R):
    s = R.choice(GROSS)
    words = [w for k, ws in GROSS_T.items() if k in s for w in ws if w[0].isupper()]
    if not words:
        return None
    t = R.choice(words)
    low = re.sub(r"\b%s\b" % t, t[0].lower() + t[1:], s, count=1)
    others = [w for w in re.findall(r"\b[a-zäöüß]{3,}\b", low) if w != t[0].lower() + t[1:]]
    if len(set(others)) < 3:
        return None
    w = R.sample(sorted(set(others)), 3)
    return item_cs("Welches Wort muss großgeschrieben werden? %s" % low, t[0].lower() + t[1:], w,
                   "Richtig ist: %s %s ist hier ein Nomen (oder ein nominalisiertes Wort) und wird großgeschrieben." % (s, t))


# ================================================================ Aktiv und Passiv
PV = [("repariert", "repariert", [("n", "Fahrrad"), ("n", "Auto"), ("f", "Tür"), ("m", "Stuhl")]),
      ("schreibt", "geschrieben", [("m", "Brief"), ("m", "Text"), ("f", "Karte")]), ("kocht", "gekocht", [("f", "Suppe"), ("n", "Essen")]),
      ("wäscht", "gewaschen", [("n", "Auto"), ("f", "Wäsche")]), ("backt", "gebacken", [("m", "Kuchen"), ("n", "Brot")]),
      ("malt", "gemalt", [("n", "Bild"), ("n", "Plakat")]), ("liest", "gelesen", [("n", "Buch"), ("f", "Zeitung")]),
      ("baut", "gebaut", [("n", "Haus"), ("m", "Turm"), ("n", "Baumhaus")]), ("öffnet", "geöffnet", [("f", "Tür"), ("n", "Fenster"), ("n", "Paket")]),
      ("putzt", "geputzt", [("n", "Fenster"), ("f", "Küche")]), ("füttert", "gefüttert", [("f", "Katze"), ("m", "Hund"), ("n", "Pferd")]),
      ("verkauft", "verkauft", [("n", "Fahrrad"), ("n", "Auto"), ("m", "Schrank")]), ("bringt", "gebracht", [("n", "Paket"), ("m", "Brief")])]
AGENT = [("der Vater", "vom Vater"), ("die Mutter", "von der Mutter"), ("der Hausmeister", "vom Hausmeister"), ("die Lehrerin", "von der Lehrerin"),
         ("das Kind", "vom Kind"), ("der Nachbar", "vom Nachbarn"), ("die Oma", "von der Oma"), ("der Postbote", "vom Postboten")]
NOMA = {"m": "der", "f": "die", "n": "das"}
AKKA2 = {"m": "den", "f": "die", "n": "das"}
PTENSE = ["Präsens", "Präteritum", "Perfekt", "Plusquamperfekt", "Futur I"]


def _passiv(obj, ag, part, t):
    s = "%s %s" % (cap1(NOMA[obj[0]]), obj[1])
    if t == "Präsens":
        return "%s wird %s %s." % (s, ag, part)
    if t == "Präteritum":
        return "%s wurde %s %s." % (s, ag, part)
    if t == "Perfekt":
        return "%s ist %s %s worden." % (s, ag, part)
    if t == "Plusquamperfekt":
        return "%s war %s %s worden." % (s, ag, part)
    return "%s wird %s %s werden." % (s, ag, part)


def passiv(R):
    v, part, objs = R.choice(PV)
    obj = R.choice(objs)
    a_nom, a_dat = R.choice(AGENT)
    act = "%s %s %s %s." % (cap1(a_nom), v, AKKA2[obj[0]], obj[1])
    right = _passiv(obj, a_dat, part, "Präsens")
    s = "%s %s" % (cap1(NOMA[obj[0]]), obj[1])
    ws = ["%s wird %s %s." % (s, a_nom, part), "%s wird %s %s." % (s, a_dat, v if v != part else part[:-1] + "en"), "%s hat %s %s." % (s, a_dat, part)]
    if R.random() < 0.6:
        return it("Wie heißt der Satz im Passiv? %s" % act, right, ws, "Passiv: Das Akkusativobjekt wird zum Subjekt. Form: werden + Partizip II, der Handelnde steht mit von. %s" % right)
    return it("Wie heißt der Satz im Aktiv? %s" % right, act, ["%s %s %s %s." % (cap1(NOMA[obj[0]]), obj[1], v, a_nom), "%s wird %s %s." % (cap1(a_nom), AKKA2[obj[0]] + " " + obj[1], part),
              "%s %s %s %s." % (cap1(a_nom), part, AKKA2[obj[0]], obj[1])], "Aktiv: Der Handelnde (%s) ist das Subjekt: %s" % (a_nom, act))


def aktiv_oder_passiv(R):
    v, part, objs = R.choice(PV)
    obj = R.choice(objs)
    a_nom, a_dat = R.choice(AGENT)
    if R.random() < 0.5:
        s = "%s %s %s %s." % (cap1(a_nom), v, AKKA2[obj[0]], obj[1])
        return it("Steht der Satz im Aktiv oder im Passiv? %s" % s, "Aktiv", ["Passiv", "Vorgangspassiv mit sein", "weder Aktiv noch Passiv"],
                  "Der Handelnde (%s) ist das Subjekt: Aktiv." % a_nom)
    t = R.choice(PTENSE)
    s = _passiv(obj, a_dat if R.random() < 0.6 else "", part, t).replace("  ", " ")
    return it("Steht der Satz im Aktiv oder im Passiv? %s" % s, "Passiv", ["Aktiv", "Futur im Aktiv", "Perfekt im Aktiv"],
              "Form von werden + Partizip II: Passiv. Im Mittelpunkt steht, was mit %s geschieht." % ("dem " + obj[1] if obj[0] != "f" else "der " + obj[1]))


def passiv_tempus(R):
    v, part, objs = R.choice(PV)
    obj = R.choice(objs)
    a_nom, a_dat = R.choice(AGENT)
    t = R.choice(PTENSE)
    if R.random() < 0.5:
        s = _passiv(obj, a_dat, part, t)
        return it("In welcher Zeitform steht der Passivsatz? %s" % s, t, R.sample([x for x in PTENSE if x != t], 3), "„%s“ steht im %s Passiv." % (s, t))
    right = _passiv(obj, a_dat, part, t)
    ws = [_passiv(obj, a_dat, part, x) for x in PTENSE if x != t]
    if t == "Perfekt":
        ws.append(right.replace(" worden.", " geworden."))
    return it("Setze ins Passiv, %s: %s %s %s %s." % (t, cap1(a_nom), v, AKKA2[obj[0]], obj[1]), right, R.sample(ws, 3),
              "Passiv %s: %s Im Perfekt und Plusquamperfekt heißt es worden (nicht geworden)." % (t, right))


# ================================================================ Relativpronomen
REL = {"Nom": {"m": "der", "f": "die", "n": "das", "pl": "die"}, "Akk": {"m": "den", "f": "die", "n": "das", "pl": "die"},
       "Dat": {"m": "dem", "f": "der", "n": "dem", "pl": "denen"}, "Gen": {"m": "dessen", "f": "deren", "n": "dessen", "pl": "deren"}}
REL_N = [("m", "Mann", "Männer"), ("f", "Frau", "Frauen"), ("n", "Kind", "Kinder"), ("m", "Hund", "Hunde"), ("f", "Katze", "Katzen"),
         ("n", "Pferd", "Pferde"), ("m", "Lehrer", "Lehrer"), ("f", "Lehrerin", "Lehrerinnen"), ("m", "Junge", "Jungen"), ("n", "Mädchen", "Mädchen"),
         ("m", "Nachbar", "Nachbarn"), ("f", "Ärztin", "Ärztinnen")]
REL_SG = {"Nom": "dort an der Ecke wartet", "Akk": "ich gestern gesehen habe", "Dat": "ich gestern geholfen habe", "Gen": "Fahrrad gestohlen wurde"}
REL_PL = {"Nom": "dort an der Ecke warten", "Akk": "ich gestern gesehen habe", "Dat": "ich gestern geholfen habe", "Gen": "Fahrräder gestohlen wurden"}
REL_K = {"Nom": "Nominativ", "Akk": "Akkusativ", "Dat": "Dativ", "Gen": "Genitiv"}


def relativ(R):
    g, sg, pl = R.choice(REL_N)
    k = R.choice(["Nom", "Akk", "Dat", "Gen"])
    plural = R.random() < 0.3
    if plural:
        head, rel, verb, gg = "Die %s" % pl, REL_PL[k], "sind", "pl"
    else:
        head, rel, verb, gg = "%s %s" % (cap1(NOMA[g]), sg), REL_SG[k], "ist", g
    if head.startswith(("Die Hunde", "Die Katzen", "Die Pferde", "Der Hund", "Die Katze", "Das Pferd")) and k == "Gen":
        rel = rel.replace("Fahrrad gestohlen wurde", "Futter nass geworden ist").replace("Fahrräder gestohlen wurden", "Futter nass geworden ist")
    a = REL[k][gg]
    w = [x for x in ("der", "die", "das", "den", "dem", "dessen", "deren", "denen") if x != a]
    pick = R.sample(w, 3)
    return it("%s, ___ %s, %s sehr nett. Welches Relativpronomen passt?" % (head, rel, verb), a, pick,
              "%s, %s %s, %s sehr nett. Das Relativpronomen richtet sich in Genus und Numerus nach %s, der Fall hängt vom Relativsatz ab (%s)." % (head, a, rel, verb, head, REL_K[k]))


# ================================================================ Adverbialsätze
ADV = [("Wir blieben drinnen, weil es stürmte.", "Kausalsatz", "weil"), ("Da der Bus ausfiel, kamen wir zu spät.", "Kausalsatz", "da"),
       ("Sie freute sich, weil sie gewonnen hatte.", "Kausalsatz", "weil"), ("Da es schon spät war, gingen wir nach Hause.", "Kausalsatz", "da"),
       ("Als das Licht ausging, schrien alle.", "Temporalsatz", "als"), ("Nachdem er gegessen hatte, legte er sich hin.", "Temporalsatz", "nachdem"),
       ("Bevor du gehst, schließ bitte das Fenster.", "Temporalsatz", "bevor"), ("Sobald der Regen aufhört, gehen wir los.", "Temporalsatz", "sobald"),
       ("Seit sie in Hamburg wohnt, segelt sie gern.", "Temporalsatz", "seit"), ("Während wir schliefen, schneite es.", "Temporalsatz", "während"),
       ("Falls du Hilfe brauchst, ruf mich an.", "Konditionalsatz", "falls"), ("Wenn du die Prüfung bestehst, bekommst du ein Fahrrad.", "Konditionalsatz", "wenn"),
       ("Sofern das Wetter gut ist, grillen wir.", "Konditionalsatz", "sofern"), ("Falls der Zug ausfällt, nehmen wir das Auto.", "Konditionalsatz", "falls"),
       ("Obwohl es regnete, gingen wir spazieren.", "Konzessivsatz", "obwohl"), ("Sie lächelte, obwohl sie traurig war.", "Konzessivsatz", "obwohl"),
       ("Obgleich er müde war, las er weiter.", "Konzessivsatz", "obgleich"), ("Wenngleich das Spiel verloren ging, war es spannend.", "Konzessivsatz", "wenngleich"),
       ("Sprich lauter, damit dich alle verstehen.", "Finalsatz", "damit"), ("Er spart, damit er sich ein Rad kaufen kann.", "Finalsatz", "damit"),
       ("Wir flüsterten, damit niemand aufwachte.", "Finalsatz", "damit"), ("Sie lernt Vokabeln, damit sie im Urlaub sprechen kann.", "Finalsatz", "damit"),
       ("Es regnete so stark, dass die Straße überflutet war.", "Konsekutivsatz", "so … dass"), ("Er lief schnell, sodass er den Bus noch erreichte.", "Konsekutivsatz", "sodass"),
       ("Der Film war so lustig, dass wir Tränen lachten.", "Konsekutivsatz", "so … dass"), ("Sie übte täglich, sodass sie bald fehlerfrei spielte.", "Konsekutivsatz", "sodass"),
       ("Er hielt sich fit, indem er jeden Tag joggte.", "Modalsatz", "indem"), ("Indem sie genau las, fand sie den Fehler.", "Modalsatz", "indem"),
       ("Wir sparen Strom, indem wir das Licht ausschalten.", "Modalsatz", "indem"), ("Sie lernte die Sprache, indem sie viele Filme sah.", "Modalsatz", "indem")]
ADV_W = {"Kausalsatz": "Grund (warum?)", "Temporalsatz": "Zeit (wann?)", "Konditionalsatz": "Bedingung (unter welcher Bedingung?)",
         "Konzessivsatz": "Einräumung / Gegengrund (trotz welchen Umstands?)", "Finalsatz": "Zweck, Absicht (wozu?)",
         "Konsekutivsatz": "Folge (mit welcher Folge?)", "Modalsatz": "Art und Weise (wie?)"}


def adverbialsatz(R):
    s, art, kj = R.choice(ADV)
    if R.random() < 0.6:
        return it("Welche Art von Adverbialsatz enthält der Satz? %s" % s, art, R.sample([x for x in ADV_W if x != art], 3),
                  "Die Konjunktion %s leitet einen %s ein. Er nennt %s." % (kj, art, ADV_W[art]))
    return it("Was drückt der Nebensatz aus? %s" % s, ADV_W[art], R.sample([v for k, v in ADV_W.items() if k != art], 3),
              "%s: Die Konjunktion %s zeigt %s." % (art, kj, ADV_W[art].split(" (")[0]))


# ================================================================ Konjunktiv
KII = [("war", "wäre"), ("hatte", "hätte"), ("wurde", "würde"), ("kam", "käme"), ("ging", "ginge"), ("wusste", "wüsste"), ("konnte", "könnte"),
       ("musste", "müsste"), ("durfte", "dürfte"), ("gab", "gäbe"), ("sah", "sähe"), ("fand", "fände"), ("las", "läse"), ("flog", "flöge"),
       ("lief", "liefe"), ("fuhr", "führe"), ("nahm", "nähme"), ("blieb", "bliebe"), ("trank", "tränke"), ("schrieb", "schriebe"),
       ("aß", "äße"), ("sprach", "spräche"), ("lag", "läge"), ("saß", "säße"), ("tat", "täte"), ("brachte", "brächte"), ("dachte", "dächte")]


def konj2(R):
    ind, k2 = R.choice(KII)
    ws = [ind, k2.replace("ä", "a").replace("ö", "o").replace("ü", "u") + ("t" if not k2.endswith("e") else "") if False else ind + "e", "würde " + ind]
    ws = [x for x in dict.fromkeys([ind, ind + "e" if not ind.endswith("e") else ind[:-1] + "en", k2 + "n" if not k2.endswith("n") else k2 + "t", "habe"]) if x != k2]
    return it("Wie heißt der Konjunktiv II zu %s (er/sie/es)?" % b(ind), k2, ws[:3],
              "Der Konjunktiv II wird vom Präteritum gebildet, oft mit Umlaut: %s → %s." % (ind, k2))


K1V = [("sein", "ist", "sei", "wäre"), ("haben", "hat", "habe", "hätte"), ("können", "kann", "könne", "könnte"), ("müssen", "muss", "müsse", "müsste"),
       ("wollen", "will", "wolle", "wollte"), ("wissen", "weiß", "wisse", "wüsste"), ("werden", "wird", "werde", "würde"), ("dürfen", "darf", "dürfe", "dürfte")]
K1S = [("sein", "Ich bin müde.", "müde"), ("sein", "Ich bin krank.", "krank"), ("haben", "Ich habe keine Zeit.", "keine Zeit"),
       ("haben", "Ich habe Hunger.", "Hunger"), ("können", "Ich kann heute nicht kommen.", "heute nicht kommen"),
       ("müssen", "Ich muss noch lernen.", "noch lernen"), ("wollen", "Ich will ins Kino gehen.", "ins Kino gehen"),
       ("wissen", "Ich weiß die Antwort.", "die Antwort"), ("werden", "Ich werde pünktlich sein.", "pünktlich sein"),
       ("dürfen", "Ich darf länger aufbleiben.", "länger aufbleiben"), ("sein", "Ich bin schon fertig.", "schon fertig"),
       ("können", "Ich kann gut schwimmen.", "gut schwimmen"), ("haben", "Ich habe den Bus verpasst.", "den Bus verpasst")]


def indirekte_rede(R):
    if R.random() < 0.5:
        v = R.choice([x for x in VERBEN if x[0] not in ("essen", "vergessen", "sitzen")])
        n = R.choice(NAMES)
        p = pron(n)
        k1 = v[0][:-2] + "e" if not v[0].endswith("ern") else v[0][:-1] + "e"
        direct = "„Ich %s %s.“" % (v[1], v[7])
        right = "%s sagt, %s %s %s." % (n, p, k1, v[7])
        ws = ["%s sagt, %s %s %s." % (n, p, v[3], v[7]), "%s sagt, %s %s %s." % (n, p, v[4], v[7]), "%s sagt, ich %s %s." % (n, v[1], v[7])]
        if k1 == v[3]:
            return None
        return it("Gib in indirekter Rede wieder: %s sagt: %s" % (n, direct), right, ws,
                  "In der indirekten Rede steht der Konjunktiv I: %s → %s. Das Pronomen ändert sich: ich → %s." % (v[3], k1, p))
    vb, sent, rest = R.choice(K1S)
    inf, ind, k1, k2 = next(x for x in K1V if x[0] == vb)
    n = R.choice(NAMES)
    p = pron(n)
    right = "%s sagt, %s %s %s." % (n, p, k1, rest) if vb not in ("wollen", "können", "müssen", "dürfen", "werden") else "%s sagt, %s %s %s." % (n, p, k1, rest)
    if vb in ("können", "müssen", "wollen", "dürfen", "werden"):
        rest_words = rest
        right = "%s sagt, %s %s %s." % (n, p, k1, rest_words)
    if vb == "haben" and rest.endswith("verpasst"):
        right = "%s sagt, %s %s %s." % (n, p, k1, rest)
    ws = ["%s sagt, %s %s %s." % (n, p, ind, rest), "%s sagt, %s %s %s." % (n, p, k2, rest), "%s sagt, ich %s %s." % (n, sent.split(" ")[1], rest)]
    if ws[1] == right:
        return None
    return it("Gib in indirekter Rede wieder: %s sagt: „%s“" % (n, sent.rstrip(".")) + "", right, ws,
              "Indirekte Rede mit Konjunktiv I: %s → %s." % (ind, k1))


# ================================================================ Metrum
METRUM = [("Gedicht", "Jambus"), ("Verstand", "Jambus"), ("Gesang", "Jambus"), ("allein", "Jambus"), ("Natur", "Jambus"), ("Beginn", "Jambus"),
          ("Geduld", "Jambus"), ("Verkehr", "Jambus"), ("Gebet", "Jambus"), ("Geschenk", "Jambus"), ("Vertrag", "Jambus"), ("Besuch", "Jambus"),
          ("Sonne", "Trochäus"), ("Rose", "Trochäus"), ("Mutter", "Trochäus"), ("Garten", "Trochäus"), ("Wolke", "Trochäus"), ("Himmel", "Trochäus"),
          ("Liebe", "Trochäus"), ("Schule", "Trochäus"), ("Winter", "Trochäus"), ("Abend", "Trochäus"), ("Vater", "Trochäus"), ("Blume", "Trochäus"),
          ("Königin", "Daktylus"), ("Ewigkeit", "Daktylus"), ("Heiligtum", "Daktylus"), ("wunderbar", "Daktylus"), ("Fröhlichkeit", "Daktylus"),
          ("Herrlichkeit", "Daktylus"), ("Seligkeit", "Daktylus"), ("Heimlichkeit", "Daktylus"), ("Dunkelheit", "Daktylus"), ("Einsamkeit", "Daktylus"),
          ("Paradies", "Anapäst"), ("Melodie", "Anapäst"), ("Harmonie", "Anapäst"), ("Poesie", "Anapäst"), ("Fantasie", "Anapäst"),
          ("Akrobat", "Anapäst"), ("Elefant", "Anapäst"), ("Telefon", "Anapäst"), ("Kompliment", "Anapäst"), ("Energie", "Anapäst")]
MET_D = {"Jambus": "unbetont – betont (x X)", "Trochäus": "betont – unbetont (X x)", "Daktylus": "betont – unbetont – unbetont (X x x)",
         "Anapäst": "unbetont – unbetont – betont (x x X)"}


def metrum(R):
    w, m = R.choice(METRUM)
    if R.random() < 0.7:
        return it("Welchem Versfuß entspricht die Betonung des Wortes %s?" % b(w), m, [x for x in MET_D if x != m],
                  "%s: %s. Das ist ein %s." % (w, MET_D[m], m))
    others = sample_other(R, [x[0] for x in METRUM if x[1] != m], set(), 3)
    return it("Welches Wort hat die Betonung %s (%s)?" % (MET_D[m], m), w, others, "%s: %s." % (w, MET_D[m]))


# ================================================================ Zitieren (Klasse 9)
ZITS = [("Der Himmel war grau und schwer", "Der Himmel war", "schwer"), ("Sie lief ohne ein Wort davon", "Sie lief", "davon"),
        ("Das Dorf lag still im Nebel", "Das Dorf lag", "im Nebel"), ("Er wartete vergeblich auf eine Antwort", "Er wartete", "auf eine Antwort"),
        ("Die Stadt schien niemals zu schlafen", "Die Stadt schien", "zu schlafen"), ("Ihre Stimme zitterte leicht", "Ihre Stimme", "leicht"),
        ("Der Brief blieb ungeöffnet auf dem Tisch", "Der Brief blieb", "auf dem Tisch"), ("Niemand wagte zu widersprechen", "Niemand wagte", "zu widersprechen"),
        ("Das Licht im Fenster erlosch langsam", "Das Licht", "langsam"), ("Er fühlte sich fremd in der eigenen Familie", "Er fühlte sich", "in der eigenen Familie"),
        ("Die Uhr tickte unerbittlich weiter", "Die Uhr tickte", "weiter"), ("Sie lachte, aber ihre Augen blieben ernst", "Sie lachte", "ernst"),
        ("Der Wald wirkte dunkel und bedrohlich", "Der Wald wirkte", "bedrohlich"), ("Am Morgen war alles anders", "Am Morgen", "anders"),
        ("Er schwieg den ganzen Abend", "Er schwieg", "Abend"), ("Die Straße war menschenleer", "Die Straße", "menschenleer")]


def zit_form(R):
    satz, a, e = R.choice(ZITS)
    z = R.randint(2, 48)
    k = R.choice(("wort", "aus", "vgl"))
    if k == "wort":
        q = "Du möchtest den Satz %s aus Zeile %d wörtlich zitieren. Welche Schreibweise ist richtig?" % (b(satz), z)
        r = "„%s“ (Z. %d)" % (satz, z)
        w = ["%s (Z. %d)" % (satz, z), "„%s“" % satz, "„%s (%d)“" % (satz, z)]
        ex = "Wörtliches Zitat: Anführungszeichen und Zeilenangabe."
    elif k == "aus":
        q = "Du zitierst aus Zeile %d nur Anfang und Ende von %s. Welche Schreibweise ist richtig?" % (z, b(satz))
        r = "„%s […] %s“ (Z. %d)" % (a, e, z)
        w = ["„%s … %s“ (Z. %d)" % (a, e, z), "„%s (…) %s“ (Z. %d)" % (a, e, z), "„%s %s“ (Z. %d)" % (a, e, z)]
        ex = "Auslassungen kennzeichnet man mit eckigen Klammern: […]."
    else:
        q = "Du gibst den Inhalt von Zeile %d (%s) mit eigenen Worten wieder. Wie verweist du?" % (z, b(satz))
        r = "(vgl. Z. %d)" % z
        w = ["„(Z. %d)“" % z, "(Zitat %d)" % z, "(siehe irgendwo)"]
        ex = "Sinngemäße Wiedergaben kennzeichnet man mit vgl."
    return it(q, r, w, ex)


def zit_zeile(R):
    z = R.randint(3, 60)
    k = R.choice(("f", "ff", "bis", "s"))
    if k == "f":
        return it("Was bedeutet die Angabe (Z. %d f.)?" % z, "Zeile %d und %d" % (z, z + 1), ["Zeile %d bis zum Ende" % z, "nur Zeile %d" % (z + 1), "Seite %d" % z],
                  "f. heißt: und die folgende Zeile.")
    if k == "ff":
        return it("Was bedeutet die Angabe (Z. %d ff.)?" % z, "Zeile %d und mehrere folgende Zeilen" % z, ["nur Zeile %d" % z, "Zeile %d und %d" % (z, z + 1), "Seite %d" % z],
                  "ff. heißt: und die folgenden Zeilen.")
    if k == "bis":
        n = R.randint(2, 6)
        return it("Wie gibst du die Zeilen %d bis %d an?" % (z, z + n), "(Z. %d–%d)" % (z, z + n), ["(Z. %d)" % z, "(Z. %d f.)" % (z + n), "(S. %d–%d)" % (z, z + n)],
                  "Mehrere Zeilen: erste und letzte Zeile mit Strich.")
    s = R.randint(5, 250)
    return it("Ein Zitat steht auf Seite %d in Zeile %d. Wie gibst du die Stelle an?" % (s, z), "(S. %d, Z. %d)" % (s, z),
              ["(Z. %d, S. %d)" % (s, z), "(%d/%d)" % (s, z), "(S. %d)" % z], "Bei Büchern gibt man Seite und Zeile an.")


# ================================================================ Mehrzahl: weitere Aufgabenformen
ZAHLW = ["zwei", "drei", "vier", "fünf", "sechs", "viele"]
ORT_MZ = ["Im Bild", "Auf dem Foto", "Im Bilderbuch", "Auf dem Plakat", "Auf der Seite", "Auf der Zeichnung"]


def mz_luecke(R):
    """Ergänze: ein Hund, zwei ___"""
    n = R.choice([x for x in NOMEN if x[2] != x[0]])
    bad = _bad_plurals(n)
    if len(bad) < 3:
        return None
    z = R.choice(ZAHLW[:5])
    e = UNBEST[n[1]] if isinstance(UNBEST, dict) and n[1] in UNBEST else ("eine" if n[1] == "f" else "ein")
    return it("Ergänze: %s %s, %s ___" % (e, b(n[0]), z), n[2], R.sample(bad, 3),
              "%s %s – %s %s. Nach einer Zahl steht die Mehrzahl." % (e, n[0], z, n[2]))


def mz_satz(R):
    """Im Garten sind drei ___ (Baum)."""
    n = R.choice([x for x in NOMEN if x[2] != x[0]])
    bad = _bad_plurals(n)
    if len(bad) < 3:
        return None
    o, z = R.choice(ORT_MZ), R.choice(ZAHLW[1:])
    v = "sind" if z != "viele" else "gibt es"
    q = "%s %s %s ___. (%s)" % (o, v, z, n[0]) if v == "sind" else "%s gibt es viele ___. (%s)" % (o, n[0])
    return it("Setze das Wort in der Mehrzahl ein: " + q, n[2], R.sample(bad, 3),
              "%s → die %s: %s" % (n[0], n[2], q.split(" (")[0].replace("___", n[2])))


def mz_welches(R, plural=True):
    """Welches Wort steht in der Mehrzahl? / in der Einzahl?"""
    xs = R.sample([x for x in NOMEN if x[2] != x[0] and x[0] not in [y[2] for y in NOMEN]], 4)
    if plural:
        right = "die " + xs[0][2]
        w = ["%s %s" % (ART[x[1]], x[0]) for x in xs[1:]]
        return it("Welches Wort steht in der <b>Mehrzahl</b>?", right, w,
                  "%s ist Mehrzahl (viele). Die anderen Wörter stehen in der Einzahl." % right)
    right = "%s %s" % (ART[xs[0][1]], xs[0][0])
    w = ["die " + x[2] for x in xs[1:]]
    return it("Welches Wort steht in der <b>Einzahl</b>?", right, w,
              "%s ist Einzahl (ein Ding). Die anderen Wörter stehen in der Mehrzahl." % right)


def mz_welches_e(R):
    return mz_welches(R, False)


MZ_ENDE = {"e": "-e", "en": "-en/-n", "er": "-er", "s": "-s", "0": "keine Endung"}


def _ende(n):
    s, p = n[0], n[2]
    base = umlaut(s) if p.startswith(umlaut(s)) and umlaut(s) != s else s
    if p == s or p == base:
        return "0"
    rest = p[len(base):] if p.startswith(base) else None
    if rest in ("en", "n"):
        return "en"
    if rest in ("e", "er", "s"):
        return rest
    return None


def mz_endung(R):
    """Welche Endung bekommt das Wort in der Mehrzahl?"""
    n = R.choice(NOMEN)
    k = _ende(n)
    if k is None:
        return None
    right = MZ_ENDE[k]
    w = [v for kk, v in MZ_ENDE.items() if kk != k]
    R.shuffle(w)
    um = " Dazu kommt ein Umlaut." if umlaut(n[0]) != n[0] and n[2].startswith(umlaut(n[0])) else ""
    return it("Welche Endung bekommt %s in der Mehrzahl?" % b("%s %s" % (ART[n[1]], n[0])), right, w[:3],
              "%s %s – die %s: %s.%s" % (ART[n[1]], n[0], n[2], right, um))


def mz_umlaut(R):
    """Welches Wort bekommt in der Mehrzahl einen Umlaut?"""
    yes = [x for x in NOMEN if umlaut(x[0]) != x[0] and x[2].startswith(umlaut(x[0]))]
    no = [x for x in NOMEN if umlaut(x[0]) != x[0] and not x[2].startswith(umlaut(x[0]))] + \
         [x for x in NOMEN if umlaut(x[0]) == x[0]]
    a = R.choice(yes)
    w = R.sample(no, 3)
    return it("Welches Wort bekommt in der Mehrzahl einen <b>Umlaut</b> (ä, ö, ü, äu)?", "%s %s" % (ART[a[1]], a[0]),
              ["%s %s" % (ART[x[1]], x[0]) for x in w],
              "%s %s – die %s. %s" % (ART[a[1]], a[0], a[2], "; ".join("%s – %s" % (x[0], x[2]) for x in w) + "."))


def mz_falsch(R):
    """Welches Paar ist falsch?"""
    xs = R.sample([x for x in NOMEN if x[2] != x[0]], 4)
    bad = _bad_plurals(xs[0])
    if not bad:
        return None
    wb = R.choice(bad)
    right = "%s %s – die %s" % (ART[xs[0][1]], xs[0][0], wb)
    w = ["%s %s – die %s" % (ART[x[1]], x[0], x[2]) for x in xs[1:]]
    return it("Bei welchem Paar ist die Mehrzahl <b>falsch</b>?", right, w,
              "Richtig heißt es: %s %s – die %s." % (ART[xs[0][1]], xs[0][0], xs[0][2]))


def mz_gleich(R):
    """Welches Wort sieht in der Mehrzahl gleich aus?"""
    same = [x for x in NOMEN if x[2] == x[0]]
    diff = [x for x in NOMEN if x[2] != x[0]]
    a = R.choice(same)
    w = R.sample(diff, 3)
    return it("Bei welchem Wort ändert sich in der Mehrzahl nur der Begleiter?", "%s %s" % (ART[a[1]], a[0]),
              ["%s %s" % (ART[x[1]], x[0]) for x in w],
              "%s %s – die %s: Nur der Begleiter wird zu die." % (ART[a[1]], a[0], a[2]))


# ================================================================ Wörtliche Rede: weitere Aufgabenformen
def _rede(R):
    s, z = R.choice(REDE)
    sp = R.choice(NAMES)
    vb = R.choice(REDE_V[z])
    if vb == "will wissen":
        vb = "fragt"
    return s, z, sp, vb


def rede_zeichen(R):
    """Welches Zeichen gehört an die Lücke?"""
    s, z, sp, vb = _rede(R)
    k = R.choice(["dp", "komma", "ende"])
    if k == "dp":
        q = "%s %s ___ „%s%s“" % (sp, vb, s, z)
        right, w, e = ":", [",", ".", "–"], "Der Begleitsatz steht vorn. Danach kommt ein Doppelpunkt."
    elif k == "komma":
        q = "„%s%s“ ___ %s %s." % (s, "" if z == "." else z, vb, sp)
        right, w, e = ",", [":", ".", "!"], "Der Begleitsatz steht hinten. Nach dem Anführungszeichen kommt ein Komma."
    else:
        if z == ".":
            return None
        q = "%s %s: „%s ___“" % (sp, vb, s)
        right = z
        w = [x for x in (".", "?", "!", ",") if x != z]
        e = "Das ist eine %s. Das Zeichen steht vor dem schließenden Anführungszeichen." % ("Frage" if z == "?" else "Aufforderung oder ein Ausruf")
    return it("Welches Zeichen gehört in die Lücke? " + q, right, w, e)


def rede_wer(R):
    """Was sagt die Person wörtlich?"""
    s, z, sp, vb = _rede(R)
    others = [x for x, _ in REDE if x != s]
    w = R.sample(others, 2) + ["%s %s" % (sp, vb)]
    if R.random() < 0.5:
        sent = "%s %s: „%s%s“" % (sp, vb, s, z)
    else:
        sent = "„%s%s“, %s %s." % (s, "" if z == "." else z, vb, sp)
    return it("Was sagt %s wörtlich? %s" % (sp, sent), s, w,
              "Die wörtliche Rede steht zwischen den Anführungszeichen: „%s“." % s)


def rede_begleit(R):
    """Wo steht der Begleitsatz?"""
    s, z, sp, vb = _rede(R)
    if R.random() < 0.5:
        sent, right = "%s %s: „%s%s“" % (sp, vb, s, z), "vor der wörtlichen Rede"
    else:
        sent, right = "„%s%s“, %s %s." % (s, "" if z == "." else z, vb, sp), "nach der wörtlichen Rede"
    w = [x for x in ("vor der wörtlichen Rede", "nach der wörtlichen Rede", "in der Mitte der Rede", "Es gibt keinen Begleitsatz.") if x != right]
    return it("Wo steht der Begleitsatz? %s" % sent, right, w,
              "Der Begleitsatz ist „%s %s“. Er steht %s." % (sp, vb, right))


def rede_umstellen(R):
    """Stelle um: Begleitsatz nach hinten / nach vorn."""
    s, z, sp, vb = _rede(R)
    zv = "" if z == "." else z
    if R.random() < 0.5:
        src = "%s %s: „%s%s“" % (sp, vb, s, z)
        right = "„%s%s“, %s %s." % (s, zv, vb, sp)
        w = ["„%s%s“, %s %s." % (s, z if z == "." else "", vb, sp) if z == "." else "„%s“%s %s %s." % (s, z, vb, sp),
             "„%s%s“ %s %s." % (s, zv, vb, sp), "%s „%s%s“, %s." % (vb.capitalize(), s, zv, sp)]
        q = "Stelle den Begleitsatz nach hinten: %s" % src
    else:
        src = "„%s%s“, %s %s." % (s, zv, vb, sp)
        right = "%s %s: „%s%s“" % (sp, vb, s, z)
        w = ["%s %s, „%s%s“" % (sp, vb, s, z), "%s %s „%s%s“" % (sp, vb, s, z), "%s %s: „%s“%s" % (sp, vb, s, z)]
        q = "Stelle den Begleitsatz nach vorn: %s" % src
    if len(set(w + [right])) < 4:
        return None
    return it(q, right, w, "Richtig: %s" % right)


def rede_falsch(R):
    """Welcher Satz ist falsch geschrieben?"""
    good = []
    while len(good) < 3:
        x = woertl_rede(R)
        if x and x["c"][x["a"]] not in good:
            good.append(x["c"][x["a"]])
    y = woertl_rede(R)
    if not y:
        return None
    bad = [c for i, c in enumerate(y["c"]) if i != y["a"]][0]
    return it("Welcher Satz ist <b>falsch</b> geschrieben?", bad, good,
              "Falsch ist: %s – Richtig wäre: %s" % (bad, y["c"][y["a"]]))
