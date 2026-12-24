# -*- coding: utf-8 -*-
"""
German for English speakers: verb engine, nouns, articles and cases, adjective endings, vocabulary makers.
German is the same on the US and UK pages (Germany German); setup() exists for symmetry with fl_es.
Persons: 0 ich, 1 du, 2 er / sie / es, 3 wir, 4 ihr, 5 sie / Sie.
Tenses: pres, prat (Präteritum), perf (Perfekt), plus (Plusquamperfekt), fut (Futur I), k2 (Konjunktiv II: würde + infinitive or own form).
form(v, t, p) -> (finite, rest): rest is the separable prefix, the participle or the infinitive that goes to the end of the clause.
"""
import re
from fl_core import word_class, item, near, pairs_maker
import fl_de_vocab as VOC

REG = "de"


def setup(region):
    global REG
    REG = region


def b(s):
    return "<b>%s</b>" % s


def cap(s):
    return s[0].upper() + s[1:] if s else s


PERS = [0, 1, 2, 3, 4, 5]
PRON = ["ich", "du", "er", "wir", "ihr", "sie"]
PNAME = ["ich (I)", "du (you, informal)", "er / sie / es (he / she / it)", "wir (we)", "ihr (you, informal plural)", "sie / Sie (they / you, formal)"]
TNAME = {"pres": "present", "prat": "simple past (Präteritum)", "perf": "perfect (Perfekt)", "plus": "pluperfect", "fut": "future",
         "k2": "Konjunktiv II (would)"}
TSHORT = {"pres": "present", "prat": "simple past", "perf": "perfect", "plus": "pluperfect", "fut": "future", "k2": "Konjunktiv II"}

