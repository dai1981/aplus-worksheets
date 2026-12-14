# -*- coding: utf-8 -*-
"""Svenska: problemfunktioner（maker(R, …) → item）。verbformer, plural, komparation, markerade meningar, stavning…"""
import re
from se_sci import it


def b(w):
    return "<b>%s</b>" % w


def pick4(R, ans, wrong):
    w = []
    for x in wrong:
        if x != ans and x not in w:
            w.append(x)
    if len(w) < 3:
        return None
    return R.sample(w, 3)


# ------------------------------------------------------------ verb: (infinitiv, presens, preteritum, supinum, felaktiga former)
VERB = [
    ("hoppa", "hoppar", "hoppade", "hoppat"), ("leka", "leker", "lekte", "lekt"), ("läsa", "läser", "läste", "läst"), ("cykla", "cyklar", "cyklade", "cyklat"),
    ("köpa", "köper", "köpte", "köpt"), ("ringa", "ringer", "ringde", "ringt"), ("spela", "spelar", "spelade", "spelat"), ("bygga", "bygger", "byggde", "byggt"),
    ("tro", "tror", "trodde", "trott"), ("bo", "bor", "bodde", "bott"), ("sy", "syr", "sydde", "sytt"), ("titta", "tittar", "tittade", "tittat"),
    ("springa", "springer", "sprang", "sprungit"), ("skriva", "skriver", "skrev", "skrivit"), ("sitta", "sitter", "satt", "suttit"),
    ("dricka", "dricker", "drack", "druckit"), ("äta", "äter", "åt", "ätit"), ("se", "ser", "såg", "sett"), ("gå", "går", "gick", "gått"),
    ("ta", "tar", "tog", "tagit"), ("ge", "ger", "gav", "gett"), ("få", "får", "fick", "fått"), ("komma", "kommer", "kom", "kommit"),
    ("sova", "sover", "sov", "sovit"), ("flyga", "flyger", "flög", "flugit"), ("bita", "biter", "bet", "bitit"), ("sjunga", "sjunger", "sjöng", "sjungit"),
    ("vinna", "vinner", "vann", "vunnit"), ("hålla", "håller", "höll", "hållit"), ("stå", "står", "stod", "stått"), ("gråta", "gråter", "grät", "gråtit"),
    ("skratta", "skrattar", "skrattade", "skrattat"), ("simma", "simmar", "simmade", "simmat"), ("måla", "målar", "målade", "målat"),
    ("glömma", "glömmer", "glömde", "glömt"), ("tänka", "tänker", "tänkte", "tänkt"), ("hjälpa", "hjälper", "hjälpte", "hjälpt"),
    ("bära", "bär", "bar", "burit"), ("frysa", "fryser", "frös", "frusit"), ("finna", "finner", "fann", "funnit"),
]
STRONG = {"springa", "skriva", "sitta", "dricka", "äta", "se", "gå", "ta", "ge", "få", "komma", "sova", "flyga", "bita", "sjunga",
          "vinna", "hålla", "stå", "gråta", "bära", "frysa", "finna"}
FORM = {1: "presens", 2: "preteritum", 3: "supinum"}


def _wrong(v, k):
    inf, pr, pt, su = v
    stem = inf[:-1] if inf.endswith("a") else inf
    w = [x for x in (inf, pr, pt, su) if x != v[k]]
    if len(stem) < 3:
        return w
    if k == 2:
        w += [stem + "ade", stem + "de", stem + "te"]
    if k == 3:
        w += [stem + "at", stem + "it", pt + "it"]
    if k == 1:
        w += [stem + "ar", inf + "r"]
    return [x for x in w if x != v[k]]


def verbform(R, kinds=(1, 2, 3), strong=None):
    pool = [v for v in VERB if strong is None or (v[0] in STRONG) == strong]
    v = R.choice(pool)
    k = R.choice(kinds)
    ws = pick4(R, v[k], _wrong(v, k))
    if not ws:
        return None
    if k == 3:
        q = "Fyll i: Jag har ___ (%s)." % v[0]
    elif k == 2:
        q = "Vilken form är preteritum (dåtid) av %s?" % b(v[0])
    else:
        q = "Vilken form är presens (nutid) av %s?" % b(v[0])
    return it(q, v[k], ws, "%s – %s – %s – %s." % v)


def verbtyp(R):
    v = R.choice(VERB)
    a = "starkt verb" if v[0] in STRONG else "svagt verb"
    return it("Är %s ett starkt eller ett svagt verb? (%s – %s – %s)" % (b(v[0]), v[1], v[2], v[3]), a,
              ["oregelbundet substantiv", "adjektiv", "starkt verb" if a == "svagt verb" else "svagt verb"],
              "Ett starkt verb byter vokal i preteritum (skriva – skrev), ett svagt verb får -de, -te eller -dde (hoppa – hoppade)." )


