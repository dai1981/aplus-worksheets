# -*- coding: utf-8 -*-
"""Nederlands groep 3–5."""
from nl_ned import I, S5
import nl_ned_gen as G
from nl_sci import it
from ela_common import item_cs

# ------------------------------------------------------------ woordenlijsten
KORT = ["maan", "boom", "vis", "kat", "roos", "pen", "bal", "huis", "deur", "muis", "bed", "kip", "zon", "boek", "jas", "taart", "fiets",
        "hond", "pop", "trein", "raam", "neus", "voet", "hand", "bos", "duif", "wolk", "paard", "koe", "melk", "brood", "tent", "lamp", "wiel",
        "sok", "riem", "geit", "tak", "vuur", "kaas", "jurk", "mus", "pet", "lip"]
SYLL = ["ba-naan", "ap-pel", "ta-fel", "ka-ter", "pa-pier", "ko-nijn", "o-li-fant", "ka-bou-ter", "ku-sen", "me-loen", "lo-pen", "fiet-sen",
        "va-ken", "zo-mer", "win-ter", "school-tas", "boom-hut", "re-gen-boog", "po-ni", "bloe-men", "keu-ken", "sla-pen", "dok-ter",
        "ver-jaar-dag", "kro-ko-dil", "spin-ne-web", "to-maat", "bak-ker", "ra-ket", "pin-da", "zand-bak", "e-mmer"]
SYLL = [w for w in SYLL if w != "e-mmer"] + ["em-mer", "vlin-der", "kik-ker", "ze-bra", "pa-ra-plu", "ka-mer", "lam-pen", "rui-ter", "ap-pel-taart",
        "boe-ken", "tij-ger", "pin-guïn", "zon-ne-bloem", "va-kan-tie", "ver-haal", "ge-schenk", "sui-ker", "kof-fie", "ca-de-au", "ba-by",
        "pi-ra-ten-schip", "ba-de-pak", "kas-teel", "ka-ra-mel", "ri-vier", "ko-ning", "ko-nin-gin", "pan-nen-koek", "tan-den-bor-stel",
        "spin", "maan", "brood", "boot", "taart", "school", "trein", "fiets", "hond"]
RIJM = [["maan", "baan", "staan", "gaan", "zaan"], ["huis", "muis", "kruis", "thuis", "luis"], ["boom", "room", "stroom", "droom"],
        ["kat", "nat", "pad", "vat", "rat"], ["pen", "ren", "ben", "hen", "men"], ["bal", "val", "stal", "kwal", "hal"],
        ["vis", "mis", "lis", "fris"], ["boek", "doek", "hoek", "zoek", "koek"], ["zon", "bon", "ton", "won"], ["bed", "pet", "net", "zet"],
        ["hand", "zand", "land", "strand", "band"], ["koe", "moe", "doe", "toe"], ["muts", "puts"], ["neus", "reus", "keus"],
        ["taart", "kaart", "paard", "staart", "zwaard"], ["deur", "kleur", "geur", "scheur"], ["kip", "slip", "schip", "tip"]]
RIJM = [g for g in RIJM if len(g) >= 3]
DE = ["tafel", "stoel", "kat", "hond", "fiets", "boom", "deur", "lamp", "juf", "jas", "zon", "maan", "bal", "pen", "school", "trein", "auto",
      "bloem", "vogel", "muis", "appel", "banaan", "koe", "tas", "trui", "beker"]
HET = ["huis", "boek", "paard", "raam", "bed", "konijn", "schaap", "kind", "meisje", "brood", "water", "ei", "bord", "glas", "hek", "potlood",
       "varken", "dak", "touw", "spel", "schrift", "lied", "vuur", "feest"]
ZINNEN = ["Ik heb een hond", "De zon schijnt", "Wij gaan naar school", "Mijn kat is zwart", "Opa leest de krant", "Het regent buiten",
          "Lisa speelt met de bal", "De bus is te laat", "Ik eet een appel", "Daan heeft een fiets", "De juf leest voor", "We spelen in het park",
          "Mijn zus zingt een lied", "Het paard rent in de wei", "De vogel zit in de boom", "Papa kookt het eten",
          "De bakker bakt brood", "Wij hebben een tuin", "De baby slaapt", "Mama drinkt koffie", "Het is mooi weer", "Sam bouwt een hut",
          "De koe staat in de wei", "Ik lees een boek", "Noor heeft een rode jas", "De vis zwemt in de sloot", "Wij eten pannenkoeken",
          "Mijn opa woont in Gouda", "De trein rijdt snel", "Het konijn eet een wortel"]
VRAAG = ["Waar woon jij", "Hoe oud ben jij", "Heb jij een huisdier", "Wat eet je graag", "Wie is jouw juf", "Ga je mee naar buiten",
         "Waar is mijn tas", "Hoe laat is het", "Ben je moe", "Wil je een koekje", "Mag ik meespelen", "Wat is jouw lievelingskleur",
         "Wanneer is het pauze", "Heb je mijn pen gezien", "Waarom huil je", "Kun jij goed zwemmen", "Hoeveel broers heb je", "Welke dag is het vandaag",
         "Zullen we naar het park gaan", "Wie heeft dit getekend"]
UITROEP = ["Pas op", "Wat een mooie tekening", "Help", "Hoera, we hebben vakantie", "Kom snel hier", "Au, dat doet pijn", "Stop", "Wat lekker",
           "Ga weg", "Wat een grote hond", "Gefeliciteerd", "Wees stil", "Wat ben jij snel", "Kijk uit"]


def zin_ok(R):
    s = R.choice(ZINNEN)
    good = s + "."
    low = s[0].lower() + s[1:]
    bad = [low + ".", s, s + "?", low]
    ws = G.pick4(R, good, bad)
    return item_cs("Welke zin is goed geschreven?", good, ws, "Een zin begint met een hoofdletter en eindigt met een punt: %s" % good)


def leesteken(R):
    k = R.random()
    if k < 0.45:
        s, a, why = R.choice(ZINNEN), ".", "Deze zin vertelt iets. Dan zet je een punt."
    elif k < 0.8:
        s, a, why = R.choice(VRAAG), "?", "Deze zin vraagt iets. Dan zet je een vraagteken."
    else:
        s, a, why = R.choice(UITROEP), "!", "Deze zin roept iets of geeft een bevel. Dan zet je een uitroepteken."
    return it("Welk leesteken hoort aan het eind? %s ___" % s, a, [x for x in (".", "?", "!", ",") if x != a], why)


def lidwoord(R):
    if R.random() < 0.5:
        w, a = R.choice(DE), "de"
        o = R.sample(HET, 2)
        bad = ["het " + w, "de " + o[0], "de " + o[1]]
    else:
        w, a = R.choice(HET), "het"
        o = R.sample(DE, 2)
        bad = ["de " + w, "het " + o[0], "het " + o[1]]
    good = a + " " + w
    return it("Welke is goed?", good, bad, "Je zegt: %s." % good)


ABC = ["appel", "boek", "citroen", "dak", "eend", "fiets", "geit", "huis", "ijs", "jas", "kat", "lamp", "muis", "neus", "oor", "pen", "quiz",
       "roos", "sok", "tafel", "uil", "vis", "wolk", "zon", "bal", "beer", "bloem", "boom", "kaas", "kip", "koe", "kast", "mama", "maan",
       "melk", "mus", "pop", "paard", "pet", "pijl", "taart", "tent", "trui", "tas"]