# ------------------------------------------------------------------ verbs
# (infinitive, du / er if the stem changes, Präteritum ich-form ("" = regular weak), Partizip II, aux h / s, separable prefix,
#  German complement, English verb, English past, English complement)
VL = [
 ("spielen", "", "", "gespielt", "h", "", "Fußball", "play", "played", "soccer"),
 ("machen", "", "", "gemacht", "h", "", "die Hausaufgaben", "do", "did", "the homework"),
 ("kaufen", "", "", "gekauft", "h", "", "Brot", "buy", "bought", "bread"),
 ("wohnen", "", "", "gewohnt", "h", "", "in Berlin", "live", "lived", "in Berlin"),
 ("lernen", "", "", "gelernt", "h", "", "Deutsch", "learn", "learned", "German"),
 ("hören", "", "", "gehört", "h", "", "Musik", "listen", "listened", "to music"),
 ("kochen", "", "", "gekocht", "h", "", "Nudeln", "cook", "cooked", "pasta"),
 ("sagen", "", "", "gesagt", "h", "", "die Wahrheit", "tell", "told", "the truth"),
 ("fragen", "", "", "gefragt", "h", "", "den Lehrer", "ask", "asked", "the teacher"),
 ("brauchen", "", "", "gebraucht", "h", "", "einen Stift", "need", "needed", "a pen"),
 ("suchen", "", "", "gesucht", "h", "", "den Schlüssel", "look", "looked", "for the key"),
 ("zeigen", "", "", "gezeigt", "h", "", "die Fotos", "show", "showed", "the photos"),
 ("tanzen", "", "", "getanzt", "h", "", "auf der Party", "dance", "danced", "at the party"),
 ("schicken", "", "", "geschickt", "h", "", "eine Nachricht", "send", "sent", "a message"),
 ("besuchen", "", "", "besucht", "h", "", "meine Oma", "visit", "visited", "my grandma"),
 ("erzählen", "", "", "erzählt", "h", "", "eine Geschichte", "tell", "told", "a story"),
 ("studieren", "", "", "studiert", "h", "", "Medizin", "study", "studied", "medicine"),
 ("reparieren", "", "", "repariert", "h", "", "das Fahrrad", "repair", "repaired", "the bike"),
 ("reisen", "", "", "gereist", "s", "", "nach Italien", "travel", "traveled", "to Italy"),
 ("arbeiten", "", "", "gearbeitet", "h", "", "im Garten", "work", "worked", "in the garden"),
 ("warten", "", "", "gewartet", "h", "", "auf den Bus", "wait", "waited", "for the bus"),
 ("öffnen", "", "", "geöffnet", "h", "", "das Fenster", "open", "opened", "the window"),
 ("putzen", "", "", "geputzt", "h", "", "die Küche", "clean", "cleaned", "the kitchen"),
 ("malen", "", "", "gemalt", "h", "", "ein Bild", "paint", "painted", "a picture"),
 ("bezahlen", "", "", "bezahlt", "h", "", "die Rechnung", "pay", "paid", "the bill"),
 ("benutzen", "", "", "benutzt", "h", "", "ein Wörterbuch", "use", "used", "a dictionary"),
 ("wandern", "", "", "gewandert", "s", "", "in den Bergen", "hike", "hiked", "in the mountains"),
 ("klettern", "", "", "geklettert", "s", "", "auf den Baum", "climb", "climbed", "the tree"),
 ("lachen", "", "", "gelacht", "h", "", "über den Witz", "laugh", "laughed", "at the joke"),
 ("glauben", "", "", "geglaubt", "h", "", "die Geschichte", "believe", "believed", "the story"),
 ("feiern", "", "", "gefeiert", "h", "", "den Geburtstag", "celebrate", "celebrated", "the birthday"),
 ("backen", "", "backte", "gebacken", "h", "", "einen Kuchen", "bake", "baked", "a cake"),
 ("fahren", "fährst/fährt", "fuhr", "gefahren", "s", "", "nach Hamburg", "go", "went", "to Hamburg"),
 ("laufen", "läufst/läuft", "lief", "gelaufen", "s", "", "in den Park", "run", "ran", "to the park"),
 ("schlafen", "schläfst/schläft", "schlief", "geschlafen", "h", "", "acht Stunden", "sleep", "slept", "for eight hours"),
 ("tragen", "trägst/trägt", "trug", "getragen", "h", "", "eine Jacke", "wear", "wore", "a jacket"),
 ("waschen", "wäschst/wäscht", "wusch", "gewaschen", "h", "", "das Auto", "wash", "washed", "the car"),
 ("fangen", "fängst/fängt", "fing", "gefangen", "h", "", "den Ball", "catch", "caught", "the ball"),
 ("fallen", "fällst/fällt", "fiel", "gefallen", "s", "", "auf den Boden", "fall", "fell", "on the floor"),
 ("essen", "isst/isst", "aß", "gegessen", "h", "", "einen Apfel", "eat", "ate", "an apple"),
 ("geben", "gibst/gibt", "gab", "gegeben", "h", "", "dem Hund Wasser", "give", "gave", "the dog water"),
 ("helfen", "hilfst/hilft", "half", "geholfen", "h", "", "meiner Mutter", "help", "helped", "my mother"),
 ("nehmen", "nimmst/nimmt", "nahm", "genommen", "h", "", "den Bus", "take", "took", "the bus"),
 ("sprechen", "sprichst/spricht", "sprach", "gesprochen", "h", "", "Deutsch", "speak", "spoke", "German"),
 ("treffen", "triffst/trifft", "traf", "getroffen", "h", "", "meine Freunde", "meet", "met", "my friends"),
 ("vergessen", "vergisst/vergisst", "vergaß", "vergessen", "h", "", "die Hausaufgaben", "forget", "forgot", "the homework"),
 ("werfen", "wirfst/wirft", "warf", "geworfen", "h", "", "den Ball", "throw", "threw", "the ball"),
 ("lesen", "liest/liest", "las", "gelesen", "h", "", "ein Buch", "read", "read", "a book"),
 ("sehen", "siehst/sieht", "sah", "gesehen", "h", "", "einen Film", "see", "saw", "a movie"),
 ("gehen", "", "ging", "gegangen", "s", "", "in die Schule", "go", "went", "to school"),
 ("kommen", "", "kam", "gekommen", "s", "", "nach Hause", "come", "came", "home"),
 ("bleiben", "", "blieb", "geblieben", "s", "", "zu Hause", "stay", "stayed", "at home"),
 ("fliegen", "", "flog", "geflogen", "s", "", "nach Spanien", "fly", "flew", "to Spain"),
 ("schwimmen", "", "schwamm", "geschwommen", "s", "", "im See", "swim", "swam", "in the lake"),
 ("springen", "", "sprang", "gesprungen", "s", "", "ins Wasser", "jump", "jumped", "into the water"),
 ("trinken", "", "trank", "getrunken", "h", "", "Wasser", "drink", "drank", "water"),
 ("singen", "", "sang", "gesungen", "h", "", "ein Lied", "sing", "sang", "a song"),
 ("schreiben", "", "schrieb", "geschrieben", "h", "", "einen Brief", "write", "wrote", "a letter"),
 ("finden", "", "fand", "gefunden", "h", "", "den Schlüssel", "find", "found", "the key"),
 ("beginnen", "", "begann", "begonnen", "h", "", "die Arbeit", "start", "started", "work"),
 ("verstehen", "", "verstand", "verstanden", "h", "", "die Frage", "understand", "understood", "the question"),
 ("bekommen", "", "bekam", "bekommen", "h", "", "ein Geschenk", "get", "got", "a present"),
 ("gewinnen", "", "gewann", "gewonnen", "h", "", "das Spiel", "win", "won", "the game"),
 ("verlieren", "", "verlor", "verloren", "h", "", "das Spiel", "lose", "lost", "the game"),
 ("sitzen", "", "saß", "gesessen", "h", "", "auf dem Sofa", "sit", "sat", "on the sofa"),
 ("stehen", "", "stand", "gestanden", "h", "", "an der Tür", "stand", "stood", "at the door"),
 ("liegen", "", "lag", "gelegen", "h", "", "im Bett", "lie", "lay", "in bed"),
 ("rufen", "", "rief", "gerufen", "h", "", "den Hund", "call", "called", "the dog"),
 ("bringen", "", "brachte", "gebracht", "h", "", "die Post", "bring", "brought", "the mail"),
 ("denken", "", "dachte", "gedacht", "h", "", "an die Ferien", "think", "thought", "about the vacation"),
 ("kennen", "", "kannte", "gekannt", "h", "", "den Lehrer", "know", "knew", "the teacher"),
 ("rennen", "", "rannte", "gerannt", "s", "", "zum Bus", "run", "ran", "to the bus"),
 # separable verbs: the infinitive is written with the prefix; forms come from the base verb
 ("aufstehen", "", "stand", "aufgestanden", "s", "auf", "um sieben Uhr", "get up", "got up", "at seven"),
 ("anrufen", "", "rief", "angerufen", "h", "an", "meine Oma", "call", "called", "my grandma"),
 ("einkaufen", "", "", "eingekauft", "h", "ein", "im Supermarkt", "shop", "shopped", "at the supermarket"),
 ("fernsehen", "siehst/sieht", "sah", "ferngesehen", "h", "fern", "am Abend", "watch TV", "watched TV", "in the evening"),
 ("ankommen", "", "kam", "angekommen", "s", "an", "am Bahnhof", "arrive", "arrived", "at the station"),
 ("abfahren", "fährst/fährt", "fuhr", "abgefahren", "s", "ab", "um acht Uhr", "leave", "left", "at eight"),
 ("aufräumen", "", "", "aufgeräumt", "h", "auf", "das Zimmer", "tidy", "tidied", "the room"),
 ("mitkommen", "", "kam", "mitgekommen", "s", "mit", "ins Kino", "come along", "came along", "to the movies"),
 ("einladen", "lädst/lädt", "lud", "eingeladen", "h", "ein", "meine Freunde", "invite", "invited", "my friends"),
 ("anfangen", "fängst/fängt", "fing", "angefangen", "h", "an", "um neun Uhr", "start", "started", "at nine"),
 ("zumachen", "", "", "zugemacht", "h", "zu", "die Tür", "close", "closed", "the door"),
 ("aufmachen", "", "", "aufgemacht", "h", "auf", "das Fenster", "open", "opened", "the window"),
 ("ausgehen", "", "ging", "ausgegangen", "s", "aus", "am Samstag", "go out", "went out", "on Saturday"),
 ("zurückkommen", "", "kam", "zurückgekommen", "s", "zurück", "um sechs Uhr", "come back", "came back", "at six"),
 ("mitbringen", "", "brachte", "mitgebracht", "h", "mit", "einen Kuchen", "bring", "brought", "a cake"),
 ("aussteigen", "", "stieg", "ausgestiegen", "s", "aus", "am Marktplatz", "get off", "got off", "at the market square"),
 ("einsteigen", "", "stieg", "eingestiegen", "s", "ein", "in den Bus", "get on", "got on", "the bus"),
 ("anziehen", "", "zog", "angezogen", "h", "an", "eine Jacke", "put on", "put on", "a jacket"),
 ("abholen", "", "", "abgeholt", "h", "ab", "meine Schwester", "pick up", "picked up", "my sister"),
 ("vorbereiten", "", "", "vorbereitet", "h", "vor", "das Essen", "prepare", "prepared", "the meal"),
]
V = {}
for _r in VL:
    inf, chg, prat, pp, aux, sep, comp, en, enp, enc = _r
    V[inf] = dict(inf=inf, chg=chg, prat=prat, pp=pp, aux="sein" if aux == "s" else "haben", sep=sep, comp=comp, en=en, enp=enp, enc=enc)

