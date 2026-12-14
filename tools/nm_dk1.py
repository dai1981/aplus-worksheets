# -*- coding: utf-8 -*-
"""Dansk 1.–3. klasse."""
import nm
from nm import I, S5
from ela_common import item_cs

N = nm

NOUN = [("en", "bil", "bilen", "biler", "bilerne"), ("en", "kat", "katten", "katte", "kattene"), ("en", "hund", "hunden", "hunde", "hundene"),
        ("en", "dreng", "drengen", "drenge", "drengene"), ("et", "hus", "huset", "huse", "husene"), ("et", "æble", "æblet", "æbler", "æblerne"),
        ("et", "barn", "barnet", "børn", "børnene"), ("en", "fod", "foden", "fødder", "fødderne"), ("en", "mand", "manden", "mænd", "mændene"),
        ("et", "bord", "bordet", "borde", "bordene"), ("et", "øje", "øjet", "øjne", "øjnene"), ("en", "stol", "stolen", "stole", "stolene"),
        ("en", "sko", "skoen", "sko", "skoene"), ("et", "træ", "træet", "træer", "træerne"), ("en", "fisk", "fisken", "fisk", "fiskene"),
        ("et", "vindue", "vinduet", "vinduer", "vinduerne"), ("en", "lærer", "læreren", "lærere", "lærerne"), ("et", "land", "landet", "lande", "landene"),
        ("en", "by", "byen", "byer", "byerne"), ("et", "æg", "ægget", "æg", "æggene"), ("en", "mus", "musen", "mus", "musene"),
        ("et", "bjerg", "bjerget", "bjerge", "bjergene"), ("en", "cykel", "cyklen", "cykler", "cyklerne"), ("en", "bror", "broren", "brødre", "brødrene"),
        ("et", "værelse", "værelset", "værelser", "værelserne"), ("en", "bold", "bolden", "bolde", "boldene"), ("et", "billede", "billedet", "billeder", "billederne"),
        ("en", "ven", "vennen", "venner", "vennerne"), ("en", "sten", "stenen", "sten", "stenene"), ("et", "skib", "skibet", "skibe", "skibene"),
        ("en", "hest", "hesten", "heste", "hestene"), ("et", "dyr", "dyret", "dyr", "dyrene"), ("en", "pige", "pigen", "piger", "pigerne"), ("en", "bog", "bogen", "bøger", "bøgerne")]
VERB = [("hoppe", "hopper", "hoppede", "hoppet"), ("kaste", "kaster", "kastede", "kastet"), ("spise", "spiser", "spiste", "spist"), ("læse", "læser", "læste", "læst"),
        ("købe", "køber", "købte", "købt"), ("lege", "leger", "legede", "leget"), ("bo", "bor", "boede", "boet"), ("tro", "tror", "troede", "troet"),
        ("snakke", "snakker", "snakkede", "snakket"), ("danse", "danser", "dansede", "danset"), ("male", "maler", "malede", "malet"), ("svømme", "svømmer", "svømmede", "svømmet"),
        ("huske", "husker", "huskede", "husket"), ("bygge", "bygger", "byggede", "bygget"), ("spille", "spiller", "spillede", "spillet"), ("hjælpe", "hjælper", "hjalp", "hjulpet"),
        ("drikke", "drikker", "drak", "drukket"), ("skrive", "skriver", "skrev", "skrevet"), ("sidde", "sidder", "sad", "siddet"), ("gå", "går", "gik", "gået"),
        ("se", "ser", "så", "set"), ("tage", "tager", "tog", "taget"), ("give", "giver", "gav", "givet"), ("få", "får", "fik", "fået"), ("komme", "kommer", "kom", "kommet"),
        ("sove", "sover", "sov", "sovet"), ("flyve", "flyver", "fløj", "fløjet"), ("synge", "synger", "sang", "sunget"), ("vinde", "vinder", "vandt", "vundet"),
        ("finde", "finder", "fandt", "fundet"), ("stå", "står", "stod", "stået"), ("græde", "græder", "græd", "grædt"), ("bide", "bider", "bed", "bidt"),
        ("ligge", "ligger", "lå", "ligget"), ("løbe", "løber", "løb", "løbet"), ("le", "ler", "lo", "leet")]
STRONG = {"hjælpe", "drikke", "skrive", "sidde", "gå", "se", "tage", "give", "få", "komme", "sove", "flyve", "synge", "vinde", "finde", "stå", "græde", "bide", "ligge", "løbe", "le"}
ADJ = [("stor", "større", "størst"), ("lille", "mindre", "mindst"), ("god", "bedre", "bedst"), ("dårlig", "værre", "værst"), ("gammel", "ældre", "ældst"),
       ("ung", "yngre", "yngst"), ("lang", "længere", "længst"), ("høj", "højere", "højest"), ("hurtig", "hurtigere", "hurtigst"), ("varm", "varmere", "varmest"),
       ("kold", "koldere", "koldest"), ("glad", "gladere", "gladest"), ("tung", "tungere", "tungest"), ("mange", "flere", "flest"), ("meget", "mere", "mest"),
       ("lav", "lavere", "lavest"), ("ny", "nyere", "nyest"), ("tyk", "tykkere", "tykkest"), ("tynd", "tyndere", "tyndest"), ("sød", "sødere", "sødest"),
       ("smuk", "smukkere", "smukkest"), ("let", "lettere", "lettest"), ("stærk", "stærkere", "stærkest"), ("klog", "klogere", "klogest")]


def genus(R):
    n = R.choice(NOUN)
    return nm.it("Hedder det en eller et %s?" % N.b(n[1]), n[0], [x for x in ("en", "et", "den", "det") if x != n[0]], "Det hedder %s %s (%s)." % (n[0], n[1], n[2]))


def plural(R):
    g, sg, best, pl, bpl = R.choice(NOUN)
    ws = N.pick4(R, pl, [sg + "er", sg + "e", sg + "r", sg + "erne", best, bpl])
    return nm.it("Hvad hedder %s %s i flertal? (flere …)" % (g, N.b(sg)), pl, ws, "%s %s – flere %s." % (g.capitalize(), sg, pl)) if ws else None


def bestemt(R, k=None):
    r = R.choice(NOUN)
    g, sg, best, pl, bpl = r
    k = k or R.choice((2, 4))
    ans = r[k]
    form = {2: "bestemt form ental", 4: "bestemt form flertal"}[k]
    ws = N.pick4(R, ans, [x for x in (sg, best, pl, bpl, sg + "en", sg + "et", pl + "ne", sg + "erne") if x != ans])
    return nm.it("Hvad er %s af %s %s?" % (form, g, N.b(sg)), ans, ws, "%s %s – %s – %s – %s." % (g.capitalize(), sg, best, pl, bpl)) if ws else None


def _vwrong(v, k):
    inf, pr, pt, pp = v
    st = inf[:-1] if inf.endswith("e") else inf
    w = [x for x in v if x != v[k]]
    if k == 2:
        w += [st + "ede", st + "te", inf + "de", st + "et"]
    if k == 3:
        w += [st + "et", st + "t", pt + "et"]
    if k == 1:
        w += [inf + "r", st + "er", inf]
    return [x for x in w if x != v[k]]


def verbform(R, kinds=(1, 2, 3), strong=None):
    v = R.choice([x for x in VERB if strong is None or (x[0] in STRONG) == strong])
    k = R.choice(kinds)
    ws = N.pick4(R, v[k], _vwrong(v, k))
    if not ws:
        return None
    q = {1: "Hvad er nutid af at %s?", 2: "Hvad er datid af at %s?", 3: "Hvad er kort tillægsform af at %s? (som i: har/er …)"}[k] % N.b(v[0])
    return nm.it(q, v[k], ws, "At %s – %s – %s – %s." % v)