# ------------------------------------------------------------ substantiv: (genus, obestämd sg, bestämd sg, obestämd pl, bestämd pl)
NOUN = [
    ("en", "katt", "katten", "katter", "katterna"), ("en", "bil", "bilen", "bilar", "bilarna"), ("en", "flicka", "flickan", "flickor", "flickorna"),
    ("en", "pojke", "pojken", "pojkar", "pojkarna"), ("ett", "hus", "huset", "hus", "husen"), ("ett", "äpple", "äpplet", "äpplen", "äpplena"),
    ("ett", "barn", "barnet", "barn", "barnen"), ("en", "bok", "boken", "böcker", "böckerna"), ("en", "fot", "foten", "fötter", "fötterna"),
    ("en", "hand", "handen", "händer", "händerna"), ("en", "man", "mannen", "män", "männen"), ("en", "mus", "musen", "möss", "mössen"),
    ("ett", "bord", "bordet", "bord", "borden"), ("ett", "öga", "ögat", "ögon", "ögonen"), ("ett", "öra", "örat", "öron", "öronen"),
    ("en", "stol", "stolen", "stolar", "stolarna"), ("en", "sko", "skon", "skor", "skorna"), ("ett", "träd", "trädet", "träd", "träden"),
    ("en", "gata", "gatan", "gator", "gatorna"), ("en", "tand", "tanden", "tänder", "tänderna"), ("en", "gås", "gåsen", "gäss", "gässen"),
    ("ett", "land", "landet", "länder", "länderna"), ("en", "fisk", "fisken", "fiskar", "fiskarna"), ("ett", "fönster", "fönstret", "fönster", "fönstren"),
    ("en", "lampa", "lampan", "lampor", "lamporna"), ("ett", "bi", "biet", "bin", "bina"), ("en", "lärare", "läraren", "lärare", "lärarna"),
    ("ett", "kök", "köket", "kök", "köken"), ("en", "stad", "staden", "städer", "städerna"), ("en", "bonde", "bonden", "bönder", "bönderna"),
]


def genus(R):
    n = R.choice(NOUN)
    return it("Heter det en eller ett %s?" % b(n[1]), n[0], [x for x in ("en", "ett", "den", "det") if x != n[0]],
              "Det heter %s %s (%s)." % (n[0], n[1], n[2]))


def plural(R):
    g, sg, best, pl, bpl = R.choice(NOUN)
    w = [sg + "ar", sg + "er", sg + "or", sg + "n", best, bpl]
    w = [x for x in w if x != pl]
    ws = pick4(R, pl, w)
    return it("Vad heter %s %s i plural? (en/ett …, flera …)" % (g, b(sg)), pl, ws, "En/ett %s – flera %s." % (sg, pl)) if ws else None


def bestamd(R, k=None):
    g, sg, best, pl, bpl = R.choice(NOUN)
    k = k or R.choice((2, 4))
    form = {2: "bestämd form singular", 4: "bestämd form plural"}[k]
    ans = (g, sg, best, pl, bpl)[k]
    w = [x for x in (sg, best, pl, bpl, sg + "en", sg + "et", pl + "na", sg + "erna") if x != ans]
    ws = pick4(R, ans, w)
    return it("Vilken är %s av %s %s?" % (form, g, b(sg)), ans, ws, "%s %s – %s – %s – %s." % (g, sg, best, pl, bpl)) if ws else None


# ------------------------------------------------------------ adjektiv: komparation
ADJ = [("stor", "större", "störst"), ("liten", "mindre", "minst"), ("bra", "bättre", "bäst"), ("dålig", "sämre", "sämst"),
       ("gammal", "äldre", "äldst"), ("ung", "yngre", "yngst"), ("lång", "längre", "längst"), ("hög", "högre", "högst"),
       ("snabb", "snabbare", "snabbast"), ("rolig", "roligare", "roligast"), ("varm", "varmare", "varmast"), ("kall", "kallare", "kallast"),
       ("glad", "gladare", "gladast"), ("tung", "tyngre", "tyngst"), ("mycket", "mer", "mest"), ("många", "fler", "flest"),
       ("låg", "lägre", "lägst"), ("ny", "nyare", "nyast"), ("smart", "smartare", "smartast"), ("trött", "tröttare", "tröttast")]


def kompar(R):
    a, k, s = R.choice(ADJ)
    i = R.choice((1, 2))
    ans = (a, k, s)[i]
    w = [a + "are", a + "ast", a + "re", a + "st", "mer " + a, "mest " + a, k, s, a]
    ws = pick4(R, ans, [x for x in w if x != ans])
    q = "Vilken är %s av %s?" % ("komparativ (jämförelse)" if i == 1 else "superlativ (högsta grad)", b(a))
    return it(q, ans, ws, "%s – %s – %s." % (a, k, s)) if ws else None