# fixed tables
TAB = {
 "sein": dict(pres="bin bist ist sind seid sind", prat="war warst war waren wart waren", k2="wäre wärst wäre wären wärt wären", pp="gewesen", aux="sein"),
 "haben": dict(pres="habe hast hat haben habt haben", prat="hatte hattest hatte hatten hattet hatten", k2="hätte hättest hätte hätten hättet hätten", pp="gehabt", aux="haben"),
 "werden": dict(pres="werde wirst wird werden werdet werden", prat="wurde wurdest wurde wurden wurdet wurden", k2="würde würdest würde würden würdet würden", pp="geworden", aux="sein"),
 "wissen": dict(pres="weiß weißt weiß wissen wisst wissen", prat="wusste wusstest wusste wussten wusstet wussten", k2="wüsste wüsstest wüsste wüssten wüsstet wüssten", pp="gewusst", aux="haben"),
 "können": dict(pres="kann kannst kann können könnt können", prat="konnte konntest konnte konnten konntet konnten", k2="könnte könntest könnte könnten könntet könnten", pp="gekonnt", aux="haben"),
 "müssen": dict(pres="muss musst muss müssen müsst müssen", prat="musste musstest musste mussten musstet mussten", k2="müsste müsstest müsste müssten müsstet müssten", pp="gemusst", aux="haben"),
 "dürfen": dict(pres="darf darfst darf dürfen dürft dürfen", prat="durfte durftest durfte durften durftet durften", k2="dürfte dürftest dürfte dürften dürftet dürften", pp="gedurft", aux="haben"),
 "sollen": dict(pres="soll sollst soll sollen sollt sollen", prat="sollte solltest sollte sollten solltet sollten", k2="sollte solltest sollte sollten solltet sollten", pp="gesollt", aux="haben"),
 "wollen": dict(pres="will willst will wollen wollt wollen", prat="wollte wolltest wollte wollten wolltet wollten", k2="wollte wolltest wollte wollten wolltet wollten", pp="gewollt", aux="haben"),
 "mögen": dict(pres="mag magst mag mögen mögt mögen", prat="mochte mochtest mochte mochten mochtet mochten", k2="möchte möchtest möchte möchten möchtet möchten", pp="gemocht", aux="haben"),
}
TAB_EXTRA = {"sein": ("müde", "be", "was", "tired"), "haben": ("Zeit", "have", "had", "time"), "werden": ("müde", "get", "got", "tired"),
             "wissen": ("die Antwort", "know", "knew", "the answer")}
for _v, (_c, _e, _ep, _ec) in TAB_EXTRA.items():
    V[_v] = dict(inf=_v, chg="", prat="", pp=TAB[_v]["pp"], aux=TAB[_v]["aux"], sep="", comp=_c, en=_e, enp=_ep, enc=_ec)
MODALS = ["können", "müssen", "dürfen", "sollen", "wollen", "mögen"]


def base(v):
    sep = V[v]["sep"]
    return v[len(sep):] if sep else v


def stem(inf):
    if inf.endswith(("ern", "eln")):
        return inf[:-1]
    return inf[:-2]


def needs_e(st):
    """arbeit-est, find-et, öffn-et, rechn-et (but beginn-t, kenn-t)"""
    if st.endswith(("d", "t")):
        return True
    # a cluster before -m / -n needs the extra e (öffnet, rechnet), a double nn / mm does not (beginnt, kennt, schwimmt)
    return bool(re.search(r"[^aeiouäöülrhmn][mn]$|ch[mn]$", st))


def hiss(st):
    return st.endswith(("s", "ß", "z", "x"))


def pres_forms(inf, chg=""):
    if inf in TAB:
        return TAB[inf]["pres"].split()
    st = stem(inf)
    e = "e" if needs_e(st) else ""
    if inf.endswith(("ern", "eln")):
        f = [st + "e", st + "st", st + "t", inf, st + "t", inf]
    else:
        f = [st + "e", st + ("t" if hiss(st) else e + "st"), st + e + "t", inf, st + e + "t", inf]
    if chg:
        du, er = chg.split("/")
        f[1], f[2] = du, er
    return f


