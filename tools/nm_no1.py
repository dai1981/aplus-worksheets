# -*- coding: utf-8 -*-
"""Norsk 1.–4. trinn."""
import nm
from nm import I, S5
from ela_common import item_cs

N = nm

# ------------------------------------------------------------ felles data
NOUN = [("en", "bil", "bilen", "biler", "bilene"), ("en", "katt", "katten", "katter", "kattene"), ("en", "hund", "hunden", "hunder", "hundene"),
        ("en", "gutt", "gutten", "gutter", "guttene"), ("et", "hus", "huset", "hus", "husene"), ("et", "eple", "eplet", "epler", "eplene"),
        ("et", "barn", "barnet", "barn", "barna"), ("en", "fot", "foten", "føtter", "føttene"), ("en", "mann", "mannen", "menn", "mennene"),
        ("et", "bord", "bordet", "bord", "bordene"), ("et", "øye", "øyet", "øyne", "øynene"), ("en", "stol", "stolen", "stoler", "stolene"),
        ("en", "sko", "skoen", "sko", "skoene"), ("et", "tre", "treet", "trær", "trærne"), ("en", "fisk", "fisken", "fisker", "fiskene"),
        ("et", "vindu", "vinduet", "vinduer", "vinduene"), ("en", "lærer", "læreren", "lærere", "lærerne"), ("et", "land", "landet", "land", "landene"),
        ("en", "by", "byen", "byer", "byene"), ("et", "egg", "egget", "egg", "eggene"), ("en", "mus", "musen", "mus", "musene"),
        ("et", "fjell", "fjellet", "fjell", "fjellene"), ("en", "sykkel", "sykkelen", "sykler", "syklene"), ("en", "bror", "broren", "brødre", "brødrene"),
        ("et", "rom", "rommet", "rom", "rommene"), ("en", "ball", "ballen", "baller", "ballene"), ("et", "bilde", "bildet", "bilder", "bildene"),
        ("en", "venn", "vennen", "venner", "vennene"), ("et", "kjøkken", "kjøkkenet", "kjøkken", "kjøkkenene"), ("en", "stein", "steinen", "steiner", "steinene"),
        ("et", "skip", "skipet", "skip", "skipene"), ("en", "hest", "hesten", "hester", "hestene"), ("et", "dyr", "dyret", "dyr", "dyrene")]
VERB = [("hoppe", "hopper", "hoppet", "hoppet"), ("kaste", "kaster", "kastet", "kastet"), ("spise", "spiser", "spiste", "spist"), ("lese", "leser", "leste", "lest"),
        ("kjøpe", "kjøper", "kjøpte", "kjøpt"), ("leke", "leker", "lekte", "lekt"), ("bo", "bor", "bodde", "bodd"), ("tro", "tror", "trodde", "trodd"),
        ("snakke", "snakker", "snakket", "snakket"), ("danse", "danser", "danset", "danset"), ("male", "maler", "malte", "malt"), ("svømme", "svømmer", "svømte", "svømt"),
        ("huske", "husker", "husket", "husket"), ("bygge", "bygger", "bygde", "bygd"), ("spille", "spiller", "spilte", "spilt"), ("hjelpe", "hjelper", "hjalp", "hjulpet"),
        ("drikke", "drikker", "drakk", "drukket"), ("skrive", "skriver", "skrev", "skrevet"), ("sitte", "sitter", "satt", "sittet"), ("gå", "går", "gikk", "gått"),
        ("se", "ser", "så", "sett"), ("ta", "tar", "tok", "tatt"), ("gi", "gir", "ga", "gitt"), ("få", "får", "fikk", "fått"), ("komme", "kommer", "kom", "kommet"),
        ("sove", "sover", "sov", "sovet"), ("fly", "flyr", "fløy", "fløyet"), ("synge", "synger", "sang", "sunget"), ("vinne", "vinner", "vant", "vunnet"),
        ("finne", "finner", "fant", "funnet"), ("stå", "står", "sto", "stått"), ("gråte", "gråter", "gråt", "grått"), ("bite", "biter", "bet", "bitt"),
        ("ligge", "ligger", "lå", "ligget"), ("løpe", "løper", "løp", "løpt"), ("le", "ler", "lo", "ledd")]
STRONG = {"hjelpe", "drikke", "skrive", "sitte", "gå", "se", "ta", "gi", "få", "komme", "sove", "fly", "synge", "vinne", "finne", "stå", "gråte", "bite", "ligge", "løpe", "le"}
ADJ = [("stor", "større", "størst"), ("liten", "mindre", "minst"), ("god", "bedre", "best"), ("dårlig", "verre", "verst"), ("gammel", "eldre", "eldst"),
       ("ung", "yngre", "yngst"), ("lang", "lengre", "lengst"), ("høy", "høyere", "høyest"), ("rask", "raskere", "raskest"), ("varm", "varmere", "varmest"),
       ("kald", "kaldere", "kaldest"), ("glad", "gladere", "gladest"), ("tung", "tyngre", "tyngst"), ("mange", "flere", "flest"), ("mye", "mer", "mest"),
       ("lav", "lavere", "lavest"), ("ny", "nyere", "nyest"), ("tykk", "tykkere", "tykkest"), ("tynn", "tynnere", "tynnest"), ("snill", "snillere", "snillest"),
       ("vakker", "vakrere", "vakrest"), ("lett", "lettere", "lettest"), ("sterk", "sterkere", "sterkest"), ("smart", "smartere", "smartest")]


def genus(R):
    n = R.choice([x for x in NOUN if x[1] not in ("tre",)])
    return nm.it("Heter det en eller et %s?" % N.b(n[1]), n[0], [x for x in ("en", "et", "den", "det") if x != n[0]], "Det heter %s %s (%s)." % (n[0], n[1], n[2]))


def plural(R):
    g, sg, best, pl, bpl = R.choice(NOUN)
    ws = N.pick4(R, pl, [sg + "er", sg + "e", sg + "r", sg + "ene", best, bpl])
    return nm.it("Hva heter %s %s i flertall? (flere …)" % (g, N.b(sg)), pl, ws, "%s %s – flere %s." % (g.capitalize(), sg, pl)) if ws else None


def bestemt(R, k=None):
    r = R.choice(NOUN)
    g, sg, best, pl, bpl = r
    k = k or R.choice((2, 4))
    ans = r[k]
    form = {2: "bestemt form entall", 4: "bestemt form flertall"}[k]
    ws = N.pick4(R, ans, [x for x in (sg, best, pl, bpl, sg + "en", sg + "et", pl + "ne", sg + "ene") if x != ans])
    return nm.it("Hva er %s av %s %s?" % (form, g, N.b(sg)), ans, ws, "%s %s – %s – %s – %s." % (g.capitalize(), sg, best, pl, bpl)) if ws else None


def _vwrong(v, k):
    inf, pr, pt, pp = v
    st = inf[:-1] if inf.endswith("e") else inf
    w = [x for x in v if x != v[k]]
    if k == 2:
        w += [st + "et", st + "te", st + "de", inf + "t"]
    if k == 3:
        w += [st + "et", st + "t", pt + "et"]
    if k == 1:
        w += [inf + "r", st + "er"]
    return [x for x in w if x != v[k]]


def verbform(R, kinds=(1, 2, 3), strong=None):
    v = R.choice([x for x in VERB if strong is None or (x[0] in STRONG) == strong])
    k = R.choice(kinds)
    ws = N.pick4(R, v[k], _vwrong(v, k))
    if not ws:
        return None
    q = {1: "Hva er presens (nåtid) av å %s?", 2: "Hva er preteritum (fortid) av å %s?", 3: "Fyll inn: Jeg har ___ (å %s)."}[k] % (N.b(v[0]) if k < 3 else v[0])
    return nm.it(q, v[k], ws, "Å %s – %s – %s – har %s." % v)


def kompar(R):
    a, k, s = R.choice(ADJ)
    i = R.choice((1, 2))
    ans = (a, k, s)[i]
    ws = N.pick4(R, ans, [a + "ere", a + "est", a + "re", a + "st", "mer " + a, "mest " + a, k, s, a])
    q = "Hva er %s av %s?" % ("komparativ" if i == 1 else "superlativ", N.b(a))
    return nm.it(q, ans, ws, "%s – %s – %s." % (a, k, s)) if ws else None


def cs_pick(R, rows, stem):
    good, bad = R.choice(rows)
    return item_cs(stem, good, list(bad), "Riktig: %s" % good)


FIRST = [("sol", "S"), ("mus", "M"), ("bil", "B"), ("katt", "K"), ("fisk", "F"), ("hus", "H"), ("ost", "O"), ("eple", "E"), ("tog", "T"), ("lam", "L"),
         ("rev", "R"), ("ugle", "U"), ("nese", "N"), ("ape", "A"), ("dør", "D"), ("gås", "G"), ("pute", "P"), ("vann", "V"), ("is", "I"), ("ærfugl", "Æ"),
         ("øre", "Ø"), ("ål", "Å"), ("jente", "J"), ("bok", "B"), ("melk", "M"), ("seng", "S")]
VOK = {"vokalene": ["A", "E", "I", "O", "U", "Y", "Æ", "Ø", "Å"], "konsonantene": ["B", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "R", "S", "T", "V"]}
ABC = ["sol", "hus", "bil", "eple", "katt", "mus", "is", "fisk", "ugle", "ape", "tog", "lam", "dør", "gås", "nese", "pute", "vann", "øre", "ål", "jente",
       "rev", "ost", "ærfugl", "yr", "zebra", "banan", "kake", "melk"]
RIM = {"katt": ["hatt", "natt", "matt", "glatt", "satt"], "hus": ["mus", "lus", "brus", "sus", "knus"], "bil": ["pil", "smil", "fil", "stil", "hvil"],
       "ball": ["fall", "hall", "kall", "stall", "trall"], "sang": ["gang", "lang", "fang", "tang", "klang"], "snø": ["sjø", "frø", "kø", "strø", "bø"],
       "mann": ["vann", "sann", "spann", "tann", "bann"]}
