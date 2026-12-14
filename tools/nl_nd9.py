# -*- coding: utf-8 -*-
"""Nederlands klas 1–3 (onderbouw vo)."""
from nl_ned import I, S5
import nl_ned_gen as G
from nl_sci import it
from ela_common import item_cs

VNW = [("ik", "persoonlijk voornaamwoord"), ("wij", "persoonlijk voornaamwoord"), ("hem", "persoonlijk voornaamwoord"), ("jullie", "persoonlijk voornaamwoord"),
       ("mijn", "bezittelijk voornaamwoord"), ("jouw", "bezittelijk voornaamwoord"), ("ons", "bezittelijk voornaamwoord"), ("hun", "bezittelijk voornaamwoord"),
       ("deze", "aanwijzend voornaamwoord"), ("die", "aanwijzend voornaamwoord"), ("dit", "aanwijzend voornaamwoord"), ("zulke", "aanwijzend voornaamwoord"),
       ("wie", "vragend voornaamwoord"), ("welke", "vragend voornaamwoord"), ("wat voor", "vragend voornaamwoord"),
       ("zich", "wederkerend voornaamwoord"), ("me (ik vergis me)", "wederkerend voornaamwoord"), ("elkaar", "wederkerig voornaamwoord"),
       ("iemand", "onbepaald voornaamwoord"), ("niemand", "onbepaald voornaamwoord"), ("alles", "onbepaald voornaamwoord"), ("iets", "onbepaald voornaamwoord")]
WSK = ["[Mijn|bez] [oude|bn] [fiets|zn] [staat|ww] [in|vz] de schuur.", "[Wij|pers] [hebben|ww] [drie|tw] [katten|zn].",
       "[Deze|aanw] [jas|zn] [is|ww] [erg|bw] [warm|bn].", "[Wie|vrag] [heeft|ww] [mijn|bez] [pen|zn] [gezien|ww]?",
       "[Zij|pers] [loopt|ww] [snel|bw] [naar|vz] [huis|zn].", "[De|lw] [eerste|tw] [prijs|zn] [is|ww] [voor|vz] [jou|pers].",
       "[Hij|pers] [vergist|ww] [zich|wed] [vaak|bw].", "[Die|aanw] [film|zn] [was|ww] [heel|bw] [spannend|bn].",
       "[Iemand|onb] [heeft|ww] [de|lw] [deur|zn] [opengelaten|ww].", "[Onze|bez] [buren|zn] [wonen|ww] [al|bw] [tien|tw] [jaar|zn] [hier|bw].",
       "[Welke|vrag] [trein|zn] [vertrekt|ww] [om|vz] [acht|tw] uur?", "[Ze|pers] [helpen|ww] [elkaar|wedk] [altijd|bw].",
       "[Het|lw] [kleine|bn] [kind|zn] [speelt|ww] [met|vz] [zijn|bez] [blokken|zn].", "[Niemand|onb] [wist|ww] [het|pers] [antwoord|zn].",
       "[Dit|aanw] [boek|zn] [ligt|ww] [onder|vz] [de|lw] [tafel|zn].", "[Jullie|pers] [moeten|ww] [morgen|bw] [vroeg|bw] [komen|ww].",
       "[Mijn|bez] [zus|zn] [zingt|ww] [prachtig|bw].", "[Vijf|tw] [vogels|zn] [zitten|ww] [op|vz] [het|lw] [dak|zn].",
       "[Wij|pers] [wassen|ww] [ons|wed] [na|vz] [het|lw] [sporten|zn].", "[Hun|bez] [auto|zn] [is|ww] [kapot|bn].", "[Zulke|aanw] [schoenen|zn] [wil|ww] [ik|pers] [ook|bw].",
       "[Alles|onb] [is|ww] [klaar|bn].", "[Wat voor|vrag] [hond|zn] [heb|ww] [jij|pers]?", "[Jullie|pers] [kennen|ww] [elkaar|wedk] [al|bw] [lang|bw].",
       "[Iets|onb] [klopt|ww] [hier|bw] [niet|bw].", "[Deze|aanw] [vraag|zn] [is|ww] [voor|vz] [hem|pers].", "[Wie|vrag] [heeft|ww] [haar|bez] [tas|zn]?",
       "[Ik|pers] [schaam|ww] [me|wed] [een beetje|bw].", "[Niemand|onb] [kent|ww] [dat|aanw] [liedje|zn].", "[Jouw|bez] [kamer|zn] [is|ww] [groter|bn] [dan|vz] [de|lw] [mijne|bez]."]
WSKL = {"zn": "zelfstandig naamwoord", "ww": "werkwoord", "bn": "bijvoeglijk naamwoord", "bw": "bijwoord", "vz": "voorzetsel", "tw": "telwoord",
        "lw": "lidwoord", "pers": "persoonlijk voornaamwoord", "bez": "bezittelijk voornaamwoord", "aanw": "aanwijzend voornaamwoord",
        "vrag": "vragend voornaamwoord", "wed": "wederkerend voornaamwoord", "wedk": "wederkerig voornaamwoord", "onb": "onbepaald voornaamwoord"}

ZO = ["[Mijn broer|ow] [heeft|pv] [gisteren|bwb] [een nieuwe fiets|lv] [gekocht|wg].", "[De juf|ow] [gaf|pv] [de leerlingen|mv] [een moeilijke toets|lv].",
      "[In de vakantie|bwb] [gaan|pv] [wij|ow] [naar Frankrijk|bwb].", "[Opa|ow] [leest|pv] [elke avond|bwb] [de krant|lv].",
      "[De kinderen|ow] [speelden|pv] [de hele middag|bwb] [in het park|bwb].", "[Lisa|ow] [stuurde|pv] [haar oma|mv] [een kaart|lv].",
      "[Morgen|bwb] [krijgen|pv] [we|ow] [een proefwerk|lv].", "[De bakker|ow] [bakt|pv] [elke ochtend|bwb] [vers brood|lv].",
      "[Sam|ow] [heeft|pv] [zijn huiswerk|lv] [snel|bwb] [gemaakt|wg].", "[Door de regen|bwb] [werd|pv] [de wedstrijd|ow] [afgelast|wg].",
      "[De burgemeester|ow] [overhandigde|pv] [de winnaar|mv] [de prijs|lv].", "[Na school|bwb] [fietst|pv] [Noor|ow] [naar huis|bwb].",
      "[Mijn moeder|ow] [heeft|pv] [de buren|mv] [een taart|lv] [gebracht|wg].", "[Vorige week|bwb] [zagen|pv] [wij|ow] [een walvis|lv] [bij Texel|bwb].",
      "[De trainer|ow] [legde|pv] [ons|mv] [de oefening|lv] [uit|wg].", "[Het vliegtuig|ow] [landde|pv] [om acht uur|bwb] [op Schiphol|bwb].",
      "[Oma|ow] [geeft|pv] [haar kleinkinderen|mv] [een cadeautje|lv].", "[De verkoper|ow] [toonde|pv] [de klant|mv] [een nieuwe telefoon|lv].",
      "[Ik|ow] [heb|pv] [mijn vriendin|mv] [een brief|lv] [geschreven|wg].", "[De dokter|ow] [gaf|pv] [de patiënt|mv] [een recept|lv].",
      "[Wij|ow] [hebben|pv] [een spannende film|lv] [gezien|wg].", "[De leraar|ow] [vertelde|pv] [de klas|mv] [een verhaal|lv].",
      "[Noor|ow] [leent|pv] [haar broer|mv] [haar fiets|lv].", "[De postbode|ow] [bezorgt|pv] [elke dag|bwb] [de post|lv].",
      "[Mijn vader|ow] [kookt|pv] [vanavond|bwb] [pasta|lv].", "[De kinderen|ow] [bouwden|pv] [op het strand|bwb] [een zandkasteel|lv].",
      "[Daan|ow] [heeft|pv] [zijn opa|mv] [een tekening|lv] [gegeven|wg].", "[Wij|ow] [verkochten|pv] [de buren|mv] [onze oude bank|lv]."]
ZOL = {"ow": "onderwerp", "pv": "persoonsvorm", "wg": "werkwoordelijk gezegde (rest)", "lv": "lijdend voorwerp", "mv": "meewerkend voorwerp",
       "bwb": "bijwoordelijke bepaling"}

TREMA = [("ideeën", ["ideeen", "idee’en", "idee-en"]), ("zeeën", ["zeeen", "zee’en", "zee-en"]), ("België", ["Belgie", "Belgïe", "Belgie’"]),
         ("knieën", ["knieen", "knie’en", "knie-en"]), ("geïnteresseerd", ["geinteresseerd", "ge-interesseerd", "geïntresseerd"]),
         ("beïnvloeden", ["beinvloeden", "be-invloeden", "beïnfloeden"]), ("naïef", ["naief", "na-ief", "naiëf"]), ("zee-egel", ["zeeëgel", "zeeegel", "zee egel"]),
         ("na-apen", ["na’apen", "naapen", "na apen"]), ("auto-ongeluk", ["auto’ongeluk", "autoongeluk", "auto ongeluk"]), ("drieënhalf", ["drieenhalf", "drie-en-half", "drie en half"]),
         ("cafés", ["café’s", "cafe’s", "café-s"]), ("foto’s", ["fotos", "foto-s", "fotoos"]), ("skiën", ["skieën", "skien", "ski-en"]),
         ("Indiaas", ["Indisch", "Indiaans", "indiaas"]), ("Europese", ["europese", "Europesche", "Europeeze"]), ("Nederlandse", ["nederlandse", "Nederlandsche", "Neederlandse"]),
         ("de Noordzee", ["de noordzee", "de Noord-zee", "de noord zee"]), ("Zuid-Holland", ["zuid-Holland", "Zuid Holland", "zuidholland"]),
         ("Amsterdammer", ["amsterdammer", "Amsterdamer", "Amsterdammers’"]), ("koninginnedag", ["Koninginnedag?", "koninginne dag", "koninginnendag"]),
         ("zo’n", ["zon", "zo-n", "z’on"]), ("’s ochtends", ["s’ochtends", "’s Ochtends", "sochtends"]), ("A4’tje", ["A4tje", "A4-tje", "a4’tje"]), ("menu’s", ["menus", "menu-s", "menuus"]),
         ("paraplu’s", ["paraplus", "paraplu-s", "paraplues"]), ("coëfficiënt", ["coefficient", "coëfficient", "coefficiënt"]), ("ruïne", ["ruine", "ru-ine", "ruiene"]),
         ("Frans", ["frans", "Fransch", "Franns"]), ("Belgische", ["belgische", "Belgiesche", "Belgisch’e"]), ("de Waddenzee", ["de waddenzee", "de Wadden-zee", "de wadden zee"]),
         ("anti-icing", ["antiïcing", "antiicing", "anti icing"]), ("politie-instructeur", ["politieïnstructeur", "politieinstructeur", "politie instructeur"])]
TREMA = [t for t in TREMA if t[0] not in ("koninginnedag", "Indiaas")]
TREMA_REGEL = [("ideeën", "trema: anders lees je ee-en als een lange e"), ("zee-egel", "koppelteken: na een samenstelling met twee klinkers"),
               ("foto’s", "apostrof: meervoud op een lange klinker"), ("België", "trema: i en e horen niet bij elkaar"), ("na-apen", "koppelteken: twee klinkers botsen in een samenstelling"),
               ("Zuid-Holland", "koppelteken en hoofdletters: samengestelde aardrijkskundige naam"), ("’s ochtends", "apostrof: weggelaten letters (des)"),
               ("Nederlandse", "hoofdletter: afgeleid van een aardrijkskundige naam")]

PERSP = [("Ik liep de klas in en zag meteen dat er iets mis was.", "ik-perspectief"), ("Toen ik klein was, woonden we in Groningen.", "ik-perspectief"),
         ("Daan keek naar buiten. Waarom belde ze niet? Hij voelde zich alleen.", "personaal perspectief"),
         ("Noor rende naar huis. Ze was bang dat ze te laat zou komen.", "personaal perspectief"),
         ("Lisa dacht dat niemand het wist, maar haar broer had alles gezien en de buurman ook.", "alwetende verteller"),
         ("Terwijl Sam sliep, maakte zijn moeder zich zorgen en zat zijn vader in de trein naar Parijs.", "alwetende verteller"),
         ("Ik had nooit gedacht dat ik zou winnen.", "ik-perspectief"), ("Hij voelde de koude wind in zijn gezicht en dacht aan zijn moeder.", "personaal perspectief")]