def weak_prat(inf):
    st = stem(inf)
    return st + ("ete" if needs_e(st) else "te")


def prat_forms(inf, prat=""):
    if inf in TAB:
        return TAB[inf]["prat"].split()
    P = prat or weak_prat(inf)
    if P.endswith("te"):
        return [P, P + "st", P, P + "n", P + "t", P + "n"]
    du = P + ("est" if P.endswith(("s", "ß", "z", "d", "t")) else "st")
    ihr = P + ("et" if P.endswith(("d", "t")) else "t")
    pl = P + ("n" if P.endswith("e") else "en")
    return [P, du, P, pl, ihr, pl]


def k2_own(v):
    return v in ("sein", "haben", "werden", "wissen") or v in MODALS


def form(v, t, p):
    """(finite, rest)"""
    d = V.get(v) or dict(inf=v, chg="", prat="", pp=TAB[v]["pp"], aux=TAB[v]["aux"], sep="")
    sep = d["sep"]
    bv = base(v) if v in V else v
    if t == "pres":
        return pres_forms(bv, d["chg"])[p], sep
    if t == "prat":
        return prat_forms(bv, d["prat"])[p], sep
    if t in ("perf", "plus"):
        aux = TAB[d["aux"]]["pres" if t == "perf" else "prat"].split()[p]
        return aux, d["pp"]
    if t == "fut":
        return TAB["werden"]["pres"].split()[p], v
    if t == "k2":
        if v in TAB and k2_own(v):
            return TAB[v]["k2"].split()[p], ""
        return TAB["werden"]["k2"].split()[p], v
    raise KeyError(t)


def joined(v, t, p):
    """forms as a learner would write them in a main clause: 'stehe … auf', 'habe … gespielt'"""
    f, r = form(v, t, p)
    return f + (" … " + r if r else "")


def sub_form(v, t, p):
    """verb group at the end of a subordinate clause: 'aufsteht', 'gespielt hat', 'spielen wird'"""
    f, r = form(v, t, p)
    if t in ("pres", "prat"):
        return (r + f) if r else f
    return r + " " + f if r else f


WRONG_PP = {"essen": "geesst", "trinken": "getrinkt", "schreiben": "geschreibt", "finden": "gefindet", "gehen": "gegeht", "kommen": "gekommt",
            "sehen": "gesieht", "lesen": "gelest", "fahren": "gefahrt", "schlafen": "geschlaft", "nehmen": "genehmt", "sprechen": "gesprecht",
            "helfen": "gehelft", "bringen": "gebringt", "denken": "gedenkt", "kennen": "gekennt", "rennen": "gerennt", "bleiben": "gebleibt",
            "fliegen": "gefliegt", "schwimmen": "geschwimmt", "singen": "gesingt", "verstehen": "geverstanden", "bekommen": "gebekommen",
            "besuchen": "gebesucht", "erzählen": "geerzählt", "studieren": "gestudiert", "reparieren": "gerepariert", "bezahlen": "gebezahlt",
            "benutzen": "gebenutzt", "vergessen": "gevergessen", "beginnen": "gebeginnt", "verlieren": "geverloren", "gewinnen": "gegewinnt",
            "aufstehen": "geaufstanden", "anrufen": "angeruft", "einkaufen": "geeinkauft", "fernsehen": "gefernsehen", "ankommen": "angekommt",
            "abfahren": "abgefahrt", "aufräumen": "geaufräumt", "mitkommen": "mitgekommt", "einladen": "eingeladet", "anfangen": "angefangt",
            "zumachen": "gezumacht", "aufmachen": "geaufmacht", "ausgehen": "ausgegeht", "zurückkommen": "zurückgekommt", "mitbringen": "mitgebringt",
            "aussteigen": "ausgesteigt", "einsteigen": "eingesteigt", "anziehen": "angeziehen", "abholen": "geabholt", "vorbereiten": "vorgebereitet",
            "sitzen": "gesitzt", "stehen": "gesteht", "liegen": "geliegt", "rufen": "geruft", "werfen": "gewerft", "treffen": "getrefft",
            "geben": "gegebt", "laufen": "gelauft", "tragen": "getragt", "waschen": "gewascht", "fangen": "gefangt", "fallen": "gefallt",
            "springen": "gespringt", "backen": "gebackt"}


def wrong_pp(v):
    if v in WRONG_PP:
        return WRONG_PP[v]
    pp = V[v]["pp"]
    if pp.endswith("t"):
        return pp[:-1] + "en"
    return pp[:-2] + "t"


def pp_kind(v):
    pp, sep = V[v]["pp"], V[v]["sep"]
    core = pp[len(sep):] if sep else pp
    if not core.startswith("ge"):
        return "no ge- (the verb starts with an unstressed prefix or ends in -ieren)"
    if v in ("bringen", "denken", "kennen", "rennen"):
        return "mixed: ge- + changed stem + -t"
    if core.endswith("t"):
        return "regular: ge- + stem + -t" + (" with ge- after the separable prefix" if sep else "")
    return "irregular: ge- + stem + -en" + (" with ge- after the separable prefix" if sep else "")


SEPV = [v for v in V if V[v]["sep"]]
WEAK = [v for v in V if not V[v]["sep"] and not V[v]["prat"] and v not in TAB]
STEMCH = [v for v in V if V[v]["chg"] and not V[v]["sep"]]
STRONG = [v for v in V if V[v]["prat"] and not V[v]["prat"].endswith("te") and not V[v]["sep"]]
MIXED = ["bringen", "denken", "kennen", "rennen", "backen"]
PLAIN = [v for v in V if not V[v]["sep"] and v not in TAB]
SEIN_V = [v for v in V if V[v]["aux"] == "sein" and v not in TAB]
HABEN_V = [v for v in V if V[v]["aux"] == "haben" and v not in TAB]
STATIVE = {"wohnen", "glauben", "kennen", "wissen", "brauchen", "verstehen", "liegen", "sitzen", "stehen", "sein", "haben"}