def kompar(R):
    a, k, s = R.choice(ADJ)
    i = R.choice((1, 2))
    ans = (a, k, s)[i]
    ws = N.pick4(R, ans, [a + "ere", a + "est", a + "re", a + "st", "mere " + a, "mest " + a, k, s, a])
    q = "Hvad er %s af %s?" % ("komparativ (højere grad)" if i == 1 else "superlativ (højeste grad)", N.b(a))
    return nm.it(q, ans, ws, "%s – %s – %s." % (a, k, s)) if ws else None


def cs_pick(R, rows, stem):
    good, bad = R.choice(rows)
    return item_cs(stem, good, list(bad), "Rigtigt: %s" % good)


FIRST = [("sol", "S"), ("mus", "M"), ("bil", "B"), ("kat", "K"), ("fisk", "F"), ("hus", "H"), ("ost", "O"), ("æble", "Æ"), ("tog", "T"), ("lam", "L"),
         ("ræv", "R"), ("ugle", "U"), ("næse", "N"), ("abe", "A"), ("dør", "D"), ("gås", "G"), ("pude", "P"), ("vand", "V"), ("is", "I"), ("øre", "Ø"),
         ("ål", "Å"), ("jakke", "J"), ("bog", "B"), ("mælk", "M"), ("seng", "S"), ("elefant", "E")]
VOK = {"vokalerne": ["A", "E", "I", "O", "U", "Y", "Æ", "Ø", "Å"], "konsonanterne": ["B", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "R", "S", "T", "V"]}
ABC = ["sol", "hus", "bil", "æble", "kat", "mus", "is", "fisk", "ugle", "abe", "tog", "lam", "dør", "gås", "næse", "pude", "vand", "øre", "ål", "jakke",
       "ræv", "ost", "elefant", "yoghurt", "zebra", "banan", "kage", "mælk"]
RIM = {"kat": ["hat", "nat", "mat", "rat", "glat"], "hus": ["mus", "lus", "brus", "sus", "knus"], "bil": ["pil", "smil", "fil", "stil", "hvil"],
       "bold": ["kold", "gold", "skjold", "trold", "hold"], "sang": ["gang", "lang", "fang", "tang", "klang"], "sø": ["frø", "kø", "strø", "hø", "dø"],
       "mand": ["vand", "sand", "spand", "tand", "land"]}
SYLL = ["sol", "kat", "hund", "bil", "æble", "mor", "far", "skole", "banan", "tomat", "elefant", "krokodille", "appelsin", "chokolade", "sommerfugl",
        "computer", "paraply", "kanin", "guitar", "fodbold", "ballon", "cykel", "lampe", "vindue", "tiger", "hammer", "ananas", "kartoffel", "salat", "radio", "pandekage"]
CAP = [("Ole bor i Aarhus.", ["ole bor i Aarhus.", "Ole bor i aarhus.", "Ole bor i Aarhus"]),
       ("Karen har en kat.", ["karen har en kat.", "Karen har en Kat.", "Karen har en kat"]),
       ("Vi skal til København.", ["vi skal til København.", "Vi skal til københavn.", "Vi skal til København"]),
       ("Hunden hedder Fido.", ["hunden hedder Fido.", "Hunden hedder fido.", "Hunden hedder Fido"]),
       ("Jeg og Ali leger.", ["jeg og Ali leger.", "Jeg og ali leger.", "Jeg og Ali leger"]),
       ("Mormor bor i Odense.", ["mormor bor i Odense.", "Mormor bor i odense.", "Mormor bor i Odense"]),
       ("Lise spiser is.", ["lise spiser is.", "Lise spiser Is.", "Lise spiser is"]),
       ("Danmark har mange øer.", ["danmark har mange øer.", "Danmark har mange Øer.", "Danmark har mange øer"]),
       ("Emil og Sara går i skole.", ["emil og Sara går i skole.", "Emil og sara går i skole.", "Emil og Sara går i skole"]),
       ("Katten hos Nora er grå.", ["katten hos Nora er grå.", "Katten hos nora er grå.", "Katten hos Nora er grå"]),
       ("Far kører til Aalborg.", ["far kører til Aalborg.", "Far kører til aalborg.", "Far kører til Aalborg"]),
       ("Hesten hedder Bella.", ["hesten hedder Bella.", "Hesten hedder bella.", "Hesten hedder Bella"]),
       ("Jonas har en ny cykel.", ["jonas har en ny cykel.", "Jonas har en ny Cykel.", "Jonas har en ny cykel"]),
       ("Vi bader ved Skagen.", ["vi bader ved Skagen.", "Vi bader ved skagen.", "Vi bader ved Skagen"]),
       ("Ida bor i Vejle.", ["ida bor i Vejle.", "Ida bor i vejle.", "Ida bor i Vejle"]),
       ("Farfar kommer fra Esbjerg.", ["farfar kommer fra Esbjerg.", "Farfar kommer fra esbjerg.", "Farfar kommer fra Esbjerg"]),
       ("Maja og Leo synger.", ["maja og Leo synger.", "Maja og leo synger.", "Maja og Leo synger"]),
       ("Jeg hedder Sofie.", ["jeg hedder Sofie.", "Jeg hedder sofie.", "Jeg hedder Sofie"]),
       ("Sommerhuset ligger på Bornholm.", ["sommerhuset ligger på Bornholm.", "Sommerhuset ligger på bornholm.", "Sommerhuset ligger på Bornholm"]),
       ("Koen hedder Rosa.", ["koen hedder Rosa.", "Koen hedder rosa.", "Koen hedder Rosa"]),
       ("Elias har fødselsdag i dag.", ["elias har fødselsdag i dag.", "Elias har Fødselsdag i dag.", "Elias har fødselsdag i dag"]),
       ("Vi besøger Roskilde.", ["vi besøger Roskilde.", "Vi besøger roskilde.", "Vi besøger Roskilde"]),
       ("Moster Ingrid bager brød.", ["moster Ingrid bager brød.", "Moster ingrid bager brød.", "Moster Ingrid bager brød"]),
       ("Freja og Noah tegner.", ["freja og Noah tegner.", "Freja og noah tegner.", "Freja og Noah tegner"]),
       ("Skolen ligger i Randers.", ["skolen ligger i Randers.", "Skolen ligger i randers.", "Skolen ligger i Randers"])]
CAPG = {"navne med stort begyndelsesbogstav": ["Ole", "Odense", "Karen", "Danmark", "Aarhus", "Skagen", "Lise", "Ali", "Bornholm", "Fido"],
        "almindelige ord med lille begyndelsesbogstav": ["hund", "by", "dreng", "land", "pige", "ø", "skole", "bil", "kat", "sø"]}