MEERV = [("kat", "katten", ["kats", "katen", "kattes"]), ("boom", "bomen", ["boomen", "booms", "bommen"]), ("auto", "auto’s", ["autos", "autoos", "auto’es"]),
         ("bal", "ballen", ["bals", "balen", "balles"]), ("huis", "huizen", ["huisen", "huizes", "huis’en"]), ("tafel", "tafels", ["tafelen", "tafels’", "tafeln"]),
         ("vogel", "vogels", ["vogelen", "vogles", "vogelz"]), ("brief", "brieven", ["briefen", "briefs", "brieve"]), ("kind", "kinderen", ["kinden", "kinds", "kindere"]),
         ("ei", "eieren", ["eien", "eis", "eiers"]), ("koe", "koeien", ["koes", "koeen", "koeën"]), ("baby", "baby’s", ["babys", "babies", "babyen"]),
         ("pen", "pennen", ["pens", "penen", "pennes"]), ("raam", "ramen", ["raamen", "raams", "rammen"]), ("vis", "vissen", ["visen", "viss", "vises"]),
         ("muis", "muizen", ["muisen", "muizes", "muis"]), ("lamp", "lampen", ["lamps", "lampe", "lampjes"]), ("oma", "oma’s", ["omas", "omaas", "omaën"]),
         ("schip", "schepen", ["schippen", "schips", "schipen"]), ("stad", "steden", ["stadden", "stads", "staden"]), ("paard", "paarden", ["paards", "paarde", "paarten"]),
         ("weg", "wegen", ["weggen", "wegs", "weggen’s"]), ("slot", "sloten", ["slotten", "slots", "slootten"]), ("gat", "gaten", ["gatten", "gats", "gaaten"]),
         ("dak", "daken", ["dakken", "daks", "daaken"]), ("hand", "handen", ["hands", "hande", "handden"]), ("taart", "taarten", ["taarts", "taartten", "taarte"]),
         ("deur", "deuren", ["deurs", "deure", "deurren"]), ("tomaat", "tomaten", ["tomaaten", "tomaats", "tomatten"]), ("radio", "radio’s", ["radios", "radioos", "radiootjes"]),
         ("menu", "menu’s", ["menus", "menuus", "menuen"]), ("kast", "kasten", ["kasts", "kastten", "kaste"]), ("neus", "neuzen", ["neusen", "neuses", "neus’en"]),
         ("duif", "duiven", ["duifen", "duifs", "duiffen"]), ("bad", "baden", ["badden", "bads", "baaden"]), ("wolf", "wolven", ["wolfen", "wolfs", "wolve"])]
VERKL = [("huis", "huisje", ["huistje", "huizje", "huisetje"]), ("boom", "boompje", ["boomtje", "boomje", "boometje"]), ("bal", "balletje", ["baltje", "balje", "ballletje"]),
         ("auto", "autootje", ["autotje", "autoje", "auto’tje"]), ("kip", "kippetje", ["kipje", "kiptje", "kipetje"]), ("ring", "ringetje", ["ringje", "ringtje", "rinkje"]),
         ("koning", "koninkje", ["koningje", "koningetje", "koningtje"]), ("raam", "raampje", ["raamtje", "raamje", "rammetje"]), ("stoel", "stoeltje", ["stoelje", "stoeletje", "stoelpje"]),
         ("kat", "katje", ["kattje", "katetje", "kattetje"]), ("pop", "popje", ["poppetje", "poptje", "popetje"]), ("vis", "visje", ["vistje", "vissetje", "viskje"]),
         ("bloem", "bloemetje", ["bloemje", "bloemtje", "bloempje"]), ("deur", "deurtje", ["deurje", "deuretje", "deurpje"]), ("zon", "zonnetje", ["zontje", "zonje", "zonetje"]),
         ("glas", "glaasje", ["glasje", "glastje", "glazetje"]), ("pad", "paadje", ["padje", "pattje", "padetje"]), ("tafel", "tafeltje", ["tafelje", "tafeletje", "tafelpje"]),
         ("oma", "omaatje", ["omatje", "omaje", "oma’tje"]), ("bed", "bedje", ["bedtje", "beddetje", "betje"]), ("boek", "boekje", ["boektje", "boeketje", "boekpje"]),
         ("hand", "handje", ["handtje", "handetje", "hantje"]), ("paraplu", "parapluutje", ["paraplutje", "parapluje", "paraplu’tje"]), ("vlag", "vlaggetje", ["vlagje", "vlagtje", "vlachje"]),
         ("weg", "weggetje", ["wegje", "wegtje", "wechje"]), ("hart", "hartje", ["harttje", "hartetje", "hardje"]), ("muur", "muurtje", ["muurje", "muuretje", "murtje"]),
         ("arm", "armpje", ["armje", "armtje", "armetje"]), ("baan", "baantje", ["baanje", "baanetje", "baantjes"]), ("lamp", "lampje", ["lamptje", "lampetje", "lammetje"]),
         ("bos", "bosje", ["bostje", "bossetje", "boskje"])]
EIJ = [("tr___n", "ei", "trein"), ("g___t", "ei", "geit"), ("kl___n", "ei", "klein"), ("pl___n", "ei", "plein"), ("m___sje", "ei", "meisje"),
       ("z___l", "ei", "zeil"), ("b___tel", "ei", "beitel"), ("w___nig", "ei", "weinig"), ("r___ger", "ei", "reiger"), ("v___lig", "ei", "veilig"),
       ("kl___", "ei", "klei"), ("pr___", "ei", "prei"), ("sch___ding", "ei", "scheiding"), ("t___d", "ij", "tijd"), ("p___l", "ij", "pijl"),
       ("l___n", "ij", "lijn"), ("w___n", "ij", "wijn"), ("v___f", "ij", "vijf"), ("str___ken", "ij", "strijken"), ("sch___f", "ij", "schijf"),
       ("schr___ven", "ij", "schrijven"), ("r___p", "ij", "rijp"), ("pr___s", "ij", "prijs"), ("st___gen", "ij", "stijgen"), ("kr___t", "ij", "krijt"),
       ("d___k", "ij", "dijk"), ("sp___ker", "ij", "spijker"), ("v___and", "ij", "vijand"), ("gl___den", "ij", "glijden"), ("sl___m", "ij", "slijm"),
       ("t___ger", "ij", "tijger"), ("ger___d", "ei", "gereid")]
EIJ = [x for x in EIJ if x[2] != "gereid"]
AUOU = [("bl___w", "auw", "blauw"), ("k___d", "ou", "koud"), ("h___t", "ou", "hout"), ("p___w", "auw", "pauw"), ("z___t", "ou", "zout"), ("g___d", "ou", "goud"),
        ("s___s", "au", "saus"), ("p___ze", "au", "pauze"), ("v___w", "rouw", ""), ("tr___wen", "ou", "trouwen"), ("aug___", "", ""), ("sch___wburg", "ou", "schouwburg"),
        ("k___wgom", "au", "kauwgom"), ("v___wen", "ou", "vouwen"), ("ou___", "", "")]
AUOU = [(a, b, c) for a, b, c in AUOU if c and b in ("au", "ou", "auw", "ouw")] + [
        ("v___dt", "ou", ""), ("w___d", "ou", "woud"), ("st___t", "ou", "stout"), ("f___t", "ou", "fout"), ("h___den", "ou", "houden"), ("sch___der", "ou", "schouder"),
        ("ch___ffeur", "au", "chauffeur"), ("r___w", "ouw", ""), ("v___w", "rouw", ""), ("d___w", "auw", ""), ("g___w", "auw", "gauw"), ("n___w", "auw", "nauw"),
        ("m___w", "ouw", "mouw"), ("j___w", "ouw", "jouw"), ("tr___w", "ouw", "trouw"), ("b___wen", "ouw", "bouwen"), ("s___na", "au", "sauna"), ("t___w", "ouw", "touw"),
        ("kl___wen", "auw", "klauwen"), ("l___w", "auw", "lauw"), ("b___t", "ou", "bout"), ("p___wen", "auw", "pauwen")]
AUOU = [(a, (b[:-1] if b.endswith("w") and a.split("___")[1].startswith("w") else b), c) for a, b, c in AUOU if c and c != "gauw"]
AUOU = [x for x in AUOU if x[0].replace("___", x[1]) == x[2]]


def eij(R):
    pat, a, w = R.choice(EIJ)
    q = "Wat hoort op de puntjes? %s" % G.b(pat)
    return it(q, a, [x for x in ("ei", "ij", "ie", "ui") if x != a], "Je schrijft %s met %s." % (w, a))


def auou(R):
    pat, a, w = R.choice(AUOU)
    opts = {"au": ["ou", "aw", "oa"], "ou": ["au", "ow", "oe"], "auw": ["ouw", "au", "aw"], "ouw": ["auw", "ou", "ow"]}[a]
    return it("Wat hoort op de puntjes? %s" % G.b(pat), a, opts, "Je schrijft %s met %s." % (w, a))