# subjects: (person, German at sentence start, English, gender m / f / n / ?)
SUBJ = [(0, "Ich", "I", "?"), (1, "Du", "you", "?"), (2, "Er", "he", "m"), (2, "Lena", "Lena", "f"), (2, "Jonas", "Jonas", "m"),
        (2, "Mein Bruder", "my brother", "m"), (2, "Meine Schwester", "my sister", "f"), (2, "Das Kind", "the child", "n"), (2, "Man", "one (people)", "?"),
        (3, "Wir", "we", "?"), (4, "Ihr", "you (all)", "?"), (5, "Meine Eltern", "my parents", "?"), (5, "Die Kinder", "the children", "?"),
        (5, "Lena und Tim", "Lena and Tim", "?")]
PRONOUNS = {"Ich", "Du", "Er", "Wir", "Ihr", "Man"}


def subj(R, p=None):
    c = [s for s in SUBJ if p is None or s[0] == p]
    return R.choice(c)


def low(s):
    if s.startswith(("Lena", "Jonas")):
        return s
    return s[0].lower() + s[1:]


MARK = {"pres": ["jeden Tag", "oft", "am Wochenende", "heute"], "prat": ["gestern", "letzte Woche", "früher"], "perf": ["gestern", "letzte Woche", "am Samstag"],
        "plus": ["vorher", "schon"], "fut": ["morgen", "nächste Woche", "bald"], "k2": ["gern", "lieber"]}


LOOSE = re.compile(r"(in|ins|im|am|um|zum|zur|an|auf|nach|bei|mit|von|vor|über|aus|acht)\b")


BOTH_AUX = ("sitzen", "stehen", "liegen")   # ich habe / ich bin gesessen: both are standard, depending on the region


def _ok_mark(v, t, mk):
    if t == "pres" and v in STATIVE and mk in ("jeden Tag", "oft"):
        return False
    if v in ("aufstehen", "ankommen", "abfahren", "anfangen", "zurückkommen") and mk in ("gern", "lieber"):
        return False
    return True


def main_clause(v, t, p, s, mark):
    """subject + finite … comp + rest with blanks: returns (sentence with ____ for the verb group, answer text)"""
    f, r = form(v, t, p)
    c = V[v]["comp"]
    if mark and (mark in c or (r and V[v]["sep"] and re.search(r"\b(Uhr|am|um)\b", c))):
        mark = ""
    mid = (mark + " " if mark else "") + c
    if r:
        sent = "%s ____ %s ____." % (s, mid)
        return sent, f + " … " + r
    return "%s ____ %s." % (s, mid), f


def conj_maker(verbs, tenses, mode="fill", show_tense=True, note=None):
    def mk(R):
        v, t = R.choice(verbs), R.choice(tenses)
        p, s, s_en, g = subj(R)
        if mode == "ask" and s not in PRONOUNS:
            p, s, s_en, g = subj(R, R.choice([0, 1, 3, 4]))
        if t == "prat" and p == 1 and form(v, t, 1)[0].endswith("est") and not form(v, t, 1)[0].endswith("test"):
            return None   # du saßest / saßt, du lasest / last: two forms in use
        mark = R.choice(MARK[t])
        if not _ok_mark(v, t, mark):
            mark = ""
        ans = joined(v, t, p)
        wr = [joined(v, t, x) for x in PERS]
        for t2 in ("pres", "prat", "perf", "fut"):
            if t2 != t:
                wr.append(joined(v, t2, p))
        f, r = form(v, t, p)
        if t == "pres":
            st = stem(base(v))
            reg = pres_forms(base(v))[p]
            if reg != f:
                wr += [reg + (" … " + r if r else "")] * 2
            if p in (1, 2) and hiss(st):
                wr.append(st + "st" + (" … " + r if r else ""))
        if t in ("perf", "plus"):
            other = "haben" if V[v]["aux"] == "sein" else "sein"
            oa = TAB[other]["pres" if t == "perf" else "prat"].split()[p]
            wr += [f + " … " + wrong_pp(v), oa + " … " + wrong_pp(v)] + ([] if v in BOTH_AUX else [oa + " … " + r])
        if t == "prat" and V[v]["prat"] and not V[v]["prat"].endswith("te"):
            wr.append(weak_prat(base(v)) + (" … " + r if r else ""))
        if t == "fut":
            wr += ["werde … " + v if p != 0 else "wird … " + v, f + " … " + V[v]["pp"]]
        if t == "k2":
            wr += [TAB["werden"]["pres"].split()[p] + " … " + v, f + " … " + V[v]["pp"]]
        wr = [w for w in dict.fromkeys(wr) if w != ans]
        if mode == "fill":
            sent, A = main_clause(v, t, p, s, mark)
            q = "Choose the correct %sform of %s: %s" % ((TSHORT[t] + " ") if show_tense else "", b(v), b(sent))
        else:
            A = ans
            q = "What is the %s of %s for %s?" % (TSHORT[t], b(v), b(s.lower()))
        w = near(A, wr, R)
        pn = PNAME[p].split(" (")[0]
        if s in PRONOUNS:
            e = "The %s of %s for %s is %s." % (TSHORT[t], b(v), b(s.lower()), b(ans))
        else:
            e = "%s = %s, so the %s of %s is %s." % (b(s), pn, TSHORT[t], b(v), b(ans))
        if t in ("perf", "plus"):
            e += " %s takes %s%s." % (b(v), b(V[v]["aux"]), " (a verb of movement or change of place / state)" if V[v]["aux"] == "sein" else "")
        if r and t in ("pres", "prat"):
            e += " The prefix %s goes to the end." % b(r)
        if note and v in note:
            e += " " + note[v]
        return item(q, A, w, e)
    return mk