TEGN = [("Jeg har en kat___", ".", "En almindelig sætning slutter med punktum."), ("Hvor bor du___", "?", "Et spørgsmål slutter med spørgsmålstegn."),
        ("Pas på___", "!", "Et udråb slutter med udråbstegn."), ("Hvad hedder du___", "?", "Et spørgsmål slutter med spørgsmålstegn."),
        ("Vi spiser aftensmad nu___", ".", "Almindelig sætning: punktum."), ("Hvor er det flot___", "!", "Et udråb: udråbstegn."),
        ("Hvornår kommer bussen___", "?", "Spørgsmål: spørgsmålstegn."), ("Hunden sover i kurven___", ".", "Almindelig sætning: punktum."),
        ("Hjælp mig___", "!", "Et råb om hjælp: udråbstegn."), ("Kan du lide is___", "?", "Spørgsmål: spørgsmålstegn."),
        ("Det regner i dag___", ".", "Almindelig sætning: punktum."), ("Av, det gør ondt___", "!", "Et udråb: udråbstegn."),
        ("Hvem er det___", "?", "Spørgsmål: spørgsmålstegn."), ("Mor læser en bog___", ".", "Almindelig sætning: punktum."),
        ("Stop___", "!", "En ordre, der råbes: udråbstegn."), ("Hvorfor græder du___", "?", "Spørgsmål: spørgsmålstegn."),
        ("Solen skinner___", ".", "Almindelig sætning: punktum."), ("Tillykke med fødselsdagen___", "!", "Et udråb: udråbstegn."),
        ("Må vi gå ud___", "?", "Spørgsmål: spørgsmålstegn."), ("Katten er sort___", ".", "Almindelig sætning: punktum."),
        ("Hurra, vi vandt___", "!", "Et glad udråb: udråbstegn."), ("Hvor mange ben har en edderkop___", "?", "Spørgsmål: spørgsmålstegn."),
        ("Bedstemor strikker___", ".", "Almindelig sætning: punktum."), ("Se op___", "!", "En advarsel: udråbstegn.")]
DOBB = [("kat", ["katt", "kaat", "kkat"]), ("hat", ["hatt", "haat", "hhat"]), ("hoppe", ["hope", "hhope", "hoppee"]), ("sommer", ["somer", "sommmer", "soomer"]),
        ("kop", ["kopp", "koop", "kkop"]), ("mus", ["muss", "muus", "mmus"]), ("sol", ["soll", "sool", "ssol"]), ("is", ["iss", "iis", "iies"]),
        ("bog", ["bogg", "boog", "bbog"]), ("nisse", ["nise", "nisssse", "niise"]), ("lampe", ["lammpe", "laampe", "lampee"]), ("klokke", ["kloke", "kloookke", "klokkke"]),
        ("hytte", ["hyte", "hyyte", "hyttte"]), ("kasse", ["kase", "kaase", "kassse"]), ("pude", ["pudde", "puude", "ppude"]), ("sne", ["snee", "ssne", "snne"]),
        ("ven", ["venn", "veen", "vven"]), ("venner", ["vener", "veenner", "vennner"]), ("trappe", ["trape", "traape", "trapppe"]), ("hund", ["hunnd", "huund", "hhund"]),
        ("hest", ["hesst", "heest", "hhest"]), ("vinter", ["vinnter", "viinter", "vvinter"]), ("hakke", ["hake", "haake", "hakkke"]), ("pige", ["pigge", "piige", "ppige"]), ("sukker", ["suker", "suukker", "sukkker"])]
KORTLANG = {"ordene med kort vokal": ["hoppe", "sommer", "nisse", "klokke", "hytte", "kasse", "venner", "trappe", "hakke", "sukker"],
            "ordene med lang vokal": ["mus", "sol", "is", "bog", "pude", "sne", "pige", "ræv", "fod", "ko"]}
MODS = [("stor", "lille"), ("varm", "kold"), ("høj", "lav"), ("lang", "kort"), ("glad", "ked af det"), ("tung", "let"), ("ny", "gammel"), ("hurtig", "langsom"),
        ("våd", "tør"), ("lys", "mørk"), ("åben", "lukket"), ("fuld", "tom"), ("ren", "beskidt"), ("blød", "hård"), ("tyk", "tynd"), ("sød", "sur"),
        ("op", "ned"), ("ind", "ud"), ("dag", "nat"), ("sommer", "vinter"), ("først", "sidst"), ("over", "under"), ("foran", "bagved"), ("le", "græde"),
        ("vinde", "tabe"), ("komme", "gå"), ("begynde", "slutte"), ("finde", "miste")]


def UNITS(n):
    return {1: _k1, 2: _k2, 3: _k3}[n]()