SYLL = ["sol", "katt", "hund", "bil", "eple", "mamma", "pappa", "skole", "banan", "tomat", "elefant", "krokodille", "appelsin", "sjokolade", "sommerfugl",
        "datamaskin", "paraply", "kanin", "gitar", "fotball", "ballong", "sykkel", "lampe", "vindu", "tiger", "hammer", "ananas", "potet", "salat", "radio", "tegnebok"]
CAP = [("Ola bor i Bergen.", ["ola bor i Bergen.", "Ola bor i bergen.", "Ola bor i Bergen"]),
       ("Kari har en katt.", ["kari har en katt.", "Kari har en Katt.", "Kari har en katt"]),
       ("Vi skal til Oslo.", ["vi skal til Oslo.", "Vi skal til oslo.", "Vi skal til Oslo"]),
       ("Hunden heter Tass.", ["hunden heter Tass.", "Hunden heter tass.", "Hunden heter Tass"]),
       ("Jeg og Ali leker.", ["jeg og Ali leker.", "Jeg og ali leker.", "Jeg og Ali leker"]),
       ("Mormor bor i Tromsø.", ["mormor bor i Tromsø.", "Mormor bor i tromsø.", "Mormor bor i Tromsø"]),
       ("Lise spiser is.", ["lise spiser is.", "Lise spiser Is.", "Lise spiser is"]),
       ("Norge har mange fjell.", ["norge har mange fjell.", "Norge har mange Fjell.", "Norge har mange fjell"]),
       ("Emil og Sara går til skolen.", ["emil og Sara går til skolen.", "Emil og sara går til skolen.", "Emil og Sara går til skolen"]),
       ("Katten til Nora er grå.", ["katten til Nora er grå.", "Katten til nora er grå.", "Katten til Nora er grå"]),
       ("Pappa kjører til Stavanger.", ["pappa kjører til Stavanger.", "Pappa kjører til stavanger.", "Pappa kjører til Stavanger"]),
       ("Hesten heter Blakken.", ["hesten heter Blakken.", "Hesten heter blakken.", "Hesten heter Blakken"]),
       ("Jonas har en ny sykkel.", ["jonas har en ny sykkel.", "Jonas har en ny Sykkel.", "Jonas har en ny sykkel"]),
       ("Vi bader i Mjøsa.", ["vi bader i Mjøsa.", "Vi bader i mjøsa.", "Vi bader i Mjøsa"]),
       ("Ida bor på Hamar.", ["ida bor på Hamar.", "Ida bor på hamar.", "Ida bor på Hamar"]),
       ("Bestefar kommer fra Bodø.", ["bestefar kommer fra Bodø.", "Bestefar kommer fra bodø.", "Bestefar kommer fra Bodø"]),
       ("Maja og Leo synger.", ["maja og Leo synger.", "Maja og leo synger.", "Maja og Leo synger"]),
       ("Jeg heter Sofie.", ["jeg heter Sofie.", "Jeg heter sofie.", "Jeg heter Sofie"]),
       ("Hytta ligger i Lofoten.", ["hytta ligger i Lofoten.", "Hytta ligger i lofoten.", "Hytta ligger i Lofoten"]),
       ("Kua heter Dagros.", ["kua heter Dagros.", "Kua heter dagros.", "Kua heter Dagros"]),
       ("Elias har bursdag i dag.", ["elias har bursdag i dag.", "Elias har Bursdag i dag.", "Elias har bursdag i dag"]),
       ("Vi besøker Trondheim.", ["vi besøker Trondheim.", "Vi besøker trondheim.", "Vi besøker Trondheim"]),
       ("Tante Ingrid baker brød.", ["tante Ingrid baker brød.", "Tante ingrid baker brød.", "Tante Ingrid baker brød"]),
       ("Hanna og Noah tegner.", ["hanna og Noah tegner.", "Hanna og noah tegner.", "Hanna og Noah tegner"]),
       ("Skolen ligger i Drammen.", ["skolen ligger i Drammen.", "Skolen ligger i drammen.", "Skolen ligger i Drammen"])]
CAPG = {"navn med stor forbokstav": ["Ola", "Oslo", "Kari", "Norge", "Bergen", "Tromsø", "Lise", "Ali", "Mjøsa", "Tass"],
        "vanlige ord med liten forbokstav": ["hund", "by", "gutt", "land", "jente", "fjell", "skole", "bil", "katt", "sjø"]}
TEGN = [("Jeg har en katt___", ".", "En vanlig fortellende setning slutter med punktum."), ("Hvor bor du___", "?", "Et spørsmål slutter med spørsmålstegn."),
        ("Pass deg___", "!", "Et utrop slutter med utropstegn."), ("Hva heter du___", "?", "Et spørsmål slutter med spørsmålstegn."),
        ("Vi spiser middag nå___", ".", "Vanlig setning: punktum."), ("Så fint det er___", "!", "Et utrop: utropstegn."),
        ("Når kommer bussen___", "?", "Spørsmål: spørsmålstegn."), ("Hunden sover i kurven___", ".", "Vanlig setning: punktum."),
        ("Hjelp meg___", "!", "Et rop om hjelp: utropstegn."), ("Liker du is___", "?", "Spørsmål: spørsmålstegn."),
        ("Det regner i dag___", ".", "Vanlig setning: punktum."), ("Au, det gjør vondt___", "!", "Et utrop: utropstegn."),
        ("Hvem er det___", "?", "Spørsmål: spørsmålstegn."), ("Mamma leser en bok___", ".", "Vanlig setning: punktum."),
        ("Stopp___", "!", "En ordre som ropes: utropstegn."), ("Hvorfor gråter du___", "?", "Spørsmål: spørsmålstegn."),
        ("Sola skinner___", ".", "Vanlig setning: punktum."), ("Gratulerer med dagen___", "!", "Et utrop: utropstegn."),
        ("Kan vi gå ut___", "?", "Spørsmål: spørsmålstegn."), ("Katten er svart___", ".", "Vanlig setning: punktum."),
        ("Hurra, vi vant___", "!", "Et glad utrop: utropstegn."), ("Hvor mange bein har en edderkopp___", "?", "Spørsmål: spørsmålstegn."),
        ("Bestemor strikker___", ".", "Vanlig setning: punktum."), ("Se opp___", "!", "En advarsel: utropstegn.")]
DOBB = [("katt", ["kat", "kkat", "katth"]), ("natt", ["nat", "naatt", "nnatt"]), ("ball", ["bal", "baal", "balll"]), ("venn", ["ven", "veen", "vvenn"]),
        ("hoppe", ["hope", "hhope", "hoppee"]), ("sykkel", ["sykel", "sykkell", "sykell"]), ("mamma", ["mama", "mammma", "maama"]), ("hatt", ["hat", "haat", "hhatt"]),
        ("takk", ["tak", "taak", "tackk"]), ("vann", ["van", "vaan", "vvann"]), ("sommer", ["somer", "sommmer", "soomer"]), ("kopp", ["kop", "koop", "kkopp"]),
        ("mus", ["muss", "muus", "mmus"]), ("sol", ["soll", "sool", "ssol"]), ("is", ["iss", "iis", "ies"]), ("tak", ["takk", "taak", "tagg"]),
        ("rød", ["rødd", "røød", "rrød"]), ("bok", ["bokk", "book", "bbok"]), ("fjell", ["fjel", "fjeel", "fjelll"]), ("penn", ["pen", "peen", "ppenn"]),
        ("trapp", ["trap", "traap", "ttrapp"]), ("gutt", ["gut", "guut", "ggutt"]), ("lamme", ["lame", "laame", "lammme"]), ("sitte", ["site", "siite", "sittte"]),
        ("hest", ["hesst", "heest", "hhest"]), ("snø", ["snøø", "ssnø", "snnø"])]
KORTLANG = {"ordene med kort vokal": ["katt", "natt", "ball", "venn", "hatt", "kopp", "penn", "gutt", "trapp", "takk"],
            "ordene med lang vokal": ["mus", "sol", "is", "bok", "tak", "rød", "bil", "hus", "fot", "ku"]}
MOTS = [("stor", "liten"), ("varm", "kald"), ("høy", "lav"), ("lang", "kort"), ("glad", "lei seg"), ("tung", "lett"), ("ny", "gammel"), ("rask", "langsom"),
        ("våt", "tørr"), ("lys", "mørk"), ("åpen", "lukket"), ("full", "tom"), ("ren", "skitten"), ("myk", "hard"), ("tykk", "tynn"), ("snill", "slem"),
        ("opp", "ned"), ("inn", "ut"), ("dag", "natt"), ("sommer", "vinter"), ("først", "sist"), ("over", "under"), ("foran", "bak"), ("le", "gråte"),
        ("vinne", "tape"), ("komme", "gå"), ("begynne", "slutte"), ("finne", "miste")]


def UNITS(n):
    return {1: _t1, 2: _t2, 3: _t3, 4: _t4}[n]()