VERHAAL = [("flashback", "een terugblik naar iets wat eerder gebeurde"), ("vooruitwijzing", "een hint naar iets wat later gebeurt"),
           ("open einde", "de lezer weet niet precies hoe het afloopt"), ("gesloten einde", "alle vragen zijn aan het eind beantwoord"),
           ("hoofdpersoon", "het belangrijkste personage"), ("bijfiguur", "een personage dat minder belangrijk is"), ("decor", "de plaats en tijd waar het verhaal speelt"),
           ("spanningsboog", "de spanning loopt op tot een hoogtepunt"), ("chronologisch", "de gebeurtenissen staan in de volgorde waarin ze gebeurden"),
           ("thema", "het onderwerp waar het verhaal eigenlijk over gaat"), ("motief", "een element dat steeds terugkomt in het verhaal")]

KERN = [("Honden zijn trouwe dieren. Ze blijven bij hun baasje en beschermen het huis. Veel honden wachten elke dag bij de deur tot hun baasje thuiskomt.",
         "Honden zijn trouwe dieren.", ["Honden blaffen veel.", "Veel mensen hebben een kat.", "Honden moeten elke dag uit."]),
        ("Fietsen is gezond. Je beweegt je benen en je hart werkt harder. Bovendien ben je buiten in de frisse lucht.",
         "Fietsen is gezond.", ["Fietsen is duur.", "Je kunt beter met de bus gaan.", "Je hart werkt soms te hard."]),
        ("Plastic in zee is een groot probleem. Vissen en vogels eten het op en worden ziek. Ook komt het plastic uiteindelijk in ons eten terecht.",
         "Plastic in zee is een groot probleem.", ["Vissen zijn lekker.", "Vogels vliegen boven zee.", "Er is veel water op aarde."]),
        ("Lezen maakt je slimmer. Je leert nieuwe woorden en je begrijpt andere mensen beter. Ook word je beter in schrijven.",
         "Lezen maakt je slimmer.", ["Boeken zijn duur.", "Schrijven is moeilijk.", "Je moet elke dag een uur lezen."]),
        ("Nederland ligt voor een groot deel onder zeeniveau. Daarom zijn er dijken en gemalen. Zonder die dijken zou veel land onder water staan.",
         "Nederland ligt voor een groot deel onder zeeniveau.", ["Gemalen zijn molens.", "Er wonen veel mensen in Nederland.", "Dijken zijn mooi."]),
        ("Slaap is belangrijk voor tieners. Wie te weinig slaapt, kan zich slechter concentreren. Ook word je sneller ziek als je moe bent.",
         "Slaap is belangrijk voor tieners.", ["Tieners slapen graag lang.", "Ziek zijn is vervelend.", "Je moet vroeg opstaan."]),
        ("Bijen zijn onmisbaar. Ze bestuiven bloemen en planten, zodat er vruchten groeien. Zonder bijen zouden we veel minder fruit hebben.",
         "Bijen zijn onmisbaar.", ["Bijen kunnen steken.", "Fruit is gezond.", "Bloemen zijn mooi."]),
        ("Smartphones veranderen hoe jongeren contact hebben. Ze sturen vaker berichtjes dan dat ze bellen. Ook spreken ze minder vaak af.",
         "Smartphones veranderen hoe jongeren contact hebben.", ["Bellen is duur.", "Jongeren hebben veel vrienden.", "Berichtjes zijn kort."]),
        ("Het Wadden­gebied is uniek. Twee keer per dag valt de zeebodem droog. Daardoor leven er dieren die je nergens anders vindt.",
         "Het Waddengebied is uniek.", ["Er is eb en vloed.", "Zeehonden zijn schattig.", "Je kunt er wadlopen."]),
        ("Sport verbindt mensen. In een team leer je samenwerken. Bovendien maak je makkelijk nieuwe vrienden.",
         "Sport verbindt mensen.", ["Sport is vermoeiend.", "Teams winnen niet altijd.", "Voetbal is populair."]),
        ("Een moestuin is leerzaam. Je ziet hoe groente groeit en leert zorgen voor planten. Bovendien smaakt eigen groente vaak beter.",
         "Een moestuin is leerzaam.", ["Groente is gezond.", "Planten hebben water nodig.", "Een tuin kost veel tijd."]),
        ("Te veel suiker is slecht voor je. Je tanden gaan eraan kapot en je kunt te zwaar worden. Ook krijg je na een suikerpiek snel weer honger.",
         "Te veel suiker is slecht voor je.", ["Snoep is lekker.", "Tanden poets je twee keer per dag.", "Honger is vervelend."]),
        ("Vrijwilligerswerk helpt de samenleving. Vrijwilligers helpen ouderen, trainen sportteams en ruimen afval op. Zonder hen zouden veel clubs niet bestaan.",
         "Vrijwilligerswerk helpt de samenleving.", ["Vrijwilligers krijgen geen geld.", "Ouderen zijn eenzaam.", "Afval is vies."]),
        ("Windmolens leveren schone energie. Ze stoten geen CO2 uit tijdens het draaien. Daardoor helpen ze tegen klimaatverandering.",
         "Windmolens leveren schone energie.", ["Windmolens zijn groot.", "Het waait vaak in Nederland.", "Klimaatverandering is ingewikkeld."])]
KERN += [("Musea zijn niet saai. Je kunt er vaak zelf dingen uitproberen. Ook zijn er speciale rondleidingen voor jongeren.",
          "Musea zijn niet saai.", ["Musea zijn duur.", "Rondleidingen duren lang.", "Er zijn veel musea in Amsterdam."]),
         ("Water drinken is beter dan frisdrank. Water bevat geen suiker. Bovendien is kraanwater in Nederland bijna gratis.",
          "Water drinken is beter dan frisdrank.", ["Frisdrank is lekker.", "Kraanwater is koud.", "Suiker zit in veel eten."]),
         ("Een huisdier vraagt veel zorg. Je moet het eten geven en schoonhouden. Ook moet iemand voor het dier zorgen als je op vakantie bent.",
          "Een huisdier vraagt veel zorg.", ["Huisdieren zijn lief.", "Vakantie is leuk.", "Katten slapen veel."]),
         ("Zwemles is belangrijk in Nederland. Er is veel water: sloten, rivieren en de zee. Wie kan zwemmen, is veiliger.",
          "Zwemles is belangrijk in Nederland.", ["Zwemmen is leuk.", "De zee is koud.", "Sloten zijn smal."]),
         ("Bomen in de stad zijn nuttig. Ze geven schaduw op hete dagen. Daarnaast maken ze de lucht schoner.",
          "Bomen in de stad zijn nuttig.", ["Bomen zijn hoog.", "Het is vaak heet in de stad.", "Bladeren vallen in de herfst."]),
         ("Ontbijten helpt je op school. Je hebt dan energie voor de ochtend. Leerlingen die ontbijten, letten beter op.",
          "Ontbijten helpt je op school.", ["Ontbijt is lekker.", "School begint vroeg.", "Brood is gezond."])]
KERN = [(a.replace("­", ""), b, c) for a, b, c in KERN]


def kern(R):
    t, a, w = R.choice(KERN)
    return it("Lees: %s Wat is de kernzin van deze alinea?" % t, a, w, "De kernzin zegt waar de hele alinea over gaat: %s" % a)


def spell_cs(R):
    good, bad = R.choice(TREMA)
    ws = G.pick4(R, good, bad)
    return item_cs("Welk woord is goed geschreven?", good, ws, "Goed: %s." % good) if ws else None


def kern_bij(R):
    t, a, w = R.choice(KERN)
    zs = [z.strip().rstrip(".") + "." for z in t.split(". ") if z.strip().rstrip(".") + "." != a]
    z = R.choice(zs)
    return it("Lees: %s Welke zin is uitleg of een voorbeeld bij de kernzin?" % t, z, [a] + w[:2], "‘%s’ is de kernzin; ‘%s’ legt die uit." % (a.rstrip("."), z.rstrip(".")))


def komma(R, stem="Welke zin heeft de komma’s goed?"):
    r = R.choice(KOMMA)
    ws = G.pick4(R, r[0], r[1])
    return item_cs(stem, r[0], ws, r[2]) if ws else None


def leenvd(R):
    r = R.choice(LEENWW)
    ws = G.pick4(R, r[1], r[2])
    return it("Wat is het voltooid deelwoord van %s?" % G.b(r[0]), r[1], ws, "Goed: %s." % r[1]) if ws else None


KOMMAGRP = {"een komma na een bijzin vooraan": ["Als het regent, blijven we binnen.", "Toen ik thuiskwam, was iedereen weg.", "Omdat de trein laat was, kwam ik te laat.",
                                                "Nadat we gegeten hadden, gingen we wandelen.", "Zodra de bel gaat, mogen jullie naar buiten.", "Hoewel het koud was, gingen we zwemmen."],
            "komma’s om een bijstelling": ["Sam, mijn broer, speelt voetbal.", "Amsterdam, de hoofdstad, is druk.", "Juf Anna, onze mentor, is ziek.",
                                          "Rex, onze hond, blaft veel.", "De Rijn, een grote rivier, stroomt door Arnhem.", "Mijn oma, een echte kok, bakt taarten."],
            "een komma tussen twee hoofdzinnen": ["Ik wilde komen, maar ik was ziek.", "Hij is moe, want hij sliep slecht.", "Het regende, dus we bleven binnen.",
                                                  "Ik fiets naar school, maar mijn zus gaat met de bus.", "We hadden haast, want de film begon.", "Zij las een boek, en hij keek tv."],
            "komma’s in een opsomming": ["Ik kocht appels, peren en bananen.", "We zagen koeien, schapen en geiten.", "Neem een pen, een schrift en een liniaal mee.",
                                         "Rood, wit en blauw zijn de kleuren van de vlag.", "Hij speelt gitaar, piano en drums.", "In de tas zitten brood, kaas en een appel."]}
KOMMAGRP["een komma tussen twee hoofdzinnen"] = [z for z in KOMMAGRP["een komma tussen twee hoofdzinnen"] if "en hij" not in z]


def kernzin_list(lo, hi):
    return [k[1] for k in KERN[lo:hi]]


def bijzin_list(lo, hi):
    out = []
    for t, a, _ in KERN[lo:hi]:
        zs = [z.strip().rstrip(".") + "." for z in t.split(". ") if z.strip().rstrip(".") + "." != a]
        out.append(zs[0])
    return out


SAMENV = [("Een samenvatting is korter dan de tekst.", True), ("In een samenvatting staan de hoofdzaken.", True), ("Je gebruikt je eigen woorden.", True),
          ("Je laat voorbeelden en details weg.", True), ("De kernzin staat vaak aan het begin van een alinea.", True)]

LEENWW = [("downloaden", "gedownload", ["gedownloadt", "gedownloat", "downgeload"]), ("faxen", "gefaxt", ["gefaxd", "gefaxed", "gevaxt"]),
          ("racen", "geracet", ["geraced", "geracesd", "geraceed"]), ("skaten", "geskatet", ["geskated", "geskaat", "geskatetd"]),
          ("barbecueën", "gebarbecued", ["gebarbecuet", "gebarbecuëd", "barbecued"]), ("updaten", "geüpdatet", ["geupdate", "geüpdated", "geupdated"]),
          ("mailen", "gemaild", ["gemailt", "gemailed", "gemaildt"]), ("chatten", "gechat", ["gechatd", "gechatted", "gechatt"]),
          ("crashen", "gecrasht", ["gecrashd", "gecrashed", "gecrasjt"]), ("baseren", "gebaseerd", ["gebaseert", "gebaserd", "gebaseerdt"]),
          ("leasen", "geleaset", ["geleased", "geleasd", "geleast"]), ("printen", "geprint", ["geprintd", "geprinted", "geprintt"]),
          ("googelen", "gegoogeld", ["gegoogled", "gegoogelt", "gegoogleld"]), ("liken", "geliket", ["geliked", "gelikt", "gelikd"]),
          ("relaxen", "gerelaxt", ["gerelaxd", "gerelaxed", "gerelaxet"]), ("timen", "getimed", ["getimet", "getimeed", "getimd"])]
