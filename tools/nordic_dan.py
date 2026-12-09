# -*- coding: utf-8 -*-
"""Norsk bokmål → dansk (Apertium nob-dan): ord der skal beskyttes før oversættelsen (PHRASE), rettelser bagefter (POST) og ukendte ord (WORDS)."""
import re

WORDS = {}


def _cap(w):
    return w[:1].upper() + w[1:]


PHRASE = []
GLOSS = [
    ("slik tenker du", "sådan tænker du"), ("vanlige feil", "typiske fejl"), ("fyll inn", "udfyld"), ("hvor mye koster", "hvad koster"), ("hvor mye", "hvor meget"),
    ("dele likt", "dele ligeligt"), ("del likt", "del ligeligt"), ("deler likt", "deler ligeligt"), ("deles likt", "deles ligeligt"), ("delte likt", "delte ligeligt"),
    ("er lik", "er lig med"), ("like mange", "lige mange"), ("like store", "lige store"), ("like stor", "lige stor"), ("like lange", "lige lange"), ("like lang", "lige lang"),
    ("like mye", "lige så meget"), ("like langt", "lige langt"), ("like tunge", "lige tunge"), ("like høye", "lige høje"), ("like", "lige"),
    ("norge", "Danmark"), ("norges", "Danmarks"), ("nordmenn", "danskere"), ("norsktalende", "dansktalende"), ("norsk", "dansk"), ("norske", "danske"),
    ("oslo", "København"), ("bergen", "Aarhus"), ("trondheim", "Odense"), ("stavanger", "Aalborg"), ("drammen", "Esbjerg"), ("tromsø", "Randers"),
    ("nord-norge", "Nordjylland"), ("lofoten", "Bornholm"), ("tønsberg", "Roskilde"), ("bodø", "Vejle"),
    ("nasjonale prøver", "nationale test"), ("de nasjonale prøvene", "de nationale test"), ("nasjonal prøve", "national test"), ("utdanningsdirektoratet", "Børne- og Undervisningsministeriet"),
    ("fødselsnummeret", "CPR-nummeret"), ("fødselsnummer", "CPR-nummer"), ("nrk", "DR"), ("meteorologisk institutt", "DMI"), ("kors på halsen", "Børns Vilkår"), ("nix", "DIX"),
    ("lk20", "fagplanen"), ("enerne", "enerne"), ("tierne", "tierne"), ("hundrerne", "hundrederne"), ("hundrere", "hundreder"), ("tusenerne", "tusinderne"), ("tusenere", "tusinder"),
    ("enerplassen", "enernes plads"), ("tierplassen", "tiernes plads"), ("hundrerplassen", "hundredernes plads"), ("tusenerplassen", "tusindernes plads"),
    ("titusenerplassen", "titusindernes plads"), ("hundretusenerplassen", "hundredtusindernes plads"), ("titusenere", "titusinder"), ("hundretusenere", "hundredtusinder"),
    ("mente", "mente"), ("menten", "menten"), ("menter", "menter"), ("oppstilling", "opstilling"), ("oppstillingen", "opstillingen"),
    ("tallvenner", "talvenner"), ("tallvenn", "talven"), ("tallrekka", "talrækken"), ("tallinjen", "tallinjen"), ("tallfølge", "talfølge"), ("tallfølgen", "talfølgen"),
    ("tallfølger", "talfølger"), ("oddetall", "ulige tal"), ("partall", "lige tal"), ("oddetallene", "de ulige tal"), ("partallene", "de lige tal"), ("et oddetall", "et ulige tal"), ("et partall", "et lige tal"),
    ("typetall", "typetal"), ("typetallet", "typetallet"), ("gjennomsnitt", "gennemsnit"), ("gjennomsnittet", "gennemsnittet"), ("sentralmål", "deskriptorer"),
    ("søylediagram", "søjlediagram"), ("søylediagrammet", "søjlediagrammet"), ("søyle", "søjle"), ("søylen", "søjlen"), ("søyler", "søjler"), ("søylene", "søjlerne"),
    ("boksplott", "boksplot"), ("boksplottet", "boksplottet"), ("tellestreker", "tællestreger"), ("piktogram", "piktogram"),
    ("rett prisme", "kasse"), ("det rette prismet", "kassen"), ("kube", "terning"), ("kuben", "terningen"), ("kuber", "terninger"), ("kubene", "terningerne"),
    ("kjegle", "kegle"), ("kjeglen", "keglen"), ("kule", "kugle"), ("kula", "kuglen"), ("kuler", "kugler"), ("kulene", "kuglerne"), ("målestokk", "målestok"), ("målestokken", "målestokken"),
    ("areal", "areal"), ("arealet", "arealet"), ("overflateareal", "overfladeareal"), ("overflatearealet", "overfladearealet"),
    ("vekstfaktor", "fremskrivningsfaktor"), ("vekstfaktoren", "fremskrivningsfaktoren"), ("standardform", "videnskabelig notation"),
    ("den deriverte", "den afledede"), ("derivert", "afledt"), ("deriverte", "afledede"), ("den andrederiverte", "den dobbelt afledede"), ("andrederivert", "dobbelt afledet"),
    ("periferivinkel", "periferivinkel"), ("sentralvinkel", "centervinkel"), ("toppvinkler", "topvinkler"), ("nabovinkler", "nabovinkler"),
    ("regnerekkefølge", "regnearternes hierarki"), ("regnerekkefølgen", "regnearternes hierarki"), ("rutetabell", "køreplan"), ("rutetabellen", "køreplanen"),
    ("mangekant", "polygon"), ("mangekanten", "polygonen"), ("mangekanter", "polygoner"), ("firkant", "firkant"), ("trekant", "trekant"),
    ("triangel", "trekant"), ("triangelen", "trekanten"), ("triangler", "trekanter"), ("trianglene", "trekanterne"),
    ("ligning", "ligning"), ("likning", "ligning"), ("likningen", "ligningen"), ("likninger", "ligninger"),
    ("stabel", "stak"), ("stabelen", "stakken"), ("stabler", "stakke"), ("kø", "kø"),
    ("regneark", "regneark"), ("regnearket", "regnearket"), ("datamaskin", "computer"), ("datamaskinen", "computeren"), ("datamaskiner", "computere"),
]
for _a, _b in GLOSS:
    PHRASE.append((r"(?<![\w-])" + re.escape(_a) + r"(?![\w-])", _b))
    PHRASE.append((r"(?<![\w-])" + re.escape(_cap(_a)) + r"(?![\w-])", _cap(_b)))


