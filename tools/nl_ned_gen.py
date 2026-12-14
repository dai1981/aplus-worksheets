# -*- coding: utf-8 -*-
"""Nederlands: probleemfuncties（maker(R, …) → item）。werkwoordspelling, meervoud, verkleinwoord, lettergrepen, zinsdelen…"""
import re
from nl_sci import it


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


# ------------------------------------------------------------ zwakke werkwoorden
# (infinitief, stam, laatste letter van de stam in de infinitief（voor ’t kofschip）)
VERBS = [
    ("werken", "werk", "k"), ("fietsen", "fiets", "s"), ("praten", "praat", "t"), ("antwoorden", "antwoord", "d"),
    ("wachten", "wacht", "t"), ("zetten", "zet", "t"), ("landen", "land", "d"), ("koken", "kook", "k"),
    ("maken", "maak", "k"), ("spelen", "speel", "l"), ("horen", "hoor", "r"), ("dansen", "dans", "s"),
    ("stoppen", "stop", "p"), ("poetsen", "poets", "s"), ("wonen", "woon", "n"), ("bellen", "bel", "l"), ("verven", "verf", "v"),
    ("reizen", "reis", "z"), ("schaatsen", "schaats", "s"), ("missen", "mis", "s"), ("hopen", "hoop", "p"), ("plakken", "plak", "k"),
    ("kloppen", "klop", "p"), ("blaffen", "blaf", "f"), ("redden", "red", "d"), ("melden", "meld", "d"), ("rusten", "rust", "t"),
    ("leren", "leer", "r"), ("tekenen", "teken", "n"), ("verhuizen", "verhuis", "z"), ("leven", "leef", "v"), ("beven", "beef", "v"),
    ("niezen", "nies", "z"), ("verdienen", "verdien", "n"), ("bestellen", "bestel", "l"), ("gebeuren", "gebeur", "r"),
    ("herhalen", "herhaal", "l"), ("ontmoeten", "ontmoet", "t"), ("vertellen", "vertel", "l"), ("beloven", "beloof", "v"),
    ("branden", "brand", "d"), ("haten", "haat", "t"), ("baden", "baad", "d"), ("roeien", "roei", "i"),
    ("huilen", "huil", "l"), ("kussen", "kus", "s"), ("kraken", "kraak", "k"), ("straffen", "straf", "f"),
    ("verbranden", "verbrand", "d"), ("ontdekken", "ontdek", "k"), ("verhuren", "verhuur", "r"),
    ("benoemen", "benoem", "m"), ("verwachten", "verwacht", "t"), ("beantwoorden", "beantwoord", "d"), ("geloven", "geloof", "v"),
    ("schudden", "schud", "d"), ("zaaien", "zaai", "i"), ("knippen", "knip", "p"), ("stofzuigen", "stofzuig", "g"),
]
NOGE = {"verhuizen", "verdienen", "bestellen", "gebeuren", "herhalen", "ontmoeten", "vertellen", "beloven", "geloven", "verbranden",
        "ontdekken", "verhuren", "benoemen", "verwachten", "beantwoorden"}
ZIJN = {"verhuizen": "Wij zijn vorige maand ___ (verhuizen).", "landen": "Het vliegtuig is net ___ (landen).",
        "gebeuren": "Wat is er gisteren ___ (gebeuren)?"}
TRANS = {"koken", "maken", "horen", "poetsen", "verven", "missen", "plakken", "melden", "leren", "tekenen", "verdienen", "bestellen",
         "herhalen", "vertellen", "beloven", "haten", "kussen", "straffen", "verbranden", "ontdekken", "verhuren", "benoemen", "verwachten",
         "beantwoorden", "geloven", "schudden", "zaaien", "knippen", "stofzuigen", "redden", "branden", "kraken"}