def _k1():
    return [
        I("L", "bogstaver-og-lyde", "Bogstaver og lyde", "Bogstaver og lyde", "Sammenhængen mellem lyd og bogstav, vokaler og konsonanter.",
          "første lyd i ord, vokaler og konsonanter",
          "Hvert bogstav har en lyd", "Lyt efter den første lyd i ordet. Vokalerne er a, e, i, o, u, y, æ, ø og å.",
          ["Alle ord er lavet af lyde. Hver lyd skrives med et bogstav.", "Sig ordet langsomt og lyt efter den første lyd: s-o-l. Sol begynder med s.",
           "Dansk har ni vokaler: a, e, i, o, u, y, æ, ø og å. De andre bogstaver er konsonanter."],
          [("Hvilken lyd begynder ordet fisk med?", ["Sig ordet langsomt: f-i-s-k.", "Den første lyd er f."], "F"),
           ("Er O en vokal eller en konsonant?", ["Vokalerne er a, e, i, o, u, y, æ, ø og å.", "O er med i listen."], "en vokal")],
          [("Ugle begynder med O.", "Ugle begynder med U."), ("B er en vokal.", "B er en konsonant."), ("Is begynder med lyden s.", "Is begynder med lyden i.")],
          [("Hvor mange vokaler har dansk?", "Ni: a, e, i, o, u, y, æ, ø og å."), ("Hvordan finder jeg den første lyd?", "Sig ordet langsomt, og lyt til, hvad du siger først.")],
          lambda K: S5(K, [("Den første lyd", FIRST, "Hvilken lyd begynder ordet {k} med?", "Hvilket ord begynder med lyden {v}?"),
                           ("Vokaler og konsonanter", VOK, "Hvilket bogstav hører til {g}?", "Hvilket bogstav hører ikke til {g}?"),
                           ("Hvilket bogstav kommer efter?", [(K.F(N.abc_next), 20)])],
                       ["Dansk har 29 bogstaver.", "Æ, Ø og Å er de tre sidste bogstaver.", "Ordet sol begynder med lyden s.", "Et bogstav kan være stort eller lille.", "A er en vokal."],
                       [("Dansk har 26 bogstaver.", "Dansk har 29: de 26 almindelige og æ, ø og å."), ("B er en vokal.", "B er en konsonant."),
                        ("Å er det første bogstav.", "Å er det sidste bogstav."), ("Ordet mus begynder med lyden u.", "Mus begynder med lyden m."),
                        ("Dansk har kun tre vokaler.", "Dansk har ni vokaler.")], "bogstaver")),
        I("L", "alfabetet", "Alfabetet", "Alfabetet", "Alfabetets rækkefølge med æ, ø og å til sidst.", "alfabetisk rækkefølge og bogstaver, der følger efter hinanden",
          "Æ, Ø og Å kommer sidst", "Ord sorteres efter det første bogstav. Er det ens, ser vi på det næste.",
          ["Alfabetet er bogstaverne i fast rækkefølge: a, b, c … x, y, z, æ, ø, å.", "Når vi sorterer ord, ser vi på det første bogstav. Bil kommer før hus, fordi b kommer før h.",
           "Æ, ø og å er de tre sidste bogstaver. Derfor kommer ål efter zebra."],
          [("Hvilket ord kommer først: tog, abe eller mus?", ["Se på det første bogstav: t, a, m.", "A kommer først i alfabetet."], "abe"),
           ("Hvilket bogstav kommer efter M?", ["Sig alfabetet: … k, l, m, n …"], "N")],
          [("Ål kommer før bil.", "Å kommer sidst, så bil kommer før ål."), ("Ø kommer før Z.", "Z kommer før Æ, Ø og Å."), ("K kommer efter L.", "K kommer før L.")],
          [("Hvorfor kommer å sidst?", "Æ, ø og å er sat bag de 26 bogstaver i alfabetet."), ("Hvad gør jeg, når to ord begynder ens?", "Se på det andet bogstav.")],
          lambda K: S5(K, [("Først i alfabetet", [(K.F(N.abc_first, ABC), 20)]), ("Bogstavet efter", [(K.F(N.abc_next), 20)]),
                           ("Sidst i alfabetet", [(K.F(N.abc_last, ABC), 20)])],
                       ["Alfabetet begynder med A.", "Å er det sidste bogstav i alfabetet.", "B kommer efter A.", "Bil kommer før hus i alfabetet.", "Z kommer før Æ."],
                       [("Alfabetet begynder med Å.", "Alfabetet begynder med A og slutter med Å."), ("Ø kommer før Z.", "Z kommer før Æ, Ø og Å."),
                        ("Hus kommer før bil i alfabetet.", "B kommer før h, så bil kommer først."), ("D kommer før C.", "C kommer før D."),
                        ("Æ er det sidste bogstav.", "Å er det sidste bogstav.")], "alfabetet",
                       mix=[(K.F(N.abc_first, ABC), 10), (K.F(N.abc_last, ABC), 10)])),
        I("L", "rim-og-stavelser", "Rim og stavelser", "Rim og stavelser", "Ord, der rimer, og ord delt i stavelser.", "rimord og antal stavelser i ord",
          "Rimord slutter med samme lyd", "Kat rimer på hat. Ba-nan har to stavelser, lige så mange som vokalerne.",
          ["To ord rimer, når slutningen af ordene lyder ens: kat – hat, hus – mus.", "Vi kan klappe ord i stavelser: som-mer-fugl har tre klap.",
           "Hver stavelse har en vokal. Tæl vokalerne, så finder du antallet af stavelser."],
          [("Hvilket ord rimer på hus: bil, mus eller sol?", ["Hus slutter på -us.", "Mus slutter også på -us."], "mus"),
           ("Hvor mange stavelser har elefant?", ["Klap: e-le-fant.", "Tre vokaler: e, e, a."], "3")],
          [("Kat rimer på kop.", "Kat rimer på hat."), ("Banan har tre stavelser.", "Ba-nan har to."), ("Rim skal begynde ens.", "Rim slutter ens.")],
          [("Skal rimord staves ens?", "Nej, de skal lyde ens til sidst."), ("Hvordan tæller jeg stavelser?", "Klap ordet, eller tæl vokalerne.")],
          lambda K: S5(K, [("Find rimordet", [(K.F(N.rhyme, RIM), 20)]), ("Tæl stavelserne", [(K.F(N.count_syll, SYLL), 20)]),
                           ("Hvilket ord rimer?", {k: v[:4] for k, v in RIM.items()}, "Hvilket ord rimer på {g}?", "Hvilket ord rimer ikke på {g}?")],
                       ["Kat og hat rimer.", "Sol har én stavelse.", "Rimord slutter med samme lyd.", "Hver stavelse har en vokal.", "Mus og hus rimer."],
                       [("Kat og kop rimer.", "De slutter ikke ens. Kat rimer på hat."), ("Banan har tre stavelser.", "Ba-nan har to stavelser."),
                        ("Rimord begynder altid med samme lyd.", "Rimord slutter med samme lyd."), ("Bil og bold rimer.", "Bil rimer på pil."),
                        ("Elefant har to stavelser.", "E-le-fant har tre.")], "rim og stavelser")),
        I("F", "stort-begyndelsesbogstav-og-punktum", "Stort begyndelsesbogstav og punktum", "Stort bogstav og punktum",
          "Sætninger, der begynder med stort bogstav og slutter med punktum, spørgsmålstegn eller udråbstegn. Navne med stort begyndelsesbogstav.",
          "stort begyndelsesbogstav, navne og tegn til sidst i sætningen",
          "Stort bogstav først, tegn til sidst", "En sætning begynder med stort bogstav og slutter med punktum, spørgsmålstegn eller udråbstegn.",
          ["En sætning begynder med stort bogstav.", "Navne på personer, dyr, byer og lande skrives med stort begyndelsesbogstav: Ole, Fido, Aarhus, Danmark.",
           "Til sidst kommer punktum (.), spørgsmålstegn (?), når vi spørger, eller udråbstegn (!), når vi råber."],
          [("Hvilken sætning er rigtig: karen bor i vejle. / Karen bor i Vejle.", ["Sætningen begynder med stort bogstav.", "Karen og Vejle er navne."], "Karen bor i Vejle."),
           ("Hvilket tegn passer: Hvor er min taske___", ["Det er et spørgsmål."], "?")],
          [("ole bor i odense.", "Ole bor i Odense."), ("Hvor bor du.", "Hvor bor du?"), ("Jeg har en Hund.", "Jeg har en hund.")],
          [("Hvorfor skriver vi Odense med stort O?", "Fordi Odense er navnet på en by."), ("Hvornår bruger jeg udråbstegn?", "Når nogen råber, bliver glad eller advarer.")],
          lambda K: S5(K, [("Rigtig sætning", [(K.F(cs_pick, CAP, "Hvilken sætning er skrevet rigtigt?"), 20)]),
                           ("Navn eller almindeligt ord?", CAPG, "Hvilket ord hører til {g}?", "Hvilket ord hører ikke til {g}?"),
                           ("Hvilket tegn passer?", [(K.F(N.gap, [("Hvilket tegn passer til sidst: " + q, a, [x for x in ".?!," if x != a], e) for q, a, e in TEGN]), 20)])],
                       ["En sætning begynder med stort bogstav.", "Navne skrives med stort begyndelsesbogstav.", "Et spørgsmål slutter med spørgsmålstegn.", "Danmark skrives med stort D.",
                        "En almindelig sætning slutter med punktum."],
                       [("Hund skrives med stort begyndelsesbogstav.", "Hund er ikke et navn og skrives med lille bogstav."),
                        ("Et spørgsmål slutter med punktum.", "Et spørgsmål slutter med spørgsmålstegn."), ("Aarhus skrives med lille a.", "Aarhus er et navn: stort A."),
                        ("En sætning begynder med lille bogstav.", "En sætning begynder med stort bogstav."), ("Et udråb slutter med komma.", "Et udråb slutter med udråbstegn.")],
                       "skrivning af sætninger")),
    ]