def _t1():
    return [
        I("P", "bokstaver-og-lyder", "Bokstaver og lyder", "Bokstaver og lyder", "Sammenhengen mellom lyd og bokstav, vokaler og konsonanter.",
          "første lyd i ord, vokaler og konsonanter",
          "Hver bokstav har en lyd", "Lytt etter den første lyden i ordet. Vokalene er a, e, i, o, u, y, æ, ø og å.",
          ["Alle ord er laget av lyder. Hver lyd skrives med en bokstav.", "Si ordet sakte og lytt etter den første lyden: s-o-l. Sol begynner med s.",
           "Norsk har ni vokaler: a, e, i, o, u, y, æ, ø og å. De andre bokstavene er konsonanter."],
          [("Hvilken lyd begynner ordet fisk med?", ["Si ordet sakte: f-i-s-k.", "Den første lyden er f."], "F"),
           ("Er O en vokal eller en konsonant?", ["Vokalene er a, e, i, o, u, y, æ, ø og å.", "O er med i listen."], "en vokal")],
          [("Ugle begynner med O.", "Ugle begynner med U."), ("B er en vokal.", "B er en konsonant."), ("Is begynner med lyden s.", "Is begynner med lyden i.")],
          [("Hvor mange vokaler har norsk?", "Ni: a, e, i, o, u, y, æ, ø og å."), ("Hvordan finner jeg den første lyden?", "Si ordet sakte og lytt til hva du sier først.")],
          lambda K: S5(K, [("Den første lyden", FIRST, "Hvilken lyd begynner ordet {k} med?", "Hvilket ord begynner med lyden {v}?"),
                           ("Vokaler og konsonanter", VOK, "Hvilken bokstav hører til {g}?", "Hvilken bokstav hører ikke til {g}?"),
                           ("Hvilken bokstav kommer etter?", [(K.F(N.abc_next), 20)])],
                       ["Norsk har 29 bokstaver.", "Æ, Ø og Å er de tre siste bokstavene.", "Ordet sol begynner med lyden s.", "En bokstav kan være stor eller liten.", "A er en vokal."],
                       [("Norsk har 26 bokstaver.", "Norsk har 29: de 26 vanlige og æ, ø og å."), ("B er en vokal.", "B er en konsonant."),
                        ("Å er den første bokstaven.", "Å er den siste bokstaven."), ("Ordet mus begynner med lyden u.", "Mus begynner med lyden m."),
                        ("Norsk har bare tre vokaler.", "Norsk har ni vokaler.")], "bokstaver")),
        I("P", "alfabetet", "Alfabetet", "Alfabetet", "Alfabetets rekkefølge, med æ, ø og å til slutt.", "alfabetisk rekkefølge og bokstaver som kommer etter hverandre",
          "Æ, Ø og Å kommer sist", "Ord sorteres etter den første bokstaven. Er den lik, ser vi på den neste.",
          ["Alfabetet er bokstavene i fast rekkefølge: a, b, c … x, y, z, æ, ø, å.", "Når vi sorterer ord, ser vi på den første bokstaven. Bil kommer før hus, fordi b kommer før h.",
           "Æ, ø og å er de tre siste bokstavene. Derfor kommer ål etter zebra."],
          [("Hvilket ord kommer først: tog, ape eller mus?", ["Se på den første bokstaven: t, a, m.", "A kommer først i alfabetet."], "ape"),
           ("Hvilken bokstav kommer etter M?", ["Si alfabetet: … k, l, m, n …"], "N")],
          [("Ål kommer før bil.", "Å kommer sist, så bil kommer før ål."), ("Ø kommer før Z.", "Z kommer før Æ, Ø og Å."), ("K kommer etter L.", "K kommer før L.")],
          [("Hvorfor kommer å sist?", "Fordi æ, ø og å er lagt til etter de 26 bokstavene i alfabetet."), ("Hva gjør jeg når to ord begynner likt?", "Se på den andre bokstaven.")],
          lambda K: S5(K, [("Først i alfabetet", [(K.F(N.abc_first, ABC), 20)]), ("Bokstaven etter", [(K.F(N.abc_next), 20)]),
                           ("Sist i alfabetet", [(K.F(N.abc_last, ABC), 20)])],
                       ["Alfabetet begynner med A.", "Å er den siste bokstaven i alfabetet.", "B kommer etter A.", "Bil kommer før hus i alfabetet.", "Z kommer før Æ."],
                       [("Alfabetet begynner med Å.", "Alfabetet begynner med A og slutter med Å."), ("Ø kommer før Z.", "Z kommer før Æ, Ø og Å."),
                        ("Hus kommer før bil i alfabetet.", "B kommer før h, så bil kommer først."), ("D kommer før C.", "C kommer før D."),
                        ("Æ er den siste bokstaven.", "Å er den siste bokstaven.")], "alfabetet",
                       mix=[(K.F(N.abc_first, ABC), 10), (K.F(N.abc_last, ABC), 10)])),
        I("P", "rim-og-stavelser", "Rim og stavelser", "Rim og stavelser", "Ord som rimer, og ord delt i stavelser.", "rimord og antall stavelser i ord",
          "Rimord slutter med samme lyd", "Katt rimer på hatt. Ba-nan har to stavelser, like mange som vokalene.",
          ["To ord rimer når slutten av ordene høres lik ut: katt – hatt, hus – mus.", "Vi kan klappe ord i stavelser: so-mmer-fugl har tre klapp.",
           "Hver stavelse har en vokal. Tell vokalene, så finner du antall stavelser."],
          [("Hvilket ord rimer på hus: bil, mus eller sol?", ["Hus slutter på -us.", "Mus slutter også på -us."], "mus"),
           ("Hvor mange stavelser har elefant?", ["Klapp: e-le-fant.", "Tre vokaler: e, e, a."], "3")],
          [("Katt rimer på kopp.", "Katt rimer på hatt."), ("Banan har tre stavelser.", "Ba-nan har to."), ("Rim må begynne likt.", "Rim slutter likt.")],
          [("Må rimord skrives likt?", "Nei, de må høres like ut på slutten."), ("Hvordan teller jeg stavelser?", "Klapp ordet, eller tell vokalene.")],
          lambda K: S5(K, [("Finn rimordet", [(K.F(N.rhyme, RIM), 20)]), ("Tell stavelsene", [(K.F(N.count_syll, SYLL), 20)]),
                           ("Hvilket ord rimer?", {k: v[:4] for k, v in RIM.items()}, "Hvilket ord rimer på {g}?", "Hvilket ord rimer ikke på {g}?")],
                       ["Katt og hatt rimer.", "Sol har én stavelse.", "Rimord slutter med samme lyd.", "Hver stavelse har en vokal.", "Mus og hus rimer."],
                       [("Katt og kopp rimer.", "De slutter ikke likt. Katt rimer på hatt."), ("Banan har tre stavelser.", "Ba-nan har to stavelser."),
                        ("Rimord begynner alltid med samme lyd.", "Rimord slutter med samme lyd."), ("Bil og ball rimer.", "Bil rimer på pil."),
                        ("Elefant har to stavelser.", "E-le-fant har tre.")], "rim og stavelser")),
        I("S", "stor-forbokstav-og-punktum", "Stor forbokstav og punktum", "Stor forbokstav og punktum", "Setninger som begynner med stor bokstav og slutter med punktum, spørsmålstegn eller utropstegn. Navn med stor forbokstav.",
          "stor forbokstav, navn og tegn til slutt i setningen",
          "Stor bokstav først, tegn til slutt", "En setning begynner med stor bokstav og slutter med punktum, spørsmålstegn eller utropstegn.",
          ["En setning begynner med stor bokstav.", "Navn på personer, dyr, byer og land skrives med stor forbokstav: Ola, Tass, Bergen, Norge.",
           "Til slutt kommer punktum (.), spørsmålstegn (?) når vi spør, eller utropstegn (!) når vi roper."],
          [("Hvilken setning er riktig: kari bor i bodø. / Kari bor i Bodø.", ["Setningen begynner med stor bokstav.", "Kari og Bodø er navn."], "Kari bor i Bodø."),
           ("Hvilket tegn passer: Hvor er sekken min___", ["Det er et spørsmål."], "?")],
          [("ola bor i oslo.", "Ola bor i Oslo."), ("Hvor bor du.", "Hvor bor du?"), ("Jeg har en Hund.", "Jeg har en hund.")],
          [("Hvorfor skriver vi Oslo med stor O?", "Fordi Oslo er et navn på en by."), ("Når bruker jeg utropstegn?", "Når noen roper, blir glad eller advarer.")],
          lambda K: S5(K, [("Riktig setning", [(K.F(cs_pick, CAP, "Hvilken setning er riktig skrevet?"), 20)]),
                           ("Navn eller vanlig ord?", CAPG, "Hvilket ord hører til {g}?", "Hvilket ord hører ikke til {g}?"),
                           ("Hvilket tegn passer?", [(K.F(N.gap, [("Hvilket tegn passer til slutt: " + q, a, [x for x in ".?!," if x != a], e) for q, a, e in TEGN]), 20)])],
                       ["En setning begynner med stor bokstav.", "Navn skrives med stor forbokstav.", "Et spørsmål slutter med spørsmålstegn.", "Norge skrives med stor N.",
                        "En vanlig setning slutter med punktum."],
                       [("Hund skrives med stor forbokstav.", "Hund er ikke et navn og skrives med liten bokstav."),
                        ("Et spørsmål slutter med punktum.", "Et spørsmål slutter med spørsmålstegn."), ("Bergen skrives med liten b.", "Bergen er et navn: stor B."),
                        ("En setning begynner med liten bokstav.", "En setning begynner med stor bokstav."), ("Et utrop slutter med komma.", "Et utrop slutter med utropstegn.")],
                       "skriving av setninger")),
    ]


