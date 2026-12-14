# -*- coding: utf-8 -*-
"""Svenska årskurs 1–3."""
from se_sve import I, S5
import se_sve_gen as G
from se_sci import it
from ela_common import item_cs

# ------------------------------------------------------------ data
FORSTA = [("sol", "s"), ("bil", "b"), ("katt", "k"), ("mus", "m"), ("ko", "k"), ("hus", "h"), ("fisk", "f"), ("ägg", "ä"), ("öra", "ö"),
          ("åsna", "å"), ("lampa", "l"), ("nalle", "n"), ("pil", "p"), ("ros", "r"), ("tå", "t"), ("väska", "v"), ("dörr", "d"),
          ("get", "g"), ("is", "i"), ("orm", "o"), ("uggla", "u"), ("apa", "a"), ("ekorre", "e"), ("yxa", "y"), ("jacka", "j")]
SISTA = [("sol", "l"), ("bil", "l"), ("katt", "t"), ("mus", "s"), ("ko", "o"), ("hus", "s"), ("fisk", "k"), ("lampa", "a"), ("ros", "s"),
         ("tå", "å"), ("dörr", "r"), ("get", "t"), ("orm", "m"), ("båt", "t"), ("glass", "s"), ("tröja", "a"), ("stol", "l"), ("hund", "d"),
         ("häst", "t"), ("boll", "l"), ("bok", "k"), ("lök", "k"), ("sko", "o"), ("ram", "m"), ("ben", "n")]
VOKALER = list("aeiouyåäö")
KONS = list("bcdfghjklmnpqrstvwxz")
ORD_SYLL = ["sol", "bil", "katt", "lampa", "tomat", "banan", "cykel", "glass", "elefant", "krokodil", "fjäril", "mus", "apa", "ananas",
            "potatis", "pannkaka", "jordgubbe", "hund", "flicka", "pojke", "telefon", "dator", "regnbåge", "snögubbe"]
RIM = {"-att": ["katt", "hatt", "natt", "skatt", "matt"], "-ål": ["mål", "skål", "bål", "hål", "nål"], "-us": ["mus", "hus", "ljus", "sus", "rus"],
       "-ol": ["sol", "stol", "kjol", "fiol", "pol"], "-ång": ["sång", "gång", "lång", "tång", "trång"], "-and": ["sand", "hand", "land", "band", "strand"],
       "-ök": ["lök", "kök", "sök", "spök", "bök"], "-ät": ["nät", "fät", "rät", "kät", "lät"], "-ik": ["fik", "pik", "kik", "vik", "rik"]}
RIM.pop("-ät")
MENING = [("Jag har en hund.", ["jag har en hund.", "Jag har en hund", "jag har en hund"]),
          ("Mamma bakar bullar.", ["mamma bakar bullar.", "Mamma bakar bullar", "mamma Bakar bullar."]),
          ("Vi bor i Göteborg.", ["Vi bor i göteborg.", "vi bor i Göteborg.", "Vi bor i Göteborg"]),
          ("Lisa och Ali leker.", ["lisa och Ali leker.", "Lisa och ali leker.", "Lisa och Ali leker"]),
          ("Katten sover i soffan.", ["katten sover i soffan.", "Katten sover i soffan", "katten Sover i soffan."]),
          ("Det regnar i dag.", ["det regnar i dag.", "Det regnar i dag", "det Regnar i dag."]),
          ("Min bror heter Elias.", ["Min bror heter elias.", "min bror heter Elias.", "Min bror heter Elias"]),
          ("Vi åker till Malmö.", ["Vi åker till malmö.", "vi åker till Malmö.", "Vi åker till Malmö"]),
          ("Farmor bor i Umeå.", ["Farmor bor i umeå.", "farmor bor i Umeå.", "Farmor bor i Umeå"]),
          ("Ella ritar en häst.", ["ella ritar en häst.", "Ella ritar en häst", "Ella Ritar en häst."]),
          ("Solen skiner.", ["solen skiner.", "Solen skiner", "solen Skiner."]),
          ("Hunden heter Sixten.", ["Hunden heter sixten.", "hunden heter Sixten.", "Hunden heter Sixten"]),
          ("Moa bor i Luleå.", ["Moa bor i luleå.", "moa bor i Luleå.", "Moa bor i Luleå"]), ("Vi badar i sjön.", ["vi badar i sjön.", "Vi badar i sjön", "vi Badar i sjön."]),
          ("Noa har en röd cykel.", ["noa har en röd cykel.", "Noa har en röd cykel", "Noa har en Röd cykel."]), ("Snön faller.", ["snön faller.", "Snön faller", "snön Faller."]),
          ("Alva åker till Visby.", ["Alva åker till visby.", "alva åker till Visby.", "Alva åker till Visby"]), ("Fåglarna sjunger.", ["fåglarna sjunger.", "Fåglarna sjunger", "fåglarna Sjunger."]),
          ("Morfar fiskar i Vättern.", ["Morfar fiskar i vättern.", "morfar fiskar i Vättern.", "Morfar fiskar i Vättern"]), ("Jag gillar pannkakor.", ["jag gillar pannkakor.", "Jag gillar pannkakor", "jag Gillar pannkakor."]),
          ("Ida och Omar spelar kort.", ["ida och Omar spelar kort.", "Ida och omar spelar kort.", "Ida och Omar spelar kort"]), ("Bussen kommer snart.", ["bussen kommer snart.", "Bussen kommer snart", "bussen Kommer snart."]),
          ("Vi firar jul i Kiruna.", ["Vi firar jul i kiruna.", "vi firar jul i Kiruna.", "Vi firar jul i Kiruna"]), ("Tim tappade sin mössa.", ["tim tappade sin mössa.", "Tim tappade sin mössa", "Tim Tappade sin mössa."])]
SKILJE = [("Vad heter du", "?"), ("Jag heter Noa", "."), ("Aj, det gör ont", "!"), ("Var bor du", "?"), ("Vi spelar fotboll", "."), ("Hjälp", "!"),
          ("Hur gammal är du", "?"), ("Katten är svart", "."), ("Vilken fin tröja", "!"), ("När börjar skolan", "?"), ("Jag tycker om glass", "."),
          ("Akta dig", "!"), ("Vem har tagit min penna", "?"), ("Vi äter middag nu", "."), ("Grattis på födelsedagen", "!"), ("Kan du hjälpa mig", "?"),
          ("Vilken dag är det i dag", "?"), ("Min katt heter Smilla", "."), ("Oj, vad stor du har blivit", "!"), ("Vart ska ni åka", "?"), ("Det snöar ute", "."),
          ("Stopp", "!"), ("Har du sett min hund", "?"), ("Jag har två syskon", "."), ("Vad roligt det var", "!"), ("Varför gråter du", "?"), ("Vi har gympa i dag", "."), ("Spring", "!")]