def _k2():
    return [
        I("L", "en-eller-et", "En eller et", "En eller et", "Navneord med en (fælleskøn) og et (intetkøn).", "fælleskøn og intetkøn",
          "En bil, men et hus", "Nogle ord bruger en, andre bruger et. Det må vi lære for hvert ord.",
          ["Navneord er navne på ting, dyr og personer. Foran dem står ofte en eller et.", "Vi siger en bil, en kat og en dreng, men et hus, et æble og et barn.",
           "Prøv at sige ordet højt med en og et, og hør, hvad der er rigtigt. Bestemt form hjælper også: bilen, men huset."],
          [("En eller et: ___ æble", ["Sig: et æble, æblet."], "et"), ("En eller et: ___ kat", ["Sig: en kat, katten."], "en")],
          [("en hus", "Det hedder et hus."), ("et bil", "Det hedder en bil."), ("en barn", "Det hedder et barn.")],
          [("Findes der en regel?", "Ikke helt, men bestemt form hjælper: -en (bilen) eller -et (huset)."), ("Hvad hedder en og et?", "En er fælleskøn, et er intetkøn.")],
          lambda K: S5(K, [("En eller et?", [(K.F(genus), 20)]),
                           ("En-ord og et-ord", {"en-ordene": ["bil", "kat", "hund", "dreng", "stol", "fisk", "ven", "bold", "hest", "pige"],
                                                 "et-ordene": ["hus", "æble", "barn", "bord", "æg", "bjerg", "billede", "skib", "dyr", "træ"]},
                            "Hvilket ord hører til {g}?", "Hvilket ord hører ikke til {g}?"),
                           ("Bestemt form", [(K.F(bestemt, 2), 20)])],
                       ["Det hedder en bil.", "Det hedder et hus.", "Æblet er bestemt form af et æble.", "Hunden er bestemt form af en hund.", "Det hedder et barn."],
                       [("Det hedder et kat.", "Det hedder en kat."), ("Det hedder en æble.", "Det hedder et æble."), ("Det hedder en bord.", "Det hedder et bord."),
                        ("Bilet er bestemt form af en bil.", "Bestemt form er bilen."), ("Det hedder et dreng.", "Det hedder en dreng.")], "en og et")),
        I("L", "ental-og-flertal", "Én og flere – flertal", "Flertal", "Navneord i ental og flertal.", "flertalsformer af almindelige ord",
          "En bil – flere biler", "Mange ord får -er eller -e i flertal. Nogle ord ændrer sig: en mand – flere mænd.",
          ["Ental er én: en bil. Flertal er flere: to biler.", "Mange ord får -er eller -e i flertal: en bil – flere biler, en hund – flere hunde.",
           "Nogle ord er ens: en mus – flere mus. Nogle ord ændrer sig: en fod – fødder, et barn – børn."],
          [("En dreng – flere ___", ["Dreng får -e."], "drenge"), ("En fod – flere ___", ["Fod ændrer sig."], "fødder")],
          [("flere mander", "flere mænd"), ("flere fodder", "flere fødder"), ("flere barner", "flere børn")],
          [("Får alle ord -er?", "Nej. Nogle får -e, nogle er ens (mus – mus), og nogle ændrer sig."), ("Hvad er flertal af barn?", "Et barn – flere børn.")],
          lambda K: S5(K, [("Hvad hedder det i flertal?", [(K.F(plural), 20)]),
                           ("Ental og flertal", [(n[1], n[3]) for n in NOUN if n[1] != n[3]], "Hvad er flertal af {k}?", "Hvilket ord har flertal {v}?"),
                           ("Bestemt form flertal", [(K.F(bestemt, 4), 20)])],
                       ["Flertal af dreng er drenge.", "Flertal af mus er mus.", "Flertal af mand er mænd.", "Flertal betyder flere end én.", "Flertal af barn er børn."],
                       [("Flertal af mand er mander.", "Det hedder mænd."), ("Flertal af fod er foder.", "Det hedder fødder."), ("Flertal af barn er barner.", "Det hedder børn."),
                        ("Ental betyder flere.", "Ental betyder én."), ("Flertal af bog er boger.", "Det hedder bøger.")], "flertal")),
        I("L", "dobbeltkonsonant", "Dobbeltkonsonant", "Dobbeltkonsonant", "Kort vokal med dobbeltkonsonant inde i ordet og lang vokal med én konsonant.", "hvornår vi skriver hoppe, og hvornår vi skriver pude",
          "Kort vokal – ofte dobbeltkonsonant", "Kort vokal giver ofte to ens konsonanter inde i ordet: hoppe, sommer. Lang vokal giver én: pude.",
          ["Sig ordet højt. Er vokalen kort og hurtig, som i hoppe? Så skriver vi ofte to ens konsonanter.", "Er vokalen lang, som i pude og pige, skriver vi kun én konsonant.",
           "Til sidst i ordet skriver vi som regel kun én konsonant, også efter kort vokal: kat, hat, kop. Men det bliver to, når der kommer en endelse: katte, hatte."],
          [("Hope eller hoppe?", ["O’et er kort.", "Kort vokal inde i ordet: to p’er."], "hoppe"), ("Kat eller katt?", ["Til sidst i ordet skriver vi én t."], "kat")],
          [("katt", "kat"), ("hope", "hoppe"), ("pudde", "pude")],
          [("Hvorfor skriver vi kat, men katte?", "Til sidst i ordet står kun én konsonant. Når der kommer en endelse, bliver den dobbelt."), ("Gælder reglen altid?", "Næsten. Nogle ord må vi lære udenad.")],
          lambda K: S5(K, [("Hvilket ord er rigtigt?", [(K.F(N.spell, DOBB, "Hvilket ord er stavet rigtigt?"), 20)]),
                           ("Kort eller lang vokal?", KORTLANG, "Hvilket ord hører til {g}?", "Hvilket ord hører ikke til {g}?"),
                           ("Endelser", [("kat", "katte"), ("hat", "hatte"), ("kop", "kopper"), ("ven", "venner"), ("hund", "hunde"), ("sol", "sole"), ("pige", "piger"),
                                         ("bog", "bøger"), ("by", "byer"), ("nat", "nætter"), ("mus", "mus"), ("tog", "tog")],
                            "Hvad er flertal af {k}?", "Hvilket ord har flertal {v}?")],
                       ["Kat skrives med én t.", "Hoppe har kort vokal.", "Pude har lang vokal.", "Katte skrives med to t’er.", "Mus skrives med én s."],
                       [("Kat skrives med to t’er.", "Til sidst i ordet: kat."), ("Pude skrives med to d’er.", "Lang vokal: pude."), ("Hoppe har lang vokal.", "Hoppe har kort vokal."),
                        ("Sommer skrives somer.", "Det skrives sommer."), ("Katte skrives med én t.", "Med endelse bliver det to: katte.")], "dobbeltkonsonant",
                       mix=[(K.F(N.spell, DOBB, "Hvilket ord er stavet rigtigt?"), 5), (K.G(KORTLANG, "Hvilket ord hører til {g}?", "Hvilket ord hører ikke til {g}?"), 15)])),
        I("L", "modsaetninger", "Modsætninger", "Modsætninger", "Ord, der betyder det modsatte.", "ord med modsat betydning",
          "Stor – lille, varm – kold", "En modsætning betyder det modsatte. Op er modsætningen til ned.",
          ["Modsætninger er ord, der betyder det modsatte af hinanden: stor – lille, dag – nat.", "Det kan være tillægsord (varm – kold), udsagnsord (vinde – tabe) og andre ord (op – ned).",
           "Spørg dig selv: Hvad er det helt modsatte?"],
          [("Hvad er modsætningen til fuld?", ["Det modsatte af fuld er, når der ikke er noget i."], "tom"), ("Hvad er modsætningen til vinde?", ["Den, der ikke vinder, taber."], "tabe")],
          [("varm – hed", "varm – kold (hed betyder næsten det samme)"), ("stor – kæmpe", "stor – lille"), ("glad – munter", "glad – ked af det")],
          [("Er stor og kæmpe modsætninger?", "Nej, de betyder næsten det samme. Modsætningen til stor er lille."), ("Har alle ord en modsætning?", "Nej. Bil og bord har ingen modsætning.")],
          lambda K: S5(K, [("Find modsætningen", MODS, "Hvad er modsætningen til {k}?", "Hvilket ord er modsætningen til {v}?"),
                           ("Den modsatte vej", [(b_, a) for a, b_ in MODS], "Hvad er modsætningen til {k}?", None),
                           ("Ordpar", MODS[:14], "Hvad er det modsatte af {k}?", None)],
                       ["Stor og lille er modsætninger.", "Dag er modsætningen til nat.", "Vinde og tabe er modsætninger.", "Fuld er modsætningen til tom.", "Op og ned er modsætninger."],
                       [("Stor og kæmpe er modsætninger.", "De betyder næsten det samme."), ("Varm er modsætningen til hed.", "Modsætningen til varm er kold."),
                        ("Op og ud er modsætninger.", "Op og ned er modsætninger."), ("Glad og munter er modsætninger.", "De betyder næsten det samme."),
                        ("Først er modsætningen til hurtigt.", "Først er modsætningen til sidst.")], "modsætninger")),
    ]