def _t2():
    return [
        I("P", "en-eller-et", "En eller et", "En eller et", "Substantiv som er hankjønn (en) eller intetkjønn (et).", "hankjønn og intetkjønn",
          "En bil, men et hus", "Noen ord bruker en, andre bruker et. Det må vi lære for hvert ord.",
          ["Substantiv er navn på ting, dyr og personer. Foran dem står ofte en eller et.", "Vi sier en bil, en katt og en gutt, men et hus, et eple og et barn.",
           "Prøv å si ordet høyt med en og et, og hør hva som er riktig. Bestemt form hjelper også: bilen, men huset."],
          [("En eller et: ___ eple", ["Si: et eple, eplet."], "et"), ("En eller et: ___ katt", ["Si: en katt, katten."], "en")],
          [("en hus", "Det heter et hus."), ("et bil", "Det heter en bil."), ("en barn", "Det heter et barn.")],
          [("Finnes det en regel?", "Nei, men bestemt form hjelper: -en (bilen) eller -et (huset)."), ("Hva med ei?", "Noen ord kan også ha ei, som ei jente. Her øver vi på en og et.")],
          lambda K: S5(K, [("En eller et?", [(K.F(genus), 20)]),
                           ("En-ord og et-ord", {"en-ordene": ["bil", "katt", "hund", "gutt", "stol", "fisk", "venn", "ball", "hest"],
                                                 "et-ordene": ["hus", "eple", "barn", "bord", "egg", "fjell", "bilde", "skip", "dyr"]},
                            "Hvilket ord hører til {g}?", "Hvilket ord hører ikke til {g}?"),
                           ("Bestemt form", [(K.F(bestemt, 2), 20)])],
                       ["Det heter en bil.", "Det heter et hus.", "Eplet er bestemt form av et eple.", "Hunden er bestemt form av en hund.", "Det heter et barn."],
                       [("Det heter et katt.", "Det heter en katt."), ("Det heter en eple.", "Det heter et eple."), ("Det heter en bord.", "Det heter et bord."),
                        ("Bilet er bestemt form av en bil.", "Bestemt form er bilen."), ("Det heter et gutt.", "Det heter en gutt.")], "en og et")),
        I("P", "entall-og-flertall", "Én og flere – flertall", "Flertall", "Substantiv i entall og flertall.", "flertallsformer av vanlige ord",
          "En bil – flere biler", "De fleste ord får -er i flertall. Noen ord forandrer seg: en mann – flere menn.",
          ["Entall er én: en bil. Flertall er flere: to biler.", "De fleste ord får -er eller -r i flertall: en katt – flere katter, et eple – flere epler.",
           "Noen korte et-ord er like: et hus – flere hus. Noen ord forandrer seg: en fot – føtter, en mann – menn."],
          [("En gutt – flere ___", ["Gutt får -er."], "gutter"), ("En fot – flere ___", ["Fot forandrer seg."], "føtter")],
          [("flere manner", "flere menn"), ("flere fotter", "flere føtter"), ("flere huser", "flere hus")],
          [("Får alle ord -er?", "Nei. Korte et-ord er ofte like (hus – hus), og noen ord forandrer seg."), ("Hva er flertall av barn?", "Barn: et barn – flere barn.")],
          lambda K: S5(K, [("Hva heter det i flertall?", [(K.F(plural), 20)]),
                           ("Entall og flertall", [(n[1], n[3]) for n in NOUN if n[1] != n[3]], "Hva er flertall av {k}?", "Hvilket ord har flertall {v}?"),
                           ("Bestemt form flertall", [(K.F(bestemt, 4), 20)])],
                       ["Flertall av gutt er gutter.", "Flertall av hus er hus.", "Flertall av mann er menn.", "Flertall betyr flere enn én.", "Flertall av fot er føtter."],
                       [("Flertall av mann er manner.", "Det heter menn."), ("Flertall av fot er fotter.", "Det heter føtter."), ("Flertall av eple er eples.", "Det heter epler."),
                        ("Entall betyr flere.", "Entall betyr én."), ("Flertall av bror er broer.", "Det heter brødre.")], "flertall")),
        I("P", "dobbel-konsonant", "Dobbel konsonant", "Dobbel konsonant", "Kort vokal med dobbel konsonant og lang vokal med enkel konsonant.", "når vi skriver katt og når vi skriver tak",
          "Kort vokal – dobbel konsonant", "Kort vokal gir ofte to like konsonanter: katt, ball. Lang vokal gir én: sol, tak.",
          ["Si ordet høyt. Er vokalen kort og rask, som i katt? Da dobler vi konsonanten.", "Er vokalen lang, som i sol og is? Da skriver vi bare én konsonant.",
           "Takk (å takke) har kort a og dobbel k. Tak (på huset) har lang a og én k."],
          [("Kat eller katt?", ["A-en er kort.", "Kort vokal: dobbel t."], "katt"), ("Mus eller muss?", ["U-en er lang.", "Lang vokal: én s."], "mus")],
          [("kat", "katt"), ("soll", "sol"), ("sykel", "sykkel")],
          [("Hvordan hører jeg om vokalen er kort?", "Den høres rask og stram ut, som i katt, ball og venn."), ("Gjelder regelen alltid?", "Nesten. Noen små ord som han og hun har bare én n.")],
          lambda K: S5(K, [("Hvilket ord er riktig?", [(K.F(N.spell, DOBB), 20)]),
                           ("Kort eller lang vokal?", KORTLANG, "Hvilket ord hører til {g}?", "Hvilket ord hører ikke til {g}?"),
                           ("Kort vokal i ordet", [(w, "dobbel konsonant") for w in KORTLANG["ordene med kort vokal"]] + [(w, "enkel konsonant") for w in KORTLANG["ordene med lang vokal"]],
                            "Hva står etter vokalen i {k}?", None, dict(extra=("ingen konsonant", "tre konsonanter"), match=False))],
                       ["Katt har kort vokal.", "Sol har lang vokal.", "Takk og tak betyr ikke det samme.", "Ball skrives med to l-er.", "Mus skrives med én s."],
                       [("Sol skrives med to l-er.", "Sol har lang vokal og skrives med én l."), ("Katt skrives med én t.", "Kort vokal: katt."),
                        ("Is skrives med to s-er.", "Lang vokal: is."), ("Ball har lang vokal.", "Ball har kort vokal."), ("Sykkel skrives sykel.", "Det skrives sykkel.")],
                       "dobbel konsonant", mix=[(K.F(N.spell, DOBB), 6), (K.G(KORTLANG, "Hvilket ord hører til {g}?", "Hvilket ord hører ikke til {g}?"), 14)])),
        I("P", "motsetninger", "Motsetninger", "Motsetninger", "Ord som betyr det motsatte.", "ord med motsatt betydning",
          "Stor – liten, varm – kald", "En motsetning betyr det motsatte. Opp er motsetningen til ned.",
          ["Motsetninger er ord som betyr det motsatte av hverandre: stor – liten, dag – natt.", "Det kan være adjektiv (varm – kald), verb (vinne – tape) og andre ord (opp – ned).",
           "Spør deg selv: hva er det helt motsatte?"],
          [("Hva er motsetningen til full?", ["Det motsatte av full er når det ikke er noe i."], "tom"), ("Hva er motsetningen til vinne?", ["Den som ikke vinner, taper."], "tape")],
          [("varm – het", "varm – kald (het betyr nesten det samme)"), ("stor – svær", "stor – liten"), ("glad – blid", "glad – lei seg")],
          [("Er stor og svær motsetninger?", "Nei, de betyr nesten det samme. Motsetningen til stor er liten."), ("Har alle ord en motsetning?", "Nei. Bil og bord har ingen motsetning.")],
          lambda K: S5(K, [("Finn motsetningen", MOTS, "Hva er motsetningen til {k}?", "Hvilket ord er motsetningen til {v}?"),
                           ("Motsatt vei", [(b_, a) for a, b_ in MOTS], "Hva er motsetningen til {k}?", None),
                           ("Ordpar", MOTS[:14], "Hva er det motsatte av {k}?", None, dict(match=True))],
                       ["Stor og liten er motsetninger.", "Dag er motsetningen til natt.", "Vinne og tape er motsetninger.", "Full er motsetningen til tom.", "Opp og ned er motsetninger."],
                       [("Stor og svær er motsetninger.", "De betyr nesten det samme."), ("Varm er motsetningen til het.", "Motsetningen til varm er kald."),
                        ("Opp og ut er motsetninger.", "Opp og ned er motsetninger."), ("Glad og blid er motsetninger.", "De betyr nesten det samme."),
                        ("Først er motsetningen til fort.", "Først er motsetningen til sist.")], "motsetninger")),
    ]


ORDKL = ["[Katten|s] [sover|v] [på|x] [den|x] [myke|a] [puta|s].", "[Ola|s] [spiser|v] [et|x] [rødt|a] [eple|s].", "[Den|x] [store|a] [hunden|s] [bjeffer|v].",
         "[Mamma|s] [leser|v] [en|x] [spennende|a] [bok|s].", "[Barna|s] [leker|v] [i|x] [den|x] [grønne|a] [parken|s].", "[Fuglen|s] [synger|v] [en|x] [fin|a] [sang|s].",
         "[Bestefar|s] [har|v] [en|x] [gammel|a] [bil|s].", "[Den|x] [lille|a] [musa|s] [løper|v] [fort|x].", "[Jenta|s] [tegner|v] [et|x] [stort|a] [hus|s].",
         "[Vi|x] [bader|v] [i|x] [det|x] [kalde|a] [vannet|s].", "[Hesten|s] [spiser|v] [tørt|a] [høy|s].", "[Læreren|s] [skriver|v] [på|x] [den|x] [hvite|a] [tavla|s].",
         "[Sola|s] [skinner|v] [på|x] [den|x] [blå|a] [himmelen|s].", "[Gutten|s] [sparker|v] [den|x] [røde|a] [ballen|s].", "[Katten|s] [drikker|v] [kald|a] [melk|s].",
         "[Pappa|s] [baker|v] [et|x] [godt|a] [brød|s].", "[Den|x] [snille|a] [kua|s] [rauter|v].", "[Kari|s] [kjøper|v] [nye|a] [sko|s]."]
ORDKL_L = {"s": "substantiv", "v": "verb", "a": "adjektiv"}
ORDKLG = {"substantiv": ["bil", "hund", "jente", "skole", "eple", "fjell", "bok", "stol", "venn", "sko"],
          "verb": ["løpe", "spise", "synge", "lese", "hoppe", "skrive", "sove", "tegne", "danse", "bade"],
          "adjektiv": ["rød", "stor", "glad", "kald", "myk", "rask", "snill", "gammel", "fin", "lang"]}
SAMM = [("fotball", "fot + ball"), ("solbriller", "sol + briller"), ("skolesekk", "skole + sekk"), ("tannbørste", "tann + børste"), ("snømann", "snø + mann"),
        ("regnjakke", "regn + jakke"), ("brannbil", "brann + bil"), ("sjokoladekake", "sjokolade + kake"), ("fiskeboller", "fiske + boller"), ("bokhylle", "bok + hylle"),
        ("lekeplass", "leke + plass"), ("sykkelhjelm", "sykkel + hjelm"), ("isbjørn", "is + bjørn"), ("blåbær", "blå + bær"), ("sommerferie", "sommer + ferie"),
        ("kjøleskap", "kjøle + skap"), ("vannkanne", "vann + kanne"), ("eplekake", "eple + kake"), ("tegnebok", "tegne + bok"), ("bursdagskake", "bursdag + kake")]