def eij_spell(R):
    pat, a, w = R.choice(EIJ)
    other = "ij" if a == "ei" else "ei"
    bad = [pat.replace("___", other), pat.replace("___", "ie"), pat.replace("___", "ai")]
    return it("Welk woord is goed geschreven?", w if pat.replace("___", a) == w else pat.replace("___", a), bad, "Goed: %s." % pat.replace("___", a))


TEGEN = [("groot", "klein"), ("warm", "koud"), ("snel", "langzaam"), ("hoog", "laag"), ("dik", "dun"), ("licht", "donker"), ("nat", "droog"),
         ("blij", "verdrietig"), ("vol", "leeg"), ("oud", "jong"), ("lang", "kort"), ("open", "dicht"), ("zwaar", "licht"), ("vroeg", "laat"),
         ("veel", "weinig"), ("schoon", "vies"), ("zacht", "hard"), ("boven", "onder"), ("binnen", "buiten"), ("aan", "uit"), ("dag", "nacht"),
         ("winnen", "verliezen"), ("geven", "nemen"), ("komen", "gaan"), ("lachen", "huilen"), ("vragen", "antwoorden"), ("duur", "goedkoop"),
         ("rijk", "arm"), ("sterk", "zwak"), ("ziek", "gezond")]
SYNO = [("blij", "vrolijk"), ("snel", "vlug"), ("groot", "reusachtig"), ("mooi", "prachtig"), ("bang", "angstig"), ("praten", "kletsen"),
        ("lopen", "wandelen"), ("kijken", "zien"), ("boos", "kwaad"), ("klein", "piepklein"), ("eten", "smullen"), ("rennen", "hollen"),
        ("stil", "rustig"), ("moe", "vermoeid"), ("dapper", "moedig"), ("slim", "knap"), ("gek", "raar"), ("vies", "smerig"),
        ("beginnen", "starten"), ("stoppen", "ophouden"), ("pakken", "grijpen"), ("auto", "wagen"), ("fiets", "rijwiel"), ("dokter", "arts")]

# woordsoorten: lw = lidwoord, zn = zelfstandig naamwoord, ww = werkwoord, bn = bijvoeglijk naamwoord
WS = ["[De|lw] [kleine|bn] [hond|zn] [blaft|ww].", "[Het|lw] [rode|bn] [huis|zn] [staat|ww] op de hoek.", "[Een|lw] [grote|bn] [vogel|zn] [vliegt|ww] over de stad.",
      "[De|lw] [juf|zn] [leest|ww] een [mooi|bn] [verhaal|zn].", "[Mijn|vnw] [zus|zn] [eet|ww] een [zure|bn] [appel|zn].", "[Opa|zn] [drinkt|ww] [hete|bn] [thee|zn].",
      "[De|lw] [kinderen|zn] [spelen|ww] in het [groene|bn] [park|zn].", "[Een|lw] [witte|bn] [kat|zn] [slaapt|ww] op de [zachte|bn] [bank|zn].",
      "[Het|lw] [kleine|bn] [meisje|zn] [zingt|ww] een [vrolijk|bn] [lied|zn].", "[De|lw] [boer|zn] [melkt|ww] de [bruine|bn] [koe|zn].",
      "[Papa|zn] [koopt|ww] [vers|bn] [brood|zn].", "[De|lw] [snelle|bn] [trein|zn] [rijdt|ww] naar [Utrecht|zn].",
      "[Een|lw] [oude|bn] [man|zn] [wandelt|ww] met zijn [trouwe|bn] [hond|zn].", "[De|lw] [natte|bn] [jas|zn] [hangt|ww] aan de [kapstok|zn].",
      "[Lisa|zn] [tekent|ww] een [paars|bn] [paard|zn].", "[Het|lw] [warme|bn] [water|zn] [stroomt|ww] in het [bad|zn].",
      "[Twee|tw] [dikke|bn] [eenden|zn] [zwemmen|ww] in de [vijver|zn].", "[De|lw] [nieuwe|bn] [fiets|zn] [glimt|ww] in de [zon|zn].",
      "[Een|lw] [klein|bn] [konijn|zn] [knabbelt|ww] aan een [oranje|bn] [wortel|zn].", "[De|lw] [luie|bn] [kater|zn] [ligt|ww] in de [tuin|zn].",
      "[De|lw] [stoere|bn] [brandweerman|zn] [blust|ww] het [felle|bn] [vuur|zn].", "[Een|lw] [blije|bn] [jongen|zn] [rent|ww] over het [strand|zn].",
      "[De|lw] [lieve|bn] [oma|zn] [breit|ww] een [warme|bn] [sjaal|zn].", "[Het|lw] [gele|bn] [kuiken|zn] [piept|ww] zacht.",
      "[Mijn|vnw] [vader|zn] [repareert|ww] de [kapotte|bn] [fiets|zn].", "[De|lw] [hongerige|bn] [beer|zn] [zoekt|ww] [zoete|bn] [honing|zn].",
      "[Een|lw] [grijze|bn] [olifant|zn] [spuit|ww] [koud|bn] [water|zn].", "[De|lw] [vrolijke|bn] [clown|zn] [maakt|ww] [grappige|bn] [grapjes|zn].",
      "[Het|lw] [lange|bn] [touw|zn] [hangt|ww] aan de [boom|zn].", "[Noor|zn] [plukt|ww] [mooie|bn] [bloemen|zn].",
      "[De|lw] [slimme|bn] [vos|zn] [sluipt|ww] door het [bos|zn].", "[Een|lw] [koude|bn] [wind|zn] [waait|ww] door de [straat|zn].",
      "[De|lw] [kleine|bn] [baby|zn] [huilt|ww] in de [wieg|zn].", "[Sam|zn] [draagt|ww] een [blauwe|bn] [pet|zn].",
      "[Het|lw] [bruine|bn] [paard|zn] [springt|ww] over het [hek|zn].", "[De|lw] [drukke|bn] [winkel|zn] [sluit|ww] om zes uur."]
WSL = {"lw": "lidwoord", "zn": "zelfstandig naamwoord", "ww": "werkwoord", "bn": "bijvoeglijk naamwoord"}

# persoonsvorm en onderwerp
PVOW = ["[Mijn broer|ow] [fietst|pv] elke dag naar school.", "[De hond|ow] [blaft|pv] naar de postbode.", "Morgen [gaan|pv] [wij|ow] naar het strand.",
        "[Lisa en Daan|ow] [spelen|pv] in de zandbak.", "In de zomer [eten|pv] [we|ow] vaak ijs.", "[De juf|ow] [heeft|pv] een nieuwe tas gekocht.",
        "[Ik|ow] [lees|pv] graag stripboeken.", "Gisteren [regende|pv] [het|ow] de hele dag.", "[Opa en oma|ow] [komen|pv] zondag op bezoek.",
        "[Het vliegtuig|ow] [landt|pv] om drie uur.", "Na school [speel|pv] [ik|ow] voetbal.", "[Jij|ow] [mag|pv] als eerste.",
        "[De kinderen|ow] [zingen|pv] een lied voor de juf.", "Waarom [huilt|pv] [de baby|ow]?", "[Mijn moeder|ow] [werkt|pv] in het ziekenhuis.",
        "Elke ochtend [poetst|pv] [Sam|ow] zijn tanden.", "[De zon|ow] [schijnt|pv] fel.", "Vanavond [kijken|pv] [wij|ow] een film.",
        "[Het konijn|ow] [eet|pv] een wortel.", "Waar [woon|pv] [jij|ow]?", "[De bakker|ow] [bakt|pv] verse broodjes.",
        "Op woensdag [gaat|pv] [Noor|ow] naar zwemles.", "[Mijn vrienden|ow] [waren|pv] gisteren op het feest.", "[De trein|ow] [vertrekt|pv] over vijf minuten.",
        "[De kat|ow] [ligt|pv] op de vensterbank.", "Na het eten [spelen|pv] [de kinderen|ow] buiten.", "[Ons huis|ow] [heeft|pv] een grote tuin.",
        "Vandaag [is|pv] [mijn zusje|ow] jarig.", "[De vogels|ow] [fluiten|pv] in de bomen.", "Wanneer [begint|pv] [de film|ow]?",
        "[Papa|ow] [bakt|pv] pannenkoeken.", "In het bos [wonen|pv] [veel dieren|ow].", "[De bus|ow] [stopt|pv] bij de school.",
        "Zaterdag [voetbalt|pv] [Daan|ow] tegen zijn vrienden.", "[Wij|ow] [gaan|pv] op vakantie naar Frankrijk.", "Daarna [gingen|pv] [zij|ow] naar huis."]