def tense_id_maker(verbs, tenses):
    def mk(R):
        v, t = R.choice(verbs), R.choice(tenses)
        p = R.choice(PERS)
        f = joined(v, t, p)
        for t2 in ("pres", "prat", "perf", "plus", "fut", "k2"):
            if t2 != t and any(joined(v, t2, x) == f for x in PERS):
                return None
        names = [TSHORT[x] for x in ("pres", "prat", "perf", "plus", "fut", "k2") if x != t]
        w = near(TSHORT[t], names, R)
        return item("Which tense is %s (from %s)?" % (b(PRON[p] + " " + f), b(v)), TSHORT[t], w,
                    "%s is the %s of %s." % (b(PRON[p] + " " + f), TNAME[t], b(v)), en=True)
    return mk


def person_id_maker(verbs, tenses):
    def mk(R):
        v, t = R.choice(verbs), R.choice(tenses)
        p = R.choice(PERS)
        f = form(v, t, p)[0]
        ps = [x for x in PERS if form(v, t, x)[0] == f]
        good = [s for s in SUBJ if s[0] in ps]
        bad = [s for s in SUBJ if s[0] not in ps]
        if not good or len({s[0] for s in bad}) < 3:
            return None
        a = R.choice(good)
        seen, w = set(), []
        for s in R.sample(bad, len(bad)):
            if s[0] not in seen:
                seen.add(s[0]); w.append(s[1])
        return item("Which subject goes with %s (%s of %s)?" % (b(f), TSHORT[t], b(v)), a[1], w,
                    "%s is the %s form, so it goes with %s." % (b(f), PNAME[a[0]].split(" (")[0], b(a[1])))
    return mk


# ------------------------------------------------------------------ nouns
ART = {"m": "der", "f": "die", "n": "das"}
GW = {"m": "masculine", "f": "feminine", "n": "neuter"}
# (noun, gender, plural, English)
NOUNS = [
 ("Hund", "m", "Hunde", "dog"), ("Tisch", "m", "Tische", "table"), ("Stuhl", "m", "Stühle", "chair"), ("Ball", "m", "Bälle", "ball"),
 ("Apfel", "m", "Äpfel", "apple"), ("Vogel", "m", "Vögel", "bird"), ("Garten", "m", "Gärten", "garden"), ("Lehrer", "m", "Lehrer", "teacher (male)"),
 ("Bruder", "m", "Brüder", "brother"), ("Vater", "m", "Väter", "father"), ("Zug", "m", "Züge", "train"), ("Freund", "m", "Freunde", "friend (male)"),
 ("Schuh", "m", "Schuhe", "shoe"), ("Brief", "m", "Briefe", "letter"), ("Koffer", "m", "Koffer", "suitcase"), ("Schlüssel", "m", "Schlüssel", "key"),
 ("Kuchen", "m", "Kuchen", "cake"), ("Bus", "m", "Busse", "bus"), ("Computer", "m", "Computer", "computer"), ("Film", "m", "Filme", "movie"),
 ("Rucksack", "m", "Rucksäcke", "backpack"), ("Stift", "m", "Stifte", "pen"), ("Baum", "m", "Bäume", "tree"), ("Mann", "m", "Männer", "man"),
 ("Arzt", "m", "Ärzte", "doctor (male)"), ("Hut", "m", "Hüte", "hat"), ("Fluss", "m", "Flüsse", "river"), ("Junge", "m", "Jungen", "boy"),
 ("Katze", "f", "Katzen", "cat"), ("Blume", "f", "Blumen", "flower"), ("Tasche", "f", "Taschen", "bag"), ("Schule", "f", "Schulen", "school"),
 ("Lampe", "f", "Lampen", "lamp"), ("Tür", "f", "Türen", "door"), ("Uhr", "f", "Uhren", "clock, watch"), ("Hand", "f", "Hände", "hand"),
 ("Stadt", "f", "Städte", "town, city"), ("Frau", "f", "Frauen", "woman"), ("Mutter", "f", "Mütter", "mother"), ("Schwester", "f", "Schwestern", "sister"),
 ("Straße", "f", "Straßen", "street"), ("Brücke", "f", "Brücken", "bridge"), ("Banane", "f", "Bananen", "banana"), ("Zeitung", "f", "Zeitungen", "newspaper"),
 ("Lehrerin", "f", "Lehrerinnen", "teacher (female)"), ("Freundin", "f", "Freundinnen", "friend (female)"), ("Jacke", "f", "Jacken", "jacket"),
 ("Kirche", "f", "Kirchen", "church"), ("Wohnung", "f", "Wohnungen", "apartment"), ("Nacht", "f", "Nächte", "night"), ("Maus", "f", "Mäuse", "mouse"),
 ("Wurst", "f", "Würste", "sausage"), ("Flasche", "f", "Flaschen", "bottle"), ("Kamera", "f", "Kameras", "camera"),
 ("Haus", "n", "Häuser", "house"), ("Kind", "n", "Kinder", "child"), ("Buch", "n", "Bücher", "book"), ("Auto", "n", "Autos", "car"),
 ("Bett", "n", "Betten", "bed"), ("Fenster", "n", "Fenster", "window"), ("Pferd", "n", "Pferde", "horse"), ("Bild", "n", "Bilder", "picture"),
 ("Glas", "n", "Gläser", "glass"), ("Ei", "n", "Eier", "egg"), ("Fahrrad", "n", "Fahrräder", "bike"), ("Heft", "n", "Hefte", "exercise book"),
 ("Zimmer", "n", "Zimmer", "room"), ("Handy", "n", "Handys", "cell phone"), ("Brot", "n", "Brote", "bread, loaf"), ("Mädchen", "n", "Mädchen", "girl"),
 ("Hotel", "n", "Hotels", "hotel"), ("Spiel", "n", "Spiele", "game"), ("Land", "n", "Länder", "country"), ("Kleid", "n", "Kleider", "dress"),
 ("Geschenk", "n", "Geschenke", "present"), ("Museum", "n", "Museen", "museum"), ("Restaurant", "n", "Restaurants", "restaurant"),
 ("Tier", "n", "Tiere", "animal"), ("Foto", "n", "Fotos", "photo"), ("Hemd", "n", "Hemden", "shirt"), ("Problem", "n", "Probleme", "problem"),
]
NOUN = {n[0]: n for n in NOUNS}
PEOPLE = {"Lehrer", "Bruder", "Vater", "Freund", "Mann", "Arzt", "Junge", "Frau", "Mutter", "Schwester", "Lehrerin", "Freundin", "Kind", "Mädchen"}
WEAKN = {"Junge": "Jungen"}   # n-declension (acc / dat sg)