SAMMG = {"de sammensatte ordene": ["fotball", "snømann", "isbjørn", "skolesekk", "brannbil", "blåbær", "lekeplass", "regnjakke", "bokhylle", "eplekake"],
         "de enkle ordene": ["ball", "katt", "skole", "jakke", "bil", "sol", "kake", "bjørn", "hylle", "sekk"]}
SAMMBET = [("en isbjørn", "en bjørn som lever i isen"), ("en snømann", "en figur laget av snø"), ("en skolesekk", "en sekk vi bruker til skolen"),
           ("en brannbil", "en bil som brukes når det brenner"), ("en eplekake", "en kake med epler"), ("en regnjakke", "en jakke vi bruker når det regner"),
           ("en tannbørste", "en børste til tennene"), ("en bokhylle", "en hylle til bøker"), ("en sykkelhjelm", "en hjelm vi bruker på sykkelen"),
           ("et kjøleskap", "et skap som holder maten kald"), ("en lekeplass", "en plass der vi leker"), ("et blåbær", "et lite, blått bær")]
SYN = [("glad", "blid"), ("stor", "svær"), ("rask", "kjapp"), ("liten", "bitte"), ("snill", "grei"), ("pen", "vakker"), ("redd", "skremt"), ("sint", "arg"),
       ("trist", "lei seg"), ("morsom", "artig"), ("sliten", "trøtt"), ("rolig", "stille"), ("begynne", "starte"), ("slutte", "stoppe"), ("snakke", "prate"),
       ("løpe", "springe"), ("se", "kikke"), ("tenke", "grunne"), ("hus", "bolig"), ("venn", "kamerat"), ("gave", "presang"), ("klær", "tøy"), ("bil", "kjøretøy"), ("sti", "vei")]
EVENTYR = [("Askeladden", "den yngste broren som klarer det de andre ikke klarer"), ("trollet", "et stort og farlig vesen i norske eventyr"),
           ("«Det var en gang …»", "en vanlig begynnelse på et eventyr"), ("«Snipp, snapp, snute, så er eventyret ute.»", "en vanlig slutt på et norsk eventyr"),
           ("tallet tre", "et tall vi ofte finner i eventyr, som tre brødre og tre prøver"), ("en fabel", "en kort fortelling der dyr snakker og vi lærer noe"),
           ("moralen", "det fabelen vil lære oss"), ("Asbjørnsen og Moe", "de som samlet norske folkeeventyr"), ("Æsop", "en gresk forteller som skrev mange fabler"),
           ("helten", "personen som kjemper mot det onde og vinner"), ("kongsdatteren", "prinsessen som helten ofte får til slutt"),
           ("halve kongeriket", "belønningen helten ofte får sammen med prinsessen")]
EVG = {"eventyr": ["Askeladden og de gode hjelperne", "De tre bukkene Bruse", "Kvitebjørn kong Valemon", "Soria Moria slott", "Pannekaken", "Gutten som kappåt med trollet", "Smørbukk", "Østenfor sol og vestenfor måne", "Kjetta på Dovre", "Gudbrand i Lia", "Mestermøy"],
       "fabler": ["Reven og ravnen", "Haren og skilpadden", "Mauren og gresshoppa", "Reven og druene", "Løven og musa", "Gutten som ropte ulv", "Ulven og lammet", "Byrotta og landrotta", "Frosken og oksen", "Vinden og sola", "Reven og storken"]}
VERBG = {"nåtid": ["hopper", "spiser", "leser", "går", "ser", "synger", "drikker", "skriver", "sover", "leker"],
         "fortid": ["hoppet", "spiste", "leste", "gikk", "så", "sang", "drakk", "skrev", "sov", "lekte"]}
TIDSORD = [("I går ___ jeg fotball. (spille)", "spilte", ["spiller", "spille", "spilt"], "I går: fortid – spilte."),
           ("Nå ___ vi middag. (spise)", "spiser", ["spiste", "spise", "spist"], "Nå: nåtid – spiser."),
           ("I fjor ___ vi i Spania. (bo)", "bodde", ["bor", "bo", "bodd"], "I fjor: fortid – bodde."),
           ("Hver dag ___ Ola til skolen. (gå)", "går", ["gikk", "gå", "gått"], "Hver dag: nåtid – går."),
           ("I går ___ katten hele dagen. (sove)", "sov", ["sover", "sove", "sovet"], "I går: fortid – sov."),
           ("Akkurat nå ___ fuglen. (synge)", "synger", ["sang", "synge", "sunget"], "Nå: nåtid – synger."),
           ("Forrige uke ___ jeg et brev. (skrive)", "skrev", ["skriver", "skrive", "skrevet"], "Forrige uke: fortid – skrev."),
           ("Nå ___ Lise en bok. (lese)", "leser", ["leste", "lese", "lest"], "Nå: nåtid – leser."),
           ("I går ___ vi melk. (drikke)", "drakk", ["drikker", "drikke", "drukket"], "I går: fortid – drakk."),
           ("I dag ___ vi på kino. (gå)", "går", ["gikk", "gå", "gått"], "I dag: nåtid – går."),
           ("I går ___ Emil en elg. (se)", "så", ["ser", "se", "sett"], "I går: fortid – så."),
           ("I sommer ___ vi i sjøen. (svømme)", "svømte", ["svømmer", "svømme", "svømt"], "I sommer som var: fortid – svømte."),
           ("Nå ___ barna i hagen. (leke)", "leker", ["lekte", "leke", "lekt"], "Nå: nåtid – leker."),
           ("I går ___ vi en hytte. (bygge)", "bygde", ["bygger", "bygge", "bygd"], "I går: fortid – bygde."),
           ("Hver morgen ___ jeg frokost. (spise)", "spiser", ["spiste", "spise", "spist"], "Hver morgen: nåtid – spiser."),
           ("I går ___ jeg på stranda. (løpe)", "løp", ["løper", "løpe", "løpt"], "I går: fortid – løp."),
           ("Nå ___ det. (regne)", "regner", ["regnet", "regne", "regnes"], "Nå: nåtid – regner."),
           ("Forrige jul ___ jeg en sykkel. (få)", "fikk", ["får", "få", "fått"], "Forrige jul: fortid – fikk."),
           ("I går ___ babyen hele natten. (gråte)", "gråt", ["gråter", "gråte", "grått"], "I går: fortid – gråt."),
           ("Nå ___ hun på stolen. (sitte)", "sitter", ["satt", "sitte", "sittet"], "Nå: nåtid – sitter.")]