# N. trinn → (N − 1). klasse, Vg → .g
def _tr(m):
    a = int(m.group(1)) - 1
    if m.group(2):
        return "%d.–%d. klasse" % (a, int(m.group(2)) - 1)
    return "%d. klasse" % a


PHRASE += [(r"\b(\d+)\.(?:–(\d+)\.)? trinn\b", _tr), (r"\bVg(\d)\b", lambda m: m.group(1) + ".g"),
           (r"\bMatematikk 1T\b", "Matematik B"), (r"\bMatematikk R1\b", "Matematik A"), (r"\bMatematikk R2\b", "Matematik A"),
           (r"\bProgrammering og modellering X\b", "Informatik C"), (r"\b(Biologi|Fysikk|Kjemi) ([12])\b", lambda m: {"Biologi": "Biologi", "Fysikk": "Fysik", "Kjemi": "Kemi"}[m.group(1)] + (" B" if m.group(2) == "1" else " A"))]

# norske talord → danske (sju hundre og trettitre → syv hundrede og treogtredive)
_NO = {"null": 0, "ett": 1, "en": 1, "to": 2, "tre": 3, "fire": 4, "fem": 5, "seks": 6, "sju": 7, "åtte": 8, "ni": 9, "ti": 10, "elleve": 11, "tolv": 12,
       "tretten": 13, "fjorten": 14, "femten": 15, "seksten": 16, "sytten": 17, "atten": 18, "nitten": 19, "tjue": 20, "tretti": 30, "førti": 40, "femti": 50,
       "seksti": 60, "sytti": 70, "åtti": 80, "nitti": 90, "hundre": 100, "tusen": 1000}