# aanvulling (en soms een eigen onderwerp) zodat de zinnen kloppen
COMP = {"werken": "in de tuin", "fietsen": "naar school", "praten": "met de juf", "antwoorden": "op de vraag", "wachten": "op de bus",
        "zetten": "thee", "landen": ("op Schiphol", ["Het vliegtuig"]), "koken": "het eten", "maken": "een tekening", "spelen": "buiten",
        "horen": "een vogel", "dansen": "op het feest", "stoppen": "bij het stoplicht", "poetsen": "de ramen", "wonen": "in Utrecht",
        "bellen": "met oma", "verven": "het hek", "reizen": "naar Spanje", "schaatsen": "op de vijver", "missen": "de trein",
        "hopen": "op mooi weer", "plakken": "een pleister", "kloppen": "op de deur", "blaffen": ("naar de postbode", ["De hond"]),
        "redden": "de kat", "melden": "het ongeluk", "rusten": "op de bank", "leren": "voor de toets", "tekenen": "een paard",
        "verhuizen": "naar Groningen", "leven": "gezond", "beven": "van de kou", "niezen": "door de stof", "verdienen": "geld",
        "bestellen": "een pizza", "gebeuren": ("vaak", ["Het"]), "herhalen": "de vraag", "ontmoeten": "een vriend",
        "vertellen": "een verhaal", "beloven": "het", "branden": ("in de open haard", ["Het vuur"]), "haten": "spruitjes",
        "baden": "in zee", "roeien": "over het meer", "huilen": "om de film", "kussen": "de baby", "kraken": ("bij elke stap", ["De vloer"]),
        "straffen": "de hond", "verbranden": "oud papier", "ontdekken": "een geheim", "verhuren": "fietsen", "benoemen": "de kleuren",
        "verwachten": "bezoek", "beantwoorden": "de mail", "geloven": "het verhaal", "schudden": "de fles", "zaaien": "bloemen",
        "knippen": "het papier", "stofzuigen": "de kamer"}
KOF = ("t", "k", "f", "s", "ch", "p", "x")
PLURAL_OK = {k for k, c in COMP.items() if not isinstance(c, tuple)}


def comp(v, plural=False):
    c = COMP[v[0]]
    if isinstance(c, tuple):
        return c[0], c[1]
    return c, None


SUBJ3 = ["Hij", "Zij", "Mijn broer", "De juf", "Het meisje", "Opa", "Mijn zus", "De buurman", "Lisa", "Daan"]
SUBJP = ["Wij", "De kinderen", "Mijn ouders", "Jullie", "De buren"]
ADV_NOW = ["vandaag", "nu", "elke dag", "vaak", "altijd"]
ADV_PAST = ["gisteren", "vorige week", "vanochtend", "in de vakantie", "gisteravond"]


def past_suffix(v):
    return "te" if v[2] in KOF else "de"


def past_sg(v):
    return v[1] + past_suffix(v)


def past_pl(v):
    return past_sg(v) + "n"


def present3(v):
    s = v[1]
    return s if s.endswith("t") else s + "t"


def vd(v):
    inf, s, last = v
    pre = "" if inf in NOGE else "ge"
    end = "" if s.endswith(("t", "d")) else ("t" if last in KOF else "d")
    return pre + s + end


def _wrong_forms(form, kind, v):
    s = v[1]
    out = set()
    if kind == "pres3":
        out |= {s + "d", s + "dt", s, s + "tt", v[0]}
    elif kind == "pres1":
        out |= {s + "t", s + "d", s + "dt", v[0]}
    elif kind == "past":
        other = "de" if form.endswith("te") else "te"
        out |= {s + other, s + "t", form + "n", s + ("dde" if other == "de" else "tte"), s + "d"}
    elif kind == "pastpl":
        other = "den" if form.endswith("ten") else "ten"
        out |= {s + other, form[:-1], v[0]}
    elif kind == "vd":
        base = form[:-1] if not s.endswith(("t", "d")) else form
        out |= {base + "d", base + "t", base + "dt", form[2:] if form.startswith("ge") else "ge" + form}
    out.discard(form)
    return sorted(x for x in out if x)