DUBBEL = [("katt", ["kat", "kaatt", "kattt"]), ("hatt", ["hat", "haatt", "hattt"]), ("boll", ["bol", "booll", "bolll"]), ("glass", ["glas", "glaass", "glasss"]),
          ("tomte", ["tommte", "toomte", "tomtte"]), ("hopp", ["hop", "hoopp", "hoppp"]), ("ägg", ["äg", "äägg", "äggg"]), ("sill", ["sil", "siill", "silll"]),
          ("vatten", ["vaten", "vaatten", "vattenn"]), ("pappa", ["papa", "paappa", "pappaa"]), ("mamma", ["mama", "maamma", "mammaa"]),
          ("blomma", ["bloma", "bloomma", "blommma"]), ("klocka", ["kloka", "klokka", "klockka"]), ("docka", ["doka", "dokka", "dockka"]),
          ("sax", ["saxx", "saks", "sakks"]), ("hylla", ["hyla", "hyylla", "hyllla"]), ("fjäll", ["fjäl", "fjääll", "fjälll"]), ("dimma", ["dima", "diimma", "dimmma"]),
          ("stuga", ["stugga", "stuuga", "stugaa"]), ("gata", ["gatta", "gaata", "gataa"]), ("mat", ["matt", "maat", "matte"]), ("sol", ["soll", "sool", "solll"]),
          ("hoppa", ["hopa", "hooppa", "hopppa"]), ("lilla", ["lila", "liilla", "lillla"]), ("tvätta", ["tväta", "tväätta", "tvättta"]), ("skratta", ["skrata", "skraatta", "skrattta"]),
          ("fot", ["fott", "foot", "fotte"]), ("bil", ["bill", "biil", "bille"]), ("tak", ["takk", "taak", "tack"]), ("rosa", ["rossa", "roosa", "rosaa"]),
          ("mössa", ["mösa", "möössa", "mösssa"]), ("kanna", ["kana", "kaanna", "kannna"])]
LANG_KORT = [("katt", "kort vokal"), ("hatt", "kort vokal"), ("boll", "kort vokal"), ("vatten", "kort vokal"), ("sill", "kort vokal"), ("hopp", "kort vokal"),
             ("mat", "lång vokal"), ("sol", "lång vokal"), ("gata", "lång vokal"), ("stuga", "lång vokal"), ("hus", "lång vokal"), ("bil", "lång vokal"),
             ("glass", "kort vokal"), ("ros", "lång vokal"), ("mus", "lång vokal"), ("docka", "kort vokal")]
MOTSATS = [("stor", "liten"), ("varm", "kall"), ("glad", "ledsen"), ("lång", "kort"), ("snabb", "långsam"), ("ljus", "mörk"), ("ny", "gammal"),
           ("tung", "lätt"), ("hög", "låg"), ("full", "tom"), ("öppen", "stängd"), ("upp", "ner"), ("dag", "natt"), ("fram", "bak"),
           ("börja", "sluta"), ("skratta", "gråta"), ("ja", "nej"), ("in", "ut"), ("först", "sist"), ("tjock", "smal")]
SYNONYM = [("glad", "lycklig"), ("stor", "jättestor"), ("snabb", "kvick"), ("ledsen", "sorgsen"), ("prata", "tala"), ("titta", "se"),
           ("springa", "rusa"), ("vacker", "fin"), ("arg", "sur"), ("börja", "starta"), ("sluta", "avsluta"), ("rädd", "skrämd"),
           ("kasta", "slänga"), ("snäll", "vänlig"), ("tyst", "stilla"), ("liten", "pytteliten")]
SAMMANS = [("snö", "gubbe", "snögubbe"), ("sol", "glasögon", "solglasögon"), ("fot", "boll", "fotboll"), ("is", "glass", "isglass"),
           ("tand", "borste", "tandborste"), ("regn", "båge", "regnbåge"), ("skol", "väska", "skolväska"), ("jord", "gubbe", "jordgubbe"),
           ("brand", "bil", "brandbil"), ("sol", "ros", "solros"), ("fjäril", "vinge", "fjärilsvinge"), ("hund", "koja", "hundkoja"),
           ("kyl", "skåp", "kylskåp"), ("leksak", "affär", "leksaksaffär"), ("bok", "hylla", "bokhylla"), ("päron", "träd", "päronträd"),
           ("sko", "snöre", "skosnöre"), ("tänd", "sticka", "tändsticka"), ("snö", "boll", "snöboll"), ("glass", "bil", "glassbil"), ("blå", "bär", "blåbär"),
           ("hand", "boll", "handboll"), ("sjö", "stjärna", "sjöstjärna"), ("tåg", "station", "tågstation"), ("korv", "bröd", "korvbröd"),
           ("vinter", "jacka", "vinterjacka"), ("bad", "kar", "badkar"), ("lek", "plats", "lekplats")]

ORDKL = ["[Katten|s] [sover|v].", "[Den|x] [stora|a] [hunden|s] [skäller|v].", "[Lisa|s] [läser|v] [en|x] [spännande|a] [bok|s].",
         "[Mormor|s] [bakar|v] [goda|a] [bullar|s].", "[Barnen|s] [springer|v] [på|x] [gården|s].", "[Den|x] [lilla|a] [fågeln|s] [sjunger|v].",
         "[Vi|x] [äter|v] [röda|a] [äpplen|s].", "[Pappa|s] [cyklar|v] [till|x] [jobbet|s].", "[En|x] [gul|a] [boll|s] [rullar|v].",
         "[Hästen|s] [äter|v] [färskt|a] [gräs|s].", "[Elias|s] [ritar|v] [ett|x] [fint|a] [hus|s].", "[Den|x] [varma|a] [solen|s] [skiner|v].",
         "[Läraren|s] [skriver|v] [på|x] [tavlan|s].", "[Två|x] [små|a] [möss|s] [gömmer|v] [sig|x].", "[Den|x] [kalla|a] [vinden|s] [blåser|v].",
         "[Ella|s] [simmar|v] [i|x] [sjön|s].", "[Hunden|s] [hittar|v] [ett|x] [gammalt|a] [ben|s].", "[Den|x] [snälla|a] [flickan|s] [hjälper|v] [mig|x]."]