# ------------------------------------------------------------ markerade meningar: [ord|etikett]
MARK = re.compile(r"\[([^\]|]+)\|([a-zåäö]+)\]")


def strip(s):
    return MARK.sub(lambda m: m.group(1), s)


def chunks(s):
    return [(m.group(1), m.group(2)) for m in MARK.finditer(s)]


def mark_find(R, rows, labels, ask):
    """ask: etikett → 'subjektet'。fråga: Vad är ___ i meningen?"""
    s = R.choice(rows)
    ch = chunks(s)
    labs = [l for _, l in ch if l in ask]
    if not labs:
        return None
    lab = R.choice(labs)
    ans = [t for t, l in ch if l == lab][0]
    same = {w for t, l in ch if l == lab for w in t.split()}
    other = [t for t, l in ch if l != lab]
    words = [w.strip(",.?!") for w in strip(s).split() if w.strip(",.?!") not in same]
    ws = pick4(R, ans, other + words)
    if not ws:
        return None
    return it("Vad är %s i meningen: %s" % (ask[lab], strip(s)), ans, ws, "%s: %s." % (ask[lab][0].upper() + ask[lab][1:], ans))


def mark_name(R, rows, labels, extra=()):
    """labels: etikett → namn。fråga: Vad är det understrukna ordet?"""
    s = R.choice(rows)
    ch = [(t, l) for t, l in chunks(s) if l in labels]
    if not ch:
        return None
    t, l = R.choice(ch)
    q = MARK.sub(lambda m: "<u>%s</u>" % m.group(1) if m.group(1) == t and m.group(2) == l else m.group(1), s)
    ws = pick4(R, labels[l], [labels[x] for x in labels if labels[x] != labels[l]] + [x for x in extra if x != labels[l]])
    if not ws:
        return None
    return it("Vad är den understrukna delen? %s" % q, labels[l], ws, "”%s” är %s." % (t, labels[l]))


# ------------------------------------------------------------ stavning och luckor
def spell(R, rows, stem="Vilket ord är rätt stavat?"):
    good, bad = R.choice(rows)
    ws = pick4(R, good, bad)
    return it(stem, good, ws, "Rätt: %s." % good) if ws else None


def gap(R, rows):
    """rows: [(mening med ___, svar, [fel…], förklaring)]"""
    q, a, bad, e = R.choice(rows)
    ws = pick4(R, a, bad)
    return it(q, a, ws, e) if ws else None


def abc_first(R, words):
    ws = R.sample(words, 4)
    a = sorted(ws, key=lambda w: w.lower().translate(str.maketrans("åäö", "{|}")))[0]
    return it("Vilket ord kommer först i alfabetisk ordning?", a, [w for w in ws if w != a], "I alfabetet kommer %s först." % a)


def abc_last(R, words):
    ws = R.sample(words, 4)
    a = sorted(ws, key=lambda w: w.lower().translate(str.maketrans("åäö", "{|}")))[-1]
    return it("Vilket ord kommer sist i alfabetisk ordning?", a, [w for w in ws if w != a], "Å, Ä och Ö kommer sist i alfabetet. Här kommer %s sist." % a)


ALFA = "abcdefghijklmnopqrstuvwxyzåäö"


def abc_next(R):
    i = R.randrange(0, len(ALFA) - 1)
    a = ALFA[i + 1]
    w = [ALFA[j] for j in (i - 1, i + 2, i + 3, i + 4) if 0 <= j < len(ALFA) and j != i + 1]
    ws = pick4(R, a.upper(), [x.upper() for x in w])
    return it("Vilken bokstav kommer efter %s?" % b(ALFA[i].upper()), a.upper(), ws, "%s kommer efter %s." % (a.upper(), ALFA[i].upper())) if ws else None


def rhyme(R, groups):
    keys = sorted(groups)
    k = R.choice(keys)
    a, cue = R.sample(groups[k], 2)
    other = [w for kk in keys if kk != k for w in groups[kk]]
    return it("Vilket ord rimmar på %s?" % b(cue), a, R.sample(other, 3), "%s och %s rimmar." % (cue, a))


VOK = set("aeiouyåäö")


def syll(w):
    return sum(1 for c in w if c in VOK)


def count_syll(R, words):
    w = R.choice(words)
    n = syll(w)
    ws = pick4(R, str(n), [str(x) for x in (n - 1, n + 1, n + 2, n + 3) if x > 0 and x != n])
    return it("Hur många stavelser har ordet %s?" % b(w), str(n), ws, "%s har %d stavelse%s (lika många som vokalerna)." % (w, n, "" if n == 1 else "r")) if ws else None