OPEN = [("boom", "bomen", ["boomen", "bommen", "booms"]), ("maan", "manen", ["maanen", "mannen", "maans"]), ("raam", "ramen", ["raamen", "rammen", "raams"]),
        ("been", "benen", ["beenen", "bennen", "beens"]), ("muur", "muren", ["muuren", "murren", "muurs"]), ("bal", "ballen", ["balen", "baalen", "bals"]),
        ("kat", "katten", ["katen", "kaaten", "kats"]), ("pop", "poppen", ["popen", "poopen", "pops"]), ("bus", "bussen", ["busen", "buusen", "buss"]),
        ("pen", "pennen", ["penen", "peenen", "pens"]), ("vuur", "vuren", ["vuuren", "vurren", "vuurs"]), ("boot", "boten", ["booten", "botten", "boots"]),
        ("haan", "hanen", ["haanen", "hannen", "haans"]), ("schaap", "schapen", ["schaapen", "schappen", "schaaps"]), ("bed", "bedden", ["beden", "beeden", "beds"]),
        ("zak", "zakken", ["zaken", "zaaken", "zaks"]), ("rok", "rokken", ["roken", "rooken", "roks"]), ("mes", "messen", ["mesen", "meesen", "mess"]),
        ("kool", "kolen", ["koolen", "kollen", "kools"]), ("noot", "noten", ["nooten", "notten", "noots"]), ("buur", "buren", ["buuren", "burren", "buurs"]),
        ("straat", "straten", ["straaten", "stratten", "straats"]), ("pet", "petten", ["peten", "peeten", "pets"]), ("kip", "kippen", ["kipen", "kiepen", "kips"]),
        ("stoep", "stoepen", ["stoeppen", "stoeps", "stoepe"]), ("brug", "bruggen", ["brugen", "bruugen", "brugs"]), ("vlag", "vlaggen", ["vlagen", "vlaagen", "vlags"]),
        ("spel", "spellen", ["spelen", "speelen", "spels"])]
SAMEN = [("voetbal", "voet + bal"), ("schooltas", "school + tas"), ("boomhut", "boom + hut"), ("zandkasteel", "zand + kasteel"), ("tandenborstel", "tanden + borstel"),
         ("fietsbel", "fiets + bel"), ("regenjas", "regen + jas"), ("sneeuwpop", "sneeuw + pop"), ("kerstboom", "kerst + boom"), ("zonnebril", "zonne + bril"),
         ("vliegtuig", "vlieg + tuig"), ("appeltaart", "appel + taart"), ("huiswerk", "huis + werk"), ("speeltuin", "speel + tuin"), ("brandweer", "brand + weer"),
         ("verjaardagsfeest", "verjaardag + feest"), ("kinderboek", "kinder + boek"), ("hondenhok", "honden + hok"), ("ijsbeer", "ijs + beer"), ("zeehond", "zee + hond"),
         ("pannenkoek", "pannen + koek"), ("waterfles", "water + fles"), ("bloempot", "bloem + pot"), ("vuilnisbak", "vuilnis + bak")]
SAMEN_B = [("een tas voor school", "schooltas"), ("een jas tegen de regen", "regenjas"), ("een pop van sneeuw", "sneeuwpop"), ("een taart met appels", "appeltaart"),
           ("een hut in een boom", "boomhut"), ("een kasteel van zand", "zandkasteel"), ("een bel op een fiets", "fietsbel"), ("een fles voor water", "waterfles"),
           ("een hok voor een hond", "hondenhok"), ("een pot voor een bloem", "bloempot"), ("een boek voor kinderen", "kinderboek"), ("een bril tegen de zon", "zonnebril")]