def _t3():
    return [
        I("P", "ordklasser", "Ordklasser: substantiv, verb og adjektiv", "Ordklasser", "Ordklassene substantiv, verb og adjektiv.", "substantiv, verb og adjektiv i setninger",
          "Ting, gjøre-ord og beskrive-ord", "Substantiv er navn på ting og personer. Verb er det vi gjør. Adjektiv beskriver hvordan noe er.",
          ["Substantiv er navn på personer, dyr, ting og steder: Ola, katt, bok, by. Du kan sette en eller et foran.",
           "Verb forteller hva noen gjør: løpe, spise, sove. Du kan sette å foran: å løpe.",
           "Adjektiv beskriver: en rød bil, en stor hund, en glad jente."],
          [("Hvilken ordklasse er sover i: Katten sover.", ["Katten gjør noe: sover.", "Å sove – det er et verb."], "verb"),
           ("Hvilken ordklasse er grønn i: en grønn jakke?", ["Grønn beskriver jakka."], "adjektiv")],
          [("løpe er et substantiv", "løpe er et verb (å løpe)"), ("rød er et verb", "rød er et adjektiv"), ("bok er et adjektiv", "bok er et substantiv (en bok)")],
          [("Hvordan finner jeg et verb?", "Sett å foran: å spise. Går det, er det et verb."), ("Hvordan finner jeg et adjektiv?", "Prøv: en … bil. Rød passer – rød er et adjektiv.")],
          lambda K: S5(K, [("Hvilken ordklasse?", [(K.F(N.mark_name, ORDKL, ORDKL_L, ("pronomen",)), 20)]),
                           ("Finn ordet", [(K.F(N.mark_find, ORDKL, {"s": "et substantiv", "v": "verbet", "a": "adjektivet"}), 20)]),
                           ("Ordgrupper", ORDKLG, "Hvilket ord er et {g}?", "Hvilket ord er ikke et {g}?")],
                       ["Bil er et substantiv.", "Hoppe er et verb.", "Glad er et adjektiv.", "Vi kan sette å foran et verb.", "Adjektiv beskriver noe."],
                       [("Spise er et substantiv.", "Spise er et verb: å spise."), ("Rød er et verb.", "Rød er et adjektiv."),
                        ("Skole er et adjektiv.", "Skole er et substantiv: en skole."), ("Adjektiv forteller hva noen gjør.", "Det gjør verb. Adjektiv beskriver."),
                        ("Substantiv beskriver hvordan noe er.", "Det gjør adjektiv. Substantiv er navn på ting.")], "ordklasser")),
        I("P", "natid-og-fortid", "Nåtid og fortid", "Nåtid og fortid", "Verb i presens (nåtid) og preteritum (fortid).", "verb i presens og preteritum",
          "Nå spiser jeg – i går spiste jeg", "Nåtid forteller om nå. Fortid forteller om det som har skjedd. Noen verb forandrer seg mye: går – gikk.",
          ["Presens (nåtid): det skjer nå eller ofte. Jeg spiser.", "Preteritum (fortid): det skjedde før. I går spiste jeg.",
           "Mange verb får -et eller -te: hoppet, spiste. Sterke verb forandrer vokalen: drikker – drakk, synger – sang."],
          [("I går ___ jeg brus. (drikke)", ["I går er fortid.", "Drikke – drakk."], "drakk"), ("Hva er fortid av å leke?", ["Leke – lekte."], "lekte")],
          [("I går spiser jeg frokost.", "I går spiste jeg frokost."), ("Jeg drikket melk.", "Jeg drakk melk."), ("Nå spiste vi.", "Nå spiser vi.")],
          [("Hvordan vet jeg om det er fortid?", "Ord som i går, i fjor og forrige uke viser fortid."), ("Hvorfor er noen verb rare?", "Det er sterke verb. Dem må vi lære utenat: gå – gikk, se – så.")],
          lambda K: S5(K, [("Fortid av verbet", [(K.F(verbform, (2,)), 20)]), ("Nåtid av verbet", [(K.F(verbform, (1,)), 20)]),
                           ("Nåtid eller fortid i setningen", [(K.F(N.gap, TIDSORD), 20)])],
                       ["Spiste er fortid av å spise.", "Går er nåtid av å gå.", "Gikk er fortid av å gå.", "I går viser fortid.", "Sang er fortid av å synge."],
                       [("Gåte er fortid av å gå.", "Fortid av å gå er gikk."), ("Drikket er fortid av å drikke.", "Det heter drakk."),
                        ("Spiser er fortid.", "Spiser er nåtid. Fortid er spiste."), ("Så er nåtid av å se.", "Så er fortid. Nåtid er ser."),
                        ("I går viser nåtid.", "I går viser fortid.")], "nåtid og fortid",
                       mix=[(K.F(verbform, (1, 2)), 10), (K.G(VERBG, "Hvilket verb står i {g}?", "Hvilket verb står ikke i {g}?"), 10)])),
        I("P", "sammensatte-ord", "Sammensatte ord", "Sammensatte ord", "Ord som er satt sammen av to ord, og hvorfor de skrives i ett ord.", "fotball, snømann og isbjørn",
          "Fot + ball = fotball", "Et sammensatt ord er to ord i ett. Det skrives sammen: fotball, ikke fot ball.",
          ["Vi kan lage nye ord ved å sette to ord sammen: fot + ball = fotball, snø + mann = snømann.",
           "Det siste ordet forteller hva det er. En snømann er en mann (figur), en eplekake er en kake.",
           "Sammensatte ord skrives i ett ord. Skriver vi dem hver for seg, kan betydningen endre seg."],
          [("Hvilke ord er isbjørn satt sammen av?", ["Is + bjørn."], "is + bjørn"), ("Hva er en sykkelhjelm?", ["Det siste ordet er hjelm."], "en hjelm vi bruker på sykkelen")],
          [("fot ball", "fotball"), ("snø mann", "snømann"), ("skole sekk", "skolesekk")],
          [("Hvorfor skal ordet skrives sammen?", "Fordi det er ett ord med én betydning."), ("Hvilket ord er viktigst?", "Det siste ordet sier hva det er.")],
          lambda K: S5(K, [("Hvilke to ord?", SAMM, "Hvilke to ord er {k} satt sammen av?", "Hvilket ord er satt sammen av {v}?"),
                           ("Sammensatt eller ikke?", SAMMG, "Hvilket ord hører til {g}?", "Hvilket ord hører ikke til {g}?"),
                           ("Hva betyr ordet?", SAMMBET, "Hva er {k}?", "Hvilket begrep passer til beskrivelsen: {v}?")],
                       ["Fotball er et sammensatt ord.", "En snømann er en figur av snø.", "Sammensatte ord skrives i ett ord.", "Isbjørn er satt sammen av is og bjørn.",
                        "Det siste ordet forteller hva det er."],
                       [("Fotball skrives fot ball.", "Det skrives i ett ord: fotball."), ("Katt er et sammensatt ord.", "Katt er bare ett ord."),
                        ("En eplekake er et eple.", "En eplekake er en kake."), ("Det første ordet forteller hva det er.", "Det siste ordet forteller hva det er."),
                        ("Skolesekk er satt sammen av skole og jakke.", "Skole + sekk.")], "sammensatte ord")),
        I("P", "synonymer", "Synonymer", "Synonymer", "Ord som betyr omtrent det samme.", "ord som betyr omtrent det samme",
          "Glad og blid betyr nesten det samme", "Synonymer er ord med nesten samme betydning. De gjør teksten mer variert.",
          ["Synonymer er ord som betyr omtrent det samme: glad – blid, rask – kjapp.", "Vi bruker synonymer for å slippe å skrive det samme ordet mange ganger.",
           "Pass på: synonymer er ikke motsetninger. Motsetningen til glad er lei seg."],
          [("Hva er et synonym til begynne?", ["Begynne betyr å sette i gang."], "starte"), ("Hva er et synonym til venn?", ["En venn er en vi liker og er sammen med."], "kamerat")],
          [("glad – lei seg er synonymer", "glad – blid er synonymer"), ("stor – liten er synonymer", "stor – svær er synonymer"), ("prate – tie er synonymer", "prate – snakke")],
          [("Betyr synonymer akkurat det samme?", "Nesten, men ikke alltid helt likt."), ("Hvorfor bruke synonymer?", "Teksten blir mer spennende når vi ikke gjentar de samme ordene.")],
          lambda K: S5(K, [("Finn synonymet", SYN, "Hvilket ord betyr omtrent det samme som {k}?", "Hvilket ord betyr omtrent det samme som {v}?"),
                           ("Synonym eller motsetning?", [("%s – %s" % (a, b_), "synonymer") for a, b_ in SYN[:14]] + [("%s – %s" % (a, b_), "motsetninger") for a, b_ in MOTS[:14]],
                            "Hva slags ordpar er {k}?", None, dict(extra=("sammensatte ord", "rimord"), match=False)),
                           ("Ordpar", SYN[10:], "Hva er et synonym til {k}?", None)],
                       ["Glad og blid er synonymer.", "Synonymer betyr omtrent det samme.", "Snakke og prate er synonymer.", "Begynne og starte er synonymer.",
                        "Synonymer gjør teksten mer variert."],
                       [("Glad og lei seg er synonymer.", "De er motsetninger."), ("Synonymer betyr det motsatte.", "Synonymer betyr omtrent det samme."),
                        ("Stor og liten er synonymer.", "De er motsetninger."), ("Løpe og sove er synonymer.", "Løpe og springe er synonymer."),
                        ("Venn og fiende er synonymer.", "De er motsetninger. Venn og kamerat er synonymer.")], "synonymer")),
        I("T", "eventyr-og-fabler", "Eventyr og fabler", "Eventyr og fabler", "Typiske trekk ved norske folkeeventyr og fabler.", "Askeladden, troll, tallet tre og fabler med moral",
          "Det var en gang …", "Eventyr har troll, helter og tallet tre. Fabler er korte fortellinger med dyr som lærer oss noe.",
          ["Norske folkeeventyr ble samlet av Asbjørnsen og Moe. De begynner ofte med «Det var en gang» og slutter med «Snipp, snapp, snute».",
           "I eventyr møter vi troll, prinsesser og Askeladden. Tallet tre går igjen: tre brødre, tre bukker, tre prøver.",
           "En fabel er en kort fortelling der dyr snakker og oppfører seg som mennesker. Til slutt kommer en moral – en lærdom."],
          [("Hva er De tre bukkene Bruse?", ["Det handler om tre bukker og et troll.", "Det er et norsk folkeeventyr."], "et eventyr"),
           ("Hva lærer vi av Haren og skilpadden?", ["Skilpadden vinner fordi den aldri gir opp."], "at den som er utholdende, kan vinne")],
          [("Haren og skilpadden er et folkeeventyr.", "Det er en fabel."), ("Eventyr har alltid moral til slutt.", "Det er fabler som har en moral."),
           ("Askeladden er den eldste broren.", "Askeladden er den yngste.")],
          [("Hva er forskjellen på eventyr og fabel?", "Fabler er korte, har dyr i hovedrollen og en moral. Eventyr er lengre og har troll og helter."),
           ("Hvem var Asbjørnsen og Moe?", "To nordmenn som samlet og skrev ned folkeeventyr på 1800-tallet.")],
          lambda K: S5(K, [("Ord fra eventyrene", EVENTYR, "Hva er {k}?", "Hva er dette: {v}?"),
                           ("Eventyr eller fabel?", EVG, "Hvilken fortelling hører til {g}?", "Hvilken fortelling hører ikke til {g}?"),
                           ("Hvilken sjanger?", [(t, "et eventyr") for t in EVG["eventyr"]] + [(t, "en fabel") for t in EVG["fabler"]], "Hva slags fortelling er {k}?", None,
                            dict(extra=("en faktatekst", "et dikt"), match=False))],
                       ["Askeladden er den yngste broren.", "Mange eventyr begynner med «Det var en gang».", "En fabel har en moral.", "Tallet tre er vanlig i eventyr.",
                        "Asbjørnsen og Moe samlet norske folkeeventyr."],
                       [("Askeladden er den eldste broren.", "Han er den yngste."), ("Fabler har ingen moral.", "Fabler har en moral."),
                        ("Tallet sju er det vanligste i norske eventyr.", "Tallet tre er vanligst."), ("Reven og ravnen er et norsk folkeeventyr.", "Det er en fabel."),
                        ("Troll er vanlige i fabler.", "Troll er vanlige i eventyr.")], "eventyr og fabler")),
    ]


STUM = [("hvem", ["vem", "hwem", "hvemm"]), ("hva", ["va", "hwa", "hvaa"]), ("hvor", ["vor", "hwor", "hvorr"]), ("hvit", ["hviit", "hwit", "hvvit"]),
        ("hval", ["val", "hwal", "hvall"]), ("hjem", ["jem", "hjemm", "hjæm"]), ("hjelpe", ["jelpe", "hjelppe", "hjælpe"]), ("hjerte", ["jerte", "hjærte", "hjertte"]),
        ("hjul", ["jul", "hjull", "hjuul"]), ("gjøre", ["jøre", "gjørre", "gjøøre"]), ("gjest", ["jest", "gjesst", "gjæst"]), ("gjerde", ["jerde", "gjærde", "gjerrde"]),
        ("land", ["lan", "lannd", "landd"]), ("sand", ["san", "sannd", "sandd"]), ("god", ["go", "godd", "gåd"]), ("fjord", ["fjor", "fjordd", "fjoord"]),
        ("ord", ["or", "ordd", "oord"]), ("rundt", ["runt", "rundtt", "runndt"]), ("hvete", ["vete", "hwete", "hvette"]), ("hjort", ["jort", "hjortt", "hjårt"]),
        ("gjennom", ["jennom", "gjenom", "gjennomm"]), ("kald", ["kal", "kalld", "kaldd"]), ("hvis", ["vis", "hviss", "hwis"])]