VERWAR = [("Hij ___ zich over het nieuws. (verbazen, tegenwoordige tijd)", "verbaast", ["verbaasd", "verbaas", "verbaasdt"], "Tegenwoordige tijd: stam verbaas + t = verbaast."),
          ("Ik was erg ___ over het nieuws.", "verbaasd", ["verbaast", "verbaas", "verbaasdt"], "Voltooid deelwoord (bijvoeglijk): verbaasd met d."),
          ("Hij ___ zijn vriend voor de grap. (beledigen)", "beledigt", ["beledigd", "belediegt", "beledigdt"], "Tegenwoordige tijd: belediG + t."),
          ("Ik voel me ___.", "beledigd", ["beledigt", "beledigdt", "beleedigd"], "Voltooid deelwoord: beledigd."),
          ("Het ___ vaak dat de bus te laat is.", "gebeurt", ["gebeurd", "gebeurdt", "gebeur"], "Tegenwoordige tijd: het gebeurt."),
          ("Wat is er gisteren ___?", "gebeurd", ["gebeurt", "gebeurdt", "gebeurtd"], "Voltooid deelwoord: is gebeurd."),
          ("Hij ___ zich voor zijn fout. (verontschuldigen)", "verontschuldigt", ["verontschuldigd", "verontschuldig", "verontschuldigdt"], "Stam + t."),
          ("De wedstrijd wordt ___. (afgelasten)", "afgelast", ["afgelasd", "afgelastt", "geafgelast"], "Stam eindigt op t: afgelast."),
          ("Mijn broer ___ vandaag achttien. (worden)", "wordt", ["word", "wort", "wordtt"], "Stam word + t."),
          ("Ik ___ moe van al dat huiswerk. (worden)", "word", ["wordt", "wort", "worden"], "Bij ik: alleen de stam."),
          ("___ jij ook zo moe van de toetsweek? (worden)", "Word", ["Wordt", "Wort", "Worden"], "Jij achter de persoonsvorm: geen t."),
          ("Hij heeft het boek al ___. (lezen)", "gelezen", ["geleest", "gelees", "geleesd"], "Lezen is sterk: gelezen."),
          ("De ___ (vermelden) gegevens kloppen niet.", "vermelde", ["vermeldde", "vermeldte", "vermelden"], "Voltooid deelwoord vermeld + e."),
          ("Ik ___ (vermelden) het gisteren al.", "vermeldde", ["vermelde", "vermeldte", "vermelden"], "Verleden tijd: vermeld + de."),
          ("Jij ___ (antwoorden) altijd snel.", "antwoordt", ["antwoord", "antwoort", "antwoordd"], "Jij vooraan: stam + t."),
          ("Zij ___ (verbazen) iedereen met haar talent.", "verbaast", ["verbaasd", "verbaas", "verbaasdt"], "Tegenwoordige tijd: stam verbaas + t."),
          ("Het ___ (vergeten) boek lag op tafel.", "vergeten", ["vergete", "vergetene", "vergeet"], "Sterk werkwoord: vergeten."),
          ("De ___ (verhuizen) familie woont nu in Utrecht.", "verhuisde", ["verhuisden", "verhuizde", "verhuisdde"], "Voltooid deelwoord verhuisd + e: verhuisde."),
          ("Ik ___ (verwachten) je om acht uur.", "verwacht", ["verwachtt", "verwachd", "verwachte"], "Ik + stam: verwacht."),
          ("Hij ___ (verwachten) veel van zijn team.", "verwacht", ["verwachtt", "verwachd", "verwachte"], "Stam eindigt al op t: geen extra t."),
          ("___ (vinden) jij dat ook?", "Vind", ["Vindt", "Vint", "Vinden"], "Jij achter de persoonsvorm: geen t."),
          ("Mijn zus ___ (vinden) het boek saai.", "vindt", ["vind", "vint", "vinde"], "Hij/zij: stam + t.")]

KOPPEL = ["zijn", "worden", "blijven", "lijken", "blijken", "schijnen", "heten", "dunken"]
NGWG = ["[Mijn broer|ow] [is|pv] [ziek|ng].", "[De lucht|ow] [wordt|pv] [donker|ng].", "[Zij|ow] [lijkt|pv] [erg moe|ng].", "[Het eten|ow] [blijft|pv] [warm|ng].",
        "[Opa|ow] [is|pv] [vroeger|bwb] [bakker|ng] [geweest|wg].", "[De film|ow] [bleek|pv] [heel spannend|ng].", "[Dat meisje|ow] [heet|pv] [Noor|ng].",
        "[Hij|ow] [schijnt|pv] [rijk|ng] [te zijn|wg].", "[De kinderen|ow] [zijn|pv] [naar school|bwb] [gegaan|wg].", "[Wij|ow] [hebben|pv] [gisteren|bwb] [gezwommen|wg].",
        "[De soep|ow] [is|pv] [koud|ng] [geworden|wg].", "[Mijn zus|ow] [wil|pv] [later|bwb] [dokter|ng] [worden|wg].", "[Het weer|ow] [blijft|pv] [onrustig|ng].",
        "[Jij|ow] [lijkt|pv] [op je vader|ng].", "[Mijn oom|ow] [is|pv] [piloot|ng].", "[De deur|ow] [blijft|pv] [dicht|ng].", "[Het water|ow] [wordt|pv] [langzaam|bwb] [warm|ng].",
        "[Het feest|ow] [was|pv] [gezellig|ng].", "[De hond|ow] [schijnt|pv] [ziek|ng] [te zijn|wg].", "[Deze vraag|ow] [lijkt|pv] [moeilijk|ng].",
        "[Na de wedstrijd|bwb] [waren|pv] [de spelers|ow] [moe|ng].", "[Mijn zus|ow] [werd|pv] [vorig jaar|bwb] [kampioen|ng]."]
NGWG = [z for z in NGWG if "op je vader" not in z]
NGL = {"ow": "onderwerp", "pv": "persoonsvorm", "ng": "naamwoordelijk deel van het gezegde", "wg": "werkwoordelijk deel (rest)", "bwb": "bijwoordelijke bepaling"}
GEZTYPE = [("Mijn broer is ziek.", "naamwoordelijk gezegde"), ("De lucht wordt donker.", "naamwoordelijk gezegde"), ("Zij lijkt moe.", "naamwoordelijk gezegde"),
           ("Het eten blijft warm.", "naamwoordelijk gezegde"), ("Dat meisje heet Noor.", "naamwoordelijk gezegde"), ("De film bleek spannend.", "naamwoordelijk gezegde"),
           ("Mijn broer is naar huis gegaan.", "werkwoordelijk gezegde"), ("De kinderen spelen buiten.", "werkwoordelijk gezegde"), ("Wij hebben gezwommen.", "werkwoordelijk gezegde"),
           ("Het boek wordt gelezen.", "werkwoordelijk gezegde"), ("Opa is in de tuin.", "werkwoordelijk gezegde"), ("Zij lacht hard.", "werkwoordelijk gezegde"),
           ("Hij blijft thuis.", "werkwoordelijk gezegde"), ("Het werd laat.", "naamwoordelijk gezegde"),
           ("De taart smaakt zoet.", "werkwoordelijk gezegde"), ("Mijn oom is piloot.", "naamwoordelijk gezegde"), ("De deur blijft dicht.", "naamwoordelijk gezegde"),
           ("Het blijkt een vergissing.", "naamwoordelijk gezegde"), ("Wij worden morgen opgehaald.", "werkwoordelijk gezegde"), ("Zij is op school.", "werkwoordelijk gezegde"),
           ("Hij heet Daan.", "naamwoordelijk gezegde"), ("De hond schijnt ziek.", "naamwoordelijk gezegde"), ("Ze blijven bij oma slapen.", "werkwoordelijk gezegde"),
           ("Het water wordt warm.", "naamwoordelijk gezegde"), ("De auto wordt gerepareerd.", "werkwoordelijk gezegde"), ("Het feest was gezellig.", "naamwoordelijk gezegde")]

KOMMA = [("Ik heb appels, peren en bananen gekocht.", ["Ik heb appels peren en bananen gekocht.", "Ik heb appels, peren, en, bananen gekocht.", "Ik heb, appels, peren en bananen gekocht."],
          "Tussen opsommingen komt een komma, maar niet voor en."),
         ("Als het regent, blijven we binnen.", ["Als het regent blijven, we binnen.", "Als, het regent blijven we binnen.", "Als het, regent blijven we binnen."],
          "Een komma tussen bijzin en hoofdzin als de bijzin vooraan staat."),
         ("Sam, mijn broer, speelt voetbal.", ["Sam mijn broer, speelt voetbal.", "Sam, mijn broer speelt, voetbal.", "Sam, mijn, broer speelt voetbal."],
          "Een bijstelling staat tussen komma’s."),
         ("Lisa, kom je ook?", ["Lisa kom, je ook?", "Lisa kom je, ook?", "Lisa, kom, je ook?"], "Een aanspreking krijgt een komma."),
         ("Ik wilde komen, maar ik was ziek.", ["Ik wilde, komen maar ik was ziek.", "Ik wilde komen maar, ik was ziek.", "Ik, wilde komen maar ik was ziek."],
          "Een komma voor maar tussen twee hoofdzinnen."),
         ("Ja, dat klopt.", ["Ja dat, klopt.", "Ja dat klopt,.", "Ja, dat, klopt."], "Na ja of nee aan het begin komt een komma."),
         ("Na het eten, dat heerlijk was, gingen we wandelen.", ["Na het eten dat heerlijk was gingen, we wandelen.", "Na, het eten dat heerlijk was, gingen we wandelen.", "Na het eten, dat heerlijk was gingen, we wandelen."],
          "Een uitbreidende bijzin staat tussen komma’s."),
         ("Hij is moe, want hij heeft slecht geslapen.", ["Hij is moe want, hij heeft slecht geslapen.", "Hij, is moe want hij heeft slecht geslapen.", "Hij is, moe want hij heeft slecht geslapen."],
          "Een komma voor want tussen twee hoofdzinnen."),
         ("Ze kocht een grote, rode, zachte trui.", ["Ze kocht een grote rode, zachte, trui.", "Ze kocht, een grote rode zachte trui.", "Ze kocht een grote, rode zachte, trui."],
          "Tussen gelijkwaardige bijvoeglijke naamwoorden komt een komma."),
         ("Toen ik thuiskwam, was iedereen al weg.", ["Toen ik, thuiskwam was iedereen al weg.", "Toen ik thuiskwam was, iedereen al weg.", "Toen, ik thuiskwam was iedereen al weg."],
          "Een komma na een bijzin vooraan."),
         ("Amsterdam, de hoofdstad van Nederland, trekt veel toeristen.", ["Amsterdam de hoofdstad van Nederland, trekt veel toeristen.", "Amsterdam, de hoofdstad, van Nederland trekt veel toeristen.", "Amsterdam de hoofdstad, van Nederland trekt veel toeristen."],
          "Een bijstelling staat tussen komma’s."),
         ("Nou, dat was een verrassing!", ["Nou dat was, een verrassing!", "Nou dat, was een verrassing!", "Nou, dat, was een verrassing!"], "Na een tussenwerpsel komt een komma."),
         ("Omdat de trein laat was, kwam ik te laat.", ["Omdat, de trein laat was kwam ik te laat.", "Omdat de trein, laat was kwam ik te laat.", "Omdat de trein laat was kwam, ik te laat."], "Een komma na een bijzin vooraan."),
         ("Daan, kun je even helpen?", ["Daan kun je, even helpen?", "Daan kun je even, helpen?", "Daan, kun, je even helpen?"], "Een aanspreking krijgt een komma."),
         ("We zagen koeien, schapen en geiten.", ["We zagen koeien schapen, en geiten.", "We zagen, koeien, schapen en geiten.", "We zagen koeien, schapen, en, geiten."], "Komma’s in een opsomming, niet voor en."),
         ("Het regende, dus we bleven binnen.", ["Het regende dus, we bleven binnen.", "Het, regende dus we bleven binnen.", "Het regende dus we, bleven binnen."], "Een komma tussen twee hoofdzinnen."),
         ("Rex, onze hond, blaft veel.", ["Rex onze hond, blaft veel.", "Rex, onze hond blaft, veel.", "Rex, onze, hond blaft veel."], "Een bijstelling staat tussen komma’s."),
         ("Nee, ik heb geen tijd.", ["Nee ik heb, geen tijd.", "Nee ik, heb geen tijd.", "Nee, ik, heb geen tijd."], "Na nee aan het begin komt een komma."),
         ("Zodra de bel gaat, mogen jullie naar buiten.", ["Zodra, de bel gaat mogen jullie naar buiten.", "Zodra de bel gaat mogen, jullie naar buiten.", "Zodra de bel, gaat mogen jullie naar buiten."], "Een komma na een bijzin vooraan."),
         ("Neem een pen, een schrift en een liniaal mee.", ["Neem een pen een schrift, en een liniaal mee.", "Neem, een pen, een schrift en een liniaal mee.", "Neem een pen, een schrift, en, een liniaal mee."], "Komma’s in een opsomming.")]
