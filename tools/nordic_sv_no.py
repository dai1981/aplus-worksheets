# -*- coding: utf-8 -*-
"""
Svensk → norsk bokmål for enhetene i content/no (matematikk, naturfag, programmering, engelsk).
Ordliste (nordic_sv_no.json, gjennomgått for hånd) i stedet for Apertium: ord for ord, faste uttrykk først, deretter samsvar
(en/et, den/det, hvilken/hvilket, adjektivets -t og denne/dette + bestemt form) med kjønn fra Apertiums norske ordbok (nordic_genus_no.json).
Samme grensesnitt som nordic.Tr: translate(strings) → {sv: no}, fix(t), save(), unknown.
  python3 nordic_sv_no.py "Vilken är arean av rektangeln?"
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = json.load(open(os.path.join(HERE, "nordic_sv_no.json"), encoding="utf-8"))
GEN = json.load(open(os.path.join(HERE, "nordic_genus_no.json"), encoding="utf-8"))
INF = set(json.load(open(os.path.join(HERE, "nordic_inf_sv.json"), encoding="utf-8")))
KW = set("for in and or not if else elif while def return import from as is with try except finally class print True False None break continue pass in range int str float list dict set len".split())
W = r"[A-Za-zÅÄÖåäöéÉüæø]+(?:-[A-Za-zÅÄÖåäöéÉüæø]+)*"
WR = re.compile(W)
TAG = re.compile(r"(<span class='code'>.*?</span>(?!</span>)|<b>(?:%s)</b>|<[^>]*>)" % "|".join(sorted(KW)), re.S)
ADV = set("inte aldrig alltid bara först sedan snabbt ofta själv också både lätt helt ännu enkelt rätt bäst då kunna".split())

# --- tallord
import nordic_nob as _N
sv_value, no_words = _N.sv_value, getattr(_N, "no_words", None)

P = [l.split("|") for l in open(os.path.join(HERE, "nordic_sv_no_phrases.txt"), encoding="utf-8").read().split("\n") if l.strip() and not l.startswith("#")]
P.sort(key=lambda r: -len(r[0]))


def cap(s):
    return s[:1].upper() + s[1:]


_PH = {}
for a, b in P:
    _PH[a] = b
    _PH[cap(a)] = cap(b)
_PRE = re.compile(r"(?<![\w-])(" + "|".join(re.escape(k) for k in sorted(_PH, key=len, reverse=True)) + r")(?![\w-])")
NAMES = dict(x.split(">") for x in "Olle>Ola Elsa>Ingrid Nils>Jonas Selma>Sara Freja>Frida Vera>Vilde Viktor>Henrik Ludvig>Magnus Saga>Solveig Liam>Sander Ebba>Emma Melvin>Mathias Oscar>Oskar William>Eirik Alice>Tiril Hugo>Håkon Wilma>Thea Maja>Maja Alma>Alma Leo>Leo Ella>Ella Noah>Noah Nora>Nora Elias>Elias".split())
NAMES_ON = [True]


def _name(m):
    n = m.group(1)
    r = NAMES[n] if NAMES_ON[0] else n
    g = m.group(2) or ""
    return "⟦%s%s⟧" % (r, "’" if g and r.endswith("s") else g)


RULES = [(re.compile(r"\b(%s)(s)?\b" % "|".join(NAMES)), _name)] + [(re.compile(a), b) for a, b in [
    (r"\b(kontrollera\w*|avgör\w*|[Uu]ndersök\w*|visar|frågar?|testa\w*|prövar?|gjorde|gör|göra|gjort|uppgifter|information|egenskaper|[Dd]e|vet|veta|se|handlar|snabbt se) om (?=\S)", lambda m: m.group(1) + " ⟦om⟧ "),
    (r"\bfor (\w+) in (?=range|\w+\b(?::|$))", r"⟦for \1 in⟧ "),
    (r"\blen\b", "⟦len⟧"),
    (r"\b[Ee]tt (?=(?:mer|mindre|till|större)\b)", lambda m: "⟦én⟧ "),
    (r"(?<=\b1 )(tiotal|ental|hundratal|tusental)\b", lambda m: "⟦%s⟧" % {"tiotal": "tier", "ental": "ener", "hundratal": "hundrer", "tusental": "tusener"}[m.group(1)]),
    (r"\bvar(?=[.,;?])", "⟦hver⟧"),
    (r"\bvar (?=\d+:e)", "⟦hver⟧ "),
    (r"\b[Vv]ar (?=(?:peker|är|ligger|saker|platsen) )", lambda m: "⟦%s⟧ " % ("Hvor" if m.group(0)[0] == "V" else "hvor")),
    (r"\b[Vv]ar (?=(?:används|brukar|använder|ser|anmäler|ska|sker|har) )", "⟦Hvor⟧ "),
    (r"(?<=och )var (?=ligger)|(?<=visar )var (?=linjen)|(?<=beskriver )var |(?<=veta )var (?=en)", "⟦hvor⟧ "),
    (r"\bvar (tjugonde|femtonde|tionde|femte)\b", lambda m: "⟦hvert %s⟧" % {"tjugonde": "tjuende", "femtonde": "femtende", "tionde": "tiende", "femte": "femte"}[m.group(1)]),
    (r", utan (?=komprimering|avrundning|återläggning)", ", ⟦uten⟧ "),
    (r"\b(?:Lgr22|Gy25)\b", lambda m: "⟦LK20⟧"),
    (r"\b(För |för |I |i )?[Åå]rskurs(?:erna)? (\d+)(?:[–-](\d+))?\b", lambda m: "⟦%s%s. trinn⟧" % ({"för ": "for ", "För ": "For "}.get(m.group(1), m.group(1) or ""), "%d.–%d" % (int(m.group(2)) + 1, int(m.group(3)) + 1) if m.group(3) else int(m.group(2)) + 1)),
    (r"\b[Åå]k (\d+)(?:[–-](\d+))?\b", lambda m: "⟦%s. trinn⟧" % ("%d.–%d" % (int(m.group(1)) + 1, int(m.group(2)) + 1) if m.group(2) else int(m.group(1)) + 1)),
    (r"\b([Mm]atematik) nivå (1c|2c|3c|4|5)\b", lambda m: "⟦%s %s⟧" % ("Matematikk" if m.group(1)[0] == "M" else "matematikk", {"1c": "1T", "2c": "R1", "3c": "R1", "4": "R2", "5": "R2"}[m.group(2)])),
    (r"\b([Bb]iologi|[Ff]ysik|[Kk]emi) nivå (1b|\d)\b", lambda m: "⟦%s %s⟧" % ({"b": "biologi", "f": "fysikk", "k": "kjemi", "B": "Biologi", "F": "Fysikk", "K": "Kjemi"}[m.group(1)[0]], m.group(2)[0])),
    (r"\b[Pp]rogrammering nivå 1\b", lambda m: "⟦Programmering og modellering X⟧"),
    (r"\b[Ee]ngelska nivå (\d)\b", lambda m: "⟦engelsk Vg%s⟧" % m.group(1)),
    (r"\b([Mm])atematik (1c|2c|3c|4|5)\b(?! [a-zåäö])", lambda m: "⟦%satematikk %s⟧" % (m.group(1), {"1c": "1T", "2c": "R1", "3c": "R1", "4": "R2", "5": "R2"}[m.group(2)])),
    (r"\bnivå (1c|2c|3c)\b", lambda m: "⟦%s⟧" % {"1c": "1T", "2c": "R1", "3c": "R1"}[m.group(1)]),
    (r"\b(\d+):(?:e|a)\b", r"⟦\1.⟧"),
    (r"\b([Vv])(?:ilken|ilket) (är|var|blir)\b(?! (?:större|störst|minst|mindre|rätt|fel|sann|falsk|längst|tyngst|dyrast|billigast|längre|tyngre|snabbast|högst|lägst))", lambda m: "⟦%sva⟧ %s" % ("H" if m.group(1) == "V" else "h", m.group(2))),
    (r"\b([Vv])ar (?=(?:är|finns|ligger|bildas|sker|hamnar|börjar|slutar|står|skär|bor|kan|sitter|hittar|går|lagras|har|ska|hör|passar|placeras|mäts|tar|syns|i|ska|lever|dras|låg|får|kommer|man|någonstans) )", lambda m: ("⟦Hvor⟧ " if m.group(1) == "V" else "⟦hvor⟧ ") if m.group(1) == "V" else m.group(0)),
    (r"\b([Oo])m (?=(?:du|man|det är|det blir|det finns|den är|han|hon|vi|de är|båda|ingen|någon|alla|[xyzabcnkpdtrmvsufgh]|z₁|x²|grafen är|talet|summan|svaret|temperaturen|strömmen|bilen|trycket|priset|linjen går|en|ett|varje)[ (])", lambda m: "⟦%svis⟧ " % ("H" if m.group(1) == "O" else "h")),
    (r"\b(noll|ett|två|tre|fyra|fem|sex|sju|åtta|nio|tio|elva|\w+ton|tolv|\w*tio\w*) komma (?=noll|ett|två|tre|fyra|fem|sex|sju|åtta|nio)", r"\1 ⟦komma⟧ "),
    (r"\b([Pp])rick 8|(?<=\d )krona(?= av)", "⟦kron⟧"),
    (r"(?<![a-zåäö,;] )(?<![a-zåäö,;])Sedan (?!dess|länge)", "⟦Deretter⟧ "),
    (r"\b([Rr])äkna(r|s|de|t)?(?= (?:(?:du|jag|man|vi|bara|även|också|först|alltid|varje|alla|gärna) )*(?:uppåt|nedåt|framåt|bakåt|från|förbi|vidare|till \d|till nästa|efter \d|på termometern|på fingrarna|alla sidor|hur många|hoppen|ett hopp|högt|en i taget|\w+ i taget|fem i|tio i|två i|i två|i fem|i tio|raden|rader|rutor(?:na)?|strecken|streck|grupperna|hörn(?:en)?|spets\w*|kuber(?:na)?|bara|cirklar|kvadrater|rektanglar|trianglar|atomer(?:na)?|element(?:en)?|granparen|grannparen|paren|noder(?:na)?|kanter(?:na)?|sidor(?:na)?|celler(?:na)?|bilder(?:na)?|mynten|antalet mynt|föremål|saker(?:na)?|en sak|samma sak|former(?:na)?|figurer(?:na)?|slag|\d+ slag|fåglar|bilar|bussar|cyklar|katter|varje färg|varje handslag|kulor(?:na)?|båda grupperna|det första|startrutan|startsiffran|stegen|ett hörn|jämna tal|och jämföra)\b)", lambda m: "⟦%s⟧" % {("R", None): "Tell", ("r", None): "telle", ("R", "r"): "Teller", ("r", "r"): "teller", ("r", "s"): "telles", ("R", "s"): "Telles", ("r", "de"): "talte", ("r", "t"): "telt"}.get((m.group(1), m.group(2)), "telte")),
    (r"\b([Rr])äkna(?= mynt| sedlar)", lambda m: "⟦%s⟧" % ("Tell" if m.group(1) == "R" else "telle")),
    (r"\b([Rr])äkna(?= (?:bilderna|grupperna|båda grupperna|sakerna|rutorna|prickarna|strecken|kanterna|hörnen|sidorna|kuberna|stegen|raden|alla|fingrarna|fiskarna|blommorna|figurerna|föremål))", lambda m: "⟦%s⟧" % ("Tell" if m.group(1) == "R" else "telle")),
    (r"\b(som|när) (?:(nyligen|redan|inte|aldrig|ofta|själv) )?(tagit|fått|legat|blivit|ändrats|förändrats|sönderfallit|lämnat|gjort|bildats|lagrats|smält|varit|haft|sagt|sett|valt|köpt|fallit|kommit|gått|lagt|använts|drabbats|utvecklats|anpassat|dött|frusit|kokat|reagerat|muterat|förstörts|försvunnit|laddats|sparats|hämtats|skrivits|skapats|publicerats)\b", lambda m: "%s ⟦har⟧ %s" % (m.group(1), ((m.group(2) + " ") if m.group(2) else "") + m.group(3))),
    (r"\bdå (?=[a-zA-Z] ?[=→<>≤≥&])", "⟦når⟧ "),
    (r"(?<=[\w)]), utan (?!att\b)", ", ⟦men⟧ "),
]]


def number(w):
    v = sv_value(w.lower())
    return None if v is None else v


def one(w, out):
    if w in LEX:
        return LEX[w]
    lw = w.lower()
    if lw in LEX:
        r = LEX[lw]
        return cap(r) if w[0].isupper() and w[1:] == w[1:].lower() else (r.upper() if w.isupper() and len(w) > 2 else (cap(r) if w[0].isupper() else r))
    v = number(w)
    if v is not None:
        r = no_words(v)
        if r:
            return cap(r) if w[0].isupper() else r
    if "-" in w:
        a, b = w.split("-", 1)
        if len(a) <= 4 and b.lower() in LEX:
            return a + "-" + LEX[b.lower()]
    out[w] = out.get(w, 0) + 1
    return w


def words(t, unk):
    toks = re.split("(⟦.*?⟧|" + W + ")", t)
    idx = [i for i in range(1, len(toks), 2)]
    res = list(toks)
    for n, i in enumerate(idx):
        w = toks[i]
        if w.startswith("⟦"):
            res[i] = w[1:-1]
            continue
        lw = w.lower()
        nxt = [toks[j] for j in idx[n + 1:n + 4]]
        gap = toks[i + 1] if i + 1 < len(toks) else ""
        if lw == "att":
            inf = bool(nxt) and gap == " " and (nxt[0].startswith("⟦") and PHI.get(nxt[0][1:-1].lower()) or nxt[0].lower() in INF or (nxt[0].lower() in ADV and len(nxt) > 1 and nxt[1].lower() in INF))
            r = "å" if inf else "at"
            if inf and n and toks[idx[n - 1]].startswith("⟦") and toks[idx[n - 1]].endswith(" å⟧"):
                r = "å"
            if not inf and n and toks[idx[n - 1]].lower() == "för" and toks[i - 1] == " ":
                pur = any(x.lower() in ("ska", "skall") for x in [toks[j] for j in idx[n + 1:n + 7]])
                res[idx[n - 1]], r = "", ("for at" if pur else "fordi") if toks[idx[n - 1]] == "för" else ("For at" if pur else "Fordi")
                res[i - 1] = ""
            if inf and n and toks[idx[n - 1]].lower() == "genom" and toks[i - 1] == " ":
                res[idx[n - 1]] = "ved" if toks[idx[n - 1]] == "genom" else "Ved"
            if not nxt or gap != " ":
                r = "å"
            res[i] = cap(r) if w[0].isupper() else r
            continue
        if lw == "hur":
            nx = nxt[0].lower() if nxt and gap == " " else ""
            r = "hvor" if nx in HOW else "hvordan"
            res[i] = cap(r) if w[0].isupper() else r
            continue
        if lw == "sätt":
            pr = toks[idx[n - 1]].lower() if n else ""
            first = n == 0 or re.search(r"[.!?:]\s*$|\u241f\d+\u241f\s*$", toks[i - 1]) and w[0].isupper()
            r = "sett" if first or pr in ("och", "sedan", "eller") else ("måter" if plural_before(toks, idx, n) else "måte")
            res[i] = cap(r) if w[0].isupper() else r
            continue
        if lw in SVPL and plural_before(toks, idx, n):
            res[i] = cap(SVPL[lw]) if w[0].isupper() else SVPL[lw]
            continue
        if lw == "mycket":
            nx = one(nxt[0], {}).lower().split(" ")[0] if nxt and gap == " " and not nxt[0].startswith("⟦") else ""
            if nx.endswith(("ere", "mer", "mindre")) or not nx or nx not in ("bra", "ofte", "sjelden", "raskt", "sakte", "fort", "langt", "små", "store", "gamle", "unge") and adj_forms(nx) is None and not (nx.endswith("e") and adj_forms(nx[:-1])):
                r = "mye"
            else:
                r = "veldig"
            res[i] = cap(r) if w[0].isupper() else r
            continue
        if lw == "sedan" and n and w == "sedan":
            prev = " ".join(toks[j].lower() for j in idx[max(0, n - 4):n])
            res[i] = "siden" if re.search(r"\bför\b", prev) or (nxt and nxt[0].lower() in ("länge", "dess")) else "deretter"
            continue
        res[i] = one(w, unk)
    # imperativ: setning som begynner med et svensk verb på -a (Beräkna, Dela …)
    start = True
    imp = False
    for n, i in enumerate(idx):
        g0 = toks[i - 1]
        if n == 0 or re.search(r"[.!?:]\s*$", g0) or "\u241f" in g0 and re.search(r"[.!?:]?\s*\u241f\d+\u241f\s*$", g0) and toks[i][:1].isupper():
            start, imp = True, False
        w = toks[i]
        lw = w.lower()
        nx = toks[idx[n + 1]].lower() if n + 1 < len(idx) else ""
        if start and w[:1].isupper() and lw in INF and lw not in NOIMP:
            if nx in ("är", "betyder", "ger", "kan", "blir", "och") and nx != "och":
                res[i] = "Å " + res[i][:1].lower() + res[i][1:]
            else:
                imp = True
                res[i] = imperative(res[i])
        elif start and w in IMPS and w not in AMBI:
            imp = True
        elif imp and cap(lw) in AMBI and w[:1].islower() and n and (toks[idx[n - 1]].lower() in ("och", "sedan", "eller", "sen") or re.search(r"[,;]\s*$", g0)):
            res[i] = AMBI[cap(lw)].lower()
        elif start and w in AMBI and not t.rstrip().endswith("?"):
            imp = True
            res[i] = AMBI[w]
        elif imp and lw in INF and lw not in NOIMP and n and (toks[idx[n - 1]].lower() in ("och", "sedan", "eller", "sen") or re.search(r"[,;]\s*$", g0)):
            res[i] = imperative(res[i])
        elif start and re.fullmatch(r"⟦[A-ZÆØÅ][a-zæøå]+e(?: [a-zæøå ]+)?⟧", w) and PHI.get(w[1:-1].lower()):
            imp = True
            res[i] = imperative(w[1:-1])
        elif imp and w.startswith("⟦") and PHI.get(w[1:-1].lower()) and n and toks[idx[n - 1]].lower() in ("och", "sedan", "eller"):
            res[i] = imperative(w[1:-1])
        start = False
    return "".join(res)


IMPS = set("Gör Skriv Lägg Sätt Lös Ställ Läs Gå Rita Dra Börja Flytta Byt Ta Välj Använd Titta Tänk Se Håll Klipp Vik Häll Bryt Stryk Ge Låt Slå Ställ Följ Kom Jämför Bestäm Sök Mät Räkna".split())
AMBI = {"Jämför": "Sammenlign", "Avgör": "Avgjør", "Utför": "Utfør", "Kör": "Kjør", "Hör": "Hør", "Genomför": "Gjennomfør", "Lär": "Lær", "Styr": "Styr", "Häng": "Heng"}
NOIMP = set("ha vara bli kunna skola få alla andra samma lika bra data ena två ta extra hela halva stora små många några båda inga raka räta låga höga gamla röda blåa gröna vita svarta falska sanna vara bada äta låta sova".split()) - {"ta", "låta"}
PHI = {b.lower(): True for a, b in P if a.split(" ")[0] in INF and a.split(" ")[0] not in ("lika", "andra", "båda", "olika", "samma", "raka", "räta", "höga") and re.match(r"[a-zæøå]+e?( |$)", b)}
SHORT = {"se": "se", "gå": "gå", "gi": "gi", "ta": "ta", "la": "la", "komme": "kom", "glemme": "glem", "åpne": "åpne", "gjøre": "gjør", "si": "si", "få": "få", "sykle": "sykle", "skifte": "skift",
         "være": "vær", "ringe": "ring", "klatre": "klatre", "endre": "endre", "forandre": "forandre", "hindre": "hindre", "samle": "samle", "koble": "koble", "vurdere": "vurder", "svømme": "svøm", "ramme": "ram",
         "klappe": "klapp", "fjerne": "fjern", "anslå": "anslå", "angi": "angi", "le": "le", "doble": "doble", "fordoble": "fordoble", "veksle": "veksle", "veie": "vei", "stemme": "stem", "gjemme": "gjem", "handle": "handle", "åpenbare": "åpenbar"}


def imperative(r):
    v, sp, rest = r.partition(" ")
    lv = v.lower()
    if lv in SHORT:
        x = SHORT[lv]
    elif lv.endswith("e") and len(lv) > 2:
        x = lv[:-1]
        if x.endswith("mm"):
            x = x[:-1]
    else:
        x = lv
    return (cap(x) if v[:1].isupper() else x) + sp + rest


SVPL = {"varv": "runder", "ljud": "lyder", "prov": "prøver", "streck": "streker", "träd": "trær", "lås": "låser", "fönster": "vinduer", "mynt": "mynter", "exempel": "eksempler", "moln": "skyer",
        "mönster": "mønstre", "paket": "pakker", "block": "blokker", "test": "tester", "nummer": "numre", "bråk": "brøker", "skäl": "grunner", "index": "indekser", "kvarter": "kvarter", "nätverk": "nettverk",
        "filter": "filtre", "papper": "papirer", "läge": "steder", "protokoll": "protokoller", "decimaltal": "desimaltall", "hörn": "hjørner", "fat": "tallerkener", "val": "valg", "material": "materialer", "avstånd": "avstander",
        "föremål": "gjenstander", "motstånd": "motstander", "system": "systemer", "program": "programmer", "problem": "problemer", "alternativ": "alternativer", "diagram": "diagrammer", "exemplar": "eksemplarer", "delare": "divisorer"}
PLW = set("andre många flera fler alla två tre fyra fem sex sju åtta nio tio elva tolv några inga olika antal andra vilka dessa båda dina mina sina lika flest få".split())


def plural_before(toks, idx, n):
    for k in range(n - 1, max(-1, n - 4), -1):
        if toks[idx[k] + 1] != " ":
            g = toks[idx[k] + 1].strip()
            return bool(re.search(r"(^|[\s ])\d[\d\s ]*$", toks[idx[k] + 1])) and g.split()[-1:] != ["1"]
        w = toks[idx[k]].lower().strip("⟦⟧")
        if w in PLW or w.startswith(("hvor mange", "antall")):
            return True
        if not w.endswith("a"):
            return False
        if w in ("samma", "hela", "halva", "denna", "första", "sista"):
            return False
    if n == 0 or True:
        g = toks[idx[n] - 1]
        return bool(re.search(r"(?<![\d,])(?!1\s*$)\d[\d\s,]*$", g))
    return False


HOW = set("många mycket stor stort stora lång långt långa högt hög höga bred brett gammal gammalt gamla länge nära lätt starkt stark varmt varm kallt ofta snabbt snabb troligt trögt noggrant tjock djup djupt pålitlig användbar tung tungt dyrt dyr brant".split())

# ------------------------------------------------------------ samsvar
DETS = {"en": ("en", "et"), "et": ("en", "et"), "den": ("den", "det"), "det": ("den", "det"), "hvilken": ("hvilken", "hvilket"), "hvilket": ("hvilken", "hvilket"),
        "denne": ("denne", "dette"), "dette": ("denne", "dette"), "noen": ("noen", "noe"), "noe": ("noen", "noe"), "hver": ("hver", "hvert"), "hvert": ("hver", "hvert"),
        "min": ("min", "mitt"), "mitt": ("min", "mitt"), "din": ("din", "ditt"), "ditt": ("din", "ditt"), "sin": ("sin", "sitt"), "sitt": ("sin", "sitt"),
        "vår": ("vår", "vårt"), "vårt": ("vår", "vårt"), "annen": ("annen", "annet"), "annet": ("annen", "annet"), "egen": ("egen", "eget"), "eget": ("egen", "eget"),
        "liten": ("liten", "lite")}
IND = ("en", "et", "hvilken", "hvilket", "noen", "noe", "hver", "hvert", "min", "mitt", "din", "ditt", "sin", "sitt", "vår", "vårt", "annen", "annet")
SPEC = {"liten": ("liten", "lite"), "lite": ("liten", "lite"), "egen": ("egen", "eget"), "eget": ("egen", "eget"), "blå": ("blå", "blått"), "grå": ("grå", "grått"),
        "blått": ("blå", "blått"), "grått": ("grå", "grått"), "ny": ("ny", "nytt"), "nytt": ("ny", "nytt"), "annen": ("annen", "annet"), "annet": ("annen", "annet"),
        "åpen": ("åpen", "åpent"), "åpent": ("åpen", "åpent"), "naken": ("naken", "nakent")}
ADJ = set(GEN["adj"])          # grunnform (hankjønn entall)
NOUN = GEN["noun"]             # form → [kjønn, tall, bestemthet]


def gender(w):
    w = w.lower().strip("-")
    r = NOUN.get(w)
    if r is None and len(w) > 6:
        for k in range(1, len(w) - 2):
            if len(w) - k == 3 and w[k:] not in ("tre", "hus", "tog", "dyr", "ord", "lys", "bad", "sår", "sol", "vei"):
                continue
            r = NOUN.get(w[k:])
            if r is not None:
                break
    return r


NOADJ = set("helt lett rett godt fort ofte mye lite like mest best først sist er på for til å en et to tre rundt langt høyt tett direkte raskt sakte jevnt fritt nært trolig veldig full fullt".split())


def adj_forms(a):
    """(m, n) av et adjektiv i entall ubestemt, ellers None"""
    if a in SPEC:
        return SPEC[a]
    if a in ADJ:
        if a.endswith(("ig", "sk", "t", "e")) or a in ("bra", "ekte", "stille"):
            return (a, a)
        if a.endswith(("ll", "nn", "mm", "tt", "gg", "kk", "ss")):
            return (a, a[:-1] + "t") if not a.endswith("tt") else (a, a)
        return (a, a + "t")
    if a.endswith("t") and len(a) > 2:
        for b in (a[:-1], a[:-1] + a[-2]):
            if b in ADJ and adj_forms(b)[1] == a:
                return (b, a)
    return None


def like(src, dst):
    return cap(dst) if src[:1].isupper() else dst


def definite(w):
    """ubestemt → bestemt form (etter denne/dette/disse)"""
    r = gender(w)
    if not r or r[2] != "ind":
        return w
    if r[1] == "sg" or r[1] == "sp" and r[0] == "n":
        if r[0] == "n":
            return w + "t" if w.endswith("e") else (w + "met" if w.endswith("rom") else w + "et")
        return w + "n" if w.endswith("e") else (w + "men" if w.endswith("um") and False else w + "en")
    return w


def agree(t):
    toks = re.split(r"(" + W + ")", t)
    n = len(toks)
    low = [x.lower() for x in toks]
    for i in range(1, n, 2):
        w = low[i]
        if w in DETS and w != "liten":
            # finn substantivet
            js, j, noun = [], i, None
            while j + 2 < n and re.fullmatch(r"[ \u00a0]", toks[j + 1]) and len(js) < 4:
                j += 2
                g = gender(low[j])
                isadj = adj_forms(low[j]) is not None or low[j].endswith(("ste", "ende")) or low[j] in ("veldig", "svært", "mer", "mest", "like", "helt", "nesten")
                if g and not (isadj and j + 2 < n and re.fullmatch(r"[ \u00a0]", toks[j + 1]) and gender(low[j + 2]) and gender(low[j + 2])[1] != "x"):
                    noun = (j, g)
                    break
                if not isadj and not low[j].endswith(("e", "t")):
                    break
                js.append(j)
            if not noun:
                continue
            j, g = noun
            if g[0] not in ("m", "n"):
                continue
            k = 0 if g[0] == "m" else 1
            dem = w in ("den", "det")
            if dem and g[2] == "ind" and g[1] in ("sg", "sp") and toks[j + 1][:1] == " " and j + 2 < n and low[j + 2] == "som":
                toks[i] = like(toks[i], DETS[w][k])
                toks[j] = like(toks[j], definite(low[j]))
                continue
            if dem and (g[2] != "def" or g[1] == "pl"):
                continue
            if w in IND and g[2] == "def":
                continue
            if g[1] == "pl" and w in ("noen", "noe"):
                toks[i] = like(toks[i], "noen")
                continue
            if g[1] == "pl" and not (g[0] == "n" and g[1] == "sp"):
                continue
            if w in ("noen", "noe") and g[0] == "m" and js == [] and low[i] == "noe":
                pass
            toks[i] = like(toks[i], DETS[w][k])
            if w in IND:
                for a in js:
                    f = adj_forms(low[a])
                    if f and low[a] not in ("veldig", "svært", "mer", "mest", "like", "helt", "nesten"):
                        toks[a] = like(toks[a], f[k])
            if w in ("denne", "dette"):
                toks[j] = like(toks[j], definite(low[j]))
        elif w in ("forskjellige", "ulike") and i + 2 < n and toks[i + 1] == " " and gender(low[i + 2]) and gender(low[i + 2])[1] == "sg" and gender(low[i + 2])[0] == "m" and gender(low[i + 2])[2] == "ind" and low[i + 2] not in ("er", "e"):
            toks[i] = like(toks[i], w[:-1])
        elif i + 2 < n and toks[i + 1] == " " and adj_forms(w) and w not in NOADJ and low[i + 2] not in NOADJ and gender(low[i + 2]) and gender(low[i + 2])[2] == "ind" and gender(low[i + 2])[0] in ("m", "n") and (gender(low[i + 2])[1] == "sg" or gender(low[i + 2])[0] == "n" and gender(low[i + 2])[1] == "sp") and adj_forms(low[i + 2]) is None and (i < 3 or low[i - 2] not in DETS):
            toks[i] = like(toks[i], adj_forms(w)[0 if gender(low[i + 2])[0] == "m" else 1])
        elif w == "disse" and i + 2 < n and toks[i + 1] == " ":
            g = gender(low[i + 2])
            if g and g[2] == "ind" and g[1] in ("pl", "sp"):
                x = low[i + 2]
                toks[i + 2] = like(toks[i + 2], x[:-1] + "ne" if False else (x + "ne" if x.endswith("e") else (x + "ene" if not x.endswith("er") else x[:-1] + "ne")))
        elif w in ("er", "blir", "var") and 2 < i and toks[i - 1] == " " and i + 2 < n and toks[i + 1] == " ":
            p = i - 2
            if low[p] == "som" and p - 2 > 0 and toks[p - 1] == " ":
                p -= 2
            g = gender(low[p])
            f = adj_forms(low[i + 2])
            if g and f and g[0] in ("m", "n") and g[1] in ("sg", "sp") and low[i + 2] not in ("like", "bra", "lite") and low[p] not in ("det", "den"):
                toks[i + 2] = like(toks[i + 2], f[0 if g[0] == "m" else 1])
    return "".join(toks)


FIN = [(re.compile(a), b) for a, b in [l.split("=>") for l in open(os.path.join(HERE, "nordic_sv_no_post.txt"), encoding="utf-8").read().split("\n") if "=>" in l and not l.startswith("#")]]


def _lit(*names):
    d = {}
    for n in names:
        p = os.path.join(HERE, n)   # hele setninger og faste feil, rettet for hånd
        if os.path.exists(p):
            d.update(l.split("=>", 1) for l in open(p, encoding="utf-8").read().split("\n") if "=>" in l and not l.startswith("#"))
    d = {k: v for k, v in d.items() if k != v}
    return d, re.compile("|".join(r"(?<!\w)" + re.escape(k) + (r"(?!\w)" if k[-1:].isalnum() else "") for k in sorted(d, key=len, reverse=True)))


LIT, LRX = _lit("nordic_sv_no_lit.txt")


def subject(s):
    """matematik / science / programmering: egne rettelser per fag"""
    global LIT, LRX
    LIT, LRX = _lit("nordic_sv_no_lit.txt", "nordic_sv_no_lit_%s.txt" % s[:3])
    NAMES_ON[0] = s != "programmering"
    MAT[0] = s == "matematik"
    SCI[0] = s == "science"
    if s == "english":   # ord som bare finnes i engelskfaget (nordic_sv_no_en.json)
        e = json.load(open(os.path.join(HERE, "nordic_sv_no_en.json"), encoding="utf-8"))
        LEX.update(e)
        LEX.update({k.lower(): v.lower() for k, v in e.items() if k != k.lower() and k.lower() not in e})


def _lr(m):
    a = m.group(0)
    b = LIT[a]
    i = b.find(a)
    if i >= 0:   # allerede rettet
        p = m.start() - i
        if p >= 0 and m.string[p:p + len(b)] == b:
            return a
    return b


def post(t):
    for a, b in FIN:
        t = a.sub(b, t)
    for _ in range(3):
        n = LRX.sub(_lr, t)
        if n == t:
            break
        t = n
    return t


MAT = [False]


SCI = [False]
_SC = [(re.compile(a), b) for a, b in [
    (r"(?<![\w])2as\b", "⟦2as⟧"), (r"(?<=[ (/])Ni(?=[ /)²-])", "⟦Ni⟧"), (r"\bBA\b", "⟦BA⟧"), (r"\bBIl\b", "⟦BIl⟧"), (r"\bBlv\b", "⟦Blv⟧"), (r"\bJs\b", "⟦Js⟧"),
    (r"\b([Hh])ess lag\b", "⟦Hess’ lov⟧"), (r"\bBoyles lag\b", "⟦Boyles lov⟧"), (r"\bWiens lag\b", "⟦Wiens lov⟧"), (r"\bHubbles lag\b", "⟦Hubbles lov⟧"), (r"\bBeer–Lamberts lag\b", "⟦Beer–Lamberts lov⟧"), (r"\bHardy–Weinbergs lag\b", "⟦Hardy–Weinbergs lov⟧"),
    (r"\brenar\b", "⟦renser⟧"), (r"\bsparar\b", "⟦sparer⟧"), (r"\bspara\b", "⟦spare⟧"), (r"\bsparas\b", "⟦spares⟧"),
    (r"\b([Hh])ög ton\b", lambda m: "⟦%søy tone⟧" % m.group(1)), (r"\b([Ll])åg ton\b", lambda m: "⟦%sav tone⟧" % m.group(1)),
    (r"\bcykeln\b", "⟦syklusen⟧"), (r"\bi varje led\b", "⟦i hvert ledd⟧"), (r"\bI varje led\b", "⟦I hvert ledd⟧"),
    (r"\bfas\b", "⟦fase⟧"), (r"\bretning\b", "⟦stimulus⟧"), (r"\bretningar\b", "⟦stimuli⟧"), (r"\b([Uu])ppför\b", lambda m: m.group(0)),
    (r"\b([Oo])lja\b", lambda m: "⟦%slje⟧" % m.group(1)), (r"\b[Dd]rivs åt (vänster|höger)", lambda m: "⟦går mot %s⟧" % {"vänster": "venstre", "höger": "høyre"}[m.group(1)]),
    (r"\båt (vänster|höger)\b", lambda m: "⟦mot %s⟧" % {"vänster": "venstre", "höger": "høyre"}[m.group(1)]), (r"\båt samma håll\b", "⟦i samme retning⟧"),
    (r"\bhalten bly\b", "⟦konsentrasjonen av bly⟧"), (r"(?<=känd )halt\b", "⟦konsentrasjon⟧"), (r"\blägsta halt\b", "⟦laveste konsentrasjon⟧"),
    (r"\bvarv (?=på (?:primär|sekundär))", "⟦vindinger⟧ "), (r"\bvarv i spolen", "⟦vindinger i spolen⟧"), (r"(?<=50 )varv", "⟦vindinger⟧"), (r"\b[Ff]ler varv\b", lambda m: "⟦%slere vindinger⟧" % m.group(0)[0]), (r"\b(?:Energins|energins) flöde\b", "⟦energistrømmen⟧"),
    (r"\b[Mm]ed en våg\b", lambda m: "⟦%sed en vekt⟧" % m.group(0)[0]), (r"\b[Ee]n våg mäter\b", "⟦En vekt måler⟧"),
    (r"\b[Ee]n våg som alltid visar", "⟦en vekt som alltid viser⟧"), (r"\bmagnetiska flödet\b", "⟦magnetiske fluksen⟧"), (r"\bflödet\b", "⟦fluksen⟧"), (r"\bflöde\b", "⟦fluks⟧"),
    (r"\b(vass)(t|a)?\b", lambda m: "⟦skarp%s⟧" % {"t": "t", "a": "e", None: ""}[m.group(2)]), (r"\bladdas ur\b", "⟦lades ut⟧"), (r"\bLandet\b", "⟦Landet⟧"),
    (r"\bi botten\b", "⟦i bunnen⟧"), (r"\bäven om\b", "⟦selv om⟧"), (r"\bfast (?=den|det|de|batteriet|lampan)", "⟦selv om⟧ "), (r"\bi onödan\b", "⟦unødvendig⟧"),
]]


def _sub(a, b, t):
    return "".join(p if p.startswith("⟦") else a.sub(b, p) for p in re.split("(⟦.*?⟧)", t))


_PAR = [(re.compile(a), b) for a, b in [
    (r"\b(?:n?ax|abx)(?=[ⁿ²³]| ?[+−=]|\b)", lambda m: "⟦%s⟧" % m.group(0)), (r"\bbi\b", "⟦bi⟧"), (r"\bby(?= = 0)", "⟦by⟧"), (r"\bmod\b", "⟦mod⟧"), (r"\bSOH CAH TOA\b", "⟦SOH CAH TOA⟧"),
    (r"\bSGD\b", "⟦SFF⟧"), (r"\bMGN\b", "⟦MFM⟧"), (r"\bpå (\d+)-lappar", r"⟦på \1-lapper⟧"), (r"A–Ö\b", "⟦A–Å⟧"),
    (r"\b[Ee]n våg som alltid visar 1 kg för mycket", "⟦En vekt som alltid viser 1 kg for mye⟧"), (r"\bsom en våg i balans", "⟦som en vekt i balanse⟧"),
    (r"\bk är sant\b", "⟦k er sant⟧"),
    (r"\b(?:ett )?jämnt eller udda(?: tal)?\b", "⟦partall eller oddetall⟧"), (r"\b(?:ett )?udda eller jämnt(?: tal)?\b", "⟦oddetall eller partall⟧"),
    (r"\bjämn eller udda\b", "⟦partall eller oddetall⟧"), (r"\bJämnt eller udda\b", "⟦Partall eller oddetall⟧"), (r"\bUdda eller jämnt\b", "⟦Oddetall eller partall⟧"),
    (r"\ben jämn siffra\b", "⟦et partallssiffer⟧"), (r"\bJämn exponent\b", "⟦Partall som eksponent⟧"),
    (r"\b[Dd]e jämna talen\b", lambda m: "⟦%sartallene⟧" % ("P" if m.group(0)[0] == "D" else "p")), (r"\b[Dd]e udda talen\b", lambda m: "⟦%sddetallene⟧" % ("O" if m.group(0)[0] == "D" else "o")),
    (r"\bjämna tal\b", "⟦partall⟧"), (r"\budda tal\b", "⟦oddetall⟧"), (r"\bJämna tal\b", "⟦Partall⟧"), (r"\bUdda tal\b", "⟦Oddetall⟧"),
    (r"\b[Jj]ämna och udda(?= på| kan|$)", lambda m: "⟦%sartall og oddetall⟧" % m.group(0)[0].replace("J", "P").replace("j", "p")),
    (r"\bett udda antal", "⟦et odde antall⟧"), (r"\budda (gradtal)", "⟦odde grad⟧"), (r"\budda (hörn)", "⟦odde hjørner⟧"),
    (r"(?<!lika )\bjämn[ta]?\b(?! (?:takt|ut|förd|fart))", "⟦partall⟧"), (r"\bJämnt\b", "⟦Partall⟧"), (r"\budda\b", "⟦oddetall⟧"), (r"\bUdda\b", "⟦Oddetall⟧"),
    (r"\b[Vv]ågen\b", "⟦vekta⟧"), (r"\b[Ee]n våg\b", "⟦en vekt⟧"), (r"\b[Dd]ra(r?) (?=(?:två |tre |en )?(?:kul|lapp|kort|röd|blå|grön|gul|\d))", lambda m: "⟦%srekke%s⟧ " % ("T" if m.group(0)[0] == "D" else "t", m.group(1))),
]]


_MATNO = [(re.compile(a), b) for a, b in [   # på norsk, etter oversettelsen (matematikk)
    (r"\b(har \d+ rett) prisme\b", r"\1e prismer"), (r"\b(epler og \d+) pære koster", r"\1 pærer koster"), (r"\bpakker om (?=\d)", "pakker på "),
    (r"\b(\d+) spanske, (\d+) tyske\b", r"\1 spansk, \2 tysk"), (r"^Høyst (\d+) (billetter|plasser) finnes", r"Det er høyst \1 \2"),
    (r"\b(andre|første|tredje|fjerde) kvadranten\b", r"\1 kvadrant"),
]]


def seg(t, unk):
    """en tekstbit uten tagger"""
    if SCI[0]:
        for a, b in _SC:
            t = _sub(a, b, t)
    if MAT[0]:
        for a, b in _PAR:
            t = _sub(a, b, t)
    if not re.search(r"[A-Za-zÅÄÖåäö]", t):
        return t
    for a, b in RULES:
        t = a.sub(b, t)
    t = _PRE.sub(lambda m: "⟦" + _PH[m.group(1)] + "⟧", t)
    return words(t, unk)


SPLIT = "\u241f"


_CX = re.compile(r"argument|\|z|konjugat|polär|\bz[₁₂]?\b|komplex", re.I)


def whole(s, unk):
    keep = []
    if re.search("[Bb]elopp", s) and (_CX.search(s) or re.search(r"[Bb]eloppen (?:multiplicer|divider)|[Aa]dderar beloppen", s)):   # komplekse tall: belopp = modulus
        for a, b in (("eloppen", "odulene"), ("eloppet", "odulusen"), ("elopp", "odulus")):
            s = s.replace("b" + a, "⟦m%s⟧" % b).replace("B" + a, "⟦M%s⟧" % b)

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
    parts = re.split("(" + SPLIT + r"\d+" + SPLIT + ")", t)
    parts = [p if p.startswith(SPLIT) else seg(p, unk) for p in parts]
    t = "".join(parts)
    # samsvar over <b>-tagger: flytt taggene ut midlertidig
    inline = re.compile(SPLIT + r"(\d+)" + SPLIT)
    pos, plain, last = [], "", 0
    for m in inline.finditer(t):
        x = keep[int(m.group(1))]
        plain += t[last:m.start()]
        last = m.end()
        if x in ("<b>", "</b>", "<i>", "</i>"):
            pos.append((len(re.findall(W, plain)), x == "</b>" or x == "</i>", m.group(0), plain[-1:] == " " or not plain))
            plain += "\u2060" if False else ""
        else:
            plain += m.group(0)
    plain += t[last:]
    nw = lambda z: len(re.findall(W, re.sub(SPLIT + r"\d+" + SPLIT, " ", z)))
    if pos and len(re.findall(W, agree(plain))) == len(re.findall(W, plain)) == nw(t):
        # sett taggene tilbake ved samme ord
        a = agree(plain)
        if a != plain:
            aw, pw = re.findall(W, a), re.findall(W, plain)
            it = iter(range(len(pw)))
            i = [0]

            def rep(m):
                r = aw[i[0]]
                i[0] += 1
                return r
            t = re.sub(SPLIT + r"\d+" + SPLIT + "|" + W, lambda m: m.group(0) if m.group(0).startswith(SPLIT) else rep(m), t)
    else:
        t = agree(t)
    t = post(t)
    if MAT[0]:
        for a, b in _MATNO:
            t = a.sub(b, t)
    t = re.sub("\u241e(\\d+)\u241e", lambda m: ent[int(m.group(1))], t)
    return re.sub(SPLIT + r"(\d+)" + SPLIT, lambda m: keep[int(m.group(1))], t)


# --- kode: faste ord i <span class='code'> (variabler og tekster)
CODEMAP = dict(x.split(">") for x in """poang>poeng area>areal summa>summen population>bestand ljus>lys lampa>lampe vatten>vann dagar>dager insattning>innskudd flytta>flytt litet>lite mellan>middels
dämpad>dempet Raknare>Teller oka>ok_med namn>navn lika>like klart>ferdig division>divisjon noll>null inte>ikke heltal>heltall saknas>mangler kör>kjør Ålder>Alder Uppsala>Bergen siffersumma>tverrsum
apa>ape cykel>sykkel Cykel>Sykkel delar>deler antal>antall klass>klasse ar>aar Djur>Dyr Fordon>Kjoretoy ljud>lyd tyst>stille ett>et Trumma>Tromme Klocka>Klokke Ko>Ku Tag>Tog Anka>And natverk>nettverk
hej>hei algoritm>algoritme dator>maskin tangentbord>tastatur""".split())
_CW = re.compile(r"(?<![A-Za-zÅÄÖåäö0-9])(" + "|".join(sorted(CODEMAP, key=len, reverse=True)) + r")(?![A-Za-zÅÄÖåäö0-9])")
SAMELEN = {"dator": "mobil", "tangentbord": "programmere", "algoritm": "tastatur", "natverk": "nettsky"}


def code(x):
    m = re.search(r"\bs = (?:'|&#39;)(\w+)(?:'|&#39;)", x)
    if m and m.group(1) in SAMELEN:
        w = m.group(1)
        y = SAMELEN[w]
        x = x.replace(w, y)
        c = re.search(r"c == (?:'|&#39;)(\w)(?:'|&#39;)", x)
        if c:
            x = x[:c.start(1)] + y[w.index(c.group(1))] + x[c.end(1):]
        return x
    return re.sub(r">[^<]+<", lambda k: _CW.sub(lambda q: CODEMAP[q.group(1)], k.group(0)), ">" + x + "<")[1:-1]


def item_fix(src, it):
    """svarene må stemme med teksten i koden"""
    cs = re.findall(r"<span class='code'>(.*?)</span>(?!</span>)", src["q"], re.S)
    if not cs:
        return it
    cs = " ".join(cs)
    m = re.search(r"\bs = (?:'|&#39;)(\w+)(?:'|&#39;)", cs)
    if m and m.group(1) in SAMELEN:
        w, y = m.group(1), SAMELEN[m.group(1)]
        c = re.search(r"c == (?:'|&#39;)(\w)(?:'|&#39;)", cs)
        if c:
            ny = y[w.index(c.group(1))]
            n = y.count(ny)
            old = src["c"][src["a"]]
            ch = list(src["c"])
            if str(n) != old:
                if str(n) in ch:
                    ch[ch.index(str(n))] = old
                ch[src["a"]] = str(n)
            it["c"] = ch
            it["e"] = it["e"].replace("”%s”" % c.group(1), "”%s”" % ny)
            if str(n) != old:
                it["e"] = re.sub(r"\b%s\." % old, "%d." % n, it["e"])
        else:
            def mp(z):
                if z in w:
                    k = w.index(z)
                    return y[k:k + len(z)]
                r = w[::-1]
                if z in r:
                    k = r.index(z)
                    return y[::-1][k:k + len(z)]
                return z
            it["c"] = [mp(z) if re.fullmatch("[a-z]+", z) else z for z in src["c"]]
        return it
    toks = [t for t in CODEMAP if re.search(r"(?<![A-Za-zÅÄÖåäö0-9])%s(?![A-Za-zÅÄÖåäö0-9])" % t, cs)]
    strs = set(re.findall(r"(?:'|&#39;|&quot;)([^'&<]+?)(?:'|&#39;|&quot;)", cs))
    if toks:
        r = re.compile("|".join(sorted(toks, key=len, reverse=True)))
        for i, z in enumerate(src["c"]):
            if len(re.findall(r"[A-Za-zÅÄÖåäö]+", re.sub("<[^>]*>", " ", z))) <= 4 and r.search(z):
                it["c"][i] = r.sub(lambda q: CODEMAP[q.group(0)], z)
    for i, z in enumerate(src["c"]):
        if z in strs and not any(t in z for t in toks):
            it["c"][i] = z
    return it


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