def ww_pres(R):
    """Hij ___ (fietsen) elke dag."""
    v = R.choice(VERBS)
    k = R.random()
    if k < 0.45:
        form, kind = present3(v), "pres3"
        c, sj = comp(v)
        q = "%s ___ (%s) %s. Welke vorm is goed?" % (R.choice(sj or SUBJ3), v[0], c)
        e = "Hij/zij: stam + t → %s + t = %s." % (v[1], form) if not v[1].endswith("t") else "De stam %s eindigt al op t; er komt geen tweede t bij." % v[1]
    elif k < 0.7:
        if v[0] not in PLURAL_OK:
            return None
        form, kind = v[1], "pres1"
        q = "Ik ___ (%s) %s. Welke vorm is goed?" % (v[0], comp(v)[0])
        e = "Bij ik gebruik je alleen de stam: %s." % form
    else:
        if v[0] not in PLURAL_OK:
            return None
        q = "___ jij %s? (%s) Welke vorm is goed?" % (comp(v)[0], v[0])
        form = v[1].capitalize()
        e = "Staat jij achter de persoonsvorm, dan komt er geen t achter de stam: %s jij." % form
        ws = pick4(R, form, [x.capitalize() for x in _wrong_forms(v[1], "pres1", v)])
        return it(q, form, ws, e) if ws else None
    ws = pick4(R, form, _wrong_forms(form, kind, v))
    return it(q, form, ws, e) if ws else None


def ww_past(R):
    v = R.choice(VERBS)
    c, sj = comp(v)
    plural = R.random() < 0.35 and not sj
    form = past_pl(v) if plural else past_sg(v)
    q = "%s ___ (%s) %s %s. Welke vorm is goed?" % (R.choice(sj or (SUBJP if plural else SUBJ3)), v[0], R.choice(ADV_PAST), c)
    last = v[2]
    rule = "De laatste letter van de stam (%s) zit %sin ’t kofschip, dus -%s." % (last, "" if last in KOF else "niet ", past_suffix(v))
    if v[1][-1] != last:
        rule += " Kijk naar de infinitief %s: daar staat een %s." % (v[0], last)
    ws = pick4(R, form, _wrong_forms(form, "pastpl" if plural else "past", v))
    return it(q, form, ws, rule + " Goed: %s." % form) if ws else None


def ww_vd(R):
    v = R.choice(VERBS)
    form = vd(v)
    if v[0] in ZIJN:
        q = ZIJN[v[0]].replace("?", ". Welke vorm is goed?") if v[0] != "gebeuren" else ZIJN[v[0]] + " Welke vorm is goed?"
        if v[0] != "gebeuren":
            q = ZIJN[v[0]] + " Welke vorm is goed?"
    else:
        c, sj = comp(v)
        if sj:
            q = "%s heeft gisteren %s ___ (%s). Welke vorm is goed?" % (sj[0], c, v[0])
        else:
            q = "%s gisteren %s ___ (%s). Welke vorm is goed?" % (R.choice(["Ik heb", "Wij hebben", "Hij heeft", "Zij hebben", "Jij hebt"]), c, v[0])
    if v[1].endswith(("t", "d")):
        e = "De stam %s eindigt al op %s; er komt niets bij: %s." % (v[1], v[1][-1], form)
    else:
        e = "Verleden tijd: %s, dus het voltooid deelwoord eindigt op %s: %s." % (past_sg(v), form[-1], form)
    if v[0] in NOGE:
        e += " Werkwoorden die al met be-, ge-, her-, ont- of ver- beginnen, krijgen geen extra ge-."
    ws = pick4(R, form, _wrong_forms(form, "vd", v))
    return it(q, form, ws, e) if ws else None


# ------------------------------------------------------------ d/t：worden, vinden, houden …（sterke werkwoorden, alleen tegenwoordige tijd）
DT = [("worden", "word", "morgen tien jaar"), ("vinden", "vind", "de film spannend"), ("houden", "houd", "van pannenkoeken"),
      ("rijden", "rijd", "naar Amsterdam"), ("snijden", "snijd", "het brood"), ("bieden", "bied", "hulp aan"), ("laden", "laad", "de vrachtwagen"),
      ("raden", "raad", "het antwoord"), ("verbinden", "verbind", "de draden"), ("verbieden", "verbied", "het spel"), ("vergoeden", "vergoed", "de schade"),
      ("wenden", "wend", "de boot")]