LEESTEKEN = [("dubbele punt", "voor een opsomming, uitleg of directe rede"), ("puntkomma", "tussen twee zinnen die bij elkaar horen"),
             ("gedachtestreepje", "voor een toevoeging of onderbreking"), ("haakjes", "om extra informatie die je kunt weglaten"),
             ("aanhalingstekens", "om wat iemand letterlijk zegt"), ("apostrof", "bij weggelaten letters of meervoud zoals foto’s"),
             ("koppelteken", "tussen delen van een samenstelling, zoals zee-egel"), ("trema", "op een klinker die een nieuwe klankgroep begint, zoals in ideeën")]

RIJMSCH = [("aabb", "gepaard rijm"), ("abab", "gekruist rijm"), ("abba", "omarmend rijm"), ("aaaa", "slagrijm of doorlopend rijm")]
RIJMSCH = RIJMSCH[:3]
POEZIE = [("alliteratie", "dezelfde beginklank: wie wat bewaart heeft wat"), ("assonantie", "dezelfde klinker: een kale klapperende kaai"),
          ("eindrijm", "rijm aan het eind van de regels"), ("binnenrijm", "rijm binnen één regel"), ("enjambement", "een zin loopt door over het einde van de regel"),
          ("strofe", "een groepje regels in een gedicht"), ("refrein", "een regel of strofe die steeds terugkomt"), ("versregel", "één regel van een gedicht")]
POEZIE[1] = ("assonantie", "dezelfde klinker in meerdere woorden: de bomen zomen de dromen")
DICHTVORM = [("haiku", "drie regels met 5, 7 en 5 lettergrepen"), ("sonnet", "veertien regels, vaak twee kwatrijnen en twee terzinen"),
             ("limerick", "vijf regels met rijmschema aabba en een grappige clou"), ("elfje", "vijf regels met samen elf woorden"),
             ("kwatrijn", "een strofe of gedicht van vier regels"), ("acrostichon", "de eerste letters van de regels vormen een woord")]

DROG = [("Jij bent pas twaalf, dus jouw mening telt niet.", "persoonlijke aanval"), ("Hij liegt altijd, dus dit klopt ook niet.", "persoonlijke aanval"),
        ("Mijn oom rookte en werd negentig, dus roken is niet ongezond.", "overhaaste generalisatie"),
        ("Twee leerlingen spijbelden, dus alle jongeren zijn lui.", "overhaaste generalisatie"),
        ("Dit is de beste school, omdat er geen betere school is.", "cirkelredenering"), ("Ik heb gelijk, want ik heb altijd gelijk.", "cirkelredenering"),
        ("Een bekende voetballer zegt dat deze zonnebrand het beste is, dus het is zo.", "verkeerd beroep op autoriteit"),
        ("Een zanger vindt dat de economie anders moet, dus dat is waar.", "verkeerd beroep op autoriteit"),
        ("Dat doen we altijd zo, dus het is goed.", "beroep op traditie"), ("Zo deden onze grootouders het ook al, dus het is de beste manier.", "beroep op traditie"),
        ("Iedereen heeft een smartphone, dus jij moet er ook een.", "bandwagon (iedereen doet het)"), ("Alle klasgenoten gaan, dus het is een goed idee.", "bandwagon (iedereen doet het)"),
        ("Als we de bel later laten gaan, wil straks niemand meer naar school.", "hellend vlak"), ("Als je één snoepje eet, eet je straks de hele dag snoep.", "hellend vlak")]
ARG = [("standpunt", "wat de schrijver vindt"), ("argument", "een reden die het standpunt steunt"), ("tegenargument", "een reden tegen het standpunt"),
       ("weerlegging", "je laat zien dat een tegenargument niet klopt"), ("conclusie", "het standpunt aan het eind nog eens herhaald"),
       ("drogreden", "een argument dat logisch lijkt, maar niet klopt"), ("feitelijk argument", "een argument met cijfers of feiten"),
       ("voorbeeld als argument", "een argument met een ervaring of geval")]

LIT = [("Karel ende Elegast", "middeleeuwen"), ("Van den vos Reynaerde", "middeleeuwen"), ("Elckerlijc", "middeleeuwen"), ("Beatrijs", "middeleeuwen"),
       ("Gijsbrecht van Aemstel (Vondel)", "Gouden Eeuw"), ("De Spaanschen Brabander (Bredero)", "Gouden Eeuw"), ("De Warenar (Hooft)", "Gouden Eeuw"),
       ("Sara Burgerhart (Wolff en Deken)", "Verlichting"), ("Camera Obscura (Hildebrand)", "Romantiek"), ("Max Havelaar (Multatuli)", "negentiende eeuw (1860)"),
       ("Mei (Gorter)", "Tachtigers"), ("Het achterhuis (Anne Frank)", "Tweede Wereldoorlog"), ("De avonden (Reve)", "na de oorlog"),
       ("De aanslag (Mulisch)", "na de oorlog"), ("Oeroeg (Hella Haasse)", "na de oorlog"), ("De donkere kamer van Damokles (Hermans)", "na de oorlog")]
LITGRP = {"middeleeuwse werken": ["Karel ende Elegast", "Van den vos Reynaerde", "Elckerlijc", "Beatrijs", "Lanseloet van Denemerken"],
          "werken uit de Gouden Eeuw": ["Gijsbrecht van Aemstel", "De Spaanschen Brabander", "De Warenar", "Granida"],
          "werken van na 1945": ["De avonden", "De aanslag", "Oeroeg", "De donkere kamer van Damokles", "Het achterhuis"]}
AUTEUR = [("Max Havelaar", "Multatuli"), ("De avonden", "Gerard Reve"), ("De aanslag", "Harry Mulisch"), ("Oeroeg", "Hella Haasse"),
          ("De donkere kamer van Damokles", "Willem Frederik Hermans"), ("Gijsbrecht van Aemstel", "Joost van den Vondel"), ("De Spaanschen Brabander", "Gerbrand Bredero"),
          ("Camera Obscura", "Hildebrand"), ("Sara Burgerhart", "Betje Wolff en Aagje Deken"), ("Het achterhuis", "Anne Frank"), ("Jip en Janneke", "Annie M.G. Schmidt"),
          ("Kaas", "Willem Elsschot"), ("Het Bittere Kruid", "Marga Minco"), ("Tonio", "A.F.Th. van der Heijden")]
LITTF = (["Van den vos Reynaerde is een middeleeuws dierenverhaal.", "Max Havelaar verscheen in 1860.", "Vondel schreef Gijsbrecht van Aemstel.",
          "De Tachtigers vonden gevoel en schoonheid belangrijk.", "De avonden is geschreven door Gerard Reve."],
         [("Max Havelaar is geschreven door Vondel.", "Max Havelaar is geschreven door Multatuli."), ("Karel ende Elegast speelt in de twintigste eeuw.", "Het is een middeleeuws verhaal."),
          ("De Gouden Eeuw was in de negentiende eeuw.", "De Gouden Eeuw was in de zeventiende eeuw."), ("Het achterhuis is een roman van Hella Haasse.", "Het is het dagboek van Anne Frank.")])

STIJLF = [("pleonasme", "een woord herhaalt een eigenschap die al in het andere woord zit: een witte schimmel"),
          ("tautologie", "twee woorden met dezelfde betekenis naast elkaar: alleen maar"),
          ("contaminatie", "twee uitdrukkingen door elkaar gehaald: ik ben bang dat het lukt (vrees + hoop)"),
          ("dubbele ontkenning", "twee ontkenningen in één zin: niemand heeft niets gezien"),
          ("anglicisme", "een Engelse constructie in het Nederlands: dat maakt geen sense"), ("verkeerde verwijzing", "een verwijswoord dat niet past: het team, die won"),
          ("foute samentrekking", "woorden weglaten die verschillende functies hebben: hij is en blijft mijn vriend (goed), ik heb en ga naar huis (fout)")]
STIJLV = [("een witte schimmel", "pleonasme"), ("een ronde cirkel", "pleonasme"), ("doodgewone dood", "pleonasme"), ("alleen maar", "tautologie"),
          ("reeds al", "tautologie"), ("enkel en alleen", "tautologie"), ("Dat maakt geen sense.", "anglicisme"), ("Het team, die verloor.", "verkeerde verwijzing"),
          ("Het meisje, die daar loopt.", "verkeerde verwijzing"), ("Niemand heeft niets gezien.", "dubbele ontkenning"), ("Ik ben bang dat het lukt.", "contaminatie"),
          ("Dat kost een vermogen geld.", "pleonasme")]
STIJLV += [("een oude grijsaard", "pleonasme"), ("vloeibaar water", "pleonasme"), ("echt waar en heus", "tautologie"),
           ("Hij heeft het nooit niet gedaan.", "dubbele ontkenning"), ("Ik ben niet onaardig.", "dubbele ontkenning"), ("Ik loop de hond uit.", "anglicisme"), ("Het bedrijf, die failliet ging.", "verkeerde verwijzing"), ("zonder enige twijfel nooit", "dubbele ontkenning")]
STIJLV = [x for x in STIJLV if x[0] not in ("Ik ben niet onaardig.", "zonder enige twijfel nooit", "echt waar en heus", "Ik loop de hond uit.")]
STIJLV += [("Dat maakt geen verschil uit.", "contaminatie"), ("Ik heb een goede tijd gehad.", "anglicisme"), ("eventueel misschien", "tautologie")]
STIJLV = [x for x in STIJLV if x[0] != "Dat kost een vermogen geld."]
REGISTER = {"formele taal": ["Geachte heer De Vries,", "Met vriendelijke groet,", "Hierbij deel ik u mee dat …", "Ik verzoek u vriendelijk …", "Graag ontvang ik uw reactie.", "Hoogachtend,", "Wilt u mij laten weten of …", "Excuses voor het ongemak."],
            "informele taal": ["Hoi Sam!", "Doei!", "Groetjes,", "Hé, kom je ook?", "Laters!", "Kun je me even appen?", "Haha, wat grappig!", "Tot zo!"]}
SPREEK = [("effe", "even"), ("ff", "even"), ("tog", "toch"), ("hun hebben", "zij hebben"), ("groter als", "groter dan"), ("me boek", "mijn boek"),
          ("ik heb het gedaan gehad", "ik had het gedaan"), ("die huis", "dat huis"), ("wat voor jas", "welke jas"), ("zo’n mooie", "zo’n mooie")]
SPREEK += [("dat boek wat ik lees", "dat boek dat ik lees"), ("hun zeggen", "zij zeggen"), ("beter als jij", "beter dan jij"), ("me fiets", "mijn fiets"),
           ("as je komt", "als je komt"), ("wie z’n jas", "wiens jas")]
SPREEK = [s for s in SPREEK if s[0] not in ("zo’n mooie", "wat voor jas", "ff")]

STRUCT = [("probleem-oplossingstructuur", "een probleem, oorzaken en mogelijke oplossingen"), ("verklaringsstructuur", "een verschijnsel en de verklaring ervan"),
          ("voor- en nadelenstructuur", "de voordelen en nadelen van iets"), ("aspectenstructuur", "verschillende kanten van één onderwerp"),
          ("chronologische structuur", "gebeurtenissen in de volgorde van de tijd"), ("betoogstructuur", "een standpunt met argumenten"),
          ("vraag-antwoordstructuur", "een vraag en het antwoord daarop"), ("verleden-heden-toekomststructuur", "hoe iets was, is en wordt")]