ORDKL_L = {"s": "substantiv", "v": "verb", "a": "adjektiv"}
SAGA = [("Rödluvan", "en flicka möter en varg på väg till mormor"), ("Askungen", "en flicka tappar en sko på slottets bal"),
        ("De tre bockarna Bruse", "tre bockar ska gå över en bro där ett troll bor"), ("Hans och Greta", "två syskon hittar ett pepparkakshus i skogen"),
        ("Guldlock och de tre björnarna", "en flicka äter gröt och sover i björnarnas hus"), ("Den fula ankungen", "en ung fågel som alla retar blir en vacker svan"),
        ("Haren och sköldpaddan", "den långsamma vinner kapplöpningen mot den snabba"), ("Räven och korpen", "en räv lurar en korp att tappa sin ost"),
        ("Pepparkaksgubben", "en pepparkaka springer ifrån alla tills räven lurar den"), ("Snövit", "en prinsessa äter ett förgiftat äpple")]
SAGA_DRAG = {"typiskt för sagor": ["det var en gång", "talande djur", "ett lyckligt slut", "en prins eller prinsessa", "trollkarlar och häxor", "tre bröder eller tre försök"],
             "typiskt för faktatexter": ["rubriker och underrubriker", "sanna uppgifter", "bilder med bildtext", "ord som förklaras", "tabeller och diagram", "en innehållsförteckning"]}
FABEL = [("Haren och sköldpaddan", "Den som är envis kan vinna, även om den är långsam."), ("Räven och korpen", "Lita inte på den som smickrar dig."),
         ("Lejonet och musen", "Även en liten kan hjälpa en stor."), ("Myran och syrsan", "Det lönar sig att förbereda sig i tid."),
         ("Pojken som ropade varg", "Den som ljuger blir inte trodd när den talar sanning."), ("Räven och druvorna", "Det man inte kan få säger man att man inte vill ha."),
        ("Grodan och oxen", "Försök inte vara något du inte är."), ("Vinden och solen", "Vänlighet når längre än våld."),
        ("Stadsmusen och landsmusen", "Ett lugnt liv kan vara bättre än ett rikt men farligt liv."), ("Hunden och skuggan", "Den som vill ha allt kan förlora det den har.")]
VERB13 = [("hoppa", "hoppar", "hoppade"), ("leka", "leker", "lekte"), ("läsa", "läser", "läste"), ("cykla", "cyklar", "cyklade"), ("köpa", "köper", "köpte"),
          ("ringa", "ringer", "ringde"), ("spela", "spelar", "spelade"), ("titta", "tittar", "tittade"), ("bo", "bor", "bodde"), ("skratta", "skrattar", "skrattade"),
          ("simma", "simmar", "simmade"), ("måla", "målar", "målade"), ("tänka", "tänker", "tänkte"), ("hjälpa", "hjälper", "hjälpte")]


def forsta(R):
    w, l = R.choice(FORSTA)
    ws = G.pick4(R, l, [x for x in "abdefghiklmnoprstuvåäö" if x != l])
    return item_cs("Vilket ljud börjar ordet %s med?" % G.b(w), l, ws, "%s börjar med %s." % (w, l))


def sista(R):
    w, l = R.choice(SISTA)
    ws = G.pick4(R, l, [x for x in "abdefghiklmnoprstuvåäö" if x != l and x != w[0]])
    return item_cs("Vilket ljud slutar ordet %s med?" % G.b(w), l, ws, "%s slutar med %s." % (w, l))


def vokal(R):
    a = R.choice(VOKALER)
    ws = R.sample(KONS, 3)
    o = sorted([a] + ws)
    return item_cs("Vilken bokstav är en vokal: %s?" % ", ".join(o), a, ws, "%s är en vokal. Vokalerna är a, e, i, o, u, y, å, ä och ö." % a)


def konsonant(R):
    a = R.choice(KONS)
    ws = R.sample(VOKALER, 3)
    o = sorted([a] + ws)
    return item_cs("Vilken bokstav är en konsonant: %s?" % ", ".join(o), a, ws, "%s är en konsonant. Alla bokstäver som inte är vokaler är konsonanter." % a)


def stor_liten(R):
    c = R.choice("abdefghiklmnoprstuvåäö")
    ws = G.pick4(R, c.upper(), [x.upper() for x in "abdefghiklmnoprstuvåäö" if x != c])
    return item_cs("Vilken är den stora bokstaven till %s?" % G.b(c), c.upper(), ws, "Stora %s ser ut så här: %s." % (c, c.upper()))


def mening(R):
    a, w = R.choice(MENING)
    return item_cs("Vilken mening är rätt skriven?", a, R.sample(w, 3), "En mening börjar med stor bokstav och slutar med punkt. Namn skrivs med stor bokstav.")


def skilje(R):
    s, t = R.choice(SKILJE)
    return item_cs("Vilket tecken ska stå sist? %s ___" % s, t, [x for x in (".", "?", "!", ",") if x != t], "%s%s" % (s, t))


def komp(R):
    a, b, c = R.choice(SAMMANS)
    w = [a + " " + b, b + a, a + "-" + b]
    if c != a + b:
        w = [a + b, a + " " + b, b + a]
    return it("Vilket sammansatt ord bildas av %s och %s?" % (G.b(a), G.b(b)), c, w, "%s + %s = %s." % (a, b, c))


VERB13 = [v[:3] for v in G.VERB if v[0] not in G.STRONG] + [v[:3] for v in G.VERB if v[0] in ("skriva", "springa", "äta", "dricka", "sitta", "gå", "se", "sova", "sjunga")]


def presens(R):
    v = R.choice(VERB13)
    ws = G.pick4(R, v[1], [v[0], v[2], v[0] + "de", v[0] + "t", v[0] + "r" if not v[1].endswith("ar") else v[0][:-1] + "er"])
    if not ws:
        return None
    return it("Vilket ord är nutid (presens) av %s?" % G.b(v[0]), v[1], ws,
              "I dag %s jag. I går %s jag." % (v[1], v[2]))


def preteritum(R):
    v = R.choice(VERB13)
    st = v[0][:-1] if v[0].endswith("a") else v[0]
    w = [x for x in (v[0], v[1], st + "ade", st + "te", st + "de", st + "at") if x != v[2]]
    ws = G.pick4(R, v[2], w)
    return it("Vilket ord är dåtid (preteritum) av %s?" % G.b(v[0]), v[2], ws, "I går %s jag." % v[2]) if ws else None


def saga_mening(R):
    m, l = R.choice(FABEL)
    if R.random() < 0.5:
        other = [x for _, x in FABEL if x != l]
        return it("Vad är sensmoralen (läxan) i fabeln %s?" % G.b(m), l, R.sample(other, 3), "%s: %s" % (m, l))
    other = [x for x, _ in FABEL if x != m]
    return it("Vilken fabel har sensmoralen: %s" % l, m, R.sample(other, 3), "%s: %s" % (m, l))