def g3():
    return [
        I("S", "klanken-en-letters", "Klanken en letters", "Klanken en letters",
          "Klanken in woorden horen en de juiste letter erbij kiezen; de eerste en de laatste klank van een woord herkennen.",
          "de eerste en de laatste letter van een woord vinden",
          "Zeg het woord langzaam.", "De eerste klank hoor je het best als je het woord langzaam zegt: m-aa-n.",
          ["Zeg het woord heel langzaam. Hak het in klanken: m – aa – n.", "De eerste klank is de beginletter. De laatste klank is de eindletter.",
           "Let op: aan het eind hoor je een d als een t. Zeg het meervoud: hond – honden. Dan hoor je de d."],
          [("Met welke letter begint <b>maan</b>?", ["Zeg: m – aa – n.", "Je hoort eerst m."], "m"),
           ("Met welke letter eindigt <b>hond</b>?", ["Zeg honden.", "Dan hoor je een d."], "d")],
          [("hont", "hond: zeg honden, dan hoor je de d."), ("Alleen naar het plaatje kijken.", "Zeg het woord hardop en luister goed.")],
          [("Wat is een klank?", "Een klank is wat je hoort. Een letter is wat je schrijft. Soms maken twee letters samen één klank, zoals aa in maan."),
           ("Waarom schrijf je hond met een d?", "Aan het eind klinkt een d als een t. Maak het woord langer: honden. Dan hoor je de d.")],
          lambda K: S5(K, [("Beginletter", [(K.F(G.first_letter, KORT), 20)]), ("Eindletter", [(K.F(G.last_letter, KORT), 20)]),
                           ("Het alfabet", [(K.F(G.abc_next), 20)])],
                       ["Elk woord begint met een klank.", "Aa in maan is één klank met twee letters.", "Je hoort de eerste klank het best als je langzaam praat.",
                        "Een d aan het eind klinkt als een t."],
                       [("Een letter en een klank zijn altijd precies hetzelfde.", "Twee letters kunnen samen één klank zijn, zoals oo of ui."),
                        ("Hond schrijf je met een t aan het eind.", "Je schrijft hond met een d: honden."), ("Je kunt klanken niet horen.", "Je hoort klanken als je het woord zegt."),
                        ("Het alfabet begint met de z.", "Het alfabet begint met de a.")], "klanken en letters")),
        I("S", "klankgroepen", "Klankgroepen klappen", "Klankgroepen",
          "Woorden in klankgroepen (lettergrepen) verdelen door te klappen; klankgroepen tellen.",
          "klankgroepen in een woord tellen en een woord in klankgroepen verdelen",
          "Klap bij elke klankgroep.", "Ba-naan heeft twee klankgroepen, o-li-fant heeft er drie.",
          ["Zeg het woord en klap bij elk stukje: ba – naan.", "In elke klankgroep zit een klinker, zoals a, e, i, o, u, aa, oo of ui.",
           "Een kort woord zoals vis of maan heeft één klankgroep."],
          [("Hoeveel klankgroepen heeft <b>olifant</b>?", ["o – li – fant", "Drie keer klappen."], "3"),
           ("Hoe verdeel je <b>appel</b>?", ["ap – pel"], "ap-pel")],
          [("a-ppel", "ap-pel: de twee p’s komen in verschillende klankgroepen."), ("Maan heeft twee klankgroepen.", "Maan heeft één klankgroep.")],
          [("Wat is een klankgroep?", "Een stukje van een woord dat je in één keer zegt, bijvoorbeeld ta en fel in tafel."),
           ("Hoe weet ik hoeveel klankgroepen er zijn?", "Klap bij het zeggen van het woord. Tel hoe vaak je klapt.")],
          lambda K: S5(K, [("Klankgroepen tellen", [(K.F(G.count_syll, SYLL), 20)]), ("Woorden verdelen", [(K.F(G.split_syll, SYLL), 20)]),
                           ("Klappen en tellen", [(K.F(G.count_syll, SYLL), 12), (K.F(G.split_syll, SYLL), 8)])],
                       ["In elke klankgroep zit een klinker.", "Vis heeft één klankgroep.", "Tafel heeft twee klankgroepen: ta-fel.", "Je kunt klankgroepen klappen."],
                       [("Olifant heeft twee klankgroepen.", "O-li-fant heeft er drie."), ("Een klankgroep heeft nooit een klinker.", "Elke klankgroep heeft een klinker."),
                        ("Appel verdeel je als a-ppel.", "Je verdeelt appel als ap-pel."), ("Lange woorden hebben altijd één klankgroep.", "Lange woorden hebben vaak meer klankgroepen.")],
                       "klankgroepen")),
        I("W", "rijmen", "Rijmwoorden", "Rijmen",
          "Rijmwoorden herkennen en bedenken; spelen met klanken en taal.",
          "woorden vinden die op elkaar rijmen",
          "Rijmwoorden klinken aan het eind hetzelfde.", "Maan rijmt op baan, huis rijmt op muis.",
          ["Twee woorden rijmen als het einde hetzelfde klinkt: maan – baan.", "Zeg beide woorden hardop. Luister naar het laatste stukje.",
           "Rijm vind je vaak in liedjes en versjes."],
          [("Wat rijmt op <b>huis</b>?", ["huis – muis", "Allebei -uis."], "muis"),
           ("Welk woord rijmt niet: kat, nat, rat, pen?", ["kat, nat, rat eindigen op -at."], "pen")],
          [("Huis en hoed rijmen, want ze beginnen hetzelfde.", "Rijm gaat over het einde van het woord."), ("Boom rijmt op bal.", "Boom rijmt op droom.")],
          [("Wat is rijm?", "Woorden rijmen als ze aan het eind hetzelfde klinken: boom – droom."),
           ("Moeten rijmwoorden hetzelfde geschreven worden?", "Nee, ze moeten hetzelfde klinken. Hand en strand rijmen allebei.")],
          lambda K: S5(K, [("Wat rijmt?", [(K.F(G.rhyme, RIJM), 20)]), ("Welk woord rijmt niet?", [(K.F(G.rhyme_odd, RIJM), 20)]),
                           ("Rijmen oefenen", [(K.F(G.rhyme, RIJM), 10), (K.F(G.rhyme_odd, RIJM), 10)])],
                       ["Maan rijmt op baan.", "Rijmwoorden klinken aan het eind hetzelfde.", "In liedjes zit vaak rijm.", "Kat rijmt op nat."],
                       [("Huis rijmt op hond.", "Huis rijmt op muis."), ("Rijmwoorden beginnen altijd hetzelfde.", "Rijmwoorden eindigen hetzelfde."),
                        ("Boom en bal rijmen.", "Boom rijmt op droom."), ("Een gedicht mag nooit rijmen.", "Veel gedichten rijmen.")], "rijmen")),
        I("G", "de-of-het", "De of het?", "De of het",
          "Bij zelfstandige naamwoorden het juiste lidwoord (de of het) kiezen.",
          "het goede lidwoord de of het bij een woord kiezen",
          "Zeg het hardop: de bal, het huis.", "Bij verkleinwoorden is het altijd het: het balletje.",
          ["Voor een ding, dier of persoon staat vaak de, het of een.", "Zeg het woord hardop met de en met het. Wat klinkt goed?",
           "Alle verkleinwoorden krijgen het: het huisje, het boompje. Meervoud krijgt altijd de: de huizen."],
          [("De of het: <b>paard</b>?", ["Het paard."], "het"), ("De of het: <b>stoel</b>?", ["De stoel."], "de")],
          [("de huis", "het huis"), ("het tafel", "de tafel"), ("het boeken", "de boeken: meervoud krijgt altijd de.")],
          [("Hoe weet ik of het de of het is?", "Vaak moet je het gewoon leren. Zeg het woord hardop en luister. Verkleinwoorden zijn altijd het."),
           ("Is meervoud de of het?", "Meervoud krijgt altijd de: de paarden, de huizen.")],
          lambda K: S5(K, [("Welke is goed?", [(K.F(lidwoord), 20)]), ("De-woorden en het-woorden", {"de-woorden": DE, "het-woorden": HET}),
                           ("Nog meer oefenen", [(K.F(lidwoord), 20)])],
                       ["Het huis is goed.", "Verkleinwoorden krijgen het.", "Meervoud krijgt altijd de.", "Je zegt de tafel."],
                       [("Je zegt de paard.", "Je zegt het paard."), ("Verkleinwoorden krijgen altijd de.", "Verkleinwoorden krijgen altijd het."),
                        ("Meervoud krijgt het.", "Meervoud krijgt de: de paarden."), ("Je zegt het fiets.", "Je zegt de fiets.")], "de en het")),
        I("C", "hoofdletter-en-punt", "Hoofdletter, punt, vraagteken", "Zinnen schrijven",
          "Een zin beginnen met een hoofdletter en eindigen met een punt, vraagteken of uitroepteken.",
          "een zin goed beginnen en het juiste leesteken aan het eind zetten",
          "Hoofdletter vooraan, punt achteraan.", "Een vraag eindigt met een vraagteken, een uitroep met een uitroepteken.",
          ["Een zin begint met een hoofdletter.", "Vertelt de zin iets? Dan zet je een punt. Vraag je iets? Dan zet je een vraagteken.",
           "Roep je iets of geef je een bevel? Dan zet je een uitroepteken: Pas op!"],
          [("Waar woon jij ___", ["Je vraagt iets."], "?"), ("Welke zin is goed: ik heb een hond. / Ik heb een hond.", ["Hoofdletter vooraan."], "Ik heb een hond.")],
          [("ik ben zes jaar.", "Ik ben zes jaar."), ("Hoe oud ben jij.", "Hoe oud ben jij?")],
          [("Wanneer gebruik ik een vraagteken?", "Als je iets vraagt: Ga je mee?"), ("Wanneer gebruik ik een uitroepteken?", "Bij een bevel of als je iets roept: Kom hier! Hoera!")],
          lambda K: S5(K, [("Welk leesteken?", [(K.F(leesteken), 20)]), ("Welke zin is goed?", [(K.F(zin_ok), 20)]),
                           ("Zinnen oefenen", [(K.F(leesteken), 15), (K.F(zin_ok), 5)])],
                       ["Een zin begint met een hoofdletter.", "Een vraag eindigt met een vraagteken.", "Na een bevel zet je vaak een uitroepteken.", "Een gewone zin eindigt met een punt."],
                       [("Een zin begint met een kleine letter.", "Een zin begint met een hoofdletter."), ("Een vraag eindigt met een punt.", "Een vraag eindigt met een vraagteken."),
                        ("Je zet nooit een uitroepteken.", "Bij een bevel of een uitroep zet je een uitroepteken."), ("Een punt staat vooraan in de zin.", "De punt staat aan het eind.")],
                       "zinnen")),
    ]


def meerv(R):
    w, p, bad = R.choice(MEERV)
    ws = G.pick4(R, p, bad)
    return it("Wat is het meervoud van %s?" % G.b(w), p, ws, "Eén %s, twee %s." % (w, p))


def verkl(R):
    w, p, bad = R.choice(VERKL)
    ws = G.pick4(R, p, bad)
    return it("Wat is het verkleinwoord van %s?" % G.b(w), p, ws, "Een klein %s is een %s." % (w, p) if False else "%s wordt %s." % (w.capitalize(), p))


def enkelv(R):
    w, p, bad = R.choice(MEERV)
    other = [x for x, _, _ in MEERV if x != w]
    ws = G.pick4(R, w, [p[:-1], p[:-2]] + R.sample(other, 3))
    return it("Wat is het enkelvoud van %s?" % G.b(p), w, ws, "Twee %s, één %s." % (p, w)) if ws else None


def vanklein(R):
    w, p, bad = R.choice(VERKL)
    other = [x for x, _, _ in VERKL if x != w]
    ws = G.pick4(R, w, R.sample(other, 4))
    return it("Van welk woord is %s het verkleinwoord?" % G.b(p), w, ws, "%s komt van %s." % (p.capitalize(), w)) if ws else None