STRUCTV = [("Waarom is het zeewater zout? De zee krijgt zout uit rivieren en gesteenten.", "verklaringsstructuur"),
           ("Er ligt te veel plastic op straat. Oorzaak: te weinig vuilnisbakken. Oplossing: meer bakken plaatsen.", "probleem-oplossingstructuur"),
           ("Een smartphone is handig, maar je raakt er ook snel door afgeleid.", "voor- en nadelenstructuur"),
           ("Over de olifant: zijn uiterlijk, zijn voedsel, zijn leefgebied en zijn vijanden.", "aspectenstructuur"),
           ("In 1940 viel Duitsland Nederland binnen, in 1945 werd het land bevrijd.", "chronologische structuur"),
           ("Scholen moeten later beginnen. Ten eerste slapen jongeren langer, ten tweede leren ze beter.", "betoogstructuur"),
           ("Hoe ontstaat een regenboog? Zonlicht breekt in regendruppels.", "vraag-antwoordstructuur"),
           ("Vroeger schreven we brieven, nu mailen we en later praten we misschien met computers.", "verleden-heden-toekomststructuur"),
           ("Veel jongeren slapen te weinig door hun telefoon. Een oplossing: de telefoon ’s nachts buiten de slaapkamer leggen.", "probleem-oplossingstructuur"),
           ("Hoe komt het dat bladeren in de herfst verkleuren? Het groene bladgroen wordt afgebroken.", "verklaringsstructuur"),
           ("Een elektrische auto is stil en schoon, maar hij is duur en de accu raakt snel leeg.", "voor- en nadelenstructuur"),
           ("De Waddenzee: het ontstaan, de dieren, het toerisme en de bescherming.", "aspectenstructuur"),
           ("Eerst plant de boer de aardappels, daarna groeien ze en in september worden ze gerooid.", "chronologische structuur"),
           ("Huisdieren horen niet in een klaslokaal. Ze geven onrust en sommige kinderen zijn allergisch.", "betoogstructuur"),
           ("Waarom heeft de zebra strepen? Onderzoekers denken dat strepen vliegen op afstand houden.", "vraag-antwoordstructuur"),
           ("Honderd jaar geleden reisde je per trein, nu per vliegtuig en straks misschien per hyperloop.", "verleden-heden-toekomststructuur")]

BRIEF = [("Geachte mevrouw Jansen,", "formele aanhef"), ("Beste Daan,", "informele aanhef"), ("Hoi Lisa,", "informele aanhef"), ("Geachte heer, mevrouw,", "formele aanhef"),
         ("Met vriendelijke groet,", "formele afsluiting"), ("Hoogachtend,", "formele afsluiting"), ("Groetjes,", "informele afsluiting"), ("Liefs,", "informele afsluiting"),
         ("Geachte heer De Vries,", "formele aanhef"), ("Hallo allemaal,", "informele aanhef"), ("Met hartelijke groet,", "formele afsluiting"), ("Doei!", "informele afsluiting"),
         ("Hé Noor,", "informele aanhef"), ("Vriendelijke groet,", "formele afsluiting")]
BRIEFTF = (["In een formele brief schrijf je u.", "Na de aanhef komt een komma.", "Het onderwerp van een e-mail is kort en duidelijk.", "Je begint een zakelijke e-mail met Geachte of Beste."],
           [("In een formele brief schrijf je je en jij.", "Je schrijft u."), ("Een formele brief begin je met Hoi.", "Begin met Geachte."),
            ("Na Met vriendelijke groet zet je een punt.", "Je zet een komma."), ("Een e-mail heeft nooit een onderwerp.", "Een e-mail heeft altijd een onderwerp.")])

HERKOMST = [("bureau", "Frans"), ("trottoir", "Frans"), ("paraplu", "Frans"), ("cadeau", "Frans"), ("restaurant", "Frans"), ("computer", "Engels"),
            ("weekend", "Engels"), ("sorry", "Engels"), ("tablet", "Engels"), ("chatten", "Engels"), ("pisang", "Maleis"), ("toko", "Maleis"),
            ("amok", "Maleis"), ("piekeren", "Maleis"), ("pakhuis", "Nederlands"), ("kindergarten", "Duits"), ("überhaupt", "Duits"), ("sowieso", "Duits"),
            ("tafel", "Latijn"), ("school", "Latijn"), ("katoen", "Arabisch"), ("suiker", "Arabisch"), ("alcohol", "Arabisch"), ("matroos", "Frans")]
HERKOMST = [h for h in HERKOMST if h[0] not in ("pakhuis", "überhaupt")]
VARIATIE = [("dialect", "een streektaal met eigen woorden en uitspraak, zoals Twents"), ("Fries", "een officiële tweede taal in Nederland"),
            ("leenwoord", "een woord dat uit een andere taal is overgenomen"), ("neologisme", "een nieuw woord, zoals appen of hamsteren"),
            ("jongerentaal", "taal die jongeren onderling gebruiken, zoals chill of bro"), ("archaïsme", "een ouderwets woord, zoals thans of weldra"),
            ("Standaardnederlands", "de taal zoals die in woordenboeken en op school wordt gebruikt"), ("verkleinwoord", "woord met -je, -tje, -pje")]
VARIATIE = VARIATIE[:7]