_UNIT = ["null", "en", "to", "tre", "fire", "fem", "seks", "sju", "åtte", "ni"]
_TENS = ["tjue", "tretti", "førti", "femti", "seksti", "sytti", "åtti", "nitti"]
_TOK = sorted([t + u for t in _TENS for u in _UNIT[1:]] + list(_NO), key=len, reverse=True)
_DA1 = ["nul", "en", "to", "tre", "fire", "fem", "seks", "syv", "otte", "ni", "ti", "elleve", "tolv", "tretten", "fjorten", "femten", "seksten", "sytten", "atten", "nitten"]
_DA10 = {20: "tyve", 30: "tredive", 40: "fyrre", 50: "halvtreds", 60: "tres", 70: "halvfjerds", 80: "firs", 90: "halvfems"}


def _val(tok):
    if tok in _NO:
        return _NO[tok]
    for t in _TENS:
        if tok.startswith(t):
            return _NO[t] + _NO[tok[len(t):]]


def da_words(n):
    def u100(k):
        if k < 20:
            return _DA1[k]
        t, e = divmod(k, 10)
        return (_DA1[e] + "og" if e else "") + _DA10[t * 10]

    def u1000(k):
        h, r = divmod(k, 100)
        if not h:
            return u100(r)
        s = ("et" if h == 1 else _DA1[h]) + " hundrede"
        return s + (" og " + u100(r) if r else "")
    if n < 1000:
        return u1000(n)
    t, r = divmod(n, 1000)
    s = ("et" if t == 1 else u1000(t)) + " tusind"
    if r:
        s += (" og " if r < 100 else " ") + u1000(r)
    return s


_T = "(?:%s)" % "|".join(_TOK)
_NUMRUN = re.compile(r"(?<![\w-])%s(?:(?: og | )%s)*(?![\w-])" % (_T, _T), re.I)


def _numrun(m):
    words = re.split(r" og | ", m.group(0).strip())
    vals = [_val(w.lower()) for w in words if w]
    if None in vals or len(vals) < 2 and (not vals or vals[0] < 13 or vals[0] in (100, 1000)):
        return m.group(0)
    total, cur = 0, 0
    for v in vals:
        if v == 100:
            cur = (cur or 1) * 100
        elif v == 1000:
            total += (cur or 1) * 1000
            cur = 0
        else:
            cur += v
    import nordic_nob
    if nordic_nob.no_words(total + cur) != m.group(0).lower():   # only real Norwegian number words (not "to og tre")
        return m.group(0)
    s = da_words(total + cur)
    return _cap(s) if m.group(0)[:1].isupper() else s


POST = [
    (r"(?<=\d)[  ](?=\d{3}(?!\d))", "."), (r"\bkunnet lide\b", "ligeligt"), (r"\bBefolk ind\b", "Udfyld"), (r"\bbefolk ind\b", "udfyld"),
]

PHRASE.append(("(?i:" + _NUMRUN.pattern + ")", _numrun))