def ww_dt(R):
    inf, s, c = R.choice(DT)
    k = R.random()
    if k < 0.4:
        sj = R.choice(SUBJ3)
        q = "%s ___ (%s) %s. Welke vorm is goed?" % (sj, inf, c)
        form, e = s + "t", "Hij/zij: stam + t → %s + t = %s. De d van de stam blijft staan." % (s, s + "t")
    elif k < 0.7:
        q = "Ik ___ (%s) %s. Welke vorm is goed?" % (inf, c)
        form, e = s, "Bij ik schrijf je alleen de stam: %s (met d, want %s)." % (s, inf)
    else:
        q = "___ jij %s? (%s) Welke vorm is goed?" % (c, inf)
        form, e = s.capitalize(), "Jij staat achter de persoonsvorm: alleen de stam, %s jij." % s.capitalize()
        ws = [x.capitalize() for x in (s + "t", s[:-1] + "t", s[:-1] + "dt", inf)]
        ws = pick4(R, form, ws)
        return it(q, form, ws, e) if ws else None
    ws = pick4(R, form, [s + "t", s, s[:-1] + "t", s[:-1] + "dt", s + "dt", inf])
    return it(q, form, ws, e) if ws else None


# ------------------------------------------------------------ zinnen met markeringen: "[Mijn broer|ow] [fietst|pv] …"
MARK = re.compile(r"\[([^\[\]|]+)\|([^\[\]]+)\]")


def strip(s):
    return MARK.sub(lambda m: m.group(1), s)


def chunks(s):
    return [(m.group(1), m.group(2)) for m in MARK.finditer(s)]


def mark_find(R, rows, labels, ask):
    """rows: zinnen met [stuk|label]。ask: label → 'het onderwerp'。vraag: Wat is ___ in de zin?"""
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
    return it("Wat is %s in de zin: %s" % (ask[lab], strip(s)), ans, ws, "%s: %s." % (ask[lab][0].upper() + ask[lab][1:], ans))


def mark_name(R, rows, labels):
    """labels: label → naam。vraag: Wat is het onderstreepte deel?"""
    s = R.choice(rows)
    ch = [(t, l) for t, l in chunks(s) if l in labels]
    if not ch:
        return None
    t, l = R.choice(ch)
    q = MARK.sub(lambda m: "<u>%s</u>" % m.group(1) if m.group(1) == t and m.group(2) == l else m.group(1), s)
    ws = pick4(R, labels[l], [labels[x] for x in labels if labels[x] != labels[l]])
    if not ws:
        return None
    return it("Wat is het onderstreepte deel? %s" % q, labels[l], ws, "‘%s’ is %s." % (t, labels[l].lower() if not labels[l][0].isupper() or labels[l][1:2].islower() else labels[l]))


# ------------------------------------------------------------ spelling: welk woord is goed geschreven?
def spell(R, rows, stem="Welk woord is goed geschreven?"):
    """rows: [(goed, [fout, fout, fout…])]"""
    good, bad = R.choice(rows)
    ws = pick4(R, good, bad)
    return it(stem, good, ws, "Goed: %s." % good) if ws else None


def gap(R, rows):
    """rows: [(zin met ___, antwoord, [fout…], uitleg)]"""
    q, a, bad, e = R.choice(rows)
    ws = pick4(R, a, bad)
    return it(q, a, ws, e) if ws else None


def count_syll(R, words):
    """words: ['ba-naan', …]"""
    w = R.choice(words)
    n = w.count("-") + 1
    plain = w.replace("-", "")
    ws = pick4(R, str(n), [str(x) for x in (n - 1, n + 1, n + 2, n - 2) if x > 0])
    return it("Hoeveel klankgroepen (lettergrepen) heeft %s?" % b(plain), str(n), ws, "%s: %d klankgroepen." % (w, n))