def g9():
    return [
        I("G", "woordsoorten-en-voornaamwoorden", "Woordsoorten en voornaamwoorden", "Woordsoorten",
          "Woordsoorten benoemen, ook bijwoorden, voorzetsels, telwoorden en de soorten voornaamwoorden.",
          "woordsoorten en soorten voornaamwoorden herkennen",
          "Elke woordsoort heeft een taak.", "Persoonlijk, bezittelijk, aanwijzend, vragend, wederkerend en onbepaald: zo verschillen voornaamwoorden.",
          ["Zelfstandige naamwoorden, werkwoorden en bijvoeglijke naamwoorden ken je al. Bijwoorden zeggen iets over een werkwoord of bijvoeglijk naamwoord: hij loopt snel, erg warm.",
           "Voorzetsels geven een plaats of verhouding: in, op, onder, naar, met. Telwoorden geven een aantal of volgorde: drie, eerste.",
           "Voornaamwoorden: persoonlijk (ik, hem), bezittelijk (mijn, hun), aanwijzend (deze, die), vragend (wie, welke), wederkerend (zich) en onbepaald (iemand, niets)."],
          [("Welk voornaamwoord is <b>hun</b> in: Dat is hun huis?", ["Van wie is het huis?"], "bezittelijk voornaamwoord"),
           ("Welke woordsoort is <b>snel</b> in: Zij loopt snel?", ["Zegt iets over loopt."], "bijwoord")],
          [("Hun hebben gelijk.", "Zij hebben gelijk: hun is geen onderwerp."), ("Snel is altijd een bijvoeglijk naamwoord.", "In 'zij loopt snel' is snel een bijwoord.")],
          [("Wat is het verschil tussen een bijwoord en een bijvoeglijk naamwoord?", "Een bijvoeglijk naamwoord hoort bij een zelfstandig naamwoord (de snelle auto), een bijwoord bij een werkwoord (hij rijdt snel)."),
           ("Is die altijd een aanwijzend voornaamwoord?", "Nee. In 'de man die daar loopt' is die een betrekkelijk voornaamwoord.")],
          lambda K: S5(K, [("Welke woordsoort?", [(K.F(G.mark_name, WSK, {k: v for k, v in WSKL.items() if k in ("zn", "ww", "bn", "bw", "vz", "tw", "lw")}), 20)]),
                           ("Soorten voornaamwoorden", VNW, "Wat voor voornaamwoord is ‘{k}’?", "Welk woord is een {v}?", dict(match=False)),
                           ("Voornaamwoorden in zinnen", [(K.F(G.mark_name, WSK, {k: v for k, v in WSKL.items() if k in ("pers", "bez", "aanw", "vrag", "wed", "onb", "wedk")}), 20)])],
                       ["Mijn is een bezittelijk voornaamwoord.", "In 'hij loopt snel' is snel een bijwoord.", "Drie is een telwoord.", "Zich is een wederkerend voornaamwoord."],
                       [("Deze is een persoonlijk voornaamwoord.", "Deze is een aanwijzend voornaamwoord."), ("Onder is een bijwoord.", "Onder is een voorzetsel."),
                        ("Iemand is een bezittelijk voornaamwoord.", "Iemand is een onbepaald voornaamwoord."), ("Hun hebben gelijk is goed Nederlands.", "Het is: zij hebben gelijk.")],
                       "woordsoorten")),
        I("G", "zinsontleding", "Zinsontleding: alle zinsdelen", "Zinsontleding",
          "Een zin redekundig ontleden: persoonsvorm, onderwerp, werkwoordelijk gezegde, lijdend en meewerkend voorwerp en bijwoordelijke bepaling.",
          "alle zinsdelen in een zin benoemen",
          "Stappenplan: pv, ow, gezegde, lv, mv, bwb.", "Eerst de persoonsvorm, dan het onderwerp, dan de rest.",
          ["1. Zoek de persoonsvorm. 2. Zoek het onderwerp. 3. Zoek het werkwoordelijk gezegde (alle werkwoorden).",
           "4. Lijdend voorwerp: wie of wat + gezegde + onderwerp? 5. Meewerkend voorwerp: aan of voor wie?",
           "6. Wat overblijft zijn vaak bijwoordelijke bepalingen: ze vertellen waar, wanneer, hoe of waarom iets gebeurt.",
           "Gebruik de verplaatsproef: wat je samen naar voren kunt zetten, is één zinsdeel."],
          [("Welk zinsdeel is <u>gisteren</u> in: Mijn broer heeft gisteren een fiets gekocht?", ["Wanneer?"], "bijwoordelijke bepaling"),
           ("Lijdend voorwerp in dezelfde zin?", ["Wat heeft mijn broer gekocht?"], "een nieuwe fiets")],
          [("Gisteren is een lijdend voorwerp.", "Gisteren zegt wanneer: bijwoordelijke bepaling."), ("Elk woord is een apart zinsdeel.", "Een zinsdeel kan uit meer woorden bestaan: een nieuwe fiets.")],
          [("Wat is de verplaatsproef?", "Woorden die je samen naar het begin van de zin kunt zetten, vormen één zinsdeel: Een nieuwe fiets heeft mijn broer gekocht."),
           ("Hoe herken je een bijwoordelijke bepaling?", "Ze geeft antwoord op waar, wanneer, hoe of waarom.")],
          lambda K: S5(K, [("Welk zinsdeel?", [(K.F(G.mark_name, ZO, ZOL), 20)]),
                           ("Zoek het lijdend en meewerkend voorwerp", [(K.F(G.mark_find, ZO, ZOL, {"lv": "het lijdend voorwerp", "mv": "het meewerkend voorwerp"}), 20)]),
                           ("Zoek de bijwoordelijke bepaling", [(K.F(G.mark_find, ZO, ZOL, {"bwb": "een bijwoordelijke bepaling", "ow": "het onderwerp"}), 20)])],
                       ["Een zinsdeel kan uit meer woorden bestaan.", "Gisteren is een bijwoordelijke bepaling van tijd.", "Met de verplaatsproef vind je zinsdelen.",
                        "Het meewerkend voorwerp vind je met aan of voor wie."],
                       [("Elk woord is een zinsdeel.", "Een zinsdeel kan meer woorden hebben."), ("Een bijwoordelijke bepaling is altijd één woord.", "Ook in de vakantie is één bijwoordelijke bepaling."),
                        ("Het lijdend voorwerp vind je met: wanneer?", "Wie of wat + gezegde + onderwerp?"), ("Elke zin heeft een lijdend voorwerp.", "Niet elke zin heeft er een.")],
                       "zinsontleding")),
        I("S", "trema-koppelteken-en-hoofdletters", "Trema, koppelteken, apostrof en hoofdletters", "Leestekens in woorden",
          "Woorden goed schrijven met trema, koppelteken en apostrof, en hoofdletters correct gebruiken bij namen en afleidingen.",
          "trema, koppelteken, apostrof en hoofdletters goed gebruiken",
          "Trema bij ideeën, koppelteken bij zee-egel.", "Apostrof bij foto’s; hoofdletter bij Nederlandse.",
          ["Een trema gebruik je als een klinker een nieuwe klankgroep begint en je hem anders verkeerd zou lezen: ideeën, België.",
           "In samenstellingen gebruik je een koppelteken als twee klinkers botsen: zee-egel, na-apen, auto-ongeluk.",
           "Meervoud op een lange klinker aan het eind krijgt een apostrof: foto’s, menu’s. Maar woorden op een stomme e of met een accent niet: cafés, tantes.",
           "Aardrijkskundige namen en woorden die ervan afgeleid zijn, krijgen een hoofdletter: Nederland, Nederlandse, Zuid-Holland."],
          [("ideeen of ideeën?", ["ee-en zou je fout lezen.", "Trema op de e."], "ideeën"), ("zeeegel of zee-egel?", ["Samenstelling: zee + egel."], "zee-egel")],
          [("Belgie", "België"), ("zeeëgel", "zee-egel: in samenstellingen een koppelteken"), ("nederlandse", "Nederlandse")],
          [("Wanneer trema en wanneer koppelteken?", "Bij een samenstelling (zee + egel) een koppelteken. Binnen één woord (ideeën) een trema."),
           ("Waarom ’s ochtends met een apostrof?", "Er zijn letters weggelaten: des ochtends.")],
          lambda K: S5(K, [("Goed geschreven?", [(K.F(spell_cs), 20)]),
                           ("Welke regel?", TREMA_REGEL, "Waarom schrijf je ‘{k}’ zo?", "Bij welk woord hoort de regel: {v}?"),
                           ("Trema of koppelteken?", {"woorden met trema": ["ideeën", "zeeën", "België", "knieën", "naïef", "beïnvloeden", "geïnteresseerd"],
                                                      "woorden met koppelteken": ["zee-egel", "na-apen", "auto-ongeluk", "Zuid-Holland", "zo-even", "radio-omroep"]},
                            "Welk woord hoort bij de {g}?", "Welk woord hoort NIET bij de {g}?")],
                       ["Ideeën schrijf je met een trema.", "Zee-egel schrijf je met een koppelteken.", "Foto’s krijgt een apostrof.", "Nederlandse krijgt een hoofdletter."],
                       [("Zee-egel schrijf je met een trema.", "Je gebruikt een koppelteken."), ("Ideeën schrijf je zonder trema.", "Je schrijft ideeën met een trema."),
                        ("Fotos is goed.", "Je schrijft foto’s."), ("Nederlandse schrijf je met een kleine letter.", "Met een hoofdletter.")], "trema, koppelteken en hoofdletters")),
        I("T", "vertelperspectief-en-verhaalopbouw", "Vertelperspectief en verhaalopbouw", "Verhaalanalyse",
          "Het vertelperspectief (ik-perspectief, personaal, alwetend) en de opbouw van een verhaal (flashback, open einde, thema) herkennen.",
          "het vertelperspectief en begrippen over verhaalopbouw herkennen",
          "Wie vertelt het verhaal?", "Ik-verteller, personale verteller of alwetende verteller.",
          ["Bij het ik-perspectief vertelt een personage zelf: Ik liep naar huis.", "Bij het personale perspectief kijk je mee met één personage, maar de verteller zegt hij of zij.",
           "Een alwetende verteller weet wat alle personages denken en voelen.", "Let ook op de opbouw: is het chronologisch, zijn er flashbacks en is het einde open of gesloten?"],
          [("Noor rende naar huis. Ze was bang dat ze te laat zou komen.", ["Hij/zij-vorm.", "We weten alleen wat Noor denkt."], "personaal perspectief"),
           ("Wat is een flashback?", ["Terug in de tijd."], "een terugblik naar iets wat eerder gebeurde")],
          [("Hij-vorm is altijd alwetend.", "Als je maar met één personage meekijkt, is het personaal."), ("Een open einde is een slecht einde.", "Een open einde laat de lezer zelf nadenken.")],
          [("Wat is het verschil tussen thema en onderwerp?", "Het onderwerp is waar het verhaal over gaat (een verhuizing), het thema is de diepere boodschap (afscheid nemen)."),
           ("Waarom gebruiken schrijvers een flashback?", "Om uit te leggen wat er vroeger gebeurde en waarom een personage zo doet.")],
          lambda K: S5(K, [("Welk perspectief?", PERSP, "Welk vertelperspectief zit in: {k}", "Welke zin heeft een {v}?"),
                           ("Begrippen", VERHAAL, "Wat is een {k}?", "Welk begrip past bij: {v}?"),
                           ("Perspectief en begrippen", VERHAAL[::-1], "Wat betekent ‘{k}’?", "Hoe heet het: {v}?")],
                       ["Bij het ik-perspectief vertelt een personage zelf.", "Een alwetende verteller weet wat iedereen denkt.", "Een flashback gaat terug in de tijd.",
                        "Bij een open einde weet je niet precies hoe het afloopt."],
                       [("Een flashback gaat vooruit in de tijd.", "Een flashback gaat terug in de tijd."), ("Een ik-verteller weet altijd alles.", "Een ik-verteller weet alleen wat hij zelf meemaakt."),
                        ("Het decor is de hoofdpersoon.", "Het decor is de plaats en tijd."), ("Bij een gesloten einde blijven alle vragen open.", "Bij een gesloten einde zijn de vragen beantwoord.")],
                       "verhalen")),
        I("L", "kernzinnen-en-samenvatten", "Kernzinnen en samenvatten", "Samenvatten",
          "De kernzin van een alinea vinden, hoofdzaken van bijzaken onderscheiden en een tekst samenvatten.",
          "de kernzin van een alinea vinden en hoofd- en bijzaken scheiden",
          "De kernzin zegt waar de alinea over gaat.", "Die staat vaak aan het begin. De rest is uitleg, voorbeeld of argument.",
          ["Een alinea gaat over één deelonderwerp. De kernzin vat dat samen en staat vaak aan het begin of het eind.",
           "De andere zinnen geven uitleg, voorbeelden of argumenten: dat zijn bijzaken.", "Een samenvatting is kort, bevat alleen hoofdzaken en is in je eigen woorden geschreven."],
          [("Lees: Fietsen is gezond. Je beweegt je benen en je hart werkt harder. Wat is de kernzin?", ["De andere zinnen leggen uit waarom."], "Fietsen is gezond.")],
          [("De kernzin is de langste zin.", "De kernzin vat de alinea samen, ook als hij kort is."), ("In een samenvatting zet je alle voorbeelden.", "Voorbeelden laat je weg.")],
          [("Staat de kernzin altijd vooraan?", "Vaak wel, maar soms aan het eind of in het midden. Vraag je af: welke zin vat de rest samen?"),
           ("Hoe lang is een samenvatting?", "Ongeveer een kwart tot een derde van de tekst.")],
          lambda K: S5(K, [("Wat is de kernzin?", [(K.F(kern), 12), (K.F(kern_bij), 8)]),
                           ("Hoofdzaak of bijzaak?", {"kernzinnen": kernzin_list(0, 8), "uitleg of voorbeeld": bijzin_list(0, 8)},
                            "Welke zin hoort bij ‘{g}’?", "Welke zin hoort NIET bij ‘{g}’?"),
                           ("Samenvatten", {"goed in een samenvatting": ["hoofdzaken", "eigen woorden", "de kernzinnen", "het onderwerp", "de belangrijkste conclusie", "de titel van de tekst"],
                                            "niet in een samenvatting": ["voorbeelden", "details", "je eigen mening", "lange citaten", "herhalingen", "grapjes uit de tekst"]},
                            "Wat hoort {g}?", "Wat hoort NIET {g}?")],
                       ["Een samenvatting is korter dan de tekst.", "De kernzin vat een alinea samen.", "In een samenvatting laat je voorbeelden weg.", "Je schrijft een samenvatting in je eigen woorden."],
                       [("De kernzin is altijd de laatste zin.", "De kernzin staat vaak vooraan."), ("In een samenvatting geef je je eigen mening.", "Een samenvatting bevat alleen de inhoud van de tekst."),
                        ("Een samenvatting is langer dan de tekst.", "Een samenvatting is korter."), ("Voorbeelden zijn hoofdzaken.", "Voorbeelden zijn bijzaken.")], "samenvatten",
                       mix=[(K.F(kern), 6), (K.G({"kernzinnen": kernzin_list(8, 20), "uitleg of voorbeeld": bijzin_list(8, 20)},
                                              "Welke zin hoort bij ‘{g}’?", "Welke zin hoort NIET bij ‘{g}’?"), 14)])),
    ]


