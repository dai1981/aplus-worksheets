# -*- coding: utf-8 -*-
"""
Norsk bokmål → dansk til enhederne i content/dk (matematik, naturfag, programmering, engelsk).
Ordliste (nordic_no_da.json, gennemgået i hånden), faste udtryk (nordic_no_da_phrases.txt) og regler: dobbelt bestemthed («det største tallet» →
»det største tal«), -ig/-igt, talord, tusindtalspunktum og navne. Samme grænseflade som nordic.Tr.
  python3 nordic_no_da.py "Hva er det største tallet?"
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = json.load(open(os.path.join(HERE, "nordic_no_da.json"), encoding="utf-8"))
_G = json.load(open(os.path.join(HERE, "nordic_genus_no.json"), encoding="utf-8"))
NOUN = _G["noun"]
_D = json.load(open(os.path.join(HERE, "nordic_genus_da.json"), encoding="utf-8"))   # dansk køn, -t-former og flertal
DN, ADJT, PL, DV = _D["noun"], _D["adjt"], _D["pl"], set(_D["verb"])
ADJB = {v: k for k, v in ADJT.items() if v != k}
SUBJ = [""]
KW = set("for in and or not if else elif while def return import from as is with try except finally class print True False None break continue pass in range int str float list dict set len".split())
W = r"[A-Za-zÆØÅæøåéÉèòôüöäÄÖ]+(?:-[A-Za-zÆØÅæøåéÉèòôüöäÄÖ]+)*"
WR = re.compile(W)
TAG = re.compile(r"(<span class='code'>.*?</span>(?!</span>)|<b>(?:%s)</b>|<[^>]*>)" % "|".join(sorted(KW)), re.S)
from nordic_dan import _NUMRUN, _numrun, _val, da_words

NAMES = dict(x.split(">") for x in "Ola>Mads Ingrid>Freja Jonas>Jonas Vilde>Ida Henrik>Emil Solveig>Karla Sander>Lauge Eirik>Viggo Tiril>Josefine Håkon>Valdemar Thea>Laura Kari>Clara Per>Anton".split())
_NRE = re.compile(r"\b(%s)(s)?(’)?(?![\w])" % "|".join(NAMES))
P = [l.split("|") for l in open(os.path.join(HERE, "nordic_no_da_phrases.txt"), encoding="utf-8").read().split("\n") if l.strip() and not l.startswith("#")]


def cap(s):
    return s[:1].upper() + s[1:]


_PH = {}
for a, b in P:
    _PH[a] = b
    _PH[cap(a)] = cap(b)
_PRE = re.compile(r"(?<![\w-])(" + "|".join(re.escape(k) for k in sorted(_PH, key=len, reverse=True)) + r")(?![\w-])")

# --- navneord: køn, tal, bestemthed (også for sammensatte ord)
_SUF = {}


def info(w):
    w = w.lower()
    if w in NOUN:
        return NOUN[w]
    if w in _SUF:
        return _SUF[w]
    r = None
    for i in range(1, len(w) - 3):
        t = w[i:]
        if len(t) >= 4 and t in NOUN and (i >= 3):
            r = NOUN[t]
            break
    _SUF[w] = r
    return r


_IRR = dict(x.split(">") for x in """barna>barn beina>bein øynene>øyne tærne>tær hendene>hender føttene>føtter trærne>trær mennene>menn dyrene>dyr årene>år ordene>ord tallene>tall spørsmålene>spørsmål
eksemplene>eksempler sifrene>sifre tegnene>tegn leddene>ledd feltene>felt målene>mål bildene>bilder hjørnene>hjørner kryssene>kryss punktene>punkter vinduet>vindu temaet>tema klokka>klokke uka>uke lufta>luft jorda>jord sola>sol
kula>kule flata>flate rekka>rekke kaka>kake boka>bok hylla>hylle sida>side tida>tid linja>linje kanten>kant armen>arm delen>del grunntallet>grunntall numeret>nummer nummeret>nummer sentrumet>sentrum mønsteret>mønster
midtpunktet>midtpunkt teateret>teater vannet>vann rommet>rom programmet>program atomet>atom systemet>system problemet>problem produktene>produkter elementene>elementer uttrykkene>uttrykk stoffene>stoffer
metallene>metaller ionene>ioner forholdet>forhold området>område øyet>øye hjertet>hjerte beltet>belte arbeidet>arbeid bildet>bilde eplet>eple stykket>stykke minnet>minne riket>rike leiet>leie språket>språk
sykdommen>sykdom sykdommene>sykdommer nullpunktene>nullpunkter toppunktene>toppunkter grenen>gren enden>ende verdien>verdi månen>måne avstanden>avstand siden>side timen>time prisen>pris tiden>tid ruten>rute linjen>linje""".split())


def indef(w):
    """bestemt form → ubestemt (norsk)"""
    x = w.lower()
    if x in _IRR:
        return _IRR[x]
    for k, v in _IRR.items():
        if x.endswith(k) and len(k) >= 6 and len(x) - len(k) >= 3:
            return x[:-len(k)] + v
    g, num, _d = info(x)
    c = []
    if num == "pl":
        b = x[:-3] if x.endswith("ene") else x[:-2] if x.endswith("ne") else x[:-1]
        if g == "n":
            c = [b, b + "er", b + "e", b + "r"]
        else:
            c = [b + "er", b + "e", b, b + "r"]
        if x.endswith("erne"):
            c = [x[:-2] + "e"] + c
        if b.endswith("ier"):
            c.append(b)
    else:
        for s in ("en", "et", "a"):
            if x.endswith(s):
                b = x[:-len(s)]
                c = [b, b + "e"] if s != "a" else [b, b + "e"]
                if len(b) > 2 and b[-1] == b[-2]:
                    c = [b, b + "e", b[:-1]]
                if b.endswith("m") and b[-2:] == "mm":
                    c = [b[:-1], b + "e"]
                break
    for y in c:
        i = info(y)
        if i and y in NOUN and i[2] != "def":
            return y
    for y in c:
        i = info(y)
        if y in LEX and i and i[2] != "def":
            return y
    for y in c:
        if y in LEX:
            return y
    return c[0] if c else x


_DET = {"den": "msg", "det": "nsg", "de": "pl", "denne": "msg", "dette": "nsg", "disse": "pl"}
_POSS = set("min mitt mine din ditt dine sin sitt sine hans hennes deres jeres vår vårt våre begge hver hvert".split())
_ADJX = set("to tre fire fem seks sju syv åtte ni ti første andre tredje fjerde femte sjette sjuende åttende niende tiende siste nest neste samme eneste små gamle egne egen eget halve hele ene annen andre øverste nederste midterste".split())
_VERBE = set("ene være legge skrive gjøre ligge finne bruke regne bare eller ikke hvilke noe".split())
UNKDEF = {}


def isdef(w):
    i = info(w)
    x = w.lower()
    if x in ("siden", "hele", "ene", "alene", "slutten", "medlemmene") and x == "siden":
        return i
    if i and i[2] == "def" and len(x) > 3 and x not in ("begge", "aldri", "gjerne", "slutte"):
        return i
    return None


def undouble(toks):
    """«den store bilen» → «den store bil»; toks: [ord, mellemrum, ord, …]"""
    n = len(toks)
    for i in range(0, n, 2):
        w = toks[i].lower()
        if w == "alle" and i + 4 < n and re.fullmatch("to|tre|fire|fem|seks|\\d+", toks[i + 2].lower()) and isdef(toks[i + 4]) and toks[i + 3] == " ":
            toks[i + 4] = indef(toks[i + 4])
            continue
        if w not in _DET and w not in _POSS:
            continue
        j = i + 2
        adj = 0
        if w in ("hans", "hennes", "deres") and i + 2 < n and isdef(toks[i + 2]) is None and i >= 2 and isdef(toks[i - 2]):
            continue
        while j < n and adj < 4:
            if not re.fullmatch(r"[ \u00a0]+|\u2063*", toks[j - 1]) and not (re.fullmatch(r", ", toks[j - 1]) and adj):
                j = n
                break
            x = toks[j].lower()
            d = isdef(x)
            if d and not (x in _ADJX):
                break
            if x in _ADJX or (x.endswith("e") and x not in _VERBE and not (info(x) and x in NOUN and x not in LEXADJ)) or re.fullmatch(r"mest|minst|mer|svært|nest|\d+|to|helt|n-te|x-te", x):
                adj += 1
                j += 2
                continue
            j = n
            break
        if j >= n and adj and w in _DET:   # ukendt navneord: den lodrette asymptoten
            q = i + 2 + 2 * adj
            x = toks[q].lower() if q < n else ""
            b = next((y for y in (x[:-2], x[:-1], x[:-2] + "e") if len(y) > 3 and y in LEX), None) if re.search("(en|et|ene)$", x) and x not in NOUN and x not in LEXADJ else None
            if b and " " in toks[q - 1]:
                toks[q] = cap(b) if toks[q][:1].isupper() else b
            continue
        if j >= n or not isdef(toks[j]):
            continue
        g, num, _ = isdef(toks[j])
        k = _DET.get(w)
        if k:
            if k == "pl" and num != "pl" or k != "pl" and (num == "pl" or (g not in ("x",) and g[0] != k[0])):
                continue
            if adj == 0 and w in ("det", "den", "de"):
                prev = toks[i - 2].lower() if i >= 2 else ""
                if w == "det" and prev in ("er", "var", "blir", "ble") and not (j + 2 < n and toks[j + 2].lower() == "som"):
                    continue
        elif adj == 0 and w not in ("begge",):
            continue
        t = toks[j]
        y = indef(t)
        UNKDEF[t.lower()] = y
        toks[j] = cap(y) if t[:1].isupper() else y
    # «bilen sin» → »sin bil«
    for i in range(0, n - 2, 2):
        p = toks[i + 2].lower()
        if p in ("sin", "sitt", "sine", "min", "mitt", "mine", "din", "ditt", "dine", "hans", "hennes", "deres", "vår", "vårt", "våre") and toks[i + 1] == " " and isdef(toks[i]):
            if p in ("hans", "hennes", "deres") and i + 4 < n and re.match(r"\s*$", toks[i + 3]) and info(toks[i + 4]):
                continue
            y = indef(toks[i])
            up = toks[i][:1].isupper()
            toks[i], toks[i + 2] = (cap(p) if up else p), y
    # størst uden artikel: «Største heltallet er 8»
    if n >= 3 and re.fullmatch(r"(Største|Minste|Høyeste|Laveste|Siste|Første|Neste|Riktige)", toks[0]) and isdef(toks[2]):
        g, num, _ = isdef(toks[2])
        toks[2] = indef(toks[2])
        toks[0] = ("De " if num == "pl" else "Det " if g == "n" else "Den ") + toks[0].lower()
    return toks


LEXADJ = set("store lille røde blå grønne gule korte lange høye lave nye gamle samme rette spisse stumpe like ulike hele halve øvre nedre ytre indre ledende lukkede åpne rene sure salte blanke svarte hvite varme kalde harde myke tunge lette vanlige".split())

AMB = {"deler": ("dele", "deler"), "ganger": ("gange", "ganger"), "ringer": ("ringe", "ringer"), "løper": ("løb", "løber"), "steiner": ("sten", "sten"), "pinner": ("pinde", "pinde"), "kamper": ("kampe", "kampe"), "lager": ("lag", "laver")}
_TWO = re.compile(r"\d+|to|tre|fire|fem|seks|sju|syv|åtte|ni|ti|mange|flere|få|noen|alle|disse|de|begge|hvilke|antall|færre")
_NUMW = set("to tre fire fem seks sju syv åtte ni ti elleve tolv tjue hundre tusen mange flere noen like alle begge ulike forskjellige store små antall få færre flest hvilke andre disse de i hverandres røde blå gule grønne av".split())
_SUBJ = set("vi du han hun jeg man det den de som ola ingrid jonas vilde henrik solveig sander eirik tiril håkon thea og å dere hvis barna programmet cellen kvinnen gutten jenta mor far mamma pappa".split())


_BIT = {"bit": "bit", "biter": "bit", "biten": "bitten", "bitene": "bittene", "lagret": "gemt"}
_LOS = {"løsning": "opløsning", "løsninger": "opløsninger", "løsningen": "opløsningen", "løsningene": "opløsningerne", "løser": "opløser", "løses": "opløses", "løst": "opløst", "løste": "opløste", "omgjøres": "omdannes", "omgjør": "omdanner", "omgjort": "omdannet"}


def lookup(w, prev, unk):
    lo = w.lower()
    if w not in (lo, w.upper(), cap(lo)) and "-" not in w:   # ValueError, NaCl, IPv
        return w
    p = prev.lower()
    if lo in AMB:
        num = p in _NUMW or re.fullmatch(r"\d+|n|x|k", p) or p.endswith(("e", "ste")) and p not in _SUBJ
        if lo == "ganger":
            num = not (p in _SUBJ or p in ("", "og", "som", "eller", "når", "så", "deretter", "først", "til", "ikke") and p != "til")
        if lo == "lager" and p in ("de", "disse", "alle", "som"):
            num = False
        r = AMB[lo][0 if num else 1]
    elif lo == "lag":
        r = "lav" if p in ("", "eller", "og", "å") else "lag"
    elif lo == "svarte":
        r = "svarede" if p in ("elever", "elevene", "spurte", "barn", "kunder", "deltakere", "mange", "personer", "som", "har", "prosent", "alle") or re.fullmatch(r"\d+", p) else "sorte"
    elif lo == "stemme":
        r = "passe" if p in ("kan", "skal", "må", "vil", "å", "ikke") else "stemme"
    elif lo in ("synes", "syns"):
        r = "synes" if p in ("jeg", "du", "vi", "de", "han", "hun", "man", "dere", "mange") else "ses"
    elif SUBJ[0] == "matematik" and lo in ("kropp", "kroppen", "kroppens", "kropper", "kroppene"):
        r = {"kropp": "rumfigur", "kroppen": "rumfiguren", "kroppens": "rumfigurens", "kropper": "rumfigurer", "kroppene": "rumfigurerne"}[lo]
    elif lo == "snus" and SUBJ[0] == "matematik":
        r = "vendes"
    elif SUBJ[0] == "programmering" and lo in _BIT:
        r = _BIT[lo]
    elif SUBJ[0] == "science" and lo in _LOS and not (lo.startswith("løsning") and p in ("på", "denne")):
        r = _LOS[lo]
    elif lo in ("barn", "navn", "bord", "hus", "land", "brev", "skip", "bad") and (_TWO.fullmatch(p) or p.endswith("e") and p not in ("ikke", "store_")):
        r = {"barn": "børn", "navn": "navne", "bord": "borde", "hus": "huse", "land": "lande", "brev": "breve", "skip": "skibe", "bad": "bade"}[lo]
    elif lo == "barn" and p not in ("et", "ett", "hvert", "som", "fra") and not p.endswith("t"):
        r = "børn"
    elif lo in LEX:
        r = LEX[lo]
    elif lo.endswith("s") and lo[:-1] in LEX and len(lo) > 4:
        r = LEX[lo[:-1]] + "s"
    else:
        v = _val(lo) if len(lo) > 3 else None
        if v is not None and v > 12:
            r = da_words(v)
        elif "-" in w:
            r = "-".join(lookup(p, "", unk) if p.lower() in LEX else p for p in w.split("-"))
            return r
        else:
            if len(w) > 1:
                unk[lo] = unk.get(lo, 0) + 1
            return w
    if w.isupper() and len(w) > 1:
        if LEX.get(lo) and lo in ("og", "eller", "ikke", "både", "hvis", "da", "ellers") and len(w) > 1:
            return r.upper()
        return w if lo not in LEX or len(w) <= 4 and lo not in ("feil", "sann", "stor") else r.upper()
    if w[:1].isupper():
        return cap(r)
    return r


SG = set("kr km cm mm dm m g kg l dl cl ml t ton gram kilo kilogram meter liter centimeter millimeter kilometer decimeter deciliter mol volt watt joule newton ampere ohm hertz minut kelvin bar pascal gange point procent byte bit euro grader".split())
_DEN = {"en": "et", "den": "det", "min": "mit", "din": "dit", "sin": "sit", "anden": "andet", "denne": "dette", "hvilken": "hvilket", "én": "ét", "egen": "eget", "hver": "hvert", "halv": "halvt", "enhver": "ethvert"}
_DET2 = {v: k for k, v in _DEN.items()}
_TWOD = re.compile(r"[2-9]|\d{2,}|to|tre|fire|fem|seks|syv|otte|ni|ti|mange|flere|få|alle|disse|hvilke|færre|antal|slags")
_GAP = re.compile(r"(?:\u241f\d+\u241f|</?[bi]>|[ \u00a0])*")


_GN = dict([(w, "nt") for w in "bogstav træ rumfang felt billede ord tal svar led point system problem netværk databasesystem diagram skema regneark websted spil ur køreplan_ element eksempel område rum niveau dyr par ben øje øre hul lån blad glas brev bræt vindue værktøj kredsløb net signal symbol tegn ikon beløb virus kabel stykke spektrum tv centrum maksimum minimum polynomium parallelogram rektangel kvadrat prisme trapez kryds hjørne slag kast spring bånd lys metal grundstof stof molekyle atom fly tog hus kort æg æble bær frø skib brød hoved barn navn år kromosom gen protein enzym organ økosystem".split()]
           + [(w, "ut") for w in "betingelse bit byte router pixel algoritme cyklus radius figur app fil mappe procent radian rombe terning følge række kolonne størrelse masse hastighed".split()])
for _x in "formel lys analog rest areal mål".split():
    ADJT.pop(_x, None)
ADJB = {v: k for k, v in ADJT.items() if v != k}
PL.update(dict(x.split(">") for x in "hul>huller ciffer>cifre app>apps satellit>satellitter træ>træer felt>felter betingelse>betingelser".split()))
for _x in "vand affald salt gennemsnit luft mad data bit gang par sukker".split():
    PL.pop(_x, None)
_GC = {}


def ggen(w):
    if w in _GN:
        return _GN[w]
    if w in ADJT or w in ADJB:
        return None
    if w in _GC:
        return _GC[w]
    r = _gg(w)
    if r is None and w not in DN and w not in DV and w not in ADJT and w not in ADJB:
        for i in range(3, len(w) - 3):
            if w[i:] in _GN or w[i:] in DN:
                r = _GN.get(w[i:]) or _gg(w[i:])
                break
    _GC[w] = r
    return r


def _gg(w):
    t = DN.get(w)
    if not t:
        return None
    s = {x[:2] for x in t if x[2:4] in ("sg", "sp") and x.endswith("ind")}
    return s.pop() if len(s) == 1 else None


def agree(t):
    """dansk køn og tal: en felt → et felt, farlig affald → farligt affald, 3 navn → 3 navne"""
    ms = list(WR.finditer(t)) if False else list(re.finditer(W + r"|\d+(?:[.,]\d+)*", t))
    w = [m.group(0) for m in ms]
    n = len(w)
    ok = [False] * n
    for i in range(n - 1):
        g = t[ms[i].end():ms[i + 1].start()]
        ok[i] = bool(_GAP.fullmatch(g)) and " " in g
    put = lambda i, x: w.__setitem__(i, cap(x) if w[i][:1].isupper() else x)
    for i in range(n):
        d = w[i].lower()
        if (d in _DEN or d in _DET2) and not (i and w[i - 1].lower() == "blandt"):
            j, a = i, []
            while j < n - 1 and ok[j] and len(a) < 3:
                j += 1
                x = w[j].lower()
                g = ggen(x)
                nxt = w[j + 1].lower() if j + 1 < n and ok[j] else ""
                isadj = x in ADJT or x in ADJB or x in _DEN or x in _DET2 or x.endswith("e") and not g
                if isadj and nxt and (ggen(nxt) or nxt in ADJT or nxt in ADJB or nxt.endswith("e") and nxt not in DV) and x not in ("en", "et", "den", "det"):
                    a.append(j)
                    continue
                if g:
                    if not a and d in ("det", "den") and (x in DV or x in ADJT):
                        break
                    if d == "det" and i and (w[i - 1].lower() in ("er", "var", "bliver", "blev") or x in ("torden", "vinter", "sommer", "nat")):
                        break
                    if not a and d in ("det", "den", "hver", "hvert", "en", "et") and x in ("dag", "gang", "par", "stund", "tid"):
                        break
                    if g == "nt" and d in _DEN:
                        put(i, _DEN[d])
                    elif g == "ut" and d in _DET2:
                        put(i, _DET2[d])
                    if d not in ("den", "det", "denne", "dette", "min", "din", "sin", "mit", "dit", "sit"):
                        for k in a:
                            y = w[k].lower()
                            if k + 1 in a and y not in _DEN and y not in _DET2:   # stærkt negativ
                                continue
                            if g == "nt" and (y in ADJT or y in _DEN):
                                put(k, _DEN.get(y) or ADJT[y])
                            elif g == "ut" and (y in ADJB or y in _DET2):
                                put(k, _DET2.get(y) or ADJB[y])
                    elif a and w[a[0]].lower() in ("egen", "eget", "anden", "andet"):
                        y = w[a[0]].lower()
                        put(a[0], (_DEN if g == "nt" else _DET2).get(y, y))
                break
        elif d in ADJT and ADJT[d] != d and i < n - 1 and ok[i] and ggen(w[i + 1].lower()) == "nt" and w[i + 1].lower() not in DV and (i == 0 or not ok[i - 1] or w[i - 1].lower() not in ("den", "de")):
            put(i, ADJT[d])
        if i < n - 1 and ok[i] and (_TWOD.fullmatch(d) or i and _TWOD.fullmatch(w[i - 1].lower()) and ok[i - 1] and d.endswith("e") and not d.endswith(("ede", "gte"))):
            x = w[i + 1].lower()
            if x in PL and ggen(x) == "nt" and x not in ("mod", "ja", "hundrede", "tusind", "lys", "han", "hun") and x not in SG and x not in DV and x not in ADJT and x not in ADJB and not (d == "ti" and False):
                put(i + 1, PL[x])
    out, last = [], 0
    for m, x in zip(ms, w):
        out += [t[last:m.start()], x]
        last = m.end()
    return "".join(out) + t[last:]


_FV = "er|bliver|kan|skal|får|har|giver|kræves|ganger|trækker|vender|går|betyder|dividerer|bruger|kommer|stiger|falder|må|vil|findes|laver|regner|skriver|behøver|ændres|forsvinder|omdannes|dannes|flytter|begynder|viser|passer|sættes|lægger"
_SV = r"(?: (?=(?:<b>)?(?:det|du|den|der|man|vi|de|jeg|han|hun|ikke|[a-zæøå]{3,}(?:en|et|ne))\b))"
_COM = re.compile(r"(?:(?<=^)|(?<=[.:?!] )|(?<=>))((?:Når|Hvis|Selvom|Fordi) [^.,:;?!<>|]{8,110}?) ((?:%s)%s)" % (_FV, _SV))


def comma(t):
    def r(m):
        a = m.group(1)
        if re.search(r" (?:som|der|og|at|hvis|når|eller|ikke)$| og \w+$", a):
            return m.group(0)
        if not re.search(r"\b(?:%s|\w+(?:er|es|e))\b" % _FV, " ".join(a.split()[2:])) and "=" not in a:
            return m.group(0)
        return a + ", " + m.group(2)
    return _COM.sub(r, t)


_NEU = set("et intet noget ethvert hvert noget".split())
_PREP = set("i på til fra med for af om under over ved uden når hvis og eller men at end som der så i mellem gennem efter".split())


def igt(t):
    """-ig → -igt: et rigtigt svar; det/svaret er rigtigt; hurtigt/forsigtigt som biord"""
    t = re.sub(r"\b([Ee]t|[Ii]ntet|[Ee]thvert|[Hh]vert|[Ii]kke noget)((?: (?:<b>)?[a-zæøå]+)?) ((?:<b>)?[a-zæøå]+[ld]?ig)\b(?=(?:</b>)? [a-zæøå(])", lambda m: m.group(1) + m.group(2) + " " + m.group(3) + "t", t)
    t = re.sub(r"\b((?:[Dd]et|[Dd]ette|[Ss]varet|[Tt]allet|[Hh]vad|[Aa]lt|[Uu]dsagnet|[Rr]esultatet|\w+et) (?:er|var|bliver|blev|virker|lyder)(?: (?:ikke|altid|kun|meget|helt|også|derfor|lige|så|lidt|normalt|nok|stadig))?) (<b>)?([a-zæøå]+ig)\b", lambda m: m.group(1) + " " + (m.group(2) or "") + m.group(3) + "t", t)
    t = re.sub(r"\b([Ee]r|[Vv]ar) (det|svaret|tallet|resultatet|dette) ([a-zæøå]+ig)\b", r"\1 \2 \3t", t)
    return t


def _inf(m):
    w = m.group(1)
    return "at " + (w + "e" if w not in DV_INF and w + "e" in DV and not w.endswith(("e", "å", "r", "s")) else w)


DV_INF = set("se gå stå få slå nå tro bo sy dø gi ske flå spå så må kan skal vil al".split())
_LNG = {"lang": "langt", "bred": "bredt", "høj": "højt", "dyb": "dybt", "tyk": "tykt"}
_ADV = "ikke|altid|ofte|meget|mere|næsten|også|lige|for|så|helt|kun|nu|normalt|aldrig"


def _nadj(m):
    n = m.group(1).lower()
    if n != "det" and not (n.endswith("et") and any(x[:2] == "nt" and x.endswith("def") for x in DN.get(n, []))):
        return m.group(0)
    return m.group(1) + m.group(2) + re.sub(r"[a-zæøå]+", lambda k: ADJT.get(k.group(0), k.group(0)), m.group(3))


POST = [(re.compile(a), b) for a, b in [
    (r"\bNår (?=([a-zæøå]+) (?:man|du|jeg|vi|de|I|det|den|en|et|ordet|han|hun)\b)", lambda m: "Hvornår " if m.group(1) in DV and (m.group(1).endswith("r") or m.group(1) in ("kan", "skal", "vil", "må")) else m.group(0)),
    (r"\b([Hh])vilke ord er lige i\b", r"\1vilke ord er ens i"), (r"\bspørgsmålet høflig\b", "spørgsmålet høfligt"), (r"\brigtig stavning\b", "rigtig stavning"),    (r"\b([Hh])ellere ikke\b", r"\1eller ikke"), (r"\bikke hellere\b", "heller ikke"),    (r"\b([Ee])t lidt (?=[a-zæøå]{3,}\b)", r"\1t lille "), (r"\b(første (?:8|16|24|32)) bittene\b", r"\1 bit"), (r"(?<=[;.] )([Oo])mdanner (?=(?:den|det|med|først)\b)", r"\1mdan "),    (r"\b((?:svar|tal|udtryk|par|spil|stof|resultat|punkt|kr|system|ord) er )(rimelig|mulig|rigtig|farlig|giftig|vigtig|tydelig|billig|nødvendig|gyldig|ugyldig)\b(?! [a-zæøå]+(?:e|er|t)\b)", r"\1\2t"),
    (r"\b(Hvor (?:mange|meget)[^?.]*?) bliver det\b", r"\1 bliver der"), (r"\bDet bliver (?=\d+ (?:flere|til)|[eé]n over|\d+ over|plads|flere|færre)", "Der bliver "),
    (r"\btil næste(?=[?.,])", "til den næste"), (r"\b[Dd]e[nt] (\d+)\. stregen\b", r"den \1. streg"), (r"\banden side linjen\b", "anden side af linjen"),
    (r"\bRigtig er (?=[A-D]\b)", "Det rigtige svar er "), (r"\bbasen (?=\d+(?:,\d+)? (?:cm|m|dm)\b)", "grundlinjen "), (r"\ben 12-timersur\b", "et 12-timersur"),
    (r"(?<=[\w)²³ⁿ])(,?) der (?=−?\d+ [≤<])", r"\1 hvor "),    (r"\b([A-Za-zæøåÆØÅ]+et|[Dd]et)( (?:er|bliver|var|blev)(?: (?:%s))? )((?:[a-zæøå]+, )*[a-zæøå]+(?: (?:og|eller) [a-zæøå]+)?)(?=[.;:?!)]|$| (?:at|end|fordi|for|hvis|når|til|i|på|som|med|her|nu)\b)" % _ADV, _nadj),
    (r"\bhar blevet\b", "er blevet"), (r"\bRigtigt par er\b", "Det rigtige par er"), (r"\b([Rr])igtigt svar er\b", lambda m: "Det rigtige svar er" if m.group(1) == "R" else "det rigtige svar er"),
    (r"\bRigtigt svar:", "Det rigtige svar:"),
    (r"\b(Hvad|hvad) sker (?=med|når|i|ved|hvis)", r"\1 sker der "),
    (r"\b([Aa])ntallet (?!af\b|er\b|i\b|på\b|der\b|som\b|med\b|stiger|falder|bliver|fordobles|ganges|vokser|skal|kan|til|og|ved|pr)(?=[a-zæøå]{4,}(?:er|e)\b)", r"\1ntallet af "),    (r"\bat ([a-zæøå]{3,})\b", _inf),
    (r"\b(hvem|hvad) som (?=\w)", r"\1 der "), (r"\b(Hvem|Hvad) som (?=\w)", r"\1 der "),
    (r"\b([Dd])et er (\d+) (?=(?!kr|cm|km|mm|dm|gange|og|mere|mindre|procent|grader|minutter|timer|sekunder|meter|som|større|højere|kroner|dage|uger|år|til|for|igen|eller|liter|gram|på|i)[a-zæøå]{3,})", r"\1er er \2 "),
    (r"\b([Dd])et er (mindst|flest) (?=[a-zæøå]+e )", r"\1er er \2 "),
    (r"\b(E)r det (ingen|nogle|nogen|mange|flere|færre|plads|liv|øre)\b", r"\1r der \2"),
    (r"\b(u?mulig|Umulig|Mulig)\b(?! (\w+))", r"\1t"),
    (r"\b(sandsynlig)(?= at\b|[?])", r"\1t"), (r"\b(det (?:er|var) (?:mest|mindst|lige) sandsynlig)\b", r"\1t"),
    (r"\bdelelig med\b", "deleligt med"), (r"\b((?:spil|spillet|her er det|det er) )retfærdig\b", r"\1retfærdigt"),
    (r"\b((?:felt|rektangel|rektanglet|kvadrat|kvadratet|hus|huset|tårn|tårnet|bord|bordet|tog|toget|træ|træet|rum|rummet|skib|skibet|reb|rebet|stykke|stykket|dyr|bånd|båndet|billede|billedet|areal|hegn|hegnet) (?:som |der )?er (?:cirka )?[\d.,]+ \w+) (lang|bred|høj|dyb|tyk)\b", lambda m: m.group(1) + " " + _LNG[m.group(2)]),
    (r"\b((?:En|en|Den) \w+ (?:som |der )?er (?:cirka )?[\d.,]+ \w+ )(lang|bred|høj|dyb)t\b", r"\1\2"),
    (r"\b([Hh]vor )(lang|bred|høj|dyb|tung)t (er|var) (\w+en)\b", r"\1\2 \3 \4"),
    (r"\b([Hh]vor )(lang|bred|høj|dyb|tung) (er|var) (?=(?:rektanglet|huset|tårnet|bordet|toget|træet|rummet|skibet|rebet|stykket|feltet|båndet|hegnet|kvadratet|tæppet|barnet|dyret)\b)", r"\1\2t \3 "),
    (r"\b([ØøNn])(vre|edre) kvartilen\b", r"\1\2 kvartil"),
    (r"\b(polygon|Polygon) \(polygon\)", r"\1 (mangekant)"),    (r"\b([Hh])vor (mange|meget) (?!(?:minutter|timer|km|kilometer|meter|cm|kroner|sekunder|dage|procent|grader?|liter|dl|gram|kg|uger|år|gange)\b)([^.?!:<|]{2,60}?) (er|var|bliver) det\b(?! som)", r"\1vor \2 \3 \4 der"),
    (r"\b([Dd])et (kræves|dannes|findes|mangler|frigives|frigøres|udvikles|opstår) (?=\w)", r"\1er \2 "),
    (r"\b(kræves|dannes|findes|mangler|sker|frigives|opstår) det\b", r"\1 der"),
    (r"\b(er|var|bliver) det (ingen|ikke nogen|nogle|nogen|mange|flere|færre|plads|liv|luft|vand i|øre|kun én|mindst én|mad)\b", r"\1 der \2"),
    (r"\b([Dd])et (er|var|bliver) (ingen|ikke nogen|nogle|mange|flere|færre|plads|liv på|vand i|mindst én|altid mindst)\b", r"\1er \2 \3"),
    (r"\b(bruges|bruger man|bruges ofte|bruges også) for at\b", r"\1 til at"),
    (r"\b(bruges) for\b", r"\1 til"),
    (r"\b(et|hvert|ethvert) betingelser\b", lambda m: {"et": "en", "hvert": "hver", "ethvert": "enhver"}[m.group(1)] + " betingelse"),
    (r"\bbetingelsen er sandt\b", "betingelsen er sand"), (r"\bbetingelse som er sandt\b", "betingelse som er sand"), (r"\bbetingelsen er falsk\b", "betingelsen er falsk"),
    (r"\b([Nn])æste hel ", r"\1æste hele "),
    (r"\b(C|c)ifferet (\d) (står på [^.]*)\. Den er\b", r"\1ifferet \2 \3. Det er"),
    (r"\b(noget|intet|et svar|et tal|et udtryk) (er )?([a-zæøå]+ig)\b", r"\1 \2\3t"),
    (r"\b([Ss])æt uden for (\S+?)(?= i\b|[:.,])", r"\1æt \2 uden for parentes"),
    (r"\b(harN|har|havde|er|bliver|blevet) (tidligere |ofte |ikke |aldrig )?sæt\b", r"\1 \2set"),
    (r"\b(fejl)(?= (?:fortegn|enhed|søjle|information|svar|tal|retning|rækkefølge|ciffer|måde|formel|regneart|akse|led|kolonne|plads|sted|vej|side|type|indrykning|navn|variabel|antal)\b)", "forkert"),
    (r"^Fejl(?=, svaret|, det rigtige)", "Forkert"), (r"^Fejl$", "Forkert"), (r"(?<=<th>)Fejl(?=</th>)", "Forkert"),
    (r"\bDa (?=(?:bliver|er|kan|har|får|skal|går|stiger|falder|kommer|vil|vælger|viser|bruger|passer|gælder|må|behøver|ændres|dannes|forsvinder|giver|sker|kræves|vokser|opstår|når|optages|deles|bevæger|ganger|findes|ser|ved|sætter|tager|lægger|smelter|regner|trækker|løber|mangler|har|begynder|slutter|falder)\b)", "Så "),
    (r", da (?=(?:bliver|er der|kan du|kan man|får du)\b)", ", så "),
    (r"\btil sammen\b(?=[?.])", "i alt"), (r"\btil sammen\b", "tilsammen"),
    (r"\bpå (\d+)\. klasse\b", r"i \1. klasse"), (r"\b[Pp]å (\d)\.g\b", r"i \1.g"),
    (r"\b0\. klasse\b", "børnehaveklassen"),
    (r"\b((?i:arealet|omkredsen|rumfanget|radius|radien|diameteren|længden|højden|massen|alderen|størrelsen|energien|farten|hastigheden|bølgelængden|temperaturen|kroppen|musklerne|øjnene|pelsen|følelserne|egenskaberne|graden|elevationsvinklen|tyngden|væksten|bevægelsen|bevægelsesmængden|svingningstiden)) til (?!at\b|højre|venstre|\d)", r"\1 af "),
    (r"\b([Gg]rafen|[Gg]raferne|[Tt]angenten|[Ss]ymmetrilinjen|[Aa]symptoten|[Nn]ulpunkterne|[Nn]ulpunktet|[Hh]ældningen|[Ll]igningen|[Tt]oppunktet|[Bb]undpunktet|[Vv]endepunktet|[Ee]kstremumspunkterne|[Aa]symptoterne|[Pp]unkterne) til (?!at\b|højre|venstre|\d)", r"\1 for "),
    (r"\b(roden|rødderne) til\b", r"\1 i"), (r"\b(løsningen|løsningerne) til (?=lign|ulig|y|x)", r"\1 på "),
    (r"(?<=\d)[ \u00a0\u202f](?=\d{3}(?!\d))", "."),
    (r"\ben kors\b", "et kryds"),
    (r"\bat at\b", "at"),
    (r"\b([Hh])vilken (tal|svar|ord|udtryk|tegn|dyr|par|led|punkt|areal|udsagn)\b", r"\1vilket \2"),
    (r"\b1 (enere|tiere|hundreder|tusinder|point)\b", lambda m: "1 " + {"enere": "ener", "tiere": "tier", "hundreder": "hundrede", "tusinder": "tusind", "point": "point"}[m.group(1)]),
    (r"(?<=\d) ?st(?=\)|\b(?!\w))(?=\))", " stk."),
    (r"\bpr\.\.", "pr."),
]]


def post(t):
    t = igt(t)
    if SUBJ[0] == "matematik" and re.search(r"linje|tangent|sekant|graf|y-akse|a-værdi|y = |f′|afled", t, re.I):
        t = re.sub(r"\b([Ss])tigning(en|er|erne)?\b(?! på \d)", lambda m: ("H" if m.group(1) == "S" else "h") + "ældning" + (m.group(2) or ""), t)
    for a, b in POST:
        t = a.sub(b, t)
    return t


def _npl(w):
    i = info(w)
    return bool(i and i[2] == "ind" and w in NOUN and LEX.get(w, w) not in DV and not re.fullmatch("er|var|kan|skal|vil|må|går|kom|kommer|får|har|bor|deler|ligger|sitter|lager|gir|vokser|bruker|viser|alltid|finnes|også|ikke", w))


_REL = "det|den|de|du|vi|man|en|et|jeg|han|hun|alle|hver|hvert|noen|ingen|ikke|både|kun|bare|to|tre|x|y|n|c|a|b|f|begge|elever|elevene|dette|disse|mange|vannet|lyset"
PRE = [(re.compile(a), b) for a, b in [
    (r"(?:(?<=^)|(?<=[.:?!] ))Om (?=(?!t år|\d|et par|en |ett |to |tre |hvor |morgenen|dagen|natten|kvelden|våren|sommeren|høsten|vinteren|frø)\w)", "Hvis "),
    (r"(?<=: )om (?!stoffet|frø)", "hvis "), (r", om (?=x-aksen|\(|sin|a²)", ", hvis "),
    (r"(?<=[\w)])(,?) der (?=(?:%s)\b)" % _REL, r"\1 hvor "),
    (r"(?<=[\w)])(,?) der (?=\w+(?:en|et|ene|a|ne)\b)", lambda m: m.group(1) + " hvor "),
    (r"\bDer (?=\w+(?:en|et|ene|ne) (?!som))", "Hvor "),
    (r"\b(Hvor (?:mye|fort|mange)[^.?]{0,20}) øker\b", r"\1 ⟦stiger⟧"),
    (r"\bøker(?= (?:med|til|fra|når|hvis|mens|ikke|jevnt|raskt|hver|og|eller|da|like|eksponentielt|lineært|igjen|mest|alltid|også)\b|[.,;:?»]|$)", "⟦stiger⟧"),
    (r"\bøker\b", "⟦øger⟧"), (r"\b(har|hadde) økt(?= med| fra| til|[.,?])", lambda m: "⟦er steget⟧" if m.group(1) == "har" else "⟦var steget⟧"), (r"\bøkte(?= (?:med|fra|til|og|i)\b|[.,?])", "⟦steg⟧"),
    (r"\b(har|hadde) minsket(?= med| fra| til|[.,?])", "⟦er faldet⟧"), (r"\bminsket(?= (?:med|fra|til|i)\b|[.,?])", "⟦faldt⟧"),
    (r"(?<=[\w)])(,?) der (?=[A-Za-zπ](?:[₀-₉²′″]|\b)(?! er en)|return\b)", r"\1 hvor "), (r"(?<=[\w)])(,?) der ([a-zæøå]+)(?= [a-zæøå])", lambda m: m.group(1) + (" hvor " if _npl(m.group(2)) else " der ") + m.group(2)),
    (r"\bminsker(?= (?:med|til|fra|når|hvis|mens|ikke|jevnt|raskt|hver|og|eller|da|i|for)\b|[.,;:?»]|$)", "⟦falder⟧"),
    (r"\bdet (kommer|går|sitter|ligger|bor|vokser|lever|mangler|skjer) (?=(?:en|et|mange|flere|ingen|noen|to|tre|\d+)\b)", r"⟦der⟧ \1 "),
    (r"\b(\d+)\.(?:[–-](\d+)\.)? trinn\b", lambda m: "⟦%s⟧" % ("%d.–%d. klasse" % (int(m.group(1)) - 1, int(m.group(2)) - 1) if m.group(2) else "%d. klasse" % (int(m.group(1)) - 1))),
    (r"\bVg(\d)\b", r"⟦\1.g⟧"), (r"\b1T\b", "⟦Matematik B⟧"), (r"\bMatematikk R[12]\b", "⟦Matematik A⟧"), (r"\bR[12](?=\)|,|\.)", "⟦Matematik A⟧"),
    (r"\b(Biologi|Fysikk|Kjemi) ([12])\b", lambda m: "⟦%s %s⟧" % ({"Biologi": "Biologi", "Fysikk": "Fysik", "Kjemi": "Kemi"}[m.group(1)], "BA"[int(m.group(2)) - 1])),
    (r"\bLK20\b", "⟦fagplanen⟧"), (r"\bOslo\b", "⟦København⟧"), (r"\bBergen\b", "⟦Aarhus⟧"), (r"\bTromsø\b", "⟦Skagen⟧"), (r"\bStavanger\b", "⟦Esbjerg⟧"), (r"\bDrammen\b", "⟦Odense⟧"),
    (r"\bFaktisk\.no\b", "⟦TjekDet⟧"), (r"\bKI\b", "⟦AI⟧"),
]]


def seg(t, unk):
    if not WR.search(t):
        return t
    for a, b in PRE:
        t = a.sub(b, t)
    t = _NRE.sub(lambda m: "⟦%s%s⟧" % (NAMES[m.group(1)], "" if not m.group(2) and not m.group(3) else "’" if NAMES[m.group(1)].endswith("s") else "s"), t)
    # hold på ⟦…⟧
    parts = re.split(r"(⟦[^⟧]*⟧)", t)
    # dobbelt bestemthed før opslag
    out = []
    for p in parts:
        if p.startswith("⟦"):
            out.append(p)
            continue
        toks, last = [], 0
        for m in WR.finditer(p):
            toks += [p[last:m.start()], m.group(0)]
            last = m.end()
        toks.append(p[last:])
        core = undouble(toks[1:-1]) if len(toks) > 2 else toks[1:-1]
        p = toks[0] + "".join(core) + (toks[-1] if len(toks) > 1 else "")
        p = re.sub(_NUMRUN.pattern, lambda m: "⟦%s⟧" % _numrun(m) if _numrun(m) != m.group(0) else m.group(0), p, flags=re.I)
        p = "".join(x if x.startswith("⟦") else _PRE.sub(lambda m: "⟦" + _PH[m.group(1)] + "⟧", x) for x in re.split(r"(⟦[^⟧]*⟧)", p))
        q = []
        for x in re.split(r"(⟦[^⟧]*⟧)", p):
            if x.startswith("⟦"):
                q.append(x)
                continue
            last, prev, r = 0, "", []
            for m in re.finditer(W + r"|\d+", x):
                r.append(x[last:m.start()])
                g = x[last:m.start()]
                if re.search(r"[.!?:;,(]", g):
                    prev = ""
                r.append(m.group(0) if m.group(0).isdigit() else lookup(m.group(0), prev, unk))
                prev = m.group(0)
                last = m.end()
            r.append(x[last:])
            q.append("".join(r))
        out.append("".join(q))
    return re.sub("[⟦⟧]", "", "".join(out))


SPLIT = "\u241f"


def whole(s, unk):
    keep = []

    def hide(m):
        x = m.group(0)
        if "aria-label='" in x:
            x = re.sub(r"aria-label='([^']*)'", lambda k: "aria-label='%s'" % whole(k.group(1), unk), x)
        if x.startswith("<span class='code'>"):
            x = code(x)
        keep.append(x)
        return SPLIT + str(len(keep) - 1) + SPLIT
    t = TAG.sub(hide, s)
    ent = []
    t = re.sub(r"&[a-z]+;|&#\d+;|\b\w+\(\)|\b(?:selection|insertion|bubble|merge) sort\b|\{[^{}]*\}|%[sd]|%\.\d+f", lambda m: (ent.append(m.group(0)), "\u241e%d\u241e" % (len(ent) - 1))[1], t)
    # <b>, </b>, <i> ud af teksten, så regler virker hen over dem: \u2060n\u2060 lige efter mellemrummet
    inline = re.compile(SPLIT + r"(\d+)" + SPLIT)
    blocks = re.split("(" + SPLIT + r"\d+" + SPLIT + ")", t)
    res, buf = [], []

    def flush():
        if not buf:
            return
        plain, marks = "", []
        for kind, x in buf:
            if kind == "t":
                plain += x
            else:
                marks.append((len(WR.findall(plain)), len(plain), x, plain[-1:].isalnum()))
        if not marks:
            res.append(seg(plain, unk))
        else:
            res.append(place(plain, marks, seg, unk))
        buf.clear()
    for b in blocks:
        m = inline.fullmatch(b)
        if m and keep[int(m.group(1))] in ("<b>", "</b>", "<i>", "</i>"):
            buf.append(("m", b))
        elif m:
            flush()
            res.append(b)
        elif b:
            buf.append(("t", b))
    flush()
    t = "".join(res)
    t = re.sub(SPLIT + r"(\d+)" + SPLIT, lambda m: keep[int(m.group(1))] if keep[int(m.group(1))] in ("<b>", "</b>", "<i>", "</i>") else m.group(0), t)
    t = agree(comma(post(t)))
    t = re.sub("\u241e(\\d+)\u241e", lambda m: ent[int(m.group(1))], t)
    t = re.sub(SPLIT + r"(\d+)" + SPLIT, lambda m: keep[int(m.group(1))], t)
    t = t.translate({171: 187, 187: 171})   # »…«
    return re.sub(r"(<th[^>]*>)Fejl(</th>\s*<th[^>]*>)Rigtig(</th>)", r"\1Forkert\2Rigtigt\3", t)


def place(plain, marks, f, unk):
    """oversæt hele teksten og sæt mærkerne tilbage: stykkerne mellem mærkerne oversættes hver for sig, men med reglerne fra helheden"""
    cuts = [0] + [m[1] for m in marks] + [len(plain)]
    pieces = [plain[cuts[i]:cuts[i + 1]] for i in range(len(cuts) - 1)]
    full = f(plain, unk)
    sep = [f(p, {}) for p in pieces]
    if "".join(sep) == full:
        out = sep
    else:
        # anden udgave: dobbelt bestemthed i helheden, resten stykvis
        fixed = plain
        toks, last = [], 0
        ms = list(WR.finditer(plain))
        core = []
        for i, m in enumerate(ms):
            if i:
                core.append(plain[last:m.start()])
            core.append(m.group(0))
            last = m.end()
        new = undouble(list(core)) if core else core
        delta, pos = [], []
        for i, m in enumerate(ms):
            pos.append((m.start(), m.end(), new[2 * i]))
        out = []
        for i in range(len(cuts) - 1):
            a, b = cuts[i], cuts[i + 1]
            s, last = "", a
            for x, y, w in pos:
                if x >= a and y <= b:
                    s += plain[last:x] + w
                    last = y
            s += plain[last:b]
            out.append(f(s, {}))
    r = out[0]
    for i, m in enumerate(marks):
        r += m[2] + out[i + 1]
    return r


# --- kode: faste ord i <span class='code'> (variabler og tekster)
CODEMAP = dict(x.split(">") for x in """poeng>point areal>areal bestand>bestand lys>lys lampe>lampe vann>vand dager>dage innskudd>indskud flytt>flyt lite>lidt middels>middel
dempet>daempet Teller>Taeller navn>navn like>lige ferdig>faerdig divisjon>division null>nul ikke>ikke heltall>heltal mangler>mangler Alder>Alder Bergen>Aarhus tverrsum>tvaersum
ape>abe sykkel>cykel Sykkel>Cykel deler>dele antall>antal klasse>klasse aar>aar Dyr>Dyr Kjoretoy>Koeretoej lyd>lyd stille>stille Tromme>Tromme Klokke>Klokke Ku>Ko Tog>Tog And>And
nettverk>netvaerk hei>hej Hei>Hej algoritme>algoritme maskin>maskine tastatur>tastatur Oslo>Odense eple>aeble banan>banan paere>paere snitt>snit poengsum>pointtal pris>pris rabatt>rabat hoyde>hoejde bredde>bredde
sum_tall>sum_tal tall>tal liste>liste storst>stoerst minst>mindst rute>felt vekt>vaegt uke>uge Kari>Clara Ola>Mads Ingrid>Freja Per>Anton maned>maaned lonn>loen teller>taeller farge>farve kull>kuld hund>hund katt>kat Katt>Kat bok>bog""".split())
_CW = re.compile(r"(?<![A-Za-zÆØÅæøå0-9])(" + "|".join(sorted(CODEMAP, key=len, reverse=True)) + r")(?![A-Za-zÆØÅæøå0-9])")
KEEPCODE = [False]


def _strs(cs):
    return set(re.findall(r"(?:'|&#39;|&quot;)([^'&<]+?)(?:'|&#39;|&quot;)", cs))


def code(x):
    if KEEPCODE[0] or re.search(r"\bs = (?:'|&#39;)(\w+)(?:'|&#39;)|len\(|\[::|\[-?\d*:|in (?:'|&#39;)", x):   # svaret afhænger af bogstaverne
        return x
    return re.sub(r">[^<]+<", lambda k: _CW.sub(lambda q: CODEMAP[q.group(1)], k.group(0)), ">" + x + "<")[1:-1]


def item_fix(src, it):
    """svarene skal passe til teksten i koden"""
    cs = re.findall(r"<span class='code'>(.*?)</span>(?!</span>)", src["q"], re.S)
    if not cs:
        return it
    cs2 = " ".join(re.findall(r"<span class='code'>(.*?)</span>(?!</span>)", it["q"], re.S))
    raw = " ".join(cs)
    same = cs2 == raw
    word = re.search(r"\bs = (?:'|&#39;)(\w+)(?:'|&#39;)", raw)
    for i, z in enumerate(src["c"]):
        if same and word and re.fullmatch(r"[a-zæøå]{1,14}", z):   # bogstaver fra strengen
            it["c"][i] = z
            continue
        zt = re.sub("<[^>]*>", "", z)
        if zt in _strs(raw) or re.search(r"(?<![\w])%s(?![\w])" % re.escape(zt), re.sub("<[^>]*>", "", raw)) and len(WR.findall(zt)) and len(zt.split()) <= 3:
            it["c"][i] = z if same else code("<span class='code'>" + z + "</span>")[len("<span class='code'>"):-7]
    return it


def subject(s):
    SUBJ[0] = {"matematikk": "matematik"}.get(s, s)


class Tr:
    def __init__(self, *a, **k):
        self.unknown = {}
        self.cache = {}

    def save(self):
        pass

    def fix(self, t):
        return post(t)

    def translate(self, strings):
        for s in strings:
            if s and s not in self.cache:
                self.cache[s] = whole(s, self.unknown)
        return {s: self.cache.get(s, s) for s in strings}


if __name__ == "__main__":
    t = Tr()
    for x in sys.argv[1:]:
        print(t.translate([x])[x])
    print(t.unknown)