def split_syll(R, words):
    w = R.choice(words)
    plain = w.replace("-", "")
    parts = w.split("-")
    if len(parts) < 2:
        return None
    bad = set()
    for i in range(1, len(plain)):
        cand = plain[:i] + "-" + plain[i:]
        if len(parts) == 2 and cand != w:
            bad.add(cand)
    if len(parts) > 2:
        for i in range(1, len(plain) - 1):
            for j in range(i + 1, len(plain)):
                c = plain[:i] + "-" + plain[i:j] + "-" + plain[j:]
                if c != w:
                    bad.add(c)
    bad = sorted(bad, key=lambda c: abs(c.index("-") - w.index("-")))[:8]
    ws = pick4(R, w, bad)
    return it("Hoe verdeel je %s in klankgroepen?" % b(plain), w, ws, "Je klapt: %s." % " – ".join(parts)) if ws else None


def abc_first(R, words):
    ws = R.sample(words, 4)
    first = sorted(ws)[0]
    return it("Welk woord komt het eerst in het alfabet? %s" % ", ".join(ws), first, [w for w in ws if w != first],
              "Op alfabetische volgorde: %s." % ", ".join(sorted(ws)))


def abc_next(R):
    A = "abcdefghijklmnopqrstuvwxyz"
    i = R.randrange(1, 24)
    c = A[i]
    if R.random() < 0.5:
        ws = pick4(R, A[i + 1], [A[i - 1], A[i + 2], A[(i + 3) % 26], A[(i + 5) % 26]])
        return it("Welke letter komt in het alfabet direct na %s?" % b(c), A[i + 1], ws, "… %s, %s …" % (c, A[i + 1]))
    ws = pick4(R, A[i - 1], [A[i + 1], A[i - 2] if i > 1 else "z", A[(i + 2) % 26], A[(i + 4) % 26]])
    return it("Welke letter komt in het alfabet direct voor %s?" % b(c), A[i - 1], ws, "… %s, %s …" % (A[i - 1], c))


def rhyme(R, groups):
    """groups: [[woorden die rijmen], …]"""
    g = R.choice(groups)
    a, ans = R.sample(g, 2)
    other = [w for h in groups if h is not g for w in h]
    ws = pick4(R, ans, R.sample(other, 6))
    return it("Welk woord rijmt op %s?" % b(a), ans, ws, "%s en %s rijmen: ze klinken aan het eind hetzelfde." % (a, ans)) if ws else None


def rhyme_odd(R, groups):
    g = R.choice([h for h in groups if len(h) >= 3])
    three = R.sample(g, 3)
    other = R.choice([w for h in groups if h is not g for w in h])
    opts = three + [other]
    return it("Welk woord rijmt NIET op de andere drie? %s" % ", ".join(sorted(opts)), other, three, "%s rijmen; %s niet." % (", ".join(three), other))


def first_letter(R, words):
    w = R.choice(words)
    c = w[0]
    near = {"b": "dpv", "d": "btp", "p": "bdt", "k": "gtc", "m": "nwl", "n": "mrl", "v": "fwb", "f": "vsh", "s": "zfc", "z": "svj", "w": "vmj",
            "r": "lnh", "l": "rnk", "t": "dpk", "h": "kgr", "g": "khj", "j": "igy", "o": "aue", "a": "oei", "e": "aio", "i": "eyj", "u": "oei"}
    ws = pick4(R, c, list(near.get(c, "abcd")) + ["e", "a"])
    return it("Met welke letter begint %s?" % b(w), c, ws, "%s begint met de klank %s." % (w, c)) if ws else None


def last_letter(R, words):
    w = R.choice(words)
    c = w[-1]
    ws = pick4(R, c, [x for x in "tdkpnmslre" if x != c])
    return it("Met welke letter eindigt %s?" % b(w), c, ws, "Aan het eind van %s schrijf je %s." % (w, c)) if ws else None