WORDS.update({
    "subtraksjon": "subtraktion", "subtraksjonen": "subtraktionen", "innebandy": "floorball", "proporsjonalt": "proportionalt", "proporsjonale": "proportionale", "proporsjonal": "proportional",
    "minskning": "formindskelse", "minskningen": "formindskelsen", "radianer": "radianer", "konjugatsetningen": "konjugatreglen", "åttetall": "ottetal", "derivertes": "aflededes",
    "desimale": "decimale", "amortering": "afdrag", "amorteringen": "afdraget", "avvikelser": "afvigelser", "avvikelse": "afvigelse", "persentil": "percentil", "persentilen": "percentilen",
    "persentiler": "percentiler", "tilbakelegging": "tilbagelægning", "hoderegning": "hovedregning", "eksponentialfunksjon": "eksponentialfunktion", "eksponentialfunksjoner": "eksponentialfunktioner",
    "eksponentialfunksjonen": "eksponentialfunktionen", "andregradslikning": "andengradsligning", "andregradslikningen": "andengradsligningen", "andregradslikninger": "andengradsligninger",
    "andregradsligning": "andengradsligning", "andregradsligninger": "andengradsligninger", "imaginærdel": "imaginærdel", "imaginærdelen": "imaginærdelen", "varmretter": "hovedretter",
    "veske": "taske", "vesken": "tasken", "rottegnet": "rodtegnet", "rottegn": "rodtegn", "terte": "lagkage", "terten": "lagkagen", "heksadesimale": "hexadecimale", "heksadesimal": "hexadecimal",
    "tresidig": "tresidet", "tresidige": "tresidede", "tosifrede": "tocifrede", "tresifrede": "trecifrede", "tosifret": "tocifret", "tresifret": "trecifret", "firesifret": "firecifret",
    "dobbeltrot": "dobbeltrod", "sykkellås": "cykellås", "hundrersifferet": "hundredercifferet", "tiersifferet": "tiercifferet", "enersifferet": "enercifferet", "årerente": "årlig rente",
    "kvadratrøtter": "kvadratrødder", "kvadratrot": "kvadratrod", "kvadratroten": "kvadratroden", "katetene": "kateterne", "kateten": "kateten", "avrunding": "afrunding", "avrundingen": "afrundingen",
    "verdiminskning": "værdiforringelse", "eulervei": "Eulervej", "todimensjonale": "todimensionale", "todimensjonal": "todimensional", "tredimensjonale": "tredimensionale", "tredimensjonal": "tredimensional",
    "rotligninger": "rodligninger", "rotligning": "rodligning", "omvandle": "omregne", "omvandling": "omregning", "multipler": "multipla", "multiplene": "multiplaene", "dorull": "toiletrulle",
    "trafikkkon": "trafikkegle", "mengdelære": "mængdelære", "forminskning": "formindskelse", "maksimumspunkt": "maksimumspunkt", "maksimumspunktet": "maksimumspunktet",
    "minimumspunkt": "minimumspunkt", "minimumspunktet": "minimumspunktet", "maksimumspunkter": "maksimumspunkter", "minimumspunkter": "minimumspunkter",
})
for _a in ("maksimumspunkt", "maksimumspunktet", "maksimumspunkter", "minimumspunkt", "minimumspunktet", "minimumspunkter", "maksimum", "minimum"):
    PHRASE.append((r"(?<![\w-])" + _a + r"(?![\w-])", _a))
    PHRASE.append((r"(?<![\w-])" + _cap(_a) + r"(?![\w-])", _cap(_a)))

WORDS.update({
    "anrop": "kald", "anropet": "kaldet", "piksler": "pixels", "pikslene": "pixelsene", "piksel": "pixel", "binærsøk": "binær søgning", "binærsøket": "den binære søgning",
    "overgjødsling": "overgødskning", "innsignalene": "indgangssignalerne", "innsignal": "indgangssignal", "innsignalet": "indgangssignalet", "feilsøking": "fejlfinding",
    "hydrogenkarbonation": "hydrogencarbonation", "polyeten": "polyethylen", "upolar": "upolær", "upolare": "upolære", "heksadesimalt": "hexadecimalt", "desimalt": "decimalt",
    "omvandles": "omregnes", "merkurius": "Merkur", "rekursjon": "rekursion", "rekursjonen": "rekursionen", "fenolftalein": "phenolphthalein", "viseren": "viseren",
    "dyp": "dybde",
})
_IMP = {"Beregne": "Beregn", "Forkorte": "Forkort", "Subtrahere": "Subtraher", "Addere": "Adder", "Multiplicere": "Multiplicer", "Dividere": "Divider", "Veksle": "Veksl",
        "Dele": "Del", "Forenkle": "Forenkl", "Udregne": "Udregn", "Løse": "Løs", "Tegne": "Tegn", "Sammenligne": "Sammenlign", "Bestemme": "Bestem", "Skrive": "Skriv",
        "Finde": "Find", "Tælle": "Tæl", "Omregne": "Omregn", "Afrunde": "Afrund", "Indsætte": "Indsæt", "Gange": "Gang"}