# ------------------------------------------------------------ units
def g1():
    return [
        I("L", "ljud-och-bokstaver", "Ljud och bokstäver", "Ljud och bokstäver", "Sambandet mellan ljud och bokstav: första och sista ljudet i ett ord.",
          "höra första och sista ljudet i ett ord",
          "Varje bokstav har ett ljud.", "Lyssna noga på början och slutet av ordet.",
          ["Säg ordet långsamt: s-o-l.", "Det första ljudet hör du först, det sista ljudet sist.", "Ljudet är det du hör, bokstaven är det du skriver."],
          [("Vilket ljud börjar sol med?", ["Säg s-o-l långsamt."], "s"), ("Vilket ljud slutar katt med?", ["Säg k-a-tt."], "t")],
          [("Bil börjar med i.", "Bil börjar med b."), ("Ljud och bokstav är samma sak.", "Ljudet hör du, bokstaven skriver du.")],
          [("Hur hör jag det första ljudet?", "Säg ordet långsamt och känn vad munnen gör först."), ("Har alla bokstäver ett ljud?", "Ja, och några ljud skrivs med två bokstäver, som sj och ng.")],
          lambda K: S5(K, [("Första ljudet", [(K.F(forsta), 20)]), ("Sista ljudet", [(K.F(sista), 20)]),
                           ("Stora och små bokstäver", [(K.F(G.abc_next), 10), (K.F(stor_liten), 10)])],
                       ["Sol börjar med s.", "Katt slutar med t.", "Ljudet hör du, bokstaven skriver du.", "Varje ord har ett första ljud."],
                       [("Bil börjar med i.", "Bil börjar med b."), ("Mus slutar med m.", "Mus slutar med s."),
                        ("Alla ord börjar med a.", "Ord kan börja med olika bokstäver."), ("Ljud och bokstav är samma sak.", "Ljudet hör du, bokstaven skriver du.")],
                       "ljud och bokstäver")),
        I("L", "vokaler-och-konsonanter", "Vokaler och konsonanter", "Vokaler", "Vokaler och konsonanter och antalet stavelser i ett ord.",
          "skilja vokaler från konsonanter och räkna stavelser",
          "a e i o u y å ä ö är vokaler.", "Alla andra bokstäver är konsonanter. Varje stavelse har en vokal.",
          ["Det finns nio vokaler: a, e, i, o, u, y, å, ä och ö.", "Alla andra bokstäver är konsonanter.", "Klappa ordet: varje klapp är en stavelse, och i varje stavelse finns en vokal."],
          [("Hur många stavelser har lampa?", ["Klappa: lam-pa."], "2"), ("Är b en vokal?", ["b finns inte bland a e i o u y å ä ö."], "nej, en konsonant")],
          [("y är en konsonant.", "y är en vokal."), ("lampa har tre stavelser.", "lam-pa har två stavelser.")],
          [("Varför är y en vokal?", "På svenska uttalas y som en vokal, som i yxa och by."), ("Hur räknar jag stavelser?", "Klappa ordet eller räkna vokalerna.")],
          lambda K: S5(K, [("Vokal eller konsonant?", [(K.F(vokal), 10), (K.F(konsonant), 10)]), ("Stavelser", [(K.F(G.count_syll, ORD_SYLL), 20)]),
                           ("Sortera bokstäver", {"vokalerna": VOKALER, "konsonanterna": KONS},
                            "Vilken bokstav hör till {g}?", "Vilken bokstav hör inte till {g}?")],
                       ["a är en vokal.", "y är en vokal.", "b är en konsonant.", "Lampa har två stavelser."],
                       [("y är en konsonant.", "y är en vokal."), ("s är en vokal.", "s är en konsonant."), ("Sol har två stavelser.", "Sol har en stavelse."),
                        ("Det finns tre vokaler.", "Det finns nio vokaler.")], "vokaler och konsonanter")),
        I("L", "rim", "Rim och rimord", "Rim", "Ord som rimmar och ramsor.", "hitta ord som rimmar",
          "Ord som slutar likadant rimmar.", "Katt – hatt – natt. Lyssna på slutet av orden.",
          ["Två ord rimmar om de låter likadant på slutet: sol – stol.", "Början kan vara olika, men slutet ska vara likadant.", "Rim finns i ramsor, sånger och dikter."],
          [("Vilket ord rimmar på katt: hatt, hund, bil?", ["Lyssna på slutet: -att."], "hatt")],
          [("Katt rimmar på kanin.", "Katt rimmar på hatt."), ("Sol rimmar på sand.", "Sol rimmar på stol.")],
          [("Måste rimord stavas likadant?", "Nej, de ska låta likadant på slutet."), ("Var hittar jag rim?", "I ramsor, visor och barnböcker.")],
          lambda K: S5(K, [("Vad rimmar?", [(K.F(G.rhyme, RIM), 20)]), ("Rimfamiljer", RIM, "Vilket ord passar i rimfamiljen {g}?", "Vilket ord passar inte i rimfamiljen {g}?"),
                           ("Rim i par", [(K.P([(g[0], g[1]) for g in RIM.values()] + [(g[2], g[3]) for g in RIM.values()], "Vilket ord rimmar på {k}?", None, match=True), 20)])],
                       ["Katt rimmar på hatt.", "Sol rimmar på stol.", "Mus rimmar på hus.", "Rimord låter likadant på slutet."],
                       [("Katt rimmar på kanin.", "Katt rimmar på hatt."), ("Sol rimmar på sand.", "Sol rimmar på stol."),
                        ("Rimord börjar alltid likadant.", "Rimord slutar likadant."), ("Mus rimmar på mål.", "Mus rimmar på hus.")], "rim")),
        I("L", "stor-bokstav-och-punkt", "Stor bokstav och punkt", "Stor bokstav och punkt", "Meningar som börjar med stor bokstav och slutar med punkt, frågetecken eller utropstecken.",
          "skriva meningar med stor bokstav och punkt",
          "Stor bokstav först, punkt sist.", "Namn har stor bokstav. Frågor slutar med frågetecken.",
          ["En mening börjar med stor bokstav: Jag har en hund.", "En mening slutar med punkt. En fråga slutar med frågetecken, och ett utrop med utropstecken.",
           "Namn på personer och platser skrivs alltid med stor bokstav: Lisa, Malmö."],
          [("Vad heter du ___", ["Det är en fråga."], "frågetecken: Vad heter du?"), ("Vilken mening är rätt? jag har en katt. / Jag har en katt.", ["Stor bokstav först."], "Jag har en katt.")],
          [("lisa bor i malmö.", "Lisa bor i Malmö."), ("Vad heter du.", "Vad heter du?")],
          [("Vilka ord skrivs med stor bokstav?", "Det första ordet i meningen och namn på personer, djur och platser."), ("När använder jag utropstecken?", "När någon ropar eller är glad, arg eller förvånad: Hjälp!")],
          lambda K: S5(K, [("Rätt skriven mening", [(K.F(mening), 20)]), ("Punkt, frågetecken eller utropstecken?", [(K.F(skilje), 20)]),
                           ("Stor eller liten bokstav?", {"ord med stor bokstav": ["Lisa", "Malmö", "Sverige", "Elias", "Göteborg", "Sixten", "Umeå"],
                                                         "ord med liten bokstav": ["katt", "bil", "sol", "glass", "skola", "hund", "regn"]},
                            "Vilket ord ska skrivas med stor bokstav?", "Vilket ord ska skrivas med liten bokstav?")],
                       ["En mening börjar med stor bokstav.", "En fråga slutar med frågetecken.", "Namn skrivs med stor bokstav.", "En mening slutar med punkt."],
                       [("En mening slutar med stor bokstav.", "Den börjar med stor bokstav."), ("Namn skrivs med liten bokstav.", "Namn skrivs med stor bokstav."),
                        ("En fråga slutar med punkt.", "En fråga slutar med frågetecken."), ("Katt skrivs med stor bokstav mitt i meningen.", "Katt skrivs med liten bokstav.")],
                       "meningar")),
        I("L", "alfabetet", "Alfabetet", "Alfabetet", "Alfabetets ordning, med å, ä och ö sist.", "kunna alfabetet och sortera ord",
          "a b c … x y z å ä ö", "Det svenska alfabetet har 29 bokstäver. Å, Ä och Ö kommer sist.",
          ["Det svenska alfabetet har 29 bokstäver.", "De tre sista bokstäverna är å, ä och ö.", "När du sorterar ord tittar du på första bokstaven. Är den likadan tittar du på nästa."],
          [("Vilken bokstav kommer efter K?", ["… J K L …"], "L"), ("Vilket ord kommer först: apa, bil, ö?", ["a kommer först."], "apa")],
          [("Å kommer efter A.", "Å kommer efter Z."), ("Alfabetet har 26 bokstäver.", "Det svenska alfabetet har 29 bokstäver.")],
          [("Varför ska jag kunna alfabetet?", "För att hitta ord i en ordbok eller namn i en lista."), ("Vilken ordning har å, ä och ö?", "Först å, sedan ä och sist ö.")],
          lambda K: S5(K, [("Vilken bokstav kommer efter?", [(K.F(G.abc_next), 20)]), ("Vilket ord kommer först?", [(K.F(G.abc_first, ORD_SYLL + ["ört", "ägg", "åsna", "zebra", "vante", "hare", "igelkott", "orm", "uggla", "kanin", "nyckel", "quiz", "xylofon", "lejon"]), 20)]),
                           ("Vilket ord kommer sist?", [(K.F(G.abc_last, ORD_SYLL + ["ört", "ägg", "åsna", "zebra", "vante", "hare", "igelkott", "orm", "uggla", "kanin", "nyckel", "quiz", "xylofon", "lejon"]), 20)])],
                       ["Det svenska alfabetet har 29 bokstäver.", "Ö är den sista bokstaven.", "A är den första bokstaven.", "Å kommer före Ä."],
                       [("Ä är den sista bokstaven.", "Ö är den sista bokstaven."), ("Alfabetet har 26 bokstäver.", "Det svenska alfabetet har 29."),
                        ("Å kommer efter A.", "Å kommer efter Z."), ("B kommer före A.", "A kommer före B.")], "alfabetet",
                       mix=[(K.F(G.abc_next), 6), (K.F(G.abc_first, ORD_SYLL), 7), (K.F(G.abc_last, ORD_SYLL), 7)])),
    ]