def a_an(en):
    w = en.split(" (")[0]
    return ("an " if w[:1].lower() in "aeiou" else "a ") + en


def plural_rule(n, g, pl):
    if pl == n:
        return "no ending (typical for masculine and neuter nouns in -er, -el, -en and for -chen / -lein)"
    if pl == n + "s" or (pl.endswith("s") and pl[:-1] == n):
        return "-s (typical for words from other languages and nouns ending in a vowel such as -o, -a, -y)"
    if pl.endswith("innen"):
        return "-nen (nouns in -in)"
    if pl.endswith(("en", "n")) and pl[:-1] == n or pl[:-2] == n:
        return "-(e)n (most feminine nouns)"
    if pl.endswith("er"):
        return "-er, often with an umlaut (many short neuter nouns)"
    if pl.endswith("e"):
        return "-e" + (", with an umlaut" if pl[:-1] != n else "") + " (common with one-syllable nouns)"
    if pl != n and pl.replace("ä", "a").replace("ö", "o").replace("ü", "u") == n:
        return "only an umlaut"
    return "an irregular plural"


def article_maker(kind="def"):
    def mk(R):
        n, g, pl, en = R.choice(NOUNS)
        if kind == "def":
            ans = ART[g]
            return item("Choose the correct article: %s (the %s)" % (b("____ " + n), en), ans, [x for x in ("der", "die", "das", "den") if x != ans],
                        "%s is %s, so it takes %s: %s." % (b(n), GW[g], b(ans), b(ans + " " + n)))
        ans = "eine" if g == "f" else "ein"
        return item("Choose the correct article: %s (%s)" % (b("____ " + n), a_an(en)), ans, [x for x in ("ein", "eine", "einen", "einer") if x != ans],
                    "%s is %s, so “%s” is %s." % (b(n), GW[g], a_an(en.split(" (")[0]), b(ans + " " + n)) +
                    (" Masculine and neuter both use ein." if g != "f" else ""))
    return mk


HINT = [(("ung", "heit", "keit", "schaft", "ion", "tät", "ie", "in"), "f", "Nouns ending in -ung, -heit, -keit, -schaft, -ion and -in are feminine."),
        (("chen", "lein", "um", "ment"), "n", "Nouns ending in -chen, -lein, -um and -ment are neuter."),
        (("er",), "m", "Many nouns ending in -er for people and machines are masculine."),
        (("e",), "f", "Most two-syllable nouns ending in -e are feminine.")]


def gender_maker():
    def mk(R):
        n, g, pl, en = R.choice(NOUNS)
        hint = ""
        for ends, gg, txt in HINT:
            if n.endswith(ends) and gg == g:
                hint = " " + txt
                break
        if n == "Mädchen":
            hint = " Mädchen ends in -chen, so it is neuter even though it means a girl."
        w = [GW[x] for x in "mfn" if x != g] + ["it depends on the sentence"]
        return item("What is the gender of %s (%s)?" % (b(n), en), GW[g], w, "We say %s, so it is %s.%s" % (b(ART[g] + " " + n), GW[g], hint), en=True)
    return mk


def plural_maker():
    def mk(R):
        n, g, pl, en = R.choice(NOUNS)
        ans = "die " + pl
        cands = ["die " + n + "s", "die " + n + ("n" if n.endswith("e") else "e"), "die " + n + ("n" if n.endswith(("e", "el", "er")) else "en"),
                 "die " + n + "er", ART[g] + " " + pl, "die " + n]
        if pl != n:
            cands.append("die " + umlaut(n) + "e")
        return item("What is the plural of %s (%s)?" % (b(ART[g] + " " + n), en), ans, near(ans, [c for c in cands if c != ans], R),
                    "%s → %s: %s. In the plural the article is always %s." % (b(ART[g] + " " + n), b(ans), plural_rule(n, g, pl), b("die")))
    return mk


def umlaut(w):
    for a, u in (("au", "äu"), ("a", "ä"), ("o", "ö"), ("u", "ü")):
        i = w.rfind(a)
        if i >= 0:
            return w[:i] + u + w[i + len(a):]
    return w


# ------------------------------------------------------------------ cases
CASES = ["nom", "acc", "dat", "gen"]
CNAME = {"nom": "nominative", "acc": "accusative", "dat": "dative", "gen": "genitive"}
DEF = {"nom": dict(m="der", f="die", n="das", pl="die"), "acc": dict(m="den", f="die", n="das", pl="die"),
       "dat": dict(m="dem", f="der", n="dem", pl="den"), "gen": dict(m="des", f="der", n="des", pl="der")}
INDEF = {"nom": dict(m="ein", f="eine", n="ein"), "acc": dict(m="einen", f="eine", n="ein"), "dat": dict(m="einem", f="einer", n="einem"),
         "gen": dict(m="eines", f="einer", n="eines")}