def g10():
    return [
        I("S", "werkwoordspelling-lastige-gevallen", "Werkwoordspelling: lastige gevallen", "Lastige werkwoorden",
          "Lastige werkwoordsvormen goed schrijven: Engelse leenwerkwoorden, verbaast/verbaasd, gebeurt/gebeurd en voltooide deelwoorden als bijvoeglijk naamwoord.",
          "leenwerkwoorden en lastige werkwoordsvormen goed schrijven",
          "Kijk naar de uitspraak van de stam.", "Gedownload (d, want downloadde), gefaxt (t, want faxte). Verbaast (tt) of verbaasd (vd)?",
          ["Bij Engelse werkwoorden kijk je naar de laatste klank van de stam: download → downloadde → gedownload; fax → faxte → gefaxt.",
           "Eindigt de stam op een stomme e, zoals bij racen en skaten? Dan schrijf je die e: geracet, geskatet.",
           "Twijfel je tussen t en d? Bepaal of het tegenwoordige tijd (hij verbaast zich) of voltooid deelwoord (ik ben verbaasd) is."],
          [("Ik heb het bestand ___ (downloaden).", ["Verleden tijd: downloadde.", "Dus d."], "gedownload"),
           ("Het ___ vaak dat de bus te laat is.", ["Tegenwoordige tijd, het + stam + t."], "gebeurt")],
          [("gedownloadt", "gedownload"), ("Ik ben verbaast.", "Ik ben verbaasd (voltooid deelwoord)."), ("geraced", "geracet")],
          [("Waarom geracet met een t?", "De stam is race (je hoort een s). Race + te = racete, dus geracet."),
           ("Hoe weet ik of het verbaast of verbaasd is?", "Zet de zin in een andere tijd. Verandert het woord? Dan is het een persoonsvorm: hij verbaast → hij verbaasde. Anders is het een deelwoord.")],
          lambda K: S5(K, [("Leenwerkwoorden", [(K.F(leenvd), 13), (K.F(G.ww_vd), 7)]),
                           ("T of d?", [(K.F(G.gap, VERWAR), 14), (K.F(G.ww_dt), 6)]), ("Gemengd", [(K.F(G.ww_vd), 7), (K.F(G.ww_dt), 7), (K.F(G.ww_past), 6)])],
                       ["Gedownload schrijf je met een d.", "Gefaxt schrijf je met een t.", "Het gebeurt vaak.", "Ik ben verbaasd."],
                       [("Gedownload schrijf je met dt.", "Gedownload, met d."), ("Ik ben verbaast.", "Ik ben verbaasd."), ("Het gebeurd vaak.", "Het gebeurt vaak."),
                        ("Geraced is goed Nederlands.", "Je schrijft geracet.")], "lastige werkwoorden",
                       mix=[(K.F(G.ww_vd), 6), (K.F(G.ww_dt), 7), (K.F(G.ww_past), 7)])),
        I("G", "naamwoordelijk-gezegde", "Naamwoordelijk en werkwoordelijk gezegde", "Naamwoordelijk gezegde",
          "Koppelwerkwoorden herkennen en het naamwoordelijk gezegde onderscheiden van het werkwoordelijk gezegde.",
          "koppelwerkwoorden en het naamwoordelijk gezegde herkennen",
          "Zijn, worden, blijven, lijken, blijken, schijnen, heten.", "Met een koppelwerkwoord en een eigenschap is het een naamwoordelijk gezegde.",
          ["Een koppelwerkwoord koppelt het onderwerp aan een eigenschap: Mijn broer is ziek.",
           "De koppelwerkwoorden zijn: zijn, worden, blijven, lijken, blijken, schijnen, heten (en dunken).",
           "Het naamwoordelijk gezegde is het koppelwerkwoord met het naamwoordelijk deel (ziek). Is er geen eigenschap? Dan is het een werkwoordelijk gezegde: Mijn broer is naar huis gegaan."],
          [("Mijn broer is ziek.", ["is = koppelwerkwoord", "ziek = eigenschap"], "naamwoordelijk gezegde"),
           ("Opa is in de tuin.", ["In de tuin is een plaats, geen eigenschap."], "werkwoordelijk gezegde")],
          [("Is is altijd een koppelwerkwoord.", "Alleen als er een eigenschap volgt. In 'Opa is in de tuin' niet."), ("Worden is nooit een koppelwerkwoord.", "In 'De lucht wordt donker' wel.")],
          [("Welke koppelwerkwoorden zijn er?", "Zijn, worden, blijven, lijken, blijken, schijnen, heten en dunken. Ezelsbrug: zwijg bliebs."),
           ("Hoe test ik het?", "Kun je het werkwoord vervangen door 'is' en blijft er een eigenschap van het onderwerp? Dan is het een koppelwerkwoord.")],
          lambda K: S5(K, [("Welk gezegde?", GEZTYPE, "Wat voor gezegde heeft de zin: {k}", "Welke zin heeft een {v}?", dict(match=False)),
                           ("Zoek het naamwoordelijk deel", [(K.F(G.mark_find, NGWG, NGL, {"ng": "het naamwoordelijk deel van het gezegde"}), 10),
                                                             (K.F(G.mark_name, NGWG, NGL), 10)]),
                           ("Koppelwerkwoorden", {"koppelwerkwoorden": KOPPEL, "geen koppelwerkwoorden": ["lopen", "hebben", "eten", "gaan", "zeggen", "kopen", "denken", "zitten"]},
                            "Welk werkwoord hoort bij de {g}?", "Welk werkwoord hoort NIET bij de {g}?")],
                       ["Zijn kan een koppelwerkwoord zijn.", "In 'De lucht wordt donker' is wordt een koppelwerkwoord.", "Blijven is een koppelwerkwoord.", "Lopen is geen koppelwerkwoord."],
                       [("Hebben is een koppelwerkwoord.", "Hebben is geen koppelwerkwoord."), ("In 'Opa is in de tuin' staat een naamwoordelijk gezegde.", "In de tuin is geen eigenschap."),
                        ("Lijken is geen koppelwerkwoord.", "Lijken is wel een koppelwerkwoord."), ("Een naamwoordelijk gezegde heeft geen werkwoord.", "Het bevat een koppelwerkwoord.")],
                       "het naamwoordelijk gezegde")),
        I("C", "komma-en-leestekens", "De komma en andere leestekens", "Komma en leestekens",
          "Komma’s goed plaatsen (opsomming, bijzin, bijstelling, aanspreking) en de functie van leestekens kennen.",
          "komma’s en andere leestekens goed gebruiken",
          "Een komma geeft een korte pauze.", "Opsomming, bijzin vooraan, bijstelling en aanspreking krijgen een komma.",
          ["Bij een opsomming zet je komma’s, maar niet voor en of of: appels, peren en bananen.", "Staat een bijzin vooraan? Dan komt er een komma: Als het regent, blijven we binnen.",
           "Een bijstelling staat tussen komma’s: Sam, mijn broer, speelt voetbal. Een aanspreking ook: Lisa, kom je?",
           "Andere leestekens: de dubbele punt (voor een opsomming of uitleg), de puntkomma (tussen nauw verbonden zinnen) en haakjes (voor extra informatie)."],
          [("Ik heb appels peren en bananen gekocht. Waar komt de komma?", ["Opsomming.", "Niet voor en."], "na appels"),
           ("Als het regent blijven we binnen. Waar komt de komma?", ["Bijzin vooraan."], "na regent")],
          [("appels, peren, en bananen", "appels, peren en bananen: geen komma voor en."), ("Sam mijn broer speelt voetbal.", "Sam, mijn broer, speelt voetbal.")],
          [("Komt er een komma voor maar?", "Meestal wel, als er twee hoofdzinnen zijn: Ik wilde komen, maar ik was ziek."),
           ("Wanneer gebruik je een puntkomma?", "Tussen twee zinnen die nauw bij elkaar horen, als een punt te sterk en een komma te zwak is.")],
          lambda K: S5(K, [("Waar staan de komma’s goed?", [(K.F(komma), 12)]),
                           ("Leestekens en hun functie", LEESTEKEN, "Waarvoor gebruik je een {k}?", "Welk leesteken gebruik je {v}?"),
                           ("Kommaregels", KOMMAGRP, "Welke zin is een voorbeeld van {g}?", "Welke zin is GEEN voorbeeld van {g}?")],
                       ["Voor en in een opsomming staat meestal geen komma.", "Een bijstelling staat tussen komma’s.", "Na een bijzin vooraan komt een komma.", "Een aanspreking krijgt een komma."],
                       [("Voor en komt altijd een komma.", "In een opsomming meestal niet."), ("Een bijstelling staat tussen haakjes.", "Tussen komma’s."),
                        ("Een dubbele punt staat aan het eind van een zin.", "Hij staat voor een opsomming, uitleg of directe rede."), ("Een puntkomma vervangt een vraagteken.", "Een puntkomma staat tussen twee nauw verbonden zinnen.")],
                       "leestekens",
                       mix=[(K.F(komma, "Waar staan de komma’s goed?"), 6),
                            (K.G(KOMMAGRP, "Welke zin past bij de regel: {g}?", "Welke zin past NIET bij de regel: {g}?"), 8), (K.P(LEESTEKEN, "Waarvoor dient de {k}?", "Welk leesteken dient {v}?"), 6)])),
        I("T", "poezie", "Poëzie: rijm, klank en dichtvormen", "Poëzie",
          "Rijmschema’s, klankmiddelen (alliteratie, assonantie) en dichtvormen (haiku, sonnet, limerick) herkennen.",
          "rijmschema’s, klankmiddelen en dichtvormen herkennen",
          "Rijmschema: aabb, abab of abba.", "Alliteratie: zelfde beginklank. Haiku: 5-7-5 lettergrepen.",
          ["Een rijmschema geef je aan met letters: aabb is gepaard rijm, abab gekruist rijm en abba omarmend rijm.",
           "Klankmiddelen: alliteratie (zelfde beginklank: wie wat bewaart) en assonantie (zelfde klinker).",
           "Dichtvormen: een haiku heeft drie regels (5-7-5 lettergrepen), een sonnet veertien regels, een limerick vijf regels (aabba)."],
          [("Rijmschema abab heet …", ["De regels rijmen om en om."], "gekruist rijm"), ("Wie wat bewaart, heeft wat.", ["Herhaalde beginklank w."], "alliteratie")],
          [("Een sonnet heeft drie regels.", "Een sonnet heeft veertien regels; een haiku drie."), ("Alliteratie is rijm aan het eind.", "Alliteratie is dezelfde beginklank.")],
          [("Moet een gedicht rijmen?", "Nee. Veel moderne gedichten rijmen niet, maar gebruiken wel klank, beeldspraak en witregels."),
           ("Wat is een enjambement?", "Een zin die doorloopt op de volgende regel.")],
          lambda K: S5(K, [("Rijmschema’s", RIJMSCH + [("aabba", "limerickrijm"), ("geen vast schema", "vrij vers")], "Hoe heet het rijmschema {k}?", "Welk rijmschema hoort bij {v}?"),
                           ("Klank en vorm", POEZIE, "Wat is {k}?", "Welk begrip past bij: {v}?"),
                           ("Dichtvormen", DICHTVORM, "Wat is een {k}?", "Welke dichtvorm heeft: {v}?")],
                       ["Een haiku heeft drie regels.", "Abab is gekruist rijm.", "Alliteratie is dezelfde beginklank.", "Een sonnet heeft veertien regels."],
                       [("Een haiku heeft veertien regels.", "Een haiku heeft drie regels."), ("Aabb is omarmend rijm.", "Aabb is gepaard rijm."),
                        ("Een limerick heeft acht regels.", "Een limerick heeft vijf regels."), ("Elk gedicht moet rijmen.", "Veel gedichten rijmen niet.")], "poëzie")),
        I("C", "betogen-en-drogredenen", "Betogen, argumenten en drogredenen", "Argumenteren",
          "Een betoog opbouwen met standpunt, argumenten en weerlegging, en drogredenen herkennen.",
          "standpunten en argumenten herkennen en drogredenen ontmaskeren",
          "Standpunt + argumenten = betoog.", "Een drogreden lijkt een argument, maar klopt niet.",
          ["Een betoog bestaat uit een standpunt (wat je vindt), argumenten (waarom) en vaak een weerlegging van tegenargumenten.",
           "Sterke argumenten zijn feiten, cijfers, voorbeelden of uitspraken van deskundigen.",
           "Drogredenen zijn foute argumenten: de persoon aanvallen, te snel generaliseren, een cirkelredenering, een verkeerd beroep op een autoriteit of op traditie."],
          [("Jij bent pas twaalf, dus jouw mening telt niet.", ["Het gaat niet over het argument, maar over de persoon."], "persoonlijke aanval"),
           ("Twee leerlingen spijbelden, dus alle jongeren zijn lui.", ["Van twee naar alle."], "overhaaste generalisatie")],
          [("Een standpunt is hetzelfde als een argument.", "Het standpunt is wat je vindt; het argument is waarom."), ("Een bekend persoon heeft altijd gelijk.", "Dat is een verkeerd beroep op autoriteit.")],
          [("Wat is een weerlegging?", "Je noemt een tegenargument en laat zien waarom het niet klopt of minder zwaar weegt."),
           ("Waarom drogredenen herkennen?", "Ze komen veel voor in reclame en discussies. Als je ze herkent, laat je je niet misleiden.")],
          lambda K: S5(K, [("Welke drogreden?", DROG, "Welke drogreden zit in: {k}", "Welke zin bevat een {v}?", dict(match=False)),
                           ("Begrippen", ARG, "Wat is een {k}?", "Welk begrip past bij: {v}?"),
                           ("Argument of drogreden?", {"goede argumenten": ["Uit onderzoek blijkt dat jongeren meer slaap nodig hebben.", "Fietsen is goedkoper dan met de auto gaan.",
                                                                            "In ons dorp zijn vorig jaar twintig ongelukken gebeurd op dit kruispunt.", "Volgens de GGD is bewegen goed voor je gezondheid.",
                                                                            "Met minder auto’s in de stad wordt de lucht schoner.", "Een bibliotheek is gratis voor kinderen, dus iedereen kan lenen.",
                                                                            "Leerlingen die genoeg slapen, halen gemiddeld hogere cijfers.", "Een fietspad voorkomt ongelukken tussen auto’s en fietsers."],
                                                       "drogredenen": [d[0] for d in DROG[::2]]},
                            "Welke zin hoort bij de {g}?", "Welke zin hoort NIET bij de {g}?")],
                       ["Een betoog heeft een standpunt.", "Een argument ondersteunt het standpunt.", "Een persoonlijke aanval is een drogreden.", "Cijfers kunnen een sterk argument zijn."],
                       [("Een persoonlijke aanval is een sterk argument.", "Het is een drogreden."), ("Een betoog heeft nooit argumenten.", "Een betoog heeft argumenten."),
                        ("Een tegenargument steunt je standpunt.", "Een tegenargument gaat ertegen in."), ("Als iets altijd zo was, is het goed.", "Dat is een beroep op traditie: een drogreden.")],
                       "argumenteren")),
    ]