def g2():
    return [
        I("G", "en-eller-ett", "En eller ett", "En eller ett", "Substantivens genus: en-ord och ett-ord.", "veta om ett substantiv är ett en-ord eller ett-ord",
          "En katt, ett hus.", "Prova: en eller ett? Det som låter rätt är rätt.",
          ["Substantiv är antingen en-ord (en katt) eller ett-ord (ett hus).", "Prova att säga ordet med en och med ett.", "En-ord får -en i bestämd form (katten), ett-ord får -et (huset)."],
          [("___ äpple", ["Ett äpple, äpplet."], "ett"), ("___ bil", ["En bil, bilen."], "en")],
          [("en hus", "ett hus (ett-ord)"), ("ett bok", "en bok (en-ord)")],
          [("Finns det en regel?", "Nej, men de flesta ord är en-ord. Lär dig ett-orden."), ("Hur testar jag?", "Säg den bestämda formen: huset (ett), katten (en).")],
          lambda K: S5(K, [("En eller ett?", [(K.F(G.genus), 20)]),
                           ("En-ord och ett-ord", {"en-orden": ["katt", "bil", "bok", "stol", "flicka", "pojke", "fisk", "lampa"],
                                                  "ett-orden": ["hus", "äpple", "barn", "bord", "träd", "kök", "öga", "fönster"]},
                            "Vilket ord hör till {g}?", "Vilket ord hör inte till {g}?"),
                           ("Bestämd form", [(K.F(G.bestamd, 2), 20)])],
                       ["Det heter en katt.", "Det heter ett hus.", "Huset är bestämd form av ett hus.", "De flesta substantiv är en-ord."],
                       [("Det heter en äpple.", "Det heter ett äpple."), ("Det heter ett bok.", "Det heter en bok."),
                        ("Katten är obestämd form.", "Katten är bestämd form."), ("Alla ord är ett-ord.", "De flesta ord är en-ord.")], "en och ett")),
        I("G", "plural", "Ett och flera – plural", "Plural", "Substantiv i singular och plural.", "böja substantiv i plural",
          "En katt – flera katter.", "Plural får ofta -ar, -er, -or eller -n. Några ord är oregelbundna: en mus – flera möss.",
          ["Singular betyder en, plural betyder flera.", "Många ord får -ar (bilar), -er (katter), -or (flickor) eller -n (äpplen).",
           "Några ord ändras inte: ett hus – flera hus. Några ändrar vokal: en fot – flera fötter."],
          [("En bil – flera ___", ["-ar"], "bilar"), ("En mus – flera ___", ["Oregelbundet."], "möss")],
          [("musar", "möss"), ("husar", "hus")],
          [("Hur vet jag vilken ändelse?", "Lyssna och läs mycket. En-ord på -a får ofta -or: flicka – flickor."), ("Vilka ord ändras inte?", "Många ett-ord som slutar på konsonant: hus, barn, bord, träd.")],
          lambda K: S5(K, [("Vad heter det i plural?", [(K.F(G.plural), 20)]),
                           ("Singular och plural", [(r[1], r[3]) for r in G.NOUN], "Vad heter flera av {k}?", "Vilket ord är singular av {v}?"),
                           ("Ändras eller inte?", {"ord som är likadana i plural": ["hus", "barn", "bord", "träd", "kök", "fönster", "lärare"],
                                                  "ord som ändras i plural": ["katt", "bil", "flicka", "mus", "fot", "bok", "stol"]},
                            "Vilket ord hör till {g}?", "Vilket ord hör inte till {g}?")],
                       ["En mus – flera möss.", "Ett hus – flera hus.", "En flicka – flera flickor.", "Plural betyder flera."],
                       [("En mus – flera musar.", "En mus – flera möss."), ("Ett hus – flera husar.", "Ett hus – flera hus."),
                        ("Singular betyder flera.", "Singular betyder en."), ("En fot – flera fotar.", "En fot – flera fötter.")], "plural")),
        I("L", "dubbelteckning", "Dubbelteckning", "Dubbelteckning", "Kort och lång vokal och dubbla konsonanter.", "veta när en konsonant ska dubbleras",
          "Kort vokal: dubbel konsonant.", "Katt har kort a och två t. Mat har långt a och ett t.",
          ["Efter en kort vokal skriver man ofta två konsonanter: katt, boll, glass.", "Efter en lång vokal skriver man en konsonant: mat, sol, gata.",
           "Lyssna: är vokalen kort eller lång?"],
          [("kat eller katt?", ["Kort a."], "katt"), ("matt eller mat (det man äter)?", ["Långt a."], "mat")],
          [("bol", "boll"), ("glas (glass att äta)", "glass")],
          [("Vad är skillnaden mellan glas och glass?", "Glas (långt a) dricker man ur. Glass (kort a) äter man."), ("Finns det undantag?", "Ja, m dubbleras inte i slutet av ord: dam, rum, hem.")],
          lambda K: S5(K, [("Rätt stavat?", [(K.F(G.spell, DUBBEL), 20)]), ("Kort eller lång vokal?", {"kort vokal": [w for w, k in LANG_KORT if k == "kort vokal"], "lång vokal": [w for w, k in LANG_KORT if k == "lång vokal"]},
                            "Vilket ord har {g}?", "Vilket ord har inte {g}?"),
                           ("Ett eller två?", {"dubbel konsonant": ["katt", "boll", "glass", "vatten", "pappa", "blomma", "hylla", "dimma"],
                                              "bara en konsonant efter vokalen": ["mat", "sol", "gata", "stuga", "hus", "bil", "ros", "mus"]},
                            "Vilket ord har {g}?", "Vilket ord har inte {g}?")],
                       ["Katt har kort vokal.", "Mat har lång vokal.", "Efter kort vokal blir det ofta dubbel konsonant.", "Boll stavas med två l."],
                       [("Katt stavas kat.", "Katt stavas med två t."), ("Sol har kort vokal.", "Sol har lång vokal."),
                        ("Mat stavas matt.", "Mat stavas med ett t."), ("Efter lång vokal blir det alltid två konsonanter.", "Efter lång vokal blir det oftast en konsonant.")],
                       "dubbelteckning")),
        I("G", "motsatsord-och-synonymer", "Motsatsord och synonymer", "Motsatsord", "Ord med motsatt betydelse och ord med samma betydelse.",
          "hitta motsatsord och synonymer",
          "Motsatsord: stor – liten.", "Synonymer betyder nästan samma sak: glad – lycklig.",
          ["Ett motsatsord betyder det motsatta: varm – kall.", "En synonym betyder nästan samma sak: prata – tala.", "Synonymer gör texter roligare att läsa."],
          [("Vad är motsatsen till full?", ["Motsatt betydelse."], "tom"), ("Vilken synonym passar till snäll?", ["Samma betydelse."], "vänlig")],
          [("Motsatsen till varm är het.", "Motsatsen till varm är kall."), ("Glad och ledsen är synonymer.", "Glad och ledsen är motsatsord.")],
          [("Varför använda synonymer?", "Så att du inte skriver samma ord hela tiden."), ("Har alla ord ett motsatsord?", "Nej, till exempel bord har inget motsatsord.")],
          lambda K: S5(K, [("Motsatsord", MOTSATS, "Vad är motsatsen till {k}?", "Vad är motsatsen till {v}?"),
                           ("Synonymer", SYNONYM, "Vilket ord betyder nästan samma sak som {k}?", "Vilket ord betyder nästan samma sak som {v}?"),
                           ("Motsats eller synonym?", {"par med motsatsord": ["stor – liten", "varm – kall", "upp – ner", "dag – natt", "full – tom", "först – sist"],
                                                      "par med synonymer": ["glad – lycklig", "prata – tala", "arg – sur", "snäll – vänlig", "kasta – slänga", "börja – starta"]},
                            "Vilket par hör till {g}?", "Vilket par hör inte till {g}?")],
                       ["Motsatsen till stor är liten.", "Prata och tala är synonymer.", "Glad och ledsen är motsatsord.", "Synonymer betyder nästan samma sak."],
                       [("Motsatsen till varm är het.", "Motsatsen till varm är kall."), ("Glad och ledsen är synonymer.", "De är motsatsord."),
                        ("Upp och ner är synonymer.", "De är motsatsord."), ("Synonymer betyder motsatt sak.", "Synonymer betyder nästan samma sak.")], "ord")),
        I("G", "sammansatta-ord", "Sammansatta ord", "Sammansatta ord", "Ord som byggs av två ord.", "bilda och dela sammansatta ord",
          "Snö + gubbe = snögubbe.", "Det sista ordet säger vad det är: en snögubbe är en gubbe.",
          ["Ett sammansatt ord är byggt av två ord: tand + borste = tandborste.", "Det sista ordet är huvudordet: en tandborste är en borste.",
           "Sammansatta ord skrivs ihop, inte isär."],
          [("fot + boll =", ["Skriv ihop."], "fotboll"), ("Vad är en bokhylla?", ["Sista ordet: hylla."], "en hylla för böcker")],
          [("fot boll", "fotboll"), ("snö gubbe", "snögubbe")],
          [("Varför skriver man ihop?", "Isär kan det betyda något annat: en brun hårig kille, en brunhårig kille."), ("Kan man sätta ihop tre ord?", "Ja: fotbollsplan = fot + boll + plan.")],
          lambda K: S5(K, [("Bygg ordet", [(K.F(komp), 20)]), ("Dela ordet", [(a + b if a + b == c else c, b) for a, b, c in SAMMANS], "Vad är huvudordet (sista delen) i {k}?", None, dict(match=False)),
                           ("Ihop eller isär?", [(K.F(G.spell, [(c, [a + " " + b, b + a, a + "-" + b]) for a, b, c in SAMMANS if c == a + b], "Vilket är rätt skrivet?"), 20)])],
                       ["Snögubbe är ett sammansatt ord.", "Sammansatta ord skrivs ihop.", "I tandborste är borste huvudordet.", "Fot och boll blir fotboll."],
                       [("Sammansatta ord skrivs isär.", "De skrivs ihop."), ("I tandborste är tand huvudordet.", "Borste är huvudordet."),
                        ("Fotboll är två ord.", "Fotboll är ett sammansatt ord."), ("Snö gubbe är rätt.", "Det heter snögubbe.")], "sammansatta ord")),
    ]