def g4():
    return [
        I("W", "het-alfabet-en-het-woordenboek", "Het alfabet en het woordenboek", "Het alfabet",
          "Het alfabet kennen en woorden op alfabetische volgorde zetten om ze in een woordenboek op te zoeken.",
          "letters in het alfabet vinden en woorden op alfabetische volgorde zetten",
          "Kijk naar de eerste letter.", "Is de eerste letter gelijk? Kijk dan naar de tweede letter.",
          ["Het alfabet heeft 26 letters: a b c d e f g h i j k l m n o p q r s t u v w x y z.",
           "In een woordenboek staan de woorden op alfabetische volgorde. Je kijkt eerst naar de eerste letter.",
           "Is de eerste letter hetzelfde, zoals bij boek en bal? Kijk dan naar de tweede letter: a komt voor o, dus bal komt eerst."],
          [("Welk woord komt eerst: kat, appel, muis?", ["a komt voor k en m."], "appel"), ("Welk woord komt eerst: bus of bal?", ["b is gelijk.", "a komt voor u."], "bal")],
          [("Bij boek en bal kijk je naar de laatste letter.", "Kijk naar de tweede letter: a voor o."), ("Na de p komt de o.", "Na de p komt de q.")],
          [("Waarom staan woorden op alfabetische volgorde?", "Dan kun je ze snel vinden, bijvoorbeeld in een woordenboek of een telefoonlijst."),
           ("Wat doe je als de eerste letters gelijk zijn?", "Dan kijk je naar de tweede letter, en als die ook gelijk is naar de derde.")],
          lambda K: S5(K, [("Welke letter?", [(K.F(G.abc_next), 20)]), ("Welk woord komt eerst?", [(K.F(G.abc_first, ABC), 20)]),
                           ("Woordenboek-oefening", [(K.F(G.abc_first, ABC), 12), (K.F(G.abc_next), 8)])],
                       ["Het alfabet heeft 26 letters.", "Bal komt voor boek.", "In een woordenboek staan woorden op alfabetische volgorde.", "Na de r komt de s."],
                       [("Het alfabet heeft 20 letters.", "Het alfabet heeft 26 letters."), ("Boek komt voor bal.", "Bal komt voor boek: a komt voor o."),
                        ("In een woordenboek staan de woorden door elkaar.", "Ze staan op alfabetische volgorde."), ("Na de m komt de l.", "Na de m komt de n.")],
                       "het alfabet")),
        I("S", "meervoud", "Meervoud: -en of -s", "Meervoud",
          "Het meervoud van zelfstandige naamwoorden goed schrijven: met -en of -s, en met een apostrof na a, i, o, u en y.",
          "het meervoud met -en, -s of ’s goed schrijven",
          "Meestal -en, soms -s.", "Na een klinker als a, o of u: ’s, zoals auto’s en oma’s.",
          ["De meeste woorden krijgen -en: boek – boeken.", "Woorden op -el, -er, -em en -je krijgen meestal -s: tafel – tafels, vogel – vogels.",
           "Eindigt een woord op a, i, o, u of y? Dan schrijf je ’s: auto’s, oma’s, baby’s."],
          [("Meervoud van <b>auto</b>?", ["Eindigt op o.", "Dus ’s."], "auto’s"), ("Meervoud van <b>huis</b>?", ["Je hoort een z.", "huizen"], "huizen")],
          [("autos", "auto’s"), ("huisen", "huizen: je hoort een z."), ("katen", "katten: korte klank, dus dubbele t.")],
          [("Wanneer schrijf je ’s?", "Als het woord eindigt op a, i, o, u of y: auto’s, oma’s, baby’s."),
           ("Waarom huizen met een z?", "In het meervoud hoor je een z. Ook brief – brieven: je hoort een v.")],
          lambda K: S5(K, [("Meervoud kiezen", [(K.F(meerv), 20)]), ("Enkelvoud en meervoud", [(K.F(enkelv), 20)]),
                           ("Goed geschreven?", [(K.F(G.spell, [(p, bad) for _, p, bad in MEERV]), 20)])],
                       ["Meervoud van auto is auto’s.", "De meeste woorden krijgen -en.", "Huis wordt huizen.", "Tafel krijgt -s: tafels."],
                       [("Meervoud van oma is omas.", "Je schrijft oma’s."), ("Huis wordt huisen.", "Huis wordt huizen."),
                        ("Kat wordt katen.", "Kat wordt katten."), ("Woorden op -el krijgen altijd -en.", "Woorden op -el krijgen meestal -s: tafels.")], "het meervoud")),
        I("S", "verkleinwoorden", "Verkleinwoorden: -je, -tje, -pje, -etje", "Verkleinwoorden",
          "Verkleinwoorden goed vormen en schrijven met -je, -tje, -pje, -etje of -kje.",
          "het goede verkleinwoord vormen",
          "Klein maken met -je.", "Huis – huisje, boom – boompje, bal – balletje.",
          ["Een verkleinwoord maak je met -je: huis – huisje.", "Na een lange klank of na l, n, r of w komt vaak -tje: stoel – stoeltje, deur – deurtje.",
           "Na m komt -pje: boom – boompje. Na een korte klank met l, m, n, r of ng komt -etje: bal – balletje, ring – ringetje."],
          [("Verkleinwoord van <b>boom</b>?", ["Na m: -pje."], "boompje"), ("Verkleinwoord van <b>kip</b>?", ["Korte klank, p blijft: kippetje."], "kippetje")],
          [("boomtje", "boompje"), ("baltje", "balletje"), ("autotje", "autootje: een lange o blijft lang.")],
          [("Welk lidwoord heeft een verkleinwoord?", "Altijd het: het huisje, het balletje."),
           ("Waarom autootje met twee o’s?", "Je wilt de lange o blijven horen. Daarom komt er een o bij: auto – autootje.")],
          lambda K: S5(K, [("Klein maken", [(K.F(verkl), 20)]), ("Waar komt het van?", [(K.F(vanklein), 20)]),
                           ("Goed geschreven?", [(K.F(G.spell, [(p, bad) for _, p, bad in VERKL]), 20)])],
                       ["Boom wordt boompje.", "Verkleinwoorden krijgen het.", "Bal wordt balletje.", "Huis wordt huisje."],
                       [("Boom wordt boomtje.", "Boom wordt boompje."), ("Verkleinwoorden krijgen de.", "Verkleinwoorden krijgen het."),
                        ("Bal wordt baltje.", "Bal wordt balletje."), ("Auto wordt autotje.", "Auto wordt autootje.")], "verkleinwoorden")),
        I("S", "ei-ij-au-ou", "Ei of ij, au of ou?", "Ei, ij, au en ou",
          "Woorden met ei of ij en met au of ou goed schrijven; deze woorden leren en opzoeken.",
          "kiezen tussen ei en ij en tussen au en ou",
          "Ei en ij klinken hetzelfde.", "Je moet ze leren: trein met ei, tijd met ij.",
          ["Ei en ij klinken hetzelfde. Daarom moet je deze woorden goed leren.", "Ook au en ou klinken hetzelfde: blauw, koud.",
           "Twijfel je? Zoek het woord op in het woordenboek of zeg een ezelsbruggetje: korte ei, lange ij."],
          [("Tr__n: ei of ij?", ["Je schrijft trein."], "ei"), ("K__d: au of ou?", ["Je schrijft koud."], "ou")],
          [("trijn", "trein"), ("kaud", "koud"), ("blouw", "blauw")],
          [("Wat is het verschil tussen ei en ij?", "Je hoort geen verschil. In de schrijfletter heet ei de korte ei en ij de lange ij."),
           ("Hoe leer je deze woorden?", "Schrijf ze vaak op, lees veel en zoek ze op in het woordenboek.")],
          lambda K: S5(K, [("Ei of ij?", [(K.F(eij), 20)]), ("Au of ou?", [(K.F(auou), 20)]), ("Goed geschreven?", [(K.F(eij_spell), 20)])],
                       ["Trein schrijf je met ei.", "Tijd schrijf je met ij.", "Koud schrijf je met ou.", "Blauw schrijf je met auw."],
                       [("Trein schrijf je met ij.", "Trein schrijf je met ei."), ("Ei en ij klinken heel anders.", "Ei en ij klinken hetzelfde."),
                        ("Koud schrijf je met au.", "Koud schrijf je met ou."), ("Blauw schrijf je met ouw.", "Blauw schrijf je met auw.")], "ei, ij, au en ou")),
        I("W", "tegenstellingen-en-synoniemen", "Tegenstellingen en synoniemen", "Tegenstellingen",
          "Woorden met een tegengestelde betekenis en woorden met dezelfde betekenis kennen en gebruiken.",
          "het tegenovergestelde en een woord met dezelfde betekenis vinden",
          "Tegenstelling: warm – koud.", "Synoniem: blij – vrolijk. Het betekent hetzelfde.",
          ["Een tegenstelling is een woord dat het omgekeerde betekent: groot – klein.", "Een synoniem betekent (bijna) hetzelfde: snel – vlug.",
           "Met synoniemen wordt je verhaal mooier: je hoeft niet steeds hetzelfde woord te gebruiken."],
          [("Tegenstelling van <b>nat</b>?", ["Het omgekeerde."], "droog"), ("Synoniem van <b>boos</b>?", ["Hetzelfde."], "kwaad")],
          [("Tegenstelling van blij is vrolijk.", "Vrolijk is een synoniem. De tegenstelling is verdrietig."), ("Synoniem van groot is klein.", "Klein is de tegenstelling.")],
          [("Wat is een synoniem?", "Een woord met (bijna) dezelfde betekenis: fiets – rijwiel."), ("Wat is een tegenstelling?", "Een woord met de omgekeerde betekenis: open – dicht.")],
          lambda K: S5(K, [("Tegenstellingen", TEGEN, "Wat is het tegenovergestelde van {k}?", "Wat is het tegenovergestelde van {v}?"),
                           ("Synoniemen", SYNO, "Welk woord betekent hetzelfde als {k}?", "Welk woord betekent hetzelfde als {v}?"),
                           ("Tegenstelling of synoniem?", {"tegenstellingen": ["%s – %s" % p for p in TEGEN], "synoniemen": ["%s – %s" % p for p in SYNO]},
                            "Welk woordpaar hoort bij de {g}?", "Welk woordpaar hoort NIET bij de {g}?")],
                       ["Groot en klein zijn tegenstellingen.", "Snel en vlug zijn synoniemen.", "Een synoniem betekent bijna hetzelfde.", "Open is de tegenstelling van dicht."],
                       [("Blij en vrolijk zijn tegenstellingen.", "Het zijn synoniemen."), ("Warm en koud betekenen hetzelfde.", "Het zijn tegenstellingen."),
                        ("Een synoniem betekent het omgekeerde.", "Een synoniem betekent hetzelfde."), ("De tegenstelling van hoog is groot.", "De tegenstelling van hoog is laag.")],
                       "tegenstellingen en synoniemen")),
    ]