ORDKL = ["[Katten|s] [sover|v] [på|x] [den|x] [bløde|a] [pude|s].", "[Ole|s] [spiser|v] [et|x] [rødt|a] [æble|s].", "[Den|x] [store|a] [hund|s] [gør|v].",
         "[Mor|s] [læser|v] [en|x] [spændende|a] [bog|s].", "[Børnene|s] [leger|v] [i|x] [den|x] [grønne|a] [park|s].", "[Fuglen|s] [synger|v] [en|x] [fin|a] [sang|s].",
         "[Bedstefar|s] [har|v] [en|x] [gammel|a] [bil|s].", "[Den|x] [lille|a] [mus|s] [løber|v] [hurtigt|x].", "[Pigen|s] [tegner|v] [et|x] [stort|a] [hus|s].",
         "[Vi|x] [bader|v] [i|x] [det|x] [kolde|a] [vand|s].", "[Hesten|s] [spiser|v] [tørt|a] [hø|s].", "[Læreren|s] [skriver|v] [på|x] [den|x] [hvide|a] [tavle|s].",
         "[Solen|s] [skinner|v] [på|x] [den|x] [blå|a] [himmel|s].", "[Drengen|s] [sparker|v] [til|x] [den|x] [røde|a] [bold|s].", "[Katten|s] [drikker|v] [kold|a] [mælk|s].",
         "[Far|s] [bager|v] [et|x] [godt|a] [brød|s].", "[Den|x] [søde|a] [ko|s] [brøler|v].", "[Karen|s] [køber|v] [nye|a] [sko|s]."]
ORDKL_L = {"s": "navneord", "v": "udsagnsord", "a": "tillægsord"}
ORDKLG = {"navneord": ["bil", "hund", "pige", "skole", "æble", "bjerg", "bog", "stol", "ven", "sko"],
          "udsagnsord": ["løbe", "spise", "synge", "læse", "hoppe", "skrive", "sove", "tegne", "danse", "bade"],
          "tillægsord": ["rød", "stor", "glad", "kold", "blød", "hurtig", "sød", "gammel", "fin", "lang"]}
SAMM = [("fodbold", "fod + bold"), ("solbriller", "sol + briller"), ("skoletaske", "skole + taske"), ("tandbørste", "tand + børste"), ("snemand", "sne + mand"),
        ("regnjakke", "regn + jakke"), ("brandbil", "brand + bil"), ("chokoladekage", "chokolade + kage"), ("fiskefrikadelle", "fiske + frikadelle"), ("bogreol", "bog + reol"),
        ("legeplads", "lege + plads"), ("cykelhjelm", "cykel + hjelm"), ("isbjørn", "is + bjørn"), ("blåbær", "blå + bær"), ("sommerferie", "sommer + ferie"),
        ("køleskab", "køle + skab"), ("vandkande", "vand + kande"), ("æblekage", "æble + kage"), ("tegnebog", "tegne + bog"), ("fødselsdagskage", "fødselsdag + kage")]
SAMMG = {"de sammensatte ord": ["fodbold", "snemand", "isbjørn", "skoletaske", "brandbil", "blåbær", "legeplads", "regnjakke", "bogreol", "æblekage"],
         "de enkle ord": ["bold", "kat", "skole", "jakke", "bil", "sol", "kage", "bjørn", "reol", "taske"]}
SAMMBET = [("en isbjørn", "en bjørn, der lever på isen"), ("en snemand", "en figur lavet af sne"), ("en skoletaske", "en taske, vi bruger i skolen"),
           ("en brandbil", "en bil, der bruges, når det brænder"), ("en æblekage", "en kage med æbler"), ("en regnjakke", "en jakke, vi bruger, når det regner"),
           ("en tandbørste", "en børste til tænderne"), ("en bogreol", "en reol til bøger"), ("en cykelhjelm", "en hjelm, vi bruger på cyklen"),
           ("et køleskab", "et skab, der holder maden kold"), ("en legeplads", "en plads, hvor vi leger"), ("et blåbær", "et lille, blåt bær")]
SYN = [("glad", "munter"), ("stor", "kæmpe"), ("hurtig", "rap"), ("lille", "lillebitte"), ("sød", "rar"), ("pæn", "smuk"), ("bange", "skræmt"), ("vred", "sur"),
       ("trist", "ked af det"), ("sjov", "morsom"), ("træt", "udmattet"), ("rolig", "stille"), ("begynde", "starte"), ("slutte", "stoppe"), ("snakke", "tale"),
       ("løbe", "rende"), ("se", "kigge"), ("tænke", "overveje"), ("hus", "bolig"), ("ven", "kammerat"), ("gave", "present"), ("tøj", "klæder"), ("bil", "vogn"), ("sti", "vej")]
EVENTYR = [("Klods-Hans", "den yngste bror, der vinder prinsessen, selvom ingen troede på ham"), ("trolden", "et stort og farligt væsen i nordiske eventyr"),
           ("»Der var engang …«", "en almindelig begyndelse på et eventyr"), ("»Og så levede de lykkeligt til deres dages ende.«", "en almindelig slutning på et eventyr"),
           ("tallet tre", "et tal, vi ofte finder i eventyr, som tre brødre og tre prøver"), ("en fabel", "en kort fortælling, hvor dyr taler, og vi lærer noget"),
           ("moralen", "det, fablen vil lære os"), ("H.C. Andersen", "dansk forfatter, der skrev kunsteventyr som Den grimme ælling"), ("Æsop", "en græsk fortæller, der skrev mange fabler"),
           ("helten", "personen, der kæmper mod det onde og vinder"), ("et folkeeventyr", "et eventyr, der er fortalt mundtligt i mange år"),
           ("et kunsteventyr", "et eventyr, som en bestemt forfatter har skrevet")]
EVG = {"eventyr": ["Den grimme ælling", "Den lille havfrue", "Klods-Hans", "Prinsessen på ærten", "Fyrtøjet", "Kejserens nye klæder", "Den standhaftige tinsoldat",
                   "Snedronningen", "Tommelise", "De vilde svaner", "Svinedrengen"],
       "fabler": ["Ræven og ravnen", "Haren og skildpadden", "Myren og græshoppen", "Ræven og druerne", "Løven og musen", "Drengen, der råbte ulv", "Ulven og lammet",
                  "Bymusen og landmusen", "Frøen og oksen", "Vinden og solen", "Ræven og storken"]}
VERBG = {"nutid": ["hopper", "spiser", "læser", "går", "ser", "synger", "drikker", "skriver", "sover", "leger"],
         "datid": ["hoppede", "spiste", "læste", "gik", "så", "sang", "drak", "skrev", "sov", "legede"]}