def g3():
    return [
        I("G", "ordklasser", "Ordklasser: substantiv, verb och adjektiv", "Ordklasser", "Ordklasserna substantiv, verb och adjektiv.",
          "känna igen substantiv, verb och adjektiv",
          "Substantiv: saker. Verb: händelser. Adjektiv: hur något är.", "Katten (substantiv) sover (verb). Den är svart (adjektiv).",
          ["Substantiv är namn på saker, djur och personer. Du kan sätta en eller ett framför: en katt.", "Verb är det man gör: springa, läser, sov.",
           "Adjektiv beskriver hur något är: stor, röd, glad."],
          [("Den stora hunden skäller. Vilket ord är ett adjektiv?", ["Hur är hunden?"], "stora"), ("Vilket ord är ett verb?", ["Vad gör hunden?"], "skäller")],
          [("Springa är ett substantiv.", "Springa är ett verb."), ("Röd är ett verb.", "Röd är ett adjektiv.")],
          [("Hur testar jag ett substantiv?", "Sätt en eller ett framför: en bok."), ("Hur testar jag ett verb?", "Sätt jag framför: jag läser.")],
          lambda K: S5(K, [("Vilken ordklass?", [(K.F(G.mark_name, ORDKL, ORDKL_L, ("pronomen", "preposition", "räkneord")), 20)]),
                           ("Sortera orden", {"substantiv": ["katt", "bok", "skola", "Lisa", "äpple", "cykel", "hund"], "verb": ["springa", "läser", "sov", "skriver", "äta", "hoppar", "sjunger"],
                                              "adjektiv": ["stor", "röd", "glad", "snabb", "kall", "mjuk", "vacker"]},
                            "Vilket ord är ett {g}?", "Vilket ord är inte ett {g}?"),
                           ("Hitta ordet", [(K.F(G.mark_find, ORDKL, ORDKL_L, {"a": "adjektivet", "v": "verbet"}), 20)])],
                       ["Katt är ett substantiv.", "Springa är ett verb.", "Röd är ett adjektiv.", "Adjektiv beskriver hur något är."],
                       [("Springa är ett substantiv.", "Springa är ett verb."), ("Röd är ett verb.", "Röd är ett adjektiv."),
                        ("Bok är ett adjektiv.", "Bok är ett substantiv."), ("Verb beskriver hur något är.", "Verb säger vad någon gör.")], "ordklasser")),
        I("G", "presens-och-preteritum", "Nutid och dåtid", "Nutid och dåtid", "Verb i presens (nutid) och preteritum (dåtid).", "böja verb i nutid och dåtid",
          "I dag hoppar jag. I går hoppade jag.", "Presens är nu, preteritum är förut.",
          ["Presens (nutid) säger vad som händer nu: jag läser.", "Preteritum (dåtid) säger vad som hände förut: jag läste.",
           "Många verb får -de eller -te i dåtid: hoppade, köpte."],
          [("I går ___ jag fotboll. (spela)", ["I går = dåtid."], "spelade"), ("Nu ___ hon en bok. (läsa)", ["Nu = nutid."], "läser")],
          [("I går spelar jag.", "I går spelade jag."), ("Nu läste jag.", "Nu läser jag.")],
          [("Vilka ord visar tiden?", "I dag och nu visar nutid. I går och förra veckan visar dåtid."), ("Får alla verb -de?", "Nej, några byter vokal: skriva – skrev.")],
          lambda K: S5(K, [("Nutid", [(K.F(presens), 20)]), ("Dåtid", [(K.F(preteritum), 20)]),
                           ("Nu eller förut?", {"nutid": ["läser", "hoppar", "springer", "äter", "tittar", "bor", "ringer"],
                                                "dåtid": ["läste", "hoppade", "sprang", "åt", "tittade", "bodde", "ringde"]},
                            "Vilket verb står i {g}?", "Vilket verb står inte i {g}?")],
                       ["Läser är nutid.", "Läste är dåtid.", "I går visar dåtid.", "Hoppade är dåtid av hoppa."],
                       [("Läste är nutid.", "Läste är dåtid."), ("I går visar nutid.", "I går visar dåtid."),
                        ("Hoppar är dåtid.", "Hoppar är nutid."), ("Alla verb får -de i dåtid.", "Några verb byter vokal.")], "nutid och dåtid")),
        I("L", "skiljetecken", "Skiljetecken", "Skiljetecken", "Punkt, frågetecken, utropstecken och kommatecken i uppräkningar.",
          "använda skiljetecken rätt",
          "Punkt, frågetecken, utropstecken.", "Komma mellan ord i en uppräkning, men inte före och.",
          ["Punkt sätter du efter en vanlig mening.", "Frågetecken sätter du efter en fråga. Utropstecken efter ett utrop.",
           "Kommatecken sätter du mellan saker i en uppräkning: äpplen, päron och bananer."],
          [("Vi köpte mjölk ___ bröd och ost.", ["Uppräkning."], "kommatecken: Vi köpte mjölk, bröd och ost."), ("Vill du leka ___", ["Det är en fråga."], "frågetecken: Vill du leka?")],
          [("Vill du leka.", "Vill du leka?"), ("äpplen, päron, och bananer", "äpplen, päron och bananer")],
          [("Komma före och?", "Nej, i en vanlig uppräkning sätter du inte komma före och."), ("Hur många utropstecken?", "Ett räcker!")],
          lambda K: S5(K, [("Vilket tecken?", [(K.F(skilje), 20)]), ("Rätt skriven mening", [(K.F(mening), 13), (K.F(G.gap, [
                               ("Jag har en katt ___ en hund och en fisk.", ",", [".", "?", "!"], "Komma mellan saker i en uppräkning."),
                               ("Vi åt glass ___ kakor och frukt.", ",", [".", "?", "!"], "Komma i uppräkningen."),
                               ("Hon spelar fotboll ___ hockey och tennis.", ",", [".", "?", "!"], "Komma i uppräkningen."),
                               ("Ta med penna ___ sudd och linjal.", ",", [".", "?", "!"], "Komma i uppräkningen."),
                               ("Mormor har höns ___ grisar och kor.", ",", [".", "?", "!"], "Komma i uppräkningen."),
                               ("I påsen fanns bröd ___ ost och mjölk.", ",", [".", "?", "!"], "Komma i uppräkningen."),
                               ("Vi såg älgar ___ rådjur och harar.", ",", [".", "?", "!"], "Komma i uppräkningen."),
                               ("Rött ___ gult och blått är färger.", ",", [".", "?", "!"], "Komma i uppräkningen."),
                               ("Han kan simma ___ cykla och åka skidor.", ",", [".", "?", "!"], "Komma i uppräkningen."),
                               ("Vi har bullar ___ saft och kakor.", ",", [".", "?", "!"], "Komma i uppräkningen."),
                               ("På bordet låg en sax ___ ett lim och papper.", ",", [".", "?", "!"], "Komma i uppräkningen."),
                               ("Vi besökte Lund ___ Ystad och Kalmar.", ",", [".", "?", "!"], "Komma i uppräkningen.")]), 7)]),
                           ("Tecknens namn", [("”.”", "punkt"), ("”?”", "frågetecken"), ("”!”", "utropstecken"), ("”,”", "kommatecken"), ("”:”", "kolon"), ("”-”", "bindestreck")],
                            "Vad heter tecknet {k}?", "Hur ser ett {v} ut?")],
                       ["En fråga slutar med frågetecken.", "Ett utrop slutar med utropstecken.", "Komma står mellan saker i en uppräkning.", "En vanlig mening slutar med punkt."],
                       [("En fråga slutar med punkt.", "En fråga slutar med frågetecken."), ("Före och ska det alltid stå komma.", "I en uppräkning står inget komma före och."),
                        ("Utropstecken sätts efter frågor.", "Efter frågor står frågetecken."), ("En mening slutar med komma.", "Den slutar med punkt.")], "skiljetecken")),
        I("T", "sagor-och-fabler", "Sagor och fabler", "Sagor och fabler", "Typiska drag i sagor och fabler och sensmoralen i fabler.",
          "känna igen sagor och fabler och hitta sensmoralen",
          "Det var en gång …", "Sagor har ofta talande djur och lyckligt slut. En fabel har en sensmoral.",
          ["En saga börjar ofta med Det var en gång och slutar lyckligt.", "I sagor finns troll, häxor, prinsar och talande djur. Ofta händer saker tre gånger.",
           "En fabel är en kort berättelse med djur som lär ut något. Läxan kallas sensmoral."],
          [("Vad är sensmoralen i Haren och sköldpaddan?", ["Sköldpaddan vinner."], "Den som är envis kan vinna, även om den är långsam.")],
          [("En fabel har ingen sensmoral.", "En fabel har alltid en sensmoral."), ("Sagor är sanna.", "Sagor är påhittade.")],
          [("Vad är skillnaden mellan saga och fabel?", "En fabel är kort och har en tydlig sensmoral, ofta med djur."), ("Varför händer saker tre gånger?", "Det gör sagan spännande och lätt att komma ihåg.")],
          lambda K: S5(K, [("Vilken saga?", SAGA, "Vad handlar {k} om?", "Vilken saga handlar om: {v}?"), ("Sensmoral", [(K.F(saga_mening), 20)]),
                           ("Saga eller faktatext?", SAGA_DRAG, "Vad är {g}?", "Vad är inte {g}?")],
                       ["Många sagor börjar med Det var en gång.", "En fabel har en sensmoral.", "I sagor kan djur prata.", "Sagor slutar ofta lyckligt."],
                       [("En fabel har ingen sensmoral.", "En fabel har en sensmoral."), ("Sagor är sanna berättelser.", "Sagor är påhittade."),
                        ("En faktatext börjar med Det var en gång.", "Det gör sagor."), ("I fabler finns aldrig djur.", "I fabler finns ofta djur.")], "sagor och fabler")),
        I("K", "faktatexter", "Faktatexter", "Faktatexter", "Faktatexters drag: rubriker, bilder med bildtext och innehållsförteckning.",
          "läsa och förstå faktatexter",
          "En faktatext berättar om något som är sant.", "Rubriker, bilder och register hjälper dig att hitta.",
          ["En faktatext berättar sanna saker, till exempel om djur eller planeter.", "Rubriken säger vad texten handlar om. Bilder har bildtexter.",
           "I innehållsförteckningen och registret hittar du rätt sida."],
          [("Var hittar du vilken sida kapitlet om hästar börjar på?", ["Först i boken."], "i innehållsförteckningen")],
          [("En faktatext är påhittad.", "En faktatext är sann."), ("Bildtexten är bokens titel.", "Bildtexten förklarar bilden.")],
          [("Hur läser jag en faktatext?", "Titta på rubriker och bilder först. Läs sedan och leta efter svar på dina frågor."), ("Kan jag lita på allt?", "Kolla vem som har skrivit texten och när.")],
          lambda K: S5(K, [("Delar i en faktatext", [("rubrik", "talar om vad texten handlar om"), ("bildtext", "förklarar vad bilden visar"),
                                                       ("innehållsförteckning", "visar vilken sida varje kapitel börjar på"), ("register", "en lista med ord längst bak i boken"),
                                                       ("ordlista", "förklarar svåra ord"), ("stycke", "en del av texten om en sak"), ("diagram", "visar siffror som en bild")],
                            "Vad gör en {k}?", "Vad heter det som {v}?"),
                           ("Saga eller faktatext?", SAGA_DRAG, "Vad är {g}?", "Vad är inte {g}?"),
                           ("Sant om djur", {"sanna fakta": ["En spindel har åtta ben.", "Valen är ett däggdjur.", "Igelkotten sover på vintern.", "Bin gör honung.", "Grodor lägger ägg i vatten.", "Älgen äter blad och kvistar."],
                                             "påhittat": ["Älgen kan flyga.", "Katter talar svenska.", "Fiskar bor i träd.", "Hästen har sex ben.", "Ugglan bakar bröd.", "Grisar kan läsa."]},
                            "Vilken mening hör till {g}?", "Vilken mening hör inte till {g}?")],
                       ["En faktatext är sann.", "Rubriken säger vad texten handlar om.", "Bildtexten förklarar bilden.", "Registret finns längst bak i boken."],
                       [("En faktatext är påhittad.", "Den är sann."), ("Innehållsförteckningen finns längst bak.", "Den finns oftast först."),
                        ("Bildtexten är en saga.", "Bildtexten förklarar bilden."), ("Faktatexter har aldrig rubriker.", "De har ofta rubriker.")], "faktatexter")),
    ]


def UNITS(grade):
    return {"arskurs-1": g1, "arskurs-2": g2, "arskurs-3": g3}[grade]()