POST += [(r"(?:(?<=^)|(?<=\. )|(?<=: )|(?<=<b>)|(?<=>))(%s)(?= )" % "|".join(_IMP), lambda m: _IMP[m.group(1)]),
         (r"\b[Mm]åde ind\b", lambda m: ("S" if m.group(0)[0] == "M" else "s") + "æt ind"), (r"(?<!\.)\.\.(?!\.)", "."), (r"\bBræt sammen\b", "Fold sammen"),
         (r"\bbræt sammen\b", "fold sammen"), (r"\bi tanken\b", "i tankerne"), (r"\bdet koste\?", "det koster?"), (r"\bHvordan stort\b", "Hvor stort"), (r"\bHvordan stor\b", "Hvor stor"),
         (r"\bHvordan mange\b", "Hvor mange"), (r"\bHvordan lang\b", "Hvor lang"), (r"\bHvordan meget\b", "Hvor meget"), (r"\bvandtrykken\b", "vandtrykket")]
_ADJ = "højt|høj|høje|bred|bredt|stort|stor|store|lang|langt|lange|mange|meget|gammel|gamle|dyb|dybt|tung|tungt|varm|varmt|kold|koldt|ofte|hurtigt|hurtig|længe|lille|tyk|tykt|lav|lavt|langsomt|sandsynligt|sikker|nøjagtigt|sent|tidligt|langt"
POST += [(r"\b([Hh])vordan (?=(%s)\b)" % _ADJ, r"\1vor ")]
WORDS.update({"rutetabeller": "køreplaner", "rudetabeller": "køreplaner", "rudetabel": "køreplan"})
for _a, _b in (("kvadreringsreglene", "kvadratsætningerne"), ("kvadreringsreglane", "kvadratsætningerne"), ("kvadreringsregel", "kvadratsætning"), ("kvadreringsregelen", "kvadratsætningen"),
               ("kvadreringsregler", "kvadratsætninger"), ("konjugatsetningen", "konjugatreglen"), ("rutetabeller", "køreplaner")):
    PHRASE.append((r"(?<![\w-])" + _a + r"(?![\w-])", _b))
    PHRASE.append((r"(?<![\w-])" + _cap(_a) + r"(?![\w-])", _cap(_b)))
for _a, _b in (("fyller år", "har fødselsdag"), ("fyll ut", "udfyld"), ("fylle ut", "udfylde"), ("fyller ut", "udfylder"), ("fylles ut", "udfyldes"), ("fylt ut", "udfyldt"),
               ("fyll på", "fyld på"), ("fylles på", "fyldes på"), ("fyller", "fylder"), ("fylle", "fylde"), ("fylles", "fyldes"), ("fylt", "fyldt"), ("fyll", "fyld"),
               ("fylte", "fyldte"), ("fyllt", "fyldt")):
    PHRASE.append((r"(?<![\w-])" + _a + r"(?![\w-])", _b))
    PHRASE.append((r"(?<![\w-])" + _cap(_a) + r"(?![\w-])", _cap(_b)))
# "setning" (sentence / theorem) comes out as "afsæt"
POST += [(r"\b([Ss])inusafsættet\b", r"\1inusrelationen"), (r"\b([Ss])inusafsæt\b", r"\1inusrelation"), (r"\b([Cc])osinusafsættet\b", r"\1osinusrelationen"),
         (r"\b([Cc])osinusafsæt\b", r"\1osinusrelation"), (r"\b([Tt])riangelafsæt(tet|tene|ter|terne|)\b", lambda m: m.group(1) + "rekantsætning" + {"tet": "en", "tene": "erne", "ter": "er", "terne": "erne", "": ""}[m.group(2)]),
         (r"\b([Mm])odafsæt(tet|ter|terne|)\b", lambda m: m.group(1) + "odsætning" + {"tet": "en", "ter": "er", "terne": "erne", "": ""}[m.group(2)]),
         (r"\b([Vv])ilkårafsæt(tet|ter|terne|)\b", lambda m: ("B" if m.group(1) == "V" else "b") + "etingelsessætning" + {"tet": "en", "ter": "er", "terne": "erne", "": ""}[m.group(2)]),
         (r"(?<=\w)afsæt(tet|tene|ter|terne|)\b", lambda m: "sætning" + {"tet": "en", "tene": "erne", "ter": "er", "terne": "erne", "": ""}[m.group(1)]),
         (r"\b([Aa])fsæt(tet|tene|ter|terne)\b", lambda m: ("S" if m.group(1) == "A" else "s") + "ætning" + {"tet": "en", "tene": "erne", "ter": "erne", "terne": "erne"}[m.group(2)]),
         (r"\b([Aa])fsæt\b(?! (?:sig|af|på|ud))", lambda m: ("S" if m.group(1) == "A" else "s") + "ætning"),
         (r"\b([Hh])vilket sætning\b", r"\1vilken sætning")]