STUMG = {"ordene med stum h": ["hvem", "hva", "hvor", "hvit", "hval", "hjem", "hjelpe", "hjerte", "hjul", "hjort"],
         "ordene med stum d": ["land", "sand", "god", "fjord", "ord", "kald", "mild", "bord", "jord", "nord"],
         "ordene med stum g": ["gjøre", "gjest", "gjerde", "gjennom", "gjemme", "gjøk", "gjerne", "gjenta", "gjette", "gjær"]}
KJ = [("kjole", ["sjole", "tjole", "skjole"]), ("tjue", ["kjue", "sjue", "skjue"]), ("kino", ["kjino", "tjino", "sjino"]), ("kirke", ["kjirke", "tjirke", "sjirke"]),
      ("kjøre", ["tjøre", "sjøre", "kjørre"]), ("kylling", ["kjylling", "tjylling", "sjylling"]), ("kjeks", ["tjeks", "sjeks", "kjekks"]), ("kjøkken", ["tjøkken", "sjøkken", "kjøken"]),
      ("sjø", ["skjø", "shø", "sjøø"]), ("skjorte", ["sjorte", "shorte", "skjorrte"]), ("ski", ["sji", "skji", "shi"]), ("sjokolade", ["skjokolade", "shokolade", "sokolade"]),
      ("skje", ["sje", "skjje", "schje"]), ("skjegg", ["sjegg", "skegg", "sjeg"]), ("sjef", ["skjef", "shef", "sef"]), ("stasjon", ["stasion", "stakjon", "stashon"]),
      ("garasje", ["garasse", "garashe", "garakje"]), ("kjenne", ["tjenne", "sjenne", "kjene"]), ("sky", ["sjy", "skjy", "shy"]), ("kiste", ["kjiste", "tjiste", "sjiste"]),
      ("kjærlighet", ["tjærlighet", "sjærlighet", "kjærlihet"]), ("tjern", ["kjern", "sjern", "tjernn"]), ("kyss", ["kjyss", "tjyss", "sjyss"]),
      ("kjedelig", ["tjedelig", "sjedelig", "kjedeli"]), ("skinne", ["sjinne", "skjinne", "shinne"]), ("sjøstjerne", ["skjøstjerne", "sjøsjerne", "sjøskjerne"]),
      ("skjære", ["sjære", "skære", "skjæære"])]
KJG = {"ordene med kj-lyd": ["kjole", "tjue", "kino", "kirke", "kjøre", "kylling", "kjeks", "kjøkken", "kjenne", "kiste"],
       "ordene med skj-lyd": ["sjø", "skjorte", "ski", "sjokolade", "skje", "skjegg", "sjef", "stasjon", "garasje", "sky"]}
KJSKRIV = [("kj", "kjole, kjøre, kjeks"), ("k foran i og y", "kino, kirke, kylling"), ("tj", "tjue, tjern, tjære"), ("sj", "sjø, sjef, sjokolade"),
           ("skj", "skjorte, skje, skjegg"), ("sk foran i og y", "ski, sky, skinne"), ("-sjon", "stasjon, nasjon, porsjon"),
           ("-sje", "garasje, bagasje, massasje")]
FAG = [("overskriften", "forteller kort hva teksten handler om"), ("ingressen", "et kort avsnitt i starten som sier det viktigste"),
       ("mellomtittelen", "en liten overskrift som deler teksten i deler"), ("bildeteksten", "forklarer hva bildet viser"),
       ("faktaboksen", "en boks med korte fakta ved siden av teksten"), ("innholdsfortegnelsen", "en liste foran i boka over kapitler og sider"),
       ("registeret", "en alfabetisk liste over ord bakerst i boka"), ("kilden", "der informasjonen kommer fra"), ("tabellen", "viser tall og fakta i rader og kolonner"),
       ("ordforklaringen", "forklarer vanskelige ord"), ("illustrasjonen", "en tegning som viser noe fra teksten")]
FAGG = {"fagtekster": ["et leksikon", "en avisartikkel", "en oppskrift", "en bruksanvisning", "en lærebok i naturfag", "en faktabok om dinosaurer"],
        "fortellinger": ["et eventyr", "en roman", "en tegneserie om en drage", "en fabel", "en novelle", "en spøkelseshistorie"]}