TIDS = [("I går ___ jeg fodbold. (spille)", "spillede", ["spiller", "spille", "spillet"], "I går: datid – spillede."),
        ("Nu ___ vi aftensmad. (spise)", "spiser", ["spiste", "spise", "spist"], "Nu: nutid – spiser."),
        ("Sidste år ___ vi i Spanien. (bo)", "boede", ["bor", "bo", "boet"], "Sidste år: datid – boede."),
        ("Hver dag ___ Ole i skole. (gå)", "går", ["gik", "gå", "gået"], "Hver dag: nutid – går."),
        ("I går ___ katten hele dagen. (sove)", "sov", ["sover", "sove", "sovet"], "I går: datid – sov."),
        ("Lige nu ___ fuglen. (synge)", "synger", ["sang", "synge", "sunget"], "Nu: nutid – synger."),
        ("Sidste uge ___ jeg et brev. (skrive)", "skrev", ["skriver", "skrive", "skrevet"], "Sidste uge: datid – skrev."),
        ("Nu ___ Lise en bog. (læse)", "læser", ["læste", "læse", "læst"], "Nu: nutid – læser."),
        ("I går ___ vi saftevand. (drikke)", "drak", ["drikker", "drikke", "drukket"], "I går: datid – drak."),
        ("I dag ___ vi i biografen. (gå)", "går", ["gik", "gå", "gået"], "I dag: nutid – går."),
        ("I går ___ Emil et rådyr. (se)", "så", ["ser", "se", "set"], "I går: datid – så."),
        ("Sidste sommer ___ vi i havet. (svømme)", "svømmede", ["svømmer", "svømme", "svømmet"], "Sidste sommer: datid – svømmede."),
        ("Nu ___ børnene i haven. (lege)", "leger", ["legede", "lege", "leget"], "Nu: nutid – leger."),
        ("I går ___ vi en hule. (bygge)", "byggede", ["bygger", "bygge", "bygget"], "I går: datid – byggede."),
        ("Hver morgen ___ jeg morgenmad. (spise)", "spiser", ["spiste", "spise", "spist"], "Hver morgen: nutid – spiser."),
        ("I går ___ jeg på stranden. (løbe)", "løb", ["løber", "løbe", "løbet"], "I går: datid – løb."),
        ("Nu ___ det. (regne)", "regner", ["regnede", "regne", "regnet"], "Nu: nutid – regner."),
        ("Sidste jul ___ jeg en cykel. (få)", "fik", ["får", "få", "fået"], "Sidste jul: datid – fik."),
        ("I går ___ babyen hele natten. (græde)", "græd", ["græder", "græde", "grædt"], "I går: datid – græd."),
        ("Nu ___ hun på stolen. (sidde)", "sidder", ["sad", "sidde", "siddet"], "Nu: nutid – sidder.")]