WORDS.update({"partisippkonstruksjoner": "participiumskonstruktioner", "partisippkonstruksjon": "participiumskonstruktion"})
WORDS.update({"tøjer": "tøj", "skolesager": "skoleting", "spørsmålord": "spørgeord", "spørsmål": "spørgsmål", "spørsmålet": "spørgsmålet", "spørsmålene": "spørgsmålene",
              "gradbøyning": "gradbøjning", "relativsetninger": "relativsætninger", "relativsetning": "relativsætning", "kollokasjoner": "kollokationer", "kollokasjon": "kollokation",
              "dåtid": "datid", "brokker": "brøker", "derivationregler": "differentiationsregler", "overslagregning": "overslagsregning", "andragegradsfunktioner": "andengradsfunktioner",
              "andragradsfunksjoner": "andengradsfunktioner", "kvadratsetningene": "kvadratsætningerne", "konjugatsetningen": "konjugatreglen", "fjerdedeler": "fjerdedele",
              "fjerdedelene": "fjerdedelene", "fjerdedel": "fjerdedel"})
POST += [(r"\b([Jj])ævnføre\b", lambda m: ("S" if m.group(1) == "J" else "s") + "ammenligne"), (r"\b([Ss])orte og regne\b", r"\1ortere og tælle"), (r"\bTag bort\b", "Tag væk"),
         (r"\bMedier og arbejder\b", "Medier og erhverv"), (r"\brækkefølge 1\b", "første orden"), (r"\brækkefølge 2\b", "anden orden"), (r"\bGeometriske sætning\b", "Geometriske sætninger"),
         (r"\bVær og årstider\b", "Vejr og årstider"), (r"\bhandl\b", "handle"), (r"\bstjæler\b", "fjerdedele")]
for _a, _b in (("fjerdedeler", "fjerdedele"), ("fjerdedelene", "fjerdedelene"), ("kvadratsetningene", "kvadratsætningerne"), ("andregradsfunksjoner", "andengradsfunktioner"), ("halvdeler", "halvdele")):
    PHRASE.append((r"(?<![\w-])" + _a + r"(?![\w-])", _b))
    PHRASE.append((r"(?<![\w-])" + _cap(_a) + r"(?![\w-])", _cap(_b)))
WORDS.update({"raskere": "hurtigere", "raskest": "hurtigst", "grøne": "grønne", "lagerhus": "lagrer", "tilvekst": "vækst", "tumler": "baser", "ringes": "kaldes", "egent": "eget",
              "vandel": "adfærd", "håndlag": "håndtryk", "firer": "fire", "rasket": "kuglen", "penne": "penne", "summe": "I alt", "valen": "hvalen", "eske": "æske", "matematikk": "matematik",
              "høyden": "højden", "verdien": "værdien", "verdier": "værdier", "verdi": "værdi", "solbrenthet": "solskoldning", "sopper": "svampe", "forflytting": "forflytning", "pågår": "foregår",
              "vilken": "hvilken", "bruk": "brug", "butikk": "butik", "mammaen": "moren", "preging": "prægning", "densitet": "massefylde", "løsemiddel": "opløsningsmiddel",
              "torget": "torvet", "termokjemi": "termokemi", "kjemi": "kemi", "kjemiske": "kemiske", "kjemisk": "kemisk", "ditt": "dit", "kontutrygghet": "kontosikkerhed",
              "innloggingkode": "loginkode", "dataskjulstatutten": "databeskyttelsesforordningen", "kodeordbehandler": "adgangskodeadministrator", "mellemsteste": "midterste",
              "arker": "arkæer", "blomvækster": "blomsterplanter", "tapevækster": "karsporeplanter", "spørsmål": "spørgsmål", "også": "også"})
POST += [(r"\bFører hvilke tegn\b", "For hvilke fortegn"), (r"\bDet er (tre|fem|to|fire) domæner\b", r"Der er \1 domæner"), (r"\bpå en raskspids\b", "på en spids")]