def g11():
    return [
        I("T", "literatuurgeschiedenis", "Literatuurgeschiedenis: van middeleeuwen tot nu", "Literatuurgeschiedenis",
          "Belangrijke werken, schrijvers en periodes uit de Nederlandse literatuurgeschiedenis kennen.",
          "werken aan schrijvers en periodes koppelen",
          "Van middeleeuwen tot na 1945.", "Middeleeuwen, Gouden Eeuw, Verlichting, Romantiek, Tachtigers en na 1945.",
          ["In de middeleeuwen werden verhalen vaak voorgedragen: ridderverhalen (Karel ende Elegast), dierenverhalen (Van den vos Reynaerde) en toneel (Elckerlijc).",
           "In de Gouden Eeuw (17e eeuw) schreven Vondel, Bredero en Hooft. In de Verlichting schreven Wolff en Deken de briefroman Sara Burgerhart.",
           "Multatuli schreef in 1860 Max Havelaar. Na de Tweede Wereldoorlog werden Hermans, Reve en Mulisch de ‘grote drie’."],
          [("Wie schreef Max Havelaar?", ["Pseudoniem van Eduard Douwes Dekker."], "Multatuli"), ("Uit welke periode komt Elckerlijc?", ["Een middeleeuws toneelstuk."], "middeleeuwen")],
          [("Vondel leefde in de middeleeuwen.", "Vondel leefde in de Gouden Eeuw."), ("Het achterhuis is een roman.", "Het is een dagboek.")],
          [("Waarom heet het de Gouden Eeuw?", "In de 17e eeuw bloeiden handel, kunst en literatuur in de Republiek."),
           ("Wie zijn de grote drie?", "Willem Frederik Hermans, Gerard Reve en Harry Mulisch, belangrijke schrijvers na 1945.")],
          lambda K: S5(K, [("Welke periode?", LIT, "Uit welke periode komt {k}?", "Welk werk komt uit de periode: {v}?", dict(match=False)),
                           ("Wie schreef het?", AUTEUR, "Wie schreef {k}?", "Welk werk schreef {v}?"),
                           ("Periodes sorteren", LITGRP, "Welk werk hoort bij de {g}?", "Welk werk hoort NIET bij de {g}?")],
                       LITTF[0], LITTF[1], "literatuurgeschiedenis")),
        I("C", "stijl-en-register", "Stijl en register", "Stijl en register",
          "Formele en informele taal onderscheiden en stijlfouten herkennen: pleonasme, tautologie, contaminatie, dubbele ontkenning, anglicisme.",
          "stijlfouten herkennen en een passend register kiezen",
          "Pas je taal aan je lezer aan.", "Formeel aan een onbekende, informeel aan een vriend. Vermijd stijlfouten.",
          ["Het register is de soort taal die je kiest: formeel (u, Geachte) of informeel (je, Hoi).",
           "Een pleonasme herhaalt een eigenschap: een witte schimmel. Een tautologie zet twee woorden met dezelfde betekenis naast elkaar: alleen maar.",
           "Een contaminatie haalt twee uitdrukkingen door elkaar. Een dubbele ontkenning zegt eigenlijk het omgekeerde."],
          [("Een ronde cirkel", ["Een cirkel is altijd rond."], "pleonasme"), ("Hun hebben het gedaan.", ["Spreektaal."], "zij hebben het gedaan")],
          [("Groter als", "groter dan"), ("Het team, die won", "het team, dat won")],
          [("Mag je hun als onderwerp gebruiken?", "In de spreektaal hoor je het vaak, maar in de schrijftaal is het fout: zij hebben."),
           ("Wat is het verschil tussen pleonasme en tautologie?", "Bij een pleonasme zit de eigenschap al in het woord (witte schimmel). Bij een tautologie zeggen twee woorden hetzelfde (alleen maar).")],
          lambda K: S5(K, [("Welke stijlfout?", STIJLV, "Welke stijlfout zit in: {k}", "Welk voorbeeld is een {v}?", dict(match=False)),
                           ("Begrippen", STIJLF, "Wat is een {k}?", "Welke stijlfout past bij: {v}?"),
                           ("Formeel of informeel?", REGISTER, "Wat hoort bij {g}?", "Wat hoort NIET bij {g}?")],
                       ["Een witte schimmel is een pleonasme.", "Alleen maar is een tautologie.", "In een sollicitatiebrief schrijf je formeel.", "Groter dan is goed Nederlands."],
                       [("Groter als is goed Nederlands.", "Het is groter dan."), ("Hun hebben het gedaan is schrijftaal.", "Zij hebben het gedaan."),
                        ("Een ronde cirkel is een tautologie.", "Het is een pleonasme."), ("In een formele brief schrijf je Hoi.", "Je schrijft Geachte.")], "stijl en register",
                       mix=[(K.P(SPREEK, "Wat is de schrijftaal van ‘{k}’?", None, match=False), 7), (K.P(STIJLV, "Wat voor stijlfout is ‘{k}’?", None, match=False), 7),
                            (K.G(REGISTER, "Welke zin is {g}?", "Welke zin is GEEN {g}?"), 6)])),
        I("L", "tekststructuren", "Tekststructuren", "Tekststructuren",
          "Tekststructuren herkennen: probleem-oplossing, verklaring, voor- en nadelen, aspecten, chronologisch en betoog.",
          "de structuur van een tekst herkennen",
          "Hoe is de tekst opgebouwd?", "Probleem + oplossing, verschijnsel + verklaring, voor- en nadelen …",
          ["Een tekststructuur is de manier waarop een tekst is opgebouwd.", "Kijk naar de kopjes en de signaalwoorden: oorzaak, oplossing, voordeel, nadeel, eerst, daarna.",
           "Als je de structuur kent, kun je de tekst sneller begrijpen en samenvatten."],
          [("Een tekst over waarom het zeewater zout is.", ["Een verschijnsel wordt verklaard."], "verklaringsstructuur"),
           ("Een tekst met voordelen en nadelen van een smartphone.", ["Twee kanten."], "voor- en nadelenstructuur")],
          [("Een probleem-oplossingstructuur bevat alleen een probleem.", "Ook oorzaken en oplossingen."), ("Elke tekst heeft dezelfde structuur.", "Er zijn veel verschillende structuren.")],
          [("Hoe herken ik de structuur?", "Let op de kopjes, de kernzinnen en de signaalwoorden."), ("Kan een tekst meerdere structuren hebben?", "Ja, maar meestal is er één hoofdstructuur.")],
          lambda K: S5(K, [("Welke structuur?", STRUCT, "Wat staat er in een {k}?", "Welke structuur heeft: {v}?"),
                           ("Herken de structuur", STRUCTV, "Welke structuur past bij: {k}", "Welk voorbeeld hoort bij de {v}?", dict(match=False)),
                           ("Signaalwoorden en structuur", {"probleem-oplossing": ["probleem", "oorzaak", "oplossing", "maatregel"], "voor- en nadelen": ["voordeel", "nadeel", "aan de ene kant", "aan de andere kant"],
                                                            "chronologisch": ["eerst", "daarna", "in 1940", "ten slotte"]},
                            "Welk woord past bij de structuur {g}?", "Welk woord past NIET bij de structuur {g}?")],
                       ["Een probleem-oplossingstructuur noemt een probleem en oplossingen.", "Een chronologische structuur volgt de tijd.", "Een betoog heeft een standpunt.",
                        "Kopjes helpen je de structuur te zien."],
                       [("Een chronologische structuur gaat over voor- en nadelen.", "Die volgt de tijd."), ("Een verklaringsstructuur heeft geen verschijnsel.", "Ze verklaart een verschijnsel."),
                        ("Signaalwoorden helpen niet bij de structuur.", "Ze helpen juist."), ("Een aspectenstructuur heeft maar één kant.", "Ze bespreekt verschillende kanten.")], "tekststructuren")),
        I("C", "formele-brief-en-e-mail", "Een formele brief en e-mail", "Formele brief",
          "Een formele brief en e-mail schrijven met de juiste aanhef, opbouw, afsluiting en toon.",
          "de juiste aanhef, afsluiting en toon kiezen in een formele brief of e-mail",
          "Geachte … , Met vriendelijke groet,", "In een formele brief schrijf je u en houd je het kort en beleefd.",
          ["Een formele brief begint met een aanhef zoals Geachte mevrouw Jansen, en eindigt met Met vriendelijke groet, en je naam.",
           "In de eerste alinea zeg je waarom je schrijft. In het middenstuk geef je uitleg. In het slot zeg je wat je verwacht.",
           "Een e-mail heeft een duidelijk onderwerp. Na de aanhef en de afsluiting staat een komma."],
          [("Welke aanhef is formeel?", ["Geachte …"], "Geachte mevrouw Jansen,"), ("Welke afsluiting is formeel?", ["Met vriendelijke groet,"], "Met vriendelijke groet,")],
          [("Hoi meneer de directeur,", "Geachte heer De Vries,"), ("Doei!", "Met vriendelijke groet,")],
          [("Schrijf je u of je?", "In een formele brief aan iemand die je niet kent, schrijf je u."), ("Wat zet je in het onderwerp van een e-mail?", "Kort en duidelijk waar de mail over gaat, bijvoorbeeld: Aanmelding bijbaan.")],
          lambda K: S5(K, [("Aanhef en afsluiting", BRIEF, "Wat is ‘{k}’?", "Welke is een {v}?", dict(match=False)),
                           ("Formeel of informeel?", REGISTER, "Wat past in {g}?", "Wat past NIET in {g}?"),
                           ("Opbouw", [("inleiding", "zeggen waarom je schrijft"), ("middenstuk", "uitleg en details geven"), ("slot", "zeggen wat je verwacht en bedanken"),
                                       ("onderwerpregel", "kort zeggen waar de e-mail over gaat"), ("aanhef", "de persoon begroeten"), ("afsluiting", "de groet aan het eind")],
                            "Wat doe je in de {k}?", "Welk deel is bedoeld om {v}?")],
                       BRIEFTF[0], BRIEFTF[1], "brieven en e-mails")),
        I("G", "taalvariatie-en-leenwoorden", "Taalvariatie en leenwoorden", "Taalvariatie",
          "Taalvariatie (dialect, Fries, jongerentaal, archaïsmen) en leenwoorden uit andere talen herkennen.",
          "taalvariatie en de herkomst van leenwoorden herkennen",
          "Het Nederlands leent woorden uit andere talen.", "Bureau komt uit het Frans, computer uit het Engels, pisang uit het Maleis.",
          ["Het Nederlands heeft in de loop der eeuwen veel woorden overgenomen: uit het Frans (cadeau, trottoir), het Engels (weekend, computer), het Maleis (pisang, piekeren) en het Duits (sowieso).",
           "In Nederland spreken mensen ook dialecten en het Fries, een officiële taal in Friesland.", "Taal verandert: er komen nieuwe woorden (neologismen) bij en oude woorden verdwijnen (archaïsmen)."],
          [("Waar komt het woord <b>piekeren</b> vandaan?", ["Uit de tijd van de kolonies."], "Maleis"), ("Wat is een neologisme?", ["Nieuw woord."], "een nieuw woord, zoals appen")],
          [("Fries is een dialect.", "Fries is een aparte, officiële taal."), ("Leenwoorden zijn fout Nederlands.", "Leenwoorden horen gewoon bij het Nederlands.")],
          [("Waarom heeft het Nederlands veel Franse woorden?", "Frans was lange tijd de taal van de adel en de handel."),
           ("Is jongerentaal slecht?", "Nee, het is een eigen register. Op school en in formele teksten gebruik je wel Standaardnederlands.")],
          lambda K: S5(K, [("Uit welke taal?", HERKOMST, "Uit welke taal komt ‘{k}’?", "Welk woord komt uit het {v}?", dict(match=False)),
                           ("Begrippen", VARIATIE, "Wat is {k}?", "Welk begrip past bij: {v}?"),
                           ("Woorden sorteren", {"Franse leenwoorden": ["bureau", "trottoir", "paraplu", "cadeau", "restaurant"], "Engelse leenwoorden": ["computer", "weekend", "sorry", "tablet", "chatten"],
                                                 "Maleise leenwoorden": ["pisang", "toko", "amok", "piekeren"]},
                            "Welk woord hoort bij de {g}?", "Welk woord hoort NIET bij de {g}?")],
                       ["Bureau is een Frans leenwoord.", "Fries is een officiële taal in Nederland.", "Appen is een neologisme.", "Piekeren komt uit het Maleis."],
                       [("Computer komt uit het Frans.", "Computer komt uit het Engels."), ("Fries is een dialect van het Nederlands.", "Fries is een aparte taal."),
                        ("Een archaïsme is een nieuw woord.", "Een archaïsme is een ouderwets woord."), ("Leenwoorden bestaan niet in het Nederlands.", "Het Nederlands heeft veel leenwoorden.")],
                       "taalvariatie")),
    ]


def UNITS(grade):
    return {"klas-1": g9, "klas-2": g10, "klas-3": g11}[grade]()