KEIN = {c: dict({k: "k" + v for k, v in INDEF[c].items()}, pl={"nom": "keine", "acc": "keine", "dat": "keinen", "gen": "keiner"}[c]) for c in CASES}
# possessive stems: person key -> (stem, English)
POSS = [("mein", "my"), ("dein", "your (du)"), ("sein", "his"), ("ihr", "her"), ("unser", "our"), ("euer", "your (ihr)"), ("ihr", "their"), ("Ihr", "your (Sie)")]


def det_end(c, g):
    """ein-word ending"""
    return {"nom": dict(m="", f="e", n="", pl="e"), "acc": dict(m="en", f="e", n="", pl="e"), "dat": dict(m="em", f="er", n="em", pl="en"),
            "gen": dict(m="es", f="er", n="es", pl="er")}[c][g]


def poss(stem, c, g):
    e = det_end(c, g)
    if stem in ("euer", "Euer") and e:
        return stem[:-2] + "r" + e
    return stem + e


def noun_case(n, g, c, pl=False):
    if pl:
        p = NOUN[n][2]
        if c == "dat" and not p.endswith(("n", "s")):
            p += "n"
        return p
    if n in WEAKN and c != "nom":
        return WEAKN[n]
    if c == "gen" and g in "mn":
        one = len(re.findall("[aeiouäöüy]+", n.lower())) == 1
        return n + ("es" if (one and not n.endswith(("e", "o", "a", "y", "u"))) or n.endswith(("s", "ß", "z", "x")) else "s")
    return n


# adjective endings
def adj_end(art, c, g):
    """art: 'def' (der-words), 'indef' (ein-words incl. kein / possessives), 'none'"""
    if art == "def":
        if g == "pl":
            return "en"
        if c == "nom":
            return "e"
        if c == "acc":
            return "en" if g == "m" else "e"
        return "en"
    if art == "indef":
        if g == "pl":
            return "en"
        if c == "nom":
            return {"m": "er", "f": "e", "n": "es"}[g]
        if c == "acc":
            return {"m": "en", "f": "e", "n": "es"}[g]
        return "en"
    # strong
    tab = {"nom": dict(m="er", f="e", n="es", pl="e"), "acc": dict(m="en", f="e", n="es", pl="e"), "dat": dict(m="em", f="er", n="em", pl="en"),
           "gen": dict(m="en", f="er", n="en", pl="er")}
    return tab[c][g]


# ------------------------------------------------------------------ vocabulary
def vocab_makers(theme):
    title, words, phrases = VOC.THEMES[theme]
    W, P = list(words), list(phrases)
    m1 = pairs_maker(W, "What does <b>{t}</b> mean?", "How do you say “{g}” in German?", "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>.")
    m2 = pairs_maker(P, "What does <b>{t}</b> mean?", "Which sentence means “{g}”?", "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>.")
    others = [(de, en, k) for k, (_, ws, _) in VOC.THEMES.items() if k != theme for de, en in ws]
    own = {x[0] for x in W}

    NW = [x for x in W if word_class(x[0]) == "n"]   # nouns only: an adjective or a verb can fit many topics

    def odd(R):
        a = R.choice(NW)
        cand = R.sample([x for x in others if x[0] not in own and word_class(x[0]) == "n"], 30)
        tags, out = [], []
        for x in cand:
            if x[2] not in tags:
                tags.append(x[2]); out.append(x[0])
            if len(out) == 3:
                break
        return item("Which word belongs to the topic “%s”?" % title, a[0], out, "%s (%s) belongs to %s." % (b(a[0]), a[1], title))
    return m1, m2, odd


def theme_nouns(theme):
    out = []
    for de, en in VOC.THEMES[theme][1]:
        m = re.match(r"^(der|die|das) ([A-ZÄÖÜ][\wäöüß-]+)$", de)
        if m and en.startswith("the ") and m.group(2) not in VOC.PLURAL:
            out.append((m.group(1), m.group(2), en))
    return out


# not counted: only the der / die / das question, no “ein / eine”
UNCOUNT_DE = set("""Käse Milch Wasser Fleisch Fisch Reis Gemüse Obst Schokolade Saft Tee Brot Frühstück Mittagessen Abendessen Erdgeschoss Post Freizeit Sport Fußball Tennis
 Schwimmen Lesen Musik Kleidung Geld Wetter Regen Schnee Wind Nebel Blitz Donner Grad Frühling Sommer Herbst Winter Klima Himmel Hitze Kälte Sonne Fieber Husten
 Schnupfen Grippe Gesundheit Schlaf Ernährung Ausland Meer Landschaft Arbeit Erfahrung Studium Zukunft Abitur Umwelt Natur Erde Klimawandel Verschmutzung Müll Plastik
 Energie Strom Luft Sonnenenergie Windkraft Recycling Abfall Verkehr Treibhausgas Mülltrennung Internet Werbung Mobbing Privatsphäre Kino Urlaub Eis""".split())


def gender_theme_maker(theme):
    NS = theme_nouns(theme)
    G = {"der": "m", "die": "f", "das": "n"}

    def mk(R):
        art, n, en = R.choice(NS)
        g = G[art]
        if n in UNCOUNT_DE or R.random() < 0.5:
            return item("Choose the article: %s (%s)" % (b("____ " + n), en), art, [x for x in ("der", "die", "das", "den") if x != art],
                        "%s is %s: %s." % (b(n), GW[g], b(art + " " + n)))
        ans = ("eine " if g == "f" else "ein ") + n
        w = [("ein " if g == "f" else "eine ") + n, "einen " + n if g != "m" else "einem " + n, "einer " + n]
        return item("Which is correct for “%s”?" % a_an(en.replace("the ", "")), ans, w, "%s is %s: %s." % (b(n), GW[g], b(ans)))
    return mk