def _t4():
    return [
        I("P", "bestemt-og-ubestemt-form", "Bestemt og ubestemt form", "Bestemt form", "Substantiv i ubestemt og bestemt form, entall og flertall.", "bilen, husene og barna",
          "En bil – bilen – biler – bilene", "Ubestemt form er en bil. Bestemt form er bilen, når vi vet hvilken bil det er.",
          ["Ubestemt form: en bil, et hus. Vi snakker om noe vi ikke har nevnt før.", "Bestemt form: bilen, huset. Vi vet hvilken det er. En-ord får -en, et-ord får -et.",
           "I flertall: biler – bilene, hus – husene. Noen ord er spesielle: barn – barna."],
          [("Hva er bestemt form entall av et eple?", ["Et-ord får -et.", "Eple + t."], "eplet"), ("Hva er bestemt form flertall av en bil?", ["Biler + ne."], "bilene")],
          [("huset (flertall)", "husene"), ("barnene", "barna"), ("en bilen", "bilen")],
          [("Hvorfor heter det barna?", "Det er en vanlig form i bokmål. Flere et-ord har -a i bestemt flertall."), ("Når bruker jeg bestemt form?", "Når vi vet hvilken ting vi snakker om.")],
          lambda K: S5(K, [("Bestemt form entall", [(K.F(bestemt, 2), 20)]), ("Bestemt form flertall", [(K.F(bestemt, 4), 20)]),
                           ("Hvilken form er det?", [(n[2], "bestemt form entall") for n in NOUN[:10]] + [(n[4], "bestemt form flertall") for n in NOUN[10:20]] +
                            [(n[3], "ubestemt form flertall") for n in NOUN[20:30] if n[3] != n[1]], "Hvilken form er {k}?", None,
                            dict(extra=("ubestemt form entall",), match=False))],
                       ["Bilen er bestemt form entall.", "Husene er bestemt form flertall.", "Et hus er ubestemt form.", "Bestemt form av et eple er eplet.", "Barna er bestemt form flertall av barn."],
                       [("Bilene er ubestemt form.", "Bilene er bestemt form flertall."), ("En katt er bestemt form.", "En katt er ubestemt form."),
                        ("Bestemt form av et hus er husen.", "Det heter huset."), ("Barnene er riktig bokmål.", "Det heter barna."),
                        ("Bestemt form av en fisk er fisket.", "Det heter fisken.")], "bestemt og ubestemt form")),
        I("P", "gradboying-av-adjektiv", "Gradbøying av adjektiv", "Gradbøying", "Adjektiv i positiv, komparativ og superlativ.", "stor – større – størst",
          "Stor – større – størst", "Når vi sammenligner, får adjektivet -ere og -est. Noen adjektiv forandrer seg: god – bedre – best.",
          ["Positiv: Ola er høy. Komparativ (sammenligner to): Kari er høyere. Superlativ (den mest av alle): Per er høyest.",
           "De fleste adjektiv får -ere og -est: rask – raskere – raskest.", "Noen er uregelmessige: god – bedre – best, liten – mindre – minst, gammel – eldre – eldst."],
          [("Hva er komparativ av ung?", ["Ung er uregelmessig.", "Ung – yngre – yngst."], "yngre"), ("Hva er superlativ av varm?", ["Varm + est."], "varmest")],
          [("godere", "bedre"), ("mer stor", "større"), ("den mest raskeste", "den raskeste")],
          [("Når bruker jeg komparativ?", "Når vi sammenligner to: Ola er eldre enn Kari."), ("Kan jeg si mer god?", "Nei, det heter bedre.")],
          lambda K: S5(K, [("Komparativ og superlativ", [(K.F(kompar), 20)]),
                           ("Uregelmessige adjektiv", [(a, "%s – %s" % (k, s)) for a, k, s in ADJ if not k.startswith(a)], "Hvordan gradbøyes {k}?", "Hvilket adjektiv gradbøyes slik: {v}?"),
                           ("Velg riktig form", [(K.F(N.gap, [
                               ("Ola er ___ enn Kari. (høy)", "høyere", ["høyest", "høy", "mer høy"], "Vi sammenligner to: komparativ."),
                               ("Per er den ___ i klassen. (høy)", "høyeste", ["høyere", "høy", "mer høy"], "Den mest av alle: superlativ."),
                               ("Bussen er ___ enn sykkelen. (rask)", "raskere", ["raskest", "rask", "mer rask"], "Komparativ."),
                               ("Dette er den ___ kaka. (god)", "beste", ["bedre", "godeste", "goder"], "God – bedre – best."),
                               ("Min bror er ___ enn meg. (gammel)", "eldre", ["eldst", "gamlere", "gammelere"], "Gammel – eldre – eldst."),
                               ("Musa er ___ enn katten. (liten)", "mindre", ["minst", "litnere", "litenere"], "Liten – mindre – minst."),
                               ("I dag er det ___ enn i går. (kald)", "kaldere", ["kaldest", "kald", "mer kald"], "Komparativ."),
                               ("Elefanten er det ___ dyret her. (tung)", "tyngste", ["tyngre", "tungeste", "tungere"], "Tung – tyngre – tyngst."),
                               ("Lise er ___ enn Ida. (ung)", "yngre", ["yngst", "ungere", "ung"], "Ung – yngre – yngst."),
                               ("Det var den ___ filmen jeg har sett. (dårlig)", "verste", ["verre", "dårligste", "dårligeste"], "Dårlig – verre – verst."),
                               ("Det er ___ snø i år enn i fjor. (mye)", "mer", ["mest", "myere", "mye"], "Mye – mer – mest."),
                               ("Vi har ___ bøker enn dere. (mange)", "flere", ["flest", "mangere", "mer"], "Mange – flere – flest."),
                               ("Juli er den ___ måneden. (varm)", "varmeste", ["varmere", "varm", "mest varm"], "Superlativ."),
                               ("Denne veien er ___ enn den andre. (lang)", "lengre", ["lengst", "langere", "lang"], "Lang – lengre – lengst."),
                               ("Hunden er ___ enn katten. (sterk)", "sterkere", ["sterkest", "sterk", "mer sterk"], "Komparativ."),
                               ("Hun er den ___ i familien. (smart)", "smarteste", ["smartere", "smart", "mest smarteste"], "Superlativ."),
                               ("Fjæra er ___ enn steinen. (lett)", "lettere", ["lettest", "lett", "mer lett"], "Komparativ."),
                               ("Det er den ___ bilen i byen. (ny)", "nyeste", ["nyere", "ny", "nyste"], "Superlativ."),
                               ("Min søster er ___ enn meg. (snill)", "snillere", ["snillest", "snill", "mer snill"], "Komparativ."),
                               ("Det er den ___ sjokoladen. (god)", "beste", ["bedre", "goeste", "godest"], "God – bedre – best."),
                               ("Fjellet er ___ enn bakken. (høy)", "høyere", ["høyest", "høy", "mer høy"], "Komparativ."),
                               ("Isen er ___ enn vannet. (kald)", "kaldere", ["kaldest", "kald", "mer kald"], "Komparativ."),
                               ("Han løp ___ av alle. (rask)", "raskest", ["raskere", "rask", "mer rask"], "Av alle: superlativ.")]), 20)])],
                       ["Større er komparativ av stor.", "Best er superlativ av god.", "Komparativ brukes når vi sammenligner to.", "Rask – raskere – raskest er riktig.",
                        "Gammel – eldre – eldst er riktig."],
                       [("Godere er komparativ av god.", "Det heter bedre."), ("Superlativ sammenligner bare to.", "Komparativ sammenligner to."),
                        ("Liten – litnere – litnest er riktig.", "Liten – mindre – minst."), ("Mer stor er riktig norsk.", "Det heter større."),
                        ("Yngre er superlativ av ung.", "Yngre er komparativ. Superlativ er yngst.")], "gradbøying")),
        I("P", "stumme-bokstaver", "Stumme bokstaver", "Stumme bokstaver", "Ord med stum h, d og g: hv, hj, gj og -d.", "hvem, hjem, gjøre og land",
          "Vi skriver h-en, men sier den ikke", "I hv- og hj- er h-en stum. I gj- er g-en stum. Mange ord slutter på en stum d: land, god.",
          ["Noen bokstaver skriver vi, men vi sier dem ikke. Det er stumme bokstaver.", "Hv og hj: hvem, hva, hvor, hjem, hjelpe. H-en høres ikke.",
           "Gj: gjøre, gjest. D til slutt: land, sand, god, fjord. Lær ordene: hv-ord er ofte spørreord."],
          [("Vem eller hvem?", ["Spørreord på v-lyd skrives med hv."], "hvem"), ("Lan eller land?", ["Land har stum d."], "land")],
          [("vem", "hvem"), ("jem", "hjem"), ("jøre", "gjøre")],
          [("Hvorfor har vi stumme bokstaver?", "Før ble bokstavene uttalt. Skrivemåten har blitt igjen."), ("Hvilke spørreord har hv?", "Hva, hvem, hvor, hvorfor, hvordan, hvilken, hvis og hvem.")],
          lambda K: S5(K, [("Hvilket ord er riktig?", [(K.F(N.spell, STUM), 20)]),
                           ("Hvilken stum bokstav?", STUMG, "Hvilket ord hører til {g}?", "Hvilket ord hører ikke til {g}?"),
                           ("Stum bokstav i ordet", [(w, "h") for w in STUMG["ordene med stum h"]] + [(w, "d") for w in STUMG["ordene med stum d"]] + [(w, "g") for w in STUMG["ordene med stum g"]],
                            "Hvilken bokstav er stum i {k}?", None, dict(extra=("t", "j"), match=False))],
                       ["H-en i hvem er stum.", "Land har en stum d.", "G-en i gjøre er stum.", "Hva skrives med hv.", "Hjem skrives med hj."],
                       [("Hvem skrives vem.", "Det skrives hvem."), ("D-en i land uttales tydelig.", "D-en i land er stum."),
                        ("Gjøre skrives jøre.", "Det skrives gjøre."), ("Hjul skrives jul når vi mener sykkelhjul.", "Sykkelhjul skrives hjul. Jul er en høytid."),
                        ("Alle spørreord begynner med k.", "Mange spørreord begynner med hv.")], "stumme bokstaver")),
        I("P", "kj-og-skj-lyd", "Kj-lyd og skj-lyd", "Kj- og skj-lyd", "Ulike skrivemåter for kj-lyden og skj-lyden.", "kjole, kino, tjue, sjø, skjorte og ski",
          "Kjole, kino og tjue – sjø, ski og skjorte", "Kj-lyden kan skrives kj, k og tj. Skj-lyden kan skrives sj, skj, sk og -sjon.",
          ["Kj-lyden høres i kjole, kino og tjue. Den skrives kj, k (foran i og y) eller tj.",
           "Skj-lyden høres i sjø, skjorte og ski. Den skrives sj, skj, sk (foran i og y) eller -sj i ord som stasjon og garasje.",
           "Lytt godt og lær ordene. Kino og ski har bare k foran i."],
          [("Kjino eller kino?", ["Foran i skriver vi bare k."], "kino"), ("Har kjole kj-lyd eller skj-lyd?", ["Si ordet: kjole."], "kj-lyd")],
          [("sjokolade med skj", "sjokolade"), ("kjino", "kino"), ("sjorte", "skjorte")],
          [("Hvordan vet jeg hva som er riktig?", "Lær ordene og se mønsteret: k og sk foran i og y."), ("Er kj-lyd og skj-lyd like?", "Nei. Kj-lyden er lysere, som i kjole. Skj-lyden er som i sjø.")],
          lambda K: S5(K, [("Hvilket ord er riktig?", [(K.F(N.spell, KJ), 20)]),
                           ("Kj-lyd eller skj-lyd?", KJG, "Hvilket ord hører til {g}?", "Hvilket ord hører ikke til {g}?"),
                           ("Skrivemåter", KJSKRIV, "Hvilke ord skrives med {k}?", "Hvilken skrivemåte har disse ordene: {v}?")],
                       ["Kino har kj-lyd.", "Sjø har skj-lyd.", "Tjue skrives med tj.", "Ski skrives med sk.", "Skjorte skrives med skj."],
                       [("Kino skrives kjino.", "Det skrives kino."), ("Sjø har kj-lyd.", "Sjø har skj-lyd."), ("Tjue skrives kjue.", "Det skrives tjue."),
                        ("Skjorte skrives sjorte.", "Det skrives skjorte."), ("Kjole har skj-lyd.", "Kjole har kj-lyd.")], "kj- og skj-lyd")),
        I("K", "fagtekster", "Fagtekster", "Fagtekster", "Fagtekstens trekk: overskrift, ingress, mellomtitler, bilder med bildetekst og faktabokser.", "deler av en fagtekst og hvordan vi leser den",
          "En fagtekst gir oss fakta", "Overskrift, ingress og mellomtitler hjelper oss å finne fram. Bildetekster forklarer bildene.",
          ["En fagtekst forteller om noe som er sant: dyr, steder, historie.", "Les overskriften og ingressen først. Da vet du hva teksten handler om.",
           "Mellomtitler, bildetekster, faktabokser og tabeller hjelper deg å finne informasjon raskt."],
          [("Hva forteller ingressen?", ["Ingressen står først, under overskriften."], "det viktigste i teksten"), ("Er et eventyr en fagtekst?", ["Et eventyr er en oppdiktet fortelling."], "nei")],
          [("bildeteksten er overskriften", "bildeteksten forklarer bildet"), ("registeret står foran i boka", "registeret står bakerst"), ("en roman er en fagtekst", "en roman er en fortelling")],
          [("Hvordan leser jeg en fagtekst?", "Se på overskrift, ingress, bilder og mellomtitler før du leser alt."), ("Hva er et register?", "En alfabetisk liste over ord bakerst i boka, med sidetall.")],
          lambda K: S5(K, [("Deler av en fagtekst", FAG, "Hva gjør {k} i en fagtekst?", "Hva heter delen som {v}?"),
                           ("Fagtekst eller fortelling?", FAGG, "Hva hører til {g}?", "Hva hører ikke til {g}?"),
                           ("Hvor finner du det?", [("sidetallet til et kapittel", "i innholdsfortegnelsen"), ("et ord bakerst i boka", "i registeret"),
                                                    ("hva teksten handler om", "i overskriften"), ("det viktigste kort fortalt", "i ingressen"),
                                                    ("hva et bilde viser", "i bildeteksten"), ("korte fakta i en boks", "i faktaboksen"),
                                                    ("hvor informasjonen kommer fra", "i kildelisten"), ("tall satt opp i rader", "i tabellen"),
                                                    ("hva et vanskelig ord betyr", "i ordforklaringen"), ("hvilken del et avsnitt hører til", "i mellomtittelen")],
                            "Hvor finner du {k}?", "Hva finner du {v}?")],
                       ["Ingressen forteller det viktigste.", "En fagtekst forteller om noe som er sant.", "Bildeteksten forklarer bildet.", "Registeret står bakerst i boka.",
                        "Et leksikon er en fagtekst."],
                       [("Et eventyr er en fagtekst.", "Et eventyr er en fortelling."), ("Registeret står foran i boka.", "Det står bakerst."),
                        ("Overskriften står nederst i teksten.", "Den står øverst."), ("En fagtekst er oppdiktet.", "En fagtekst gir fakta."),
                        ("Bildeteksten er en liste over kapitler.", "Det er innholdsfortegnelsen.")], "fagtekster")),
    ]