def _k3():
    return [
        I("L", "ordklasser", "Ordklasser: navneord, udsagnsord og tillægsord", "Ordklasser", "Ordklasserne navneord, udsagnsord og tillægsord.", "navneord, udsagnsord og tillægsord i sætninger",
          "Ting, gøre-ord og beskrive-ord", "Navneord er navne på ting og personer. Udsagnsord er det, vi gør. Tillægsord beskriver, hvordan noget er.",
          ["Navneord er navne på personer, dyr, ting og steder: Ole, kat, bog, by. Du kan sætte en eller et foran.",
           "Udsagnsord fortæller, hvad nogen gør: løbe, spise, sove. Du kan sætte at foran: at løbe.",
           "Tillægsord beskriver: en rød bil, en stor hund, en glad pige."],
          [("Hvilken ordklasse er sover i: Katten sover?", ["Katten gør noget: sover.", "At sove – det er et udsagnsord."], "udsagnsord"),
           ("Hvilken ordklasse er grøn i: en grøn jakke?", ["Grøn beskriver jakken."], "tillægsord")],
          [("løbe er et navneord", "løbe er et udsagnsord (at løbe)"), ("rød er et udsagnsord", "rød er et tillægsord"), ("bog er et tillægsord", "bog er et navneord (en bog)")],
          [("Hvordan finder jeg et udsagnsord?", "Sæt at foran: at spise. Går det, er det et udsagnsord."), ("Hvordan finder jeg et tillægsord?", "Prøv: en … bil. Rød passer – rød er et tillægsord.")],
          lambda K: S5(K, [("Hvilken ordklasse?", [(K.F(N.mark_name, ORDKL, ORDKL_L, ("stedord",)), 20)]),
                           ("Find ordet", [(K.F(N.mark_find, ORDKL, {"s": "et navneord", "v": "udsagnsordet", "a": "tillægsordet"}), 20)]),
                           ("Ordgrupper", ORDKLG, "Hvilket ord er et {g}?", "Hvilket ord er ikke et {g}?")],
                       ["Bil er et navneord.", "Hoppe er et udsagnsord.", "Glad er et tillægsord.", "Vi kan sætte at foran et udsagnsord.", "Tillægsord beskriver noget."],
                       [("Spise er et navneord.", "Spise er et udsagnsord: at spise."), ("Rød er et udsagnsord.", "Rød er et tillægsord."),
                        ("Skole er et tillægsord.", "Skole er et navneord: en skole."), ("Tillægsord fortæller, hvad nogen gør.", "Det gør udsagnsord. Tillægsord beskriver."),
                        ("Navneord beskriver, hvordan noget er.", "Det gør tillægsord. Navneord er navne på ting.")], "ordklasser")),
        I("L", "nutid-og-datid", "Nutid og datid", "Nutid og datid", "Udsagnsord i nutid og datid.", "udsagnsord i nutid og datid",
          "Nu spiser jeg – i går spiste jeg", "Nutid fortæller om nu. Datid fortæller om det, der er sket. Nogle udsagnsord ændrer sig meget: går – gik.",
          ["Nutid: det sker nu eller ofte. Jeg spiser.", "Datid: det skete før. I går spiste jeg.",
           "Mange udsagnsord får -ede eller -te: hoppede, spiste. Stærke udsagnsord skifter vokal: drikker – drak, synger – sang."],
          [("I går ___ jeg sodavand. (drikke)", ["I går er datid.", "Drikke – drak."], "drak"), ("Hvad er datid af at lege?", ["Lege – legede."], "legede")],
          [("I går spiser jeg morgenmad.", "I går spiste jeg morgenmad."), ("Jeg drikkede mælk.", "Jeg drak mælk."), ("Nu spiste vi.", "Nu spiser vi.")],
          [("Hvordan ved jeg, at det er datid?", "Ord som i går, sidste år og sidste uge viser datid."), ("Hvorfor er nogle udsagnsord mærkelige?", "Det er stærke udsagnsord. Dem må vi lære udenad: gå – gik, se – så.")],
          lambda K: S5(K, [("Datid af udsagnsordet", [(K.F(verbform, (2,)), 20)]), ("Nutid af udsagnsordet", [(K.F(verbform, (1,)), 20)]),
                           ("Nutid eller datid i sætningen", [(K.F(N.gap, TIDS), 20)])],
                       ["Spiste er datid af at spise.", "Går er nutid af at gå.", "Gik er datid af at gå.", "I går viser datid.", "Sang er datid af at synge."],
                       [("Gåede er datid af at gå.", "Datid af at gå er gik."), ("Drikkede er datid af at drikke.", "Det hedder drak."),
                        ("Spiser er datid.", "Spiser er nutid. Datid er spiste."), ("Så er nutid af at se.", "Så er datid. Nutid er ser."),
                        ("I går viser nutid.", "I går viser datid.")], "nutid og datid",
                       mix=[(K.F(verbform, (1, 2)), 10), (K.G(VERBG, "Hvilket udsagnsord står i {g}?", "Hvilket udsagnsord står ikke i {g}?"), 10)])),
        I("L", "sammensatte-ord", "Sammensatte ord", "Sammensatte ord", "Ord, der er sat sammen af to ord, og hvorfor de skrives i ét ord.", "fodbold, snemand og isbjørn",
          "Fod + bold = fodbold", "Et sammensat ord er to ord i ét. Det skrives sammen: fodbold, ikke fod bold.",
          ["Vi kan lave nye ord ved at sætte to ord sammen: fod + bold = fodbold, sne + mand = snemand.",
           "Det sidste ord fortæller, hvad det er. En snemand er en mand (figur), en æblekage er en kage.",
           "Sammensatte ord skrives i ét ord. Skriver vi dem hver for sig, kan betydningen ændre sig."],
          [("Hvilke ord er isbjørn sat sammen af?", ["Is + bjørn."], "is + bjørn"), ("Hvad er en cykelhjelm?", ["Det sidste ord er hjelm."], "en hjelm, vi bruger på cyklen")],
          [("fod bold", "fodbold"), ("sne mand", "snemand"), ("skole taske", "skoletaske")],
          [("Hvorfor skal ordet skrives sammen?", "Fordi det er ét ord med én betydning."), ("Hvilket ord er vigtigst?", "Det sidste ord siger, hvad det er.")],
          lambda K: S5(K, [("Hvilke to ord?", SAMM, "Hvilke to ord er {k} sat sammen af?", "Hvilket ord er sat sammen af {v}?"),
                           ("Sammensat eller ej?", SAMMG, "Hvilket ord hører til {g}?", "Hvilket ord hører ikke til {g}?"),
                           ("Hvad betyder ordet?", SAMMBET, "Hvad er {k}?", "Hvilket ord passer til beskrivelsen: {v}?")],
                       ["Fodbold er et sammensat ord.", "En snemand er en figur af sne.", "Sammensatte ord skrives i ét ord.", "Isbjørn er sat sammen af is og bjørn.",
                        "Det sidste ord fortæller, hvad det er."],
                       [("Fodbold skrives fod bold.", "Det skrives i ét ord: fodbold."), ("Kat er et sammensat ord.", "Kat er kun ét ord."),
                        ("En æblekage er et æble.", "En æblekage er en kage."), ("Det første ord fortæller, hvad det er.", "Det sidste ord fortæller, hvad det er."),
                        ("Skoletaske er sat sammen af skole og jakke.", "Skole + taske.")], "sammensatte ord")),
        I("L", "synonymer", "Synonymer", "Synonymer", "Ord, der betyder omtrent det samme.", "ord, der betyder omtrent det samme",
          "Glad og munter betyder næsten det samme", "Synonymer er ord med næsten samme betydning. De gør teksten mere varieret.",
          ["Synonymer er ord, der betyder omtrent det samme: glad – munter, hurtig – rap.", "Vi bruger synonymer for ikke at skrive det samme ord mange gange.",
           "Pas på: Synonymer er ikke modsætninger. Modsætningen til glad er ked af det."],
          [("Hvad er et synonym til begynde?", ["Begynde betyder at sætte i gang."], "starte"), ("Hvad er et synonym til ven?", ["En ven er en, vi kan lide og er sammen med."], "kammerat")],
          [("glad – ked af det er synonymer", "glad – munter er synonymer"), ("stor – lille er synonymer", "stor – kæmpe er synonymer"), ("tale – tie er synonymer", "tale – snakke")],
          [("Betyder synonymer præcis det samme?", "Næsten, men ikke altid helt ens."), ("Hvorfor bruge synonymer?", "Teksten bliver mere spændende, når vi ikke gentager de samme ord.")],
          lambda K: S5(K, [("Find synonymet", SYN, "Hvilket ord betyder omtrent det samme som {k}?", "Hvilket ord betyder omtrent det samme som {v}?"),
                           ("Synonym eller modsætning?", [("%s – %s" % (a, b_), "synonymer") for a, b_ in SYN[:14]] + [("%s – %s" % (a, b_), "modsætninger") for a, b_ in MODS[:14]],
                            "Hvad slags ordpar er {k}?", None, dict(extra=("sammensatte ord", "rimord"), match=False)),
                           ("Ordpar", SYN[10:], "Hvad er et synonym til {k}?", None)],
                       ["Glad og munter er synonymer.", "Synonymer betyder omtrent det samme.", "Snakke og tale er synonymer.", "Begynde og starte er synonymer.",
                        "Synonymer gør teksten mere varieret."],
                       [("Glad og ked af det er synonymer.", "De er modsætninger."), ("Synonymer betyder det modsatte.", "Synonymer betyder omtrent det samme."),
                        ("Stor og lille er synonymer.", "De er modsætninger."), ("Løbe og sove er synonymer.", "Løbe og rende er synonymer."),
                        ("Ven og fjende er synonymer.", "De er modsætninger. Ven og kammerat er synonymer.")], "synonymer")),
        I("T", "eventyr-og-fabler", "Eventyr og fabler", "Eventyr og fabler", "Kendetegn ved folkeeventyr, H.C. Andersens kunsteventyr og fabler.", "Klods-Hans, H.C. Andersen og fabler med moral",
          "Der var engang …", "Eventyr har trolde, helte og tallet tre. Fabler er korte fortællinger med dyr, der lærer os noget.",
          ["Folkeeventyr er blevet fortalt mundtligt i mange år. De begynder ofte med »Der var engang« og har tallet tre: tre brødre, tre prøver.",
           "H.C. Andersen skrev kunsteventyr som Den grimme ælling og Den lille havfrue. Kunsteventyr har en bestemt forfatter.",
           "En fabel er en kort fortælling, hvor dyr taler og opfører sig som mennesker. Til sidst kommer en moral – en lære."],
          [("Hvem skrev Den grimme ælling?", ["Det er et kunsteventyr."], "H.C. Andersen"),
           ("Hvad lærer vi af Haren og skildpadden?", ["Skildpadden vinder, fordi den aldrig giver op."], "at den, der holder ud, kan vinde")],
          [("Haren og skildpadden er et eventyr af H.C. Andersen.", "Det er en fabel."), ("Eventyr har altid en moral til sidst.", "Det er fabler, der har en moral."),
           ("Klods-Hans er den ældste bror.", "Klods-Hans er den yngste.")],
          [("Hvad er forskellen på eventyr og fabel?", "Fabler er korte, har dyr i hovedrollen og en moral. Eventyr er længere og har trolde, helte og prinsesser."),
           ("Hvad er et kunsteventyr?", "Et eventyr, som en bestemt forfatter har skrevet, fx H.C. Andersen.")],
          lambda K: S5(K, [("Ord fra eventyrene", EVENTYR, "Hvad er {k}?", "Hvad passer til beskrivelsen: {v}?"),
                           ("Eventyr eller fabel?", EVG, "Hvilken fortælling hører til {g}?", "Hvilken fortælling hører ikke til {g}?"),
                           ("Hvilken genre?", [(t, "et eventyr") for t in EVG["eventyr"]] + [(t, "en fabel") for t in EVG["fabler"]], "Hvad slags fortælling er {k}?", None,
                            dict(extra=("en faktatekst", "et digt"), match=False))],
                       ["Klods-Hans er den yngste bror.", "Mange eventyr begynder med »Der var engang«.", "En fabel har en moral.", "Tallet tre er almindeligt i eventyr.",
                        "H.C. Andersen skrev Den grimme ælling."],
                       [("Klods-Hans er den ældste bror.", "Han er den yngste."), ("Fabler har ingen moral.", "Fabler har en moral."),
                        ("Tallet syv er det mest almindelige i eventyr.", "Tallet tre er mest almindeligt."), ("Ræven og ravnen er et eventyr af H.C. Andersen.", "Det er en fabel."),
                        ("Trolde er almindelige i fabler.", "Trolde er almindelige i eventyr.")], "eventyr og fabler")),
    ]