def g5():
    return [
        I("G", "woordsoorten", "Woordsoorten: zelfstandig naamwoord en werkwoord", "Woordsoorten",
          "Woordsoorten benoemen: lidwoord, zelfstandig naamwoord, werkwoord en bijvoeglijk naamwoord.",
          "lidwoorden, zelfstandige naamwoorden, werkwoorden en bijvoeglijke naamwoorden herkennen",
          "Zelfstandig naamwoord: de of het ervoor.", "Werkwoord: wat je doet. Bijvoeglijk naamwoord: hoe iets is.",
          ["Een zelfstandig naamwoord is een mens, dier, ding of naam. Je kunt er de, het of een voor zetten: de hond.",
           "Een werkwoord zegt wat iemand doet of wat er gebeurt: lopen, eet, blaft.", "Een bijvoeglijk naamwoord zegt hoe iets is: groot, rode, zachte.",
           "De, het en een zijn lidwoorden."],
          [("Welke woordsoort is <b>blaft</b> in: De kleine hond blaft?", ["Wat doet de hond? Blaffen."], "werkwoord"),
           ("Welk woord is een bijvoeglijk naamwoord: De kleine hond blaft?", ["Hoe is de hond? Klein."], "kleine")],
          [("Rode is een werkwoord.", "Rode zegt hoe iets is: bijvoeglijk naamwoord."), ("Een naam zoals Lisa is geen zelfstandig naamwoord.", "Namen zijn ook zelfstandige naamwoorden.")],
          [("Hoe herken ik een werkwoord?", "Zet er ik of wij voor: ik loop, wij lopen. Kan dat, dan is het een werkwoord."),
           ("Hoe herken ik een bijvoeglijk naamwoord?", "Het zegt iets over een zelfstandig naamwoord: de rode bal. Je kunt vragen: hoe is de bal?")],
          lambda K: S5(K, [("Welke woordsoort?", [(K.F(G.mark_name, WS, WSL), 20)]),
                           ("Zoek het werkwoord", [(K.F(G.mark_find, WS, WSL, {"ww": "het werkwoord"}), 20)]),
                           ("Zoek het zelfstandig naamwoord", [(K.F(G.mark_find, WS, WSL, {"zn": "een zelfstandig naamwoord", "bn": "een bijvoeglijk naamwoord"}), 20)])],
                       ["Hond is een zelfstandig naamwoord.", "Blaft is een werkwoord.", "Rood is een bijvoeglijk naamwoord.", "De en het zijn lidwoorden."],
                       [("Lopen is een bijvoeglijk naamwoord.", "Lopen is een werkwoord."), ("Groot is een werkwoord.", "Groot is een bijvoeglijk naamwoord."),
                        ("Een is een werkwoord.", "Een is een lidwoord."), ("Namen zijn geen zelfstandige naamwoorden.", "Namen zijn ook zelfstandige naamwoorden.")],
                       "woordsoorten")),
        I("G", "persoonsvorm-en-onderwerp", "De persoonsvorm en het onderwerp", "Persoonsvorm en onderwerp",
          "In een zin de persoonsvorm en het onderwerp vinden met de vraagproef en de tijdproef.",
          "de persoonsvorm en het onderwerp van een zin vinden",
          "Maak er een vraag van.", "Het werkwoord dat vooraan komt, is de persoonsvorm. Wie of wat + pv? Dat is het onderwerp.",
          ["De persoonsvorm is het werkwoord dat verandert als je de zin in een andere tijd zet (tijdproef) of het woord dat vooraan staat als je er een vraag van maakt (vraagproef).",
           "Mijn broer fietst naar school. → Fietst mijn broer naar school? De persoonsvorm is fietst.",
           "Het onderwerp vind je met de vraag: wie of wat + persoonsvorm? Wie fietst? Mijn broer."],
          [("Wat is de persoonsvorm in: De hond blaft naar de postbode.", ["Vraag: Blaft de hond naar de postbode?"], "blaft"),
           ("Wat is het onderwerp in: Morgen gaan wij naar het strand.", ["Wie gaan? Wij."], "wij")],
          [("De persoonsvorm is altijd het eerste woord.", "Doe de vraagproef. In 'Morgen gaan wij' is gaan de persoonsvorm."), ("Het onderwerp is altijd een naam.", "Het onderwerp kan ook ik, wij of de hond zijn.")],
          [("Wat is de vraagproef?", "Je maakt van de zin een vraag. Het woord dat dan vooraan staat, is de persoonsvorm."),
           ("Wat is de tijdproef?", "Je zet de zin in een andere tijd. Het werkwoord dat verandert, is de persoonsvorm: fietst – fietste.")],
          lambda K: S5(K, [("Zoek de persoonsvorm", [(K.F(G.mark_find, PVOW, {}, {"pv": "de persoonsvorm"}), 20)]),
                           ("Zoek het onderwerp", [(K.F(G.mark_find, PVOW, {}, {"ow": "het onderwerp"}), 20)]),
                           ("Wat is het onderstreepte deel?", [(K.F(G.mark_name, PVOW, {"pv": "persoonsvorm", "ow": "onderwerp", "x": "lidwoord", "y": "bijvoeglijk naamwoord"}), 20)])],
                       ["Met de vraagproef vind je de persoonsvorm.", "Het onderwerp vind je met: wie of wat + persoonsvorm?", "In elke zin zit een persoonsvorm.",
                        "De persoonsvorm verandert als je de zin in de verleden tijd zet."],
                       [("De persoonsvorm staat altijd vooraan in de zin.", "In 'Morgen gaan wij' staat gaan op de tweede plaats."),
                        ("Het onderwerp is altijd het eerste woord.", "In 'Morgen gaan wij' is wij het onderwerp."),
                        ("Een zin heeft nooit een persoonsvorm.", "Elke zin heeft een persoonsvorm."), ("Het onderwerp vind je met: waar?", "Je vraagt: wie of wat + persoonsvorm?")],
                       "de persoonsvorm en het onderwerp")),
        I("S", "open-en-gesloten-klankgroep", "Open en gesloten klankgroepen", "Open en gesloten klankgroep",
          "De regels voor open en gesloten klankgroepen gebruiken bij het meervoud: bomen met één o, ballen met dubbele l.",
          "het meervoud schrijven met één klinker of met een dubbele medeklinker",
          "Lange klank aan het eind: één klinker.", "Boom – bo-men. Korte klank: dubbele medeklinker, bal – bal-len.",
          ["Een klankgroep is open als hij eindigt op een klinker: bo-men. Dan schrijf je één klinker, want je hoort hem toch lang.",
           "Een klankgroep is gesloten als hij eindigt op een medeklinker: bal-len.", "Hoor je een korte klank, zoals de a in bal? Dan verdubbel je de medeklinker: ballen, katten."],
          [("Meervoud van <b>boom</b>?", ["bo-men: open klankgroep.", "Eén o."], "bomen"), ("Meervoud van <b>pop</b>?", ["Korte o.", "pop-pen"], "poppen")],
          [("boomen", "bomen: een open klankgroep, één o."), ("balen", "ballen: korte a, dubbele l.")],
          [("Waarom schrijf je bomen met één o?", "De klankgroep bo is open. Een klinker aan het eind van een klankgroep klinkt lang, ook als hij alleen staat."),
           ("Waarom ballen met twee l’en?", "De a is kort. Met twee l’en blijft de klankgroep bal gesloten, zodat de a kort blijft.")],
          lambda K: S5(K, [("Meervoud", [(K.F(lambda R: (lambda w: it("Wat is het meervoud van %s?" % G.b(w[0]), w[1], G.pick4(R, w[1], w[2]), "%s – %s." % (w[0], w[1])))(R.choice(OPEN))), 20)]),
                           ("Goed geschreven?", [(K.F(G.spell, [(p, bad) for _, p, bad in OPEN]), 20)]),
                           ("Klankgroepen", [(K.F(G.split_syll, ["bo-men", "bal-len", "ma-nen", "kat-ten", "ra-men", "pop-pen", "be-nen", "pen-nen", "vu-ren",
                                                                  "bus-sen", "scha-pen", "bed-den", "bo-ten", "mes-sen", "stra-ten", "kip-pen", "no-ten", "pet-ten",
                                                                  "ha-nen", "zak-ken", "rok-ken", "ko-len", "bu-ren", "brug-gen", "vlag-gen", "spel-len", "la-ten",
                                                                  "rui-ten", "ze-ven", "bot-ten", "ka-mers", "pak-ken"]), 20)])],
                       ["Boom wordt bomen.", "Bal wordt ballen.", "In een open klankgroep klinkt een klinker lang.", "Bij een korte klank verdubbel je de medeklinker."],
                       [("Boom wordt boomen.", "Boom wordt bomen."), ("Kat wordt katen.", "Kat wordt katten."),
                        ("Een open klankgroep eindigt op een medeklinker.", "Een open klankgroep eindigt op een klinker."),
                        ("Bij een lange klank verdubbel je de medeklinker.", "Bij een korte klank verdubbel je de medeklinker.")], "open en gesloten klankgroepen")),
        I("W", "samenstellingen", "Samenstellingen", "Samenstellingen",
          "Samengestelde woorden herkennen, in delen splitsen en hun betekenis uitleggen.",
          "samenstellingen in twee delen splitsen en de betekenis begrijpen",
          "Twee woorden worden één woord.", "Voet + bal = voetbal. Het laatste deel zegt wat het is.",
          ["Een samenstelling bestaat uit twee (of meer) woorden: school + tas = schooltas.", "Het laatste deel zegt wat het is: een schooltas is een tas.",
           "Samenstellingen schrijf je aan elkaar: regenjas, niet regen jas."],
          [("Welke woorden zitten in <b>zandkasteel</b>?", ["zand + kasteel"], "zand + kasteel"), ("Een jas tegen de regen is een …", ["regen + jas"], "regenjas")],
          [("regen jas", "regenjas: aan elkaar."), ("Een schooltas is een school.", "Een schooltas is een tas: het laatste deel telt.")],
          [("Wat is een samenstelling?", "Een woord dat uit twee woorden bestaat: boom + hut = boomhut."),
           ("Welk deel is het belangrijkst?", "Het laatste deel: een boomhut is een hut, geen boom.")],
          lambda K: S5(K, [("Welke delen?", SAMEN, "Uit welke woorden bestaat {k}?", "Welk woord bestaat uit {v}?"),
                           ("Wat is het?", SAMEN_B, "Hoe noem je {k}?", "Wat is een {v}?"),
                           ("Samenstellingen", SAMEN[12:] + SAMEN[:12], "Welke delen heeft {k}?", "Welke samenstelling is {v}?")],
                       ["Voetbal is een samenstelling.", "Een schooltas is een tas.", "Samenstellingen schrijf je aan elkaar.", "Regenjas bestaat uit regen en jas."],
                       [("Een schooltas is een school.", "Een schooltas is een tas."), ("Samenstellingen schrijf je los: regen jas.", "Je schrijft regenjas aan elkaar."),
                        ("Een samenstelling heeft altijd drie delen.", "Meestal twee, soms meer."), ("Een boomhut is een boom.", "Een boomhut is een hut.")], "samenstellingen")),
        I("S", "werkwoorden-tegenwoordige-tijd", "Werkwoorden in de tegenwoordige tijd", "Tegenwoordige tijd",
          "Werkwoorden in de tegenwoordige tijd goed schrijven: ik + stam, hij + stam + t, jij + stam + t (maar: fiets jij).",
          "werkwoorden in de tegenwoordige tijd goed schrijven",
          "Ik fiets, hij fietst.", "Hij, zij en het: stam + t. Staat jij achter het werkwoord? Dan geen t.",
          ["Zoek eerst de stam: haal -en van het hele werkwoord af. Fietsen → fiets.", "Ik: alleen de stam (ik fiets). Hij, zij, het: stam + t (hij fietst).",
           "Jij: stam + t (jij fietst). Maar staat jij achter het werkwoord, dan geen t: fiets jij?", "Wij, jullie, zij: het hele werkwoord (wij fietsen)."],
          [("Hij ___ (werken) in de tuin.", ["Stam: werk.", "Hij: stam + t."], "werkt"), ("___ jij mee? (fietsen)", ["Jij staat achter het werkwoord.", "Geen t."], "Fiets")],
          [("ik fietst", "ik fiets"), ("hij wach", "hij wacht"), ("Fietst jij mee?", "Fiets jij mee?")],
          [("Wat is de stam?", "Het hele werkwoord zonder -en: werken → werk. Soms verandert er iets: maken → maak, leven → leef."),
           ("Waarom 'praat' en niet 'praatt'?", "De stam praat eindigt al op een t. Je zet er geen tweede t achter.")],
          lambda K: S5(K, [("Stam + t", [(K.F(G.ww_pres), 20)]), ("Ik, jij en hij", [(K.F(G.ww_pres), 20)]),
                           ("Woorden met een d", [(K.F(G.ww_dt), 20)])],
                       ["Bij ik schrijf je de stam.", "Hij fietst krijgt een t.", "Fiets jij? Zonder t.", "Hij praat met één t."],
                       [("Ik fietst naar school.", "Ik fiets: bij ik alleen de stam."), ("Fietst jij mee?", "Fiets jij mee? Jij staat achter het werkwoord."),
                        ("Hij praatt met de juf.", "De stam praat eindigt al op t: hij praat."), ("Hij word morgen tien.", "Hij wordt: stam word + t.")],
                       "de tegenwoordige tijd")),
    ]


def UNITS(grade):
    return {"groep-3": g3, "groep-4": g4, "groep-5": g5}[grade]()
