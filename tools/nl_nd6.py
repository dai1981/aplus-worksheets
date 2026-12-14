# -*- coding: utf-8 -*-
"""Nederlands groep 6–8."""
from nl_ned import I, S5
import nl_ned_gen as G
from nl_sci import it
from ela_common import item_cs

KOFSCHIP = {"in ’t kofschip (verleden tijd met -te)": ["werken", "fietsen", "praten", "stoppen", "lachen", "poetsen", "blaffen", "koken", "maken", "hopen",
                                                       "missen", "dansen", "knippen", "rusten", "kussen", "plakken", "straffen", "wachten"],
            "niet in ’t kofschip (verleden tijd met -de)": ["spelen", "horen", "wonen", "bellen", "verven", "reizen", "leven", "huilen", "redden",
                                                            "melden", "leren", "tekenen", "verhuizen", "branden", "roeien", "zaaien", "landen", "beloven"]}

ZD = ["[Mijn broer|ow] [heeft|pv] gisteren een nieuwe fiets [gekocht|wg].", "[De kinderen|ow] [willen|pv] buiten [spelen|wg].",
      "Morgen [gaan|pv] [wij|ow] naar oma [fietsen|wg].", "[De juf|ow] [heeft|pv] het verhaal al [voorgelezen|wg].", "[Ik|ow] [kan|pv] goed [zwemmen|wg].",
      "[Het vliegtuig|ow] [is|pv] om drie uur [geland|wg].", "Vanavond [wil|pv] [mijn zus|ow] een film [kijken|wg].",
      "[Opa|ow] [heeft|pv] de hele middag in de tuin [gewerkt|wg].", "[De hond|ow] [moet|pv] elke dag [wandelen|wg].",
      "[Wij|ow] [hebben|pv] de taart samen [gebakken|wg].", "Gisteren [is|pv] [de bus|ow] te laat [gekomen|wg].", "[Jullie|ow] [mogen|pv] nu [beginnen|wg].",
      "[Noor|ow] [gaat|pv] volgend jaar naar de middelbare school.", "In de zomer [hebben|pv] [we|ow] in een tent [geslapen|wg].",
      "[De bakker|ow] [heeft|pv] vanochtend vers brood [gebakken|wg].", "[Sam|ow] [zal|pv] je morgen [helpen|wg].",
      "Waarom [heb|pv] [jij|ow] niets [gezegd|wg]?", "[Mijn ouders|ow] [zijn|pv] naar Spanje [gevlogen|wg].",
      "[De leerlingen|ow] [moeten|pv] hun huiswerk [maken|wg].", "[Het konijn|ow] [is|pv] uit zijn hok [ontsnapt|wg].",
      "[De winkel|ow] [wordt|pv] om zes uur [gesloten|wg].", "Volgende week [gaan|pv] [wij|ow] [verhuizen|wg].",
      "[Lisa|ow] [heeft|pv] een mooi gedicht [geschreven|wg].", "[De vogels|ow] [zijn|pv] naar het zuiden [vertrokken|wg]."]
ZDL = {"pv": "persoonsvorm", "ow": "onderwerp", "wg": "werkwoord (geen persoonsvorm)", "x": "lidwoord"}

SPREKERS = [("Lisa", "zegt"), ("Daan", "roept"), ("De juf", "vraagt"), ("Opa", "zegt"), ("Mama", "zegt"), ("Sam", "fluistert"), ("Noor", "vraagt")]
UITSPRAKEN = [("Ik heb honger.", "."), ("Kom je mee naar buiten?", "?"), ("Wat een mooie dag!", "!"), ("We gaan morgen naar het strand.", "."),
              ("Heb jij mijn pen gezien?", "?"), ("Pas op voor de auto!", "!"), ("Ik ben mijn sleutel kwijt.", "."), ("Hoe laat begint de film?", "?"),
              ("Morgen is het mijn verjaardag.", "."), ("Wie wil er ijs?", "?"), ("Wat ben je laat!", "!"), ("De hond is weggelopen.", ".")]


def rede(R):
    """Lisa zegt: ‘Ik heb honger.’"""
    sp, ww = R.choice(SPREKERS)
    if ww == "vraagt":
        cands = [u for u in UITSPRAKEN if u[1] == "?"]
    else:
        cands = [u for u in UITSPRAKEN if u[1] != "?"]
    zin, _ = R.choice(cands)
    good = "%s %s: ‘%s’" % (sp, ww, zin)
    bad = ["%s %s ‘%s’" % (sp, ww, zin), "%s %s: %s" % (sp, ww, zin), "%s %s: ‘%s’" % (sp, ww, zin[0].lower() + zin[1:]),
           "%s %s: ‘%s’." % (sp, ww, zin[:-1])]
    ws = G.pick4(R, good, bad)
    return item_cs("Welke zin is goed geschreven?", good, ws,
                   "Na zegt of vraagt komt een dubbele punt. De woorden van de spreker staan tussen aanhalingstekens en beginnen met een hoofdletter: %s" % good) if ws else None


def rede_achter(R):
    """‘Ik heb honger,’ zegt Lisa."""
    sp, ww = R.choice([s for s in SPREKERS if s[1] != "vraagt"])
    zin, t = R.choice([u for u in UITSPRAKEN if u[1] == "."])
    body = zin[:-1]
    good = "‘%s,’ %s %s." % (body, ww, sp if sp[0].isupper() and sp not in ("De juf",) else sp)
    good = good.replace("zegt De juf", "zegt de juf").replace("roept De juf", "roept de juf")
    bad = ["‘%s.’ %s %s." % (body, ww, sp), "‘%s’, %s %s." % (body, ww, sp), "‘%s,’ %s %s." % (body, ww.capitalize(), sp), "‘%s’ %s %s." % (body, ww, sp)]
    bad = [x.replace(" De juf", " de juf") for x in bad]
    ws = G.pick4(R, good, bad)
    return item_cs("Welke zin is goed geschreven?", good, ws,
                   "Staat de spreker achter de zin, dan wordt de punt een komma binnen de aanhalingstekens: %s" % good) if ws else None


GEZEGDEN = [("de kat uit de boom kijken", "eerst afwachten hoe iets afloopt"), ("met de deur in huis vallen", "meteen zeggen waar het om gaat"),
            ("de koe bij de hoorns vatten", "een probleem moedig aanpakken"), ("een kat in de zak kopen", "iets kopen dat tegenvalt"),
            ("de spijker op de kop slaan", "precies het goede zeggen"), ("iemand een hart onder de riem steken", "iemand moed geven"),
            ("twee vliegen in één klap slaan", "twee dingen tegelijk bereiken"), ("door de mand vallen", "betrapt worden"),
            ("de draad kwijt zijn", "niet meer weten waar je was"), ("in de wolken zijn", "heel blij zijn"), ("op hete kolen zitten", "ongeduldig wachten"),
            ("iets uit je duim zuigen", "iets verzinnen"), ("met je mond vol tanden staan", "niets weten te zeggen"), ("de handen uit de mouwen steken", "hard aan het werk gaan"),
            ("een oogje in het zeil houden", "goed opletten"), ("de kool en de geit sparen", "iedereen tevreden willen houden"), ("tegen de lamp lopen", "betrapt worden"),
            ("iemand de les lezen", "iemand flink berispen"), ("je hart vasthouden", "bang zijn voor wat er gaat gebeuren"), ("de bloemetjes buiten zetten", "uitbundig feestvieren"),
            ("water bij de wijn doen", "toegeven"), ("het hoofd boven water houden", "het net redden"), ("iemand voor de gek houden", "iemand bedriegen voor de grap")]
GEZEGDEN = [g for g in GEZEGDEN if g[0] != "tegen de lamp lopen"]
SPREEKW = [("Wie het laatst lacht, lacht het best.", "Je weet pas aan het eind wie echt wint."), ("Oefening baart kunst.", "Door veel te oefenen word je ergens goed in."),
           ("Haastige spoed is zelden goed.", "Als je te snel werkt, maak je fouten."), ("Beter laat dan nooit.", "Het is beter om iets laat te doen dan helemaal niet."),
           ("Wie niet waagt, die niet wint.", "Je moet soms iets durven om iets te bereiken."), ("Al doende leert men.", "Je leert het meest door het te doen."),
           ("Een ongeluk komt zelden alleen.", "Na één tegenvaller volgen er vaak meer."), ("Oost west, thuis best.", "Thuis voel je je het fijnst."),
           ("Stille wateren hebben diepe gronden.", "Rustige mensen denken vaak veel na."), ("Wie A zegt, moet ook B zeggen.", "Als je ergens aan begint, moet je het afmaken."),
           ("De appel valt niet ver van de boom.", "Kinderen lijken op hun ouders."), ("Na regen komt zonneschijn.", "Na een moeilijke tijd komt weer een goede tijd.")]

LVMV = ["[Lisa|ow] [geeft|pv] [haar moeder|mv] [een bos bloemen|lv].", "[De juf|ow] [leest|pv] [de klas|mv] [een spannend verhaal|lv] voor.",
        "[Opa|ow] [koopt|pv] [een nieuwe fiets|lv].", "[Ik|ow] [stuur|pv] [mijn vriend|mv] [een kaart|lv].", "[Daan|ow] [heeft|pv] [zijn huiswerk|lv] gemaakt.",
        "[Wij|ow] [bakken|pv] [een taart|lv] voor oma.", "[De postbode|ow] [brengt|pv] [de buren|mv] [een pakketje|lv].", "[Mijn zus|ow] [eet|pv] [een appel|lv].",
        "Gisteren [vertelde|pv] [Sam|ow] [ons|mv] [een grap|lv].", "[De kok|ow] [snijdt|pv] [de uien|lv].", "[Noor|ow] [leent|pv] [haar vriendin|mv] [een boek|lv].",
        "[Papa|ow] [wast|pv] [de auto|lv].", "[De koning|ow] [gaf|pv] [de ridder|mv] [een zwaard|lv].", "[Wij|ow] [hebben|pv] [een hond|lv].",
        "[De trainer|ow] [legt|pv] [de spelers|mv] [de regels|lv] uit.", "[Ik|ow] [heb|pv] [de deur|lv] dichtgedaan.", "[Mama|ow] [schenkt|pv] [de gasten|mv] [koffie|lv] in.",
        "[De leerlingen|ow] [schrijven|pv] [een brief|lv].", "[Jij|ow] [geeft|pv] [de plantjes|mv] [water|lv].", "[De dokter|ow] [geeft|pv] [de patiënt|mv] [een pil|lv].",
        "[Oma|ow] [breit|pv] [een sjaal|lv] voor mij.", "[De buurman|ow] [maait|pv] [het gras|lv].", "Morgen [laat|pv] [ik|ow] [jou|mv] [mijn tekening|lv] zien.",
        "[De meester|ow] [heeft|pv] [de klas|mv] [een opdracht|lv] gegeven.", "[Sinterklaas|ow] [brengt|pv] [de kinderen|mv] [cadeaus|lv].",
        "[Ik|ow] [vertel|pv] [mijn opa|mv] [een geheim|lv].", "[Mijn buurvrouw|ow] [leent|pv] [ons|mv] [haar ladder|lv].", "[De ober|ow] [brengt|pv] [de gasten|mv] [het menu|lv].",
        "[Daan|ow] [geeft|pv] [de hond|mv] [een bot|lv].", "[De juf|ow] [stuurt|pv] [de ouders|mv] [een brief|lv].", "[Oma|ow] [geeft|pv] [mij|mv] [een zoen|lv].",
        "[Wij|ow] [bieden|pv] [de nieuwe buren|mv] [een taart|lv] aan.", "[De burgemeester|ow] [geeft|pv] [de winnaar|mv] [een beker|lv].",
        "[Lisa|ow] [schrijft|pv] [haar tante|mv] [een kaart|lv].", "[De gids|ow] [laat|pv] [de toeristen|mv] [de molen|lv] zien.",
        "[Papa|ow] [leest|pv] [mijn broertje|mv] [een sprookje|lv] voor.", "[Noor|ow] [vraagt|pv] [de juf|mv] [een nieuw schrift|lv].",
        "[De verkoper|ow] [geeft|pv] [de klant|mv] [het wisselgeld|lv].", "[Jij|ow] [stuurt|pv] [je vriendin|mv] [een berichtje|lv]."]
LVL = {"ow": "onderwerp", "pv": "persoonsvorm", "lv": "lijdend voorwerp", "mv": "meewerkend voorwerp"}

VERWIJS = [("Lisa heeft een hond. <b>Hij</b> heet Max.", "Hij", "de hond", ["Lisa", "Max", "de kat"]),
           ("Daan en Sam gaan naar het park. Daar spelen <b>ze</b> voetbal.", "ze", "Daan en Sam", ["het park", "voetbal", "de buren"]),
           ("De juf las een boek voor. <b>Het</b> was erg spannend.", "Het", "het boek", ["de juf", "de klas", "het voorlezen"]),
           ("Opa kocht een fiets. <b>Die</b> was rood.", "Die", "de fiets", ["opa", "de winkel", "het geld"]),
           ("Noor woont in Gouda. <b>Daar</b> is een grote kaasmarkt.", "Daar", "in Gouda", ["bij Noor", "op de markt", "in het huis"]),
           ("Mijn zus en ik maken een taart. <b>Wij</b> bakken hem samen.", "Wij", "mijn zus en ik", ["de taart", "mama en papa", "de oven"]),
           ("Er lag een appel op tafel. Sam pakte <b>hem</b> en at hem op.", "hem", "de appel", ["Sam", "de tafel", "het bord"]),
           ("De kinderen zagen een vos. <b>Hij</b> rende het bos in.", "Hij", "de vos", ["de kinderen", "het bos", "de jager"]),
           ("Mama belde de dokter. <b>Zij</b> had buikpijn.", "Zij", "mama", ["de dokter", "de buikpijn", "de apotheek"]),
           ("Het regende de hele dag. <b>Daardoor</b> bleven we binnen.", "Daardoor", "omdat het regende", ["omdat we binnen waren", "de hele dag", "het weer van morgen"]),
           ("We gingen naar het museum. <b>Daarna</b> aten we pannenkoeken.", "Daarna", "na het museumbezoek", ["voor het museumbezoek", "tijdens het eten", "de volgende dag"]),
           ("De vogels bouwen een nest. <b>Het</b> zit hoog in de boom.", "Het", "het nest", ["de vogels", "de boom", "het ei"]),
           ("Mijn opa heeft veel boeken. <b>Die</b> staan in een grote kast.", "Die", "de boeken", ["mijn opa", "de kast", "de verhalen"]),
           ("Lisa vroeg aan Noor of <b>zij</b> mee wilde.", "zij", "Noor", ["Lisa", "de juf", "de moeder"]),
           ("De bakker opent om zeven uur. <b>Dan</b> zijn de broodjes nog warm.", "Dan", "om zeven uur", ["na sluitingstijd", "in de middag", "morgen"]),
           ("Sam won de wedstrijd. <b>Dat</b> had niemand verwacht.", "Dat", "dat Sam won", ["de wedstrijd zelf", "dat Sam verloor", "Sam"]),
           ("Mijn tante woont in Spanje. <b>Zij</b> werkt daar als lerares.", "Zij", "mijn tante", ["Spanje", "de lerares", "mijn moeder"]),
           ("We vonden een oude kist op zolder. <b>Die</b> zat vol foto’s.", "Die", "de oude kist", ["de zolder", "de foto’s", "wij"]),
           ("In 1953 was er een grote overstroming. <b>Toen</b> liep een groot deel van Zeeland onder water.", "Toen", "in 1953", ["vandaag", "na de overstroming", "in de zomer"]),
           ("Sam en Noor maakten ruzie. <b>Daarom</b> praatten ze niet meer met elkaar.", "Daarom", "omdat ze ruzie maakten", ["omdat ze vrienden waren", "omdat Noor ziek was", "na school"]),
           ("De boer heeft twintig koeien. <b>Ze</b> staan de hele zomer in de wei.", "Ze", "de koeien", ["de boer", "de wei", "de kinderen"]),
           ("Ik zag een film over pinguïns. <b>Die</b> leven op de Zuidpool.", "Die", "de pinguïns", ["de film", "de mensen", "de vissen"]),
           ("Noor won een prijs. <b>Ze</b> was er erg blij mee.", "Ze", "Noor", ["de prijs", "de juf", "de jury"]),
           ("We gaan naar Texel. <b>Daar</b> kun je zeehonden zien.", "Daar", "op Texel", ["thuis", "in de dierentuin", "in de zee bij Spanje"]),
           ("Daan kreeg een puppy. <b>Hij</b> noemde hem Bram.", "Hij", "Daan", ["de puppy", "Bram", "de dierenarts"])]

SIGNAAL = [("ten eerste", "opsomming"), ("bovendien", "opsomming"), ("ook", "opsomming"), ("maar", "tegenstelling"), ("toch", "tegenstelling"), ("echter", "tegenstelling"),
           ("daarentegen", "tegenstelling"), ("omdat", "oorzaak"), ("doordat", "oorzaak"), ("want", "reden"), ("daardoor", "gevolg"), ("dus", "conclusie"),
           ("daarom", "gevolg"), ("concluderend", "conclusie"), ("kortom", "conclusie"), ("bijvoorbeeld", "voorbeeld"), ("zoals", "voorbeeld"), ("eerst", "tijd"),
           ("daarna", "tijd"), ("ten slotte", "tijd"), ("als", "voorwaarde"), ("tenzij", "voorwaarde"), ("net als", "vergelijking"), ("evenals", "vergelijking"),
           ("om … te", "doel"), ("zodat", "doel"), ("ook al", "toegeving")]
SIGNAAL_GAP = [("Het regende hard, ___ gingen we toch naar buiten.", "maar", ["omdat", "dus", "zoals"], "Er is een tegenstelling: regen, toch buiten. Dus: maar."),
               ("We bleven binnen, ___ het hard regende.", "omdat", ["maar", "zodat", "bijvoorbeeld"], "De regen is de oorzaak: omdat."),
               ("Sam had veel geoefend. ___ won hij de wedstrijd.", "Daardoor", ["Maar", "Bijvoorbeeld", "Tenzij"], "Winnen is het gevolg van oefenen: daardoor."),
               ("Je kunt veel fruit eten, ___ appels, peren en bananen.", "zoals", ["maar", "omdat", "dus"], "Er volgen voorbeelden: zoals."),
               ("___ doe je de eieren in de kom. Daarna klop je ze los.", "Eerst", ["Toch", "Want", "Kortom"], "Het gaat om de volgorde: eerst … daarna."),
               ("Hij is ziek. ___ kan hij niet naar school.", "Daarom", ["Maar", "Zoals", "Toch"], "Het tweede is het gevolg van het eerste: daarom."),
               ("We gaan naar het strand, ___ het gaat regenen.", "tenzij", ["omdat", "zoals", "dus"], "Het is een voorwaarde: tenzij."),
               ("Ik neem een paraplu mee, ___ ik niet nat word.", "zodat", ["omdat", "maar", "tenzij"], "Het gaat om het doel: zodat."),
               ("Lezen is leuk. ___ leer je er veel van.", "Bovendien", ["Maar", "Tenzij", "Omdat"], "Er komt een argument bij: bovendien."),
               ("___ ik moe was, ging ik toch mee.", "Ook al", ["Omdat", "Zodat", "Daarom"], "Je geeft iets toe: ook al."),
               ("De film was lang. ___, het was een geslaagde avond.", "Kortom", ["Maar", "Zoals", "Tenzij"], "Je vat samen: kortom."),
               ("Hij kon niet komen, ___ hij was ziek.", "want", ["maar", "dus", "zodat"], "Je geeft een reden: want."),
               ("Ik hou van sport. Ik voetbal, ___ zwem ik graag.", "bovendien", ["maar", "omdat", "tenzij"], "Er komt iets bij: bovendien."),
               ("Het was koud. ___ trok ik een dikke jas aan.", "Daarom", ["Maar", "Hoewel", "Bijvoorbeeld"], "De jas is het gevolg van de kou: daarom."),
               ("Sam is goed in rekenen, ___ in taal is hij minder goed.", "maar", ["dus", "zoals", "omdat"], "Een tegenstelling: maar."),
               ("De weg was glad ___ het gevroren had.", "doordat", ["maar", "zodat", "tenzij"], "Een oorzaak: doordat."),
               ("Veel dieren slapen in de winter, ___ de egel en de beer.", "zoals", ["omdat", "maar", "dus"], "Voorbeelden: zoals."),
               ("___ moet je de doos openen. Ten slotte haal je het speelgoed eruit.", "Eerst", ["Maar", "Omdat", "Zoals"], "Een volgorde: eerst … ten slotte."),
               ("Je hebt hard gewerkt. ___ heb je een goed cijfer.", "Daardoor", ["Maar", "Tenzij", "Hoewel"], "Het cijfer is het gevolg: daardoor."),
               ("Ik wilde naar buiten. Het regende ___.", "echter", ["omdat", "zoals", "bovendien"], "Een tegenstelling: echter.")]

TEKSTSOORT = [("een recept voor pannenkoeken", "instructieve tekst"), ("een handleiding van een spelcomputer", "instructieve tekst"),
              ("een spelregel van een bordspel", "instructieve tekst"), ("een artikel in een encyclopedie over walvissen", "informatieve tekst"),
              ("een nieuwsbericht over een storm", "informatieve tekst"), ("een folder over de openingstijden van het zwembad", "informatieve tekst"),
              ("een reclame voor een nieuwe sportschoen", "betogende tekst"), ("een ingezonden brief tegen een nieuwe snelweg", "betogende tekst"),
              ("een spreekbeurt waarin je anderen wilt overhalen om minder vlees te eten", "betogende tekst"), ("een sprookje over een prinses en een draak", "verhalende tekst"),
              ("een spannend jeugdboek", "verhalende tekst"), ("een stripverhaal", "verhalende tekst"), ("een moppenboek", "verhalende tekst"),
              ("een gedicht over de herfst", "gedicht"), ("een rijmend versje voor Sinterklaas", "gedicht"), ("een haiku", "gedicht")]
TEKSTDOEL = [("instructieve tekst", "uitleggen hoe je iets moet doen"), ("informatieve tekst", "informeren"), ("betogende tekst", "overtuigen"),
             ("verhalende tekst", "vermaken of ontroeren")]

ADJVD = [("verbranden", "verbrande", "taart"), ("plakken", "geplakte", "poster"), ("verven", "geverfde", "muur"), ("redden", "geredde", "kat"),
         ("bestellen", "bestelde", "pizza"), ("verhuren", "verhuurde", "fiets"), ("knippen", "geknipte", "foto"), ("zaaien", "gezaaide", "bloemen"),
         ("melden", "gemelde", "schade"), ("koken", "gekookte", "aardappels"), ("poetsen", "gepoetste", "ramen"), ("leren", "geleerde", "woorden"),
         ("tekenen", "getekende", "kaart"), ("verwachten", "verwachte", "regen"), ("vertellen", "vertelde", "grap"), ("kraken", "gekraakte", "noten"),
         ("ontdekken", "ontdekte", "schat"), ("stofzuigen", "gestofzuigde", "kamer"), ("schudden", "geschudde", "kaarten"), ("beantwoorden", "beantwoorde", "vragen"),
         ("branden", "gebrande", "koffiebonen"), ("baden", "gebade", "baby"), ("haten", "gehate", "vijand"), ("vergoeden", "vergoede", "schade"), ("stoppen", "gestopte", "trein"),
         ("bellen", "gebelde", "nummer"), ("plakken", "geplakte", "band"), ("missen", "gemiste", "kans"), ("straffen", "gestrafte", "leerling"), ("benoemen", "benoemde", "burgemeester"),
         ("verwarmen", "verwarmde", "kamer"), ("herhalen", "herhaalde", "vraag")]


def adjvd(R):
    v, form, n = R.choice(ADJVD)
    base = form[:-1]
    bad = [base + "de" if not base.endswith("d") else base[:-1] + "tte", base + "te" if not base.endswith("t") else base + "de", base, base + "dde"]
    if base.endswith("d"):
        bad = [base[:-1] + "tte", base + "de", base, base[:-1] + "te"]
    elif base.endswith("t"):
        bad = [base + "te", base[:-1] + "de", base, base[:-1] + "dde"]
    ws = G.pick4(R, form, bad)
    if not ws:
        return None
    vdf = {"baden": "gebaad", "haten": "gehaat"}.get(v, base)
    return it("De ___ (%s) %s. Welke vorm is goed?" % (v, n), form, ws,
              "Het voltooid deelwoord is %s. Als bijvoeglijk naamwoord komt er een e achter: %s." % (vdf, form))


VOEGW = [("omdat", "reden of oorzaak"), ("doordat", "oorzaak"), ("als", "voorwaarde"), ("tenzij", "voorwaarde"), ("terwijl", "tijd"), ("nadat", "tijd"),
         ("voordat", "tijd"), ("zodra", "tijd"), ("zodat", "doel of gevolg"), ("hoewel", "toegeving"), ("ofschoon", "toegeving"), ("dat", "inhoud"),
         ("of", "inhoud"), ("totdat", "tijd"), ("sinds", "tijd")]
BIJZIN = [("Ik ga naar bed ___ ik moe ben.", "omdat", ["maar", "dus", "en"], "Moe zijn is de reden: omdat. Na omdat staat de persoonsvorm achteraan: … ik moe ben."),
          ("___ het regent, blijven we binnen.", "Als", ["Maar", "Dus", "En"], "Het is een voorwaarde: als het regent."),
          ("Ze speelde buiten ___ haar broer huiswerk maakte.", "terwijl", ["want", "dus", "maar"], "Twee dingen gebeuren tegelijk: terwijl."),
          ("___ hij hard liep, kwam hij te laat.", "Hoewel", ["Omdat", "Zodat", "Want"], "Je geeft iets toe: hoewel."),
          ("We wachten ___ de bus komt.", "totdat", ["want", "maar", "en"], "Wachten tot een moment: totdat."),
          ("Ik weet niet ___ hij komt.", "of", ["maar", "want", "dus"], "Een vraag binnen een zin: of."),
          ("Hij zei ___ hij ziek was.", "dat", ["of", "want", "maar"], "Wat hij zei: dat."),
          ("Ik zet de wekker ___ ik op tijd wakker word.", "zodat", ["omdat", "hoewel", "tenzij"], "Het doel: zodat."),
          ("We gaan zwemmen, ___ het onweert.", "tenzij", ["omdat", "zodat", "nadat"], "Een voorwaarde: tenzij."),
          ("___ we gegeten hadden, gingen we wandelen.", "Nadat", ["Omdat", "Zodat", "Hoewel"], "Eerst eten, dan wandelen: nadat."),
          ("Bel me ___ je thuis bent.", "zodra", ["hoewel", "omdat", "of"], "Op het moment dat: zodra."),
          ("Hij las een boek ___ zijn zus tv keek.", "terwijl", ["omdat", "tenzij", "of"], "Tegelijkertijd: terwijl."),
          ("___ het warm was, droeg hij een jas.", "Hoewel", ["Omdat", "Zodat", "Nadat"], "Je verwacht het niet: hoewel."),
          ("Ik ga pas slapen ___ de film is afgelopen.", "als", ["hoewel", "of", "omdat"], "Op het moment dat: als."),
          ("Ze vroeg ___ ik mee wilde.", "of", ["dat", "want", "omdat"], "Een vraag binnen de zin: of."),
          ("___ hij de prijs won, was hij heel blij.", "Omdat", ["Hoewel", "Tenzij", "Of"], "De reden: omdat."),
          ("Wacht hier ___ ik terug ben.", "totdat", ["omdat", "of", "hoewel"], "Tot een moment: totdat."),
          ("De weg was glad ___ het gevroren had.", "doordat", ["hoewel", "zodat", "tenzij"], "Het vriezen is de oorzaak: doordat.")]
HZBZ = ["[Ik ga naar bed|hz] [omdat ik moe ben|bz].", "[Als het regent|bz], [blijven we binnen|hz].", "[We wachten|hz] [totdat de bus komt|bz].",
        "[Hoewel hij hard liep|bz], [kwam hij te laat|hz].", "[Hij zei|hz] [dat hij ziek was|bz].", "[Nadat we gegeten hadden|bz], [gingen we wandelen|hz].",
        "[Ik weet niet|hz] [of hij komt|bz].", "[Ze las een boek|hz] [terwijl haar broer sliep|bz].", "[Zodra je thuis bent|bz], [moet je bellen|hz].",
        "[De weg was glad|hz] [doordat het gevroren had|bz].", "[Ik zet de wekker|hz] [zodat ik op tijd ben|bz].", "[Tenzij het onweert|bz], [gaan we zwemmen|hz].",
        "[Hij las een boek|hz] [terwijl zijn zus tv keek|bz].", "[Hoewel het warm was|bz], [droeg hij een jas|hz].", "[Ze vroeg|hz] [of ik mee wilde|bz].",
        "[Omdat hij de prijs won|bz], [was hij heel blij|hz].", "[Wacht hier|hz] [totdat ik terug ben|bz].", "[Voordat we vertrekken|bz], [eten we iets|hz].",
        "[Ik bleef thuis|hz] [omdat ik ziek was|bz].", "[Sinds hij een hond heeft|bz], [wandelt hij elke dag|hz]."]
HZL = {"hz": "hoofdzin", "bz": "bijzin", "x": "voegwoord", "y": "persoonsvorm"}

BEELD = [("Hij is zo sterk als een beer.", "vergelijking"), ("Ze rent als een haas.", "vergelijking"), ("Het is zo koud als ijs.", "vergelijking"),
         ("Hij heeft een hart van goud.", "metafoor"), ("Mijn kamer is een zwijnenstal.", "metafoor"), ("De zee van bloemen kleurde het veld.", "metafoor"),
         ("De zon lacht ons toe.", "personificatie"), ("De wind fluit door de bomen.", "personificatie"), ("De oude deur klaagde bij elke stap.", "personificatie"),
         ("Ik heb je al duizend keer gezegd dat je moet opruimen.", "overdrijving"), ("Ik sterf van de honger.", "overdrijving"), ("Het regent pijpenstelen.", "overdrijving"),
         ("Zo sluw als een vos.", "vergelijking"), ("Die man is een rots in de branding.", "metafoor"), ("De sterren knipogen naar ons.", "personificatie"),
         ("Ik heb een berg huiswerk.", "metafoor")]
BEELDDEF = [("vergelijking", "als je twee dingen vergelijkt met als of zoals"), ("metafoor", "als je iets met een ander woord noemt, zonder als"),
            ("personificatie", "als een ding of dier iets doet wat alleen mensen kunnen"), ("overdrijving", "als je iets veel groter maakt dan het is")]

FEIT = ["Amsterdam is de hoofdstad van Nederland.", "Een jaar heeft twaalf maanden.", "Water kookt bij 100 graden Celsius.", "De walvis is een zoogdier.",
        "In de klas zitten 28 leerlingen.", "De Rijn stroomt door Nederland.", "Een spin heeft acht poten.", "De school begint om half negen.",
        "Fietsen is een vorm van beweging.", "Op 27 april is het Koningsdag.", "De maan draait om de aarde.", "Er zitten zeven dagen in een week."]
MENING = ["Amsterdam is de mooiste stad van Nederland.", "Winter is het leukste seizoen.", "Pannenkoeken zijn lekkerder dan pizza.", "Voetbal is een saaie sport.",
          "Die film was veel te lang.", "Huiswerk is zinloos.", "Katten zijn de beste huisdieren.", "De school begint veel te vroeg.",
          "Iedereen zou meer moeten fietsen.", "Koningsdag is het gezelligste feest.", "Dit boek is spannender dan het vorige.", "Blauw is een mooiere kleur dan geel."]

AFFIX = [("on-", "niet (onaardig, onmogelijk)"), ("her-", "opnieuw (herhalen, herschrijven)"), ("oud-", "vroeger (oud-leerling)"), ("wan-", "slecht (wanorde)"),
         ("-loos", "zonder (zorgeloos, draadloos)"), ("-baar", "kan (eetbaar, leesbaar)"), ("-heid", "maakt een zelfstandig naamwoord (vrijheid, snelheid)"),
         ("-ster", "vrouw die iets doet (verkoopster, schrijfster)"), ("-achtig", "lijkt op (kinderachtig, groenachtig)"), ("-ig", "met de eigenschap (zonnig, vrolijk)"),
         ("mis-", "verkeerd (misverstand, misdragen)"), ("vice-", "plaatsvervangend (vicevoorzitter)"), ("anti-", "tegen (antivries)"), ("-tje", "klein (huisje, stoeltje)"),
         ("super-", "heel erg (supersnel)"), ("-vol", "met veel (smaakvol, zorgvol)")]
AFFIX = [a for a in AFFIX if a[0] != "-vol"]
AFFIXW = [("onaardig", "on-"), ("herschrijven", "her-"), ("oud-leerling", "oud-"), ("wanorde", "wan-"), ("draadloos", "-loos"), ("eetbaar", "-baar"),
          ("snelheid", "-heid"), ("schrijfster", "-ster"), ("kinderachtig", "-achtig"), ("zonnig", "-ig"), ("misverstand", "mis-"), ("antivries", "anti-"),
          ("onmogelijk", "on-"), ("herhalen", "her-"), ("zorgeloos", "-loos"), ("leesbaar", "-baar"), ("vrijheid", "-heid"), ("verkoopster", "-ster"),
          ("bruinachtig", "-achtig"), ("supersnel", "super-"), ("vicevoorzitter", "vice-"), ("misdragen", "mis-")]


def g6():
    return [
        I("S", "werkwoorden-verleden-tijd", "Werkwoorden in de verleden tijd", "Verleden tijd",
          "Zwakke werkwoorden in de verleden tijd goed schrijven met ’t kofschip: -te of -de, -ten of -den.",
          "met ’t kofschip kiezen tussen -te en -de",
          "Stam + te of de.", "Zit de laatste letter van de stam in ’t kofschip (t, k, f, s, ch, p)? Dan -te, anders -de.",
          ["Zoek de stam: fietsen → fiets. Kijk naar de laatste letter van de stam.", "Zit die letter in ’t kofschip (t, k, f, s, ch, p)? Dan komt er -te achter: fietste. Anders -de: speelde.",
           "Meervoud: -ten of -den: wij fietsten, wij speelden.", "Let op bij v en z: kijk naar de infinitief. Leven → leefde (v), verhuizen → verhuisde (z)."],
          [("Hij ___ (praten) met de juf.", ["Stam: praat.", "t zit in ’t kofschip.", "praat + te"], "praatte"),
           ("Wij ___ (verhuizen) naar Groningen.", ["Stam: verhuis, maar infinitief met z.", "z zit niet in ’t kofschip.", "verhuis + den"], "verhuisden")],
          [("hij fietsde", "hij fietste: s zit in ’t kofschip."), ("hij verhuiste", "hij verhuisde: kijk naar de z van verhuizen."), ("hij praate", "hij praatte: stam praat + te.")],
          [("Wat is ’t kofschip?", "Een ezelsbruggetje met de letters t, k, f, s, ch en p. Eindigt de stam op een van die letters, dan krijgt de verleden tijd -te of -ten."),
           ("Waarom praatte met twee t’s?", "De stam is praat (met t). Daar komt -te achter: praat + te = praatte.")],
          lambda K: S5(K, [("Te of de?", [(K.F(G.ww_past), 20)]), ("’t Kofschip", KOFSCHIP, "Welk werkwoord hoort {g}?", "Welk werkwoord hoort NIET {g}?"),
                           ("Verleden tijd schrijven", [(K.F(G.ww_past), 20)])],
                       ["Fietsen wordt fietste.", "Spelen wordt speelde.", "Praten wordt praatte.", "Verhuizen wordt verhuisde."],
                       [("Fietsen wordt fietsde.", "Fietsen wordt fietste: s zit in ’t kofschip."), ("Leven wordt leefte.", "Leven wordt leefde: kijk naar de v."),
                        ("Praten wordt praate.", "Praten wordt praatte."), ("’t Kofschip bevat de letter d.", "’t Kofschip: t, k, f, s, ch, p.")], "de verleden tijd",
                       mix=[(K.F(G.ww_past), 20)])),
        I("S", "voltooid-deelwoord", "Het voltooid deelwoord", "Voltooid deelwoord",
          "Voltooide deelwoorden van zwakke werkwoorden goed schrijven: ge- + stam + t of d.",
          "voltooide deelwoorden met t of d goed schrijven",
          "Ge + stam + t of d.", "Verleden tijd met -te? Dan eindigt het deelwoord op t. Met -de? Dan op d.",
          ["Het voltooid deelwoord gebruik je met heb, heeft, ben of is: ik heb gefietst.", "Je maakt het met ge + stam + t of d.",
           "Kies t of d met de verleden tijd: fietste → gefietst, speelde → gespeeld.", "Eindigt de stam al op t of d? Dan komt er niets bij: gepraat, geland.",
           "Begint het werkwoord met be-, ge-, her-, ont- of ver-? Dan geen extra ge-: verhuisd, besteld."],
          [("Ik heb ___ (fietsen).", ["fietste → t", "ge + fiets + t"], "gefietst"), ("Het vliegtuig is ___ (landen).", ["Stam land eindigt op d.", "Niets erbij."], "geland")],
          [("gefietsd", "gefietst"), ("gebeurt (voltooid deelwoord)", "gebeurd: verleden tijd gebeurde, dus d."), ("geverhuisd", "verhuisd: geen extra ge-.")],
          [("Hoe kies ik tussen t en d?", "Zet het werkwoord in de verleden tijd. Fietste (-te) → gefietst. Speelde (-de) → gespeeld."),
           ("Wanneer geen ge- ervoor?", "Als het werkwoord al met be-, ge-, her-, ont- of ver- begint: bestellen → besteld, gebeuren → gebeurd.")],
          lambda K: S5(K, [("T of d?", [(K.F(G.ww_vd), 20)]), ("Voltooid deelwoord kiezen", [(K.F(G.ww_vd), 20)]),
                           ("Verleden tijd en deelwoord", [(K.F(G.ww_vd), 10), (K.F(G.ww_past), 10)])],
                       ["Fietsen wordt gefietst.", "Spelen wordt gespeeld.", "Landen wordt geland.", "Bestellen wordt besteld."],
                       [("Fietsen wordt gefietsd.", "Fietsen wordt gefietst."), ("Gebeuren wordt gebeurt.", "Gebeuren wordt gebeurd."),
                        ("Verhuizen wordt geverhuisd.", "Verhuizen wordt verhuisd."), ("Landen wordt gelandt.", "Landen wordt geland.")], "het voltooid deelwoord")),
        I("G", "persoonsvorm-onderwerp-gezegde", "Persoonsvorm, onderwerp en werkwoorden", "Zinsdelen",
          "In een zin de persoonsvorm, het onderwerp en de andere werkwoorden (het werkwoordelijk gezegde) vinden.",
          "de persoonsvorm, het onderwerp en de andere werkwoorden in een zin vinden",
          "Eerst de persoonsvorm, dan het onderwerp.", "Alle werkwoorden samen vormen het werkwoordelijk gezegde.",
          ["Zoek eerst de persoonsvorm met de vraagproef of de tijdproef.", "Zoek daarna het onderwerp: wie of wat + persoonsvorm?",
           "Alle werkwoorden in de zin samen heten het werkwoordelijk gezegde: heeft … gekocht."],
          [("Persoonsvorm in: Mijn broer heeft een fiets gekocht.", ["Vraag: Heeft mijn broer …?"], "heeft"),
           ("Welke werkwoorden horen bij heeft?", ["heeft … gekocht"], "gekocht")],
          [("Gekocht is de persoonsvorm.", "De persoonsvorm is heeft. Gekocht is een ander werkwoord in het gezegde."), ("Het onderwerp is altijd een persoon.", "Het kan ook een ding zijn: het vliegtuig.")],
          [("Wat is het werkwoordelijk gezegde?", "Alle werkwoorden in de zin samen: heeft … gekocht, wil … spelen."),
           ("Kan een zin twee persoonsvormen hebben?", "In een gewone zin is er één persoonsvorm. In een zin met een bijzin zit er in elke deelzin een.")],
          lambda K: S5(K, [("Zoek de persoonsvorm", [(K.F(G.mark_find, ZD, ZDL, {"pv": "de persoonsvorm"}), 20)]),
                           ("Zoek het onderwerp", [(K.F(G.mark_find, ZD, ZDL, {"ow": "het onderwerp"}), 20)]),
                           ("Welk deel is onderstreept?", [(K.F(G.mark_name, ZD, ZDL), 20)])],
                       ["Elke zin heeft een persoonsvorm.", "Het onderwerp vind je met: wie of wat + persoonsvorm?", "Heeft … gekocht is een werkwoordelijk gezegde.",
                        "De persoonsvorm verandert in een andere tijd."],
                       [("In 'Ik heb gegeten' is gegeten de persoonsvorm.", "Heb is de persoonsvorm."), ("Het onderwerp vind je met: waar + persoonsvorm?", "Wie of wat + persoonsvorm?"),
                        ("Een zin heeft drie persoonsvormen.", "Een gewone zin heeft één persoonsvorm."), ("Een werkwoordelijk gezegde bestaat uit zelfstandige naamwoorden.", "Het bestaat uit werkwoorden.")],
                       "zinsdelen")),
        I("C", "directe-rede", "Directe rede en aanhalingstekens", "Directe rede",
          "Directe rede goed schrijven met dubbele punt, aanhalingstekens, hoofdletter en komma.",
          "zinnen met directe rede goed schrijven",
          "Lisa zegt: ‘Ik heb honger.’", "Spreker achteraan? ‘Ik heb honger,’ zegt Lisa.",
          ["Directe rede: je schrijft precies op wat iemand zegt.", "Staat de spreker vooraan? Dan dubbele punt en aanhalingstekens: Lisa zegt: ‘Ik heb honger.’",
           "Het eerste woord binnen de aanhalingstekens krijgt een hoofdletter. De punt, het vraagteken of het uitroepteken staat binnen de aanhalingstekens.",
           "Staat de spreker achteraan? Dan wordt de punt een komma: ‘Ik heb honger,’ zegt Lisa."],
          [("Welke is goed: Sam zegt ‘Kom mee.’ / Sam zegt: ‘Kom mee.’", ["Na zegt een dubbele punt."], "Sam zegt: ‘Kom mee.’"),
           ("‘Ik ga naar huis.’ zegt Noor. Goed?", ["Spreker achteraan: komma."], "‘Ik ga naar huis,’ zegt Noor.")],
          [("Lisa zegt: ‘ik heb honger.’", "Lisa zegt: ‘Ik heb honger.’"), ("‘Ik heb honger.’ zegt Lisa.", "‘Ik heb honger,’ zegt Lisa.")],
          [("Enkele of dubbele aanhalingstekens?", "Allebei mag, als je het maar overal hetzelfde doet. In dit werkblad gebruiken we enkele: ‘…’."),
           ("Wat is indirecte rede?", "Je vertelt na wat iemand zei, zonder aanhalingstekens: Lisa zegt dat ze honger heeft.")],
          lambda K: S5(K, [("Spreker vooraan", [(K.F(rede), 20)]), ("Spreker achteraan", [(K.F(rede_achter), 20)]),
                           ("Directe of indirecte rede?", {"directe rede": ["Lisa zegt: ‘Ik heb honger.’", "‘Kom je mee?’ vraagt Sam.", "Opa zegt: ‘Wat een mooi weer!’",
                                                                            "‘Ik ben moe,’ zucht Noor.", "Mama roept: ‘Eten!’", "De juf vraagt: ‘Wie weet het antwoord?’"],
                                                            "indirecte rede": ["Lisa zegt dat ze honger heeft.", "Sam vraagt of ik meekom.", "Opa zegt dat het mooi weer is.",
                                                                               "Noor zucht dat ze moe is.", "Mama roept dat het eten klaar is.", "De juf vraagt wie het antwoord weet."]},
                            "Welke zin is {g}?", "Welke zin is GEEN {g}?")],
                       ["Na zegt komt een dubbele punt.", "Het eerste woord tussen aanhalingstekens krijgt een hoofdletter.", "Bij indirecte rede gebruik je geen aanhalingstekens.",
                        "Staat de spreker achteraan, dan wordt de punt een komma."],
                       [("Na zegt komt een komma.", "Na zegt komt een dubbele punt."), ("Binnen de aanhalingstekens begin je met een kleine letter.", "Je begint met een hoofdletter."),
                        ("Bij indirecte rede gebruik je aanhalingstekens.", "Bij indirecte rede gebruik je geen aanhalingstekens."),
                        ("De punt staat buiten de aanhalingstekens.", "De punt staat binnen de aanhalingstekens.")], "directe rede",
                       mix=[(K.F(rede), 10), (K.F(rede_achter), 10)])),
        I("W", "spreekwoorden-en-gezegden", "Spreekwoorden en gezegden", "Spreekwoorden",
          "Spreekwoorden en gezegden kennen en hun figuurlijke betekenis uitleggen.",
          "de betekenis van bekende spreekwoorden en gezegden kennen",
          "Een gezegde is figuurlijk.", "De kat uit de boom kijken = eerst afwachten.",
          ["Een gezegde is een vaste uitdrukking met een figuurlijke betekenis: de kat uit de boom kijken.",
           "Een spreekwoord is een hele zin met een levenswijsheid: Oefening baart kunst.", "Probeer niet letterlijk te denken. Vraag je af: wat bedoelt iemand ermee?"],
          [("Wat betekent: met de deur in huis vallen?", ["Er valt geen deur.", "Je zegt meteen waar het om gaat."], "meteen zeggen waar het om gaat"),
           ("Wat betekent: Oefening baart kunst?", ["Door oefenen word je goed."], "Door veel te oefenen word je ergens goed in.")],
          [("De kat uit de boom kijken: naar een kat kijken.", "Het betekent: afwachten hoe iets afloopt."), ("Een gezegde is altijd letterlijk.", "Een gezegde is figuurlijk.")],
          [("Wat is het verschil tussen een spreekwoord en een gezegde?", "Een spreekwoord is een hele zin met een wijze les. Een gezegde is een uitdrukking die je in een zin gebruikt."),
           ("Waarom gebruiken mensen gezegden?", "Ze maken taal levendig en zeggen veel in een paar woorden.")],
          lambda K: S5(K, [("Gezegden", GEZEGDEN, "Wat betekent: {k}?", "Welk gezegde betekent: {v}?"),
                           ("Spreekwoorden", SPREEKW, "Wat betekent het spreekwoord: {k}", "Welk spreekwoord past bij: {v}"),
                           ("Gezegden herkennen", GEZEGDEN[::-1], "Welke betekenis past bij: {k}?", "Welke uitdrukking past bij: {v}?")],
                       ["Een gezegde heeft een figuurlijke betekenis.", "Oefening baart kunst is een spreekwoord.", "In de wolken zijn betekent heel blij zijn.",
                        "Een spreekwoord is een hele zin."],
                       [("Een gezegde moet je letterlijk nemen.", "Een gezegde is figuurlijk."), ("In de wolken zijn betekent vliegen.", "Het betekent heel blij zijn."),
                        ("Door de mand vallen betekent vallen.", "Het betekent betrapt worden."), ("Een spreekwoord is altijd één woord.", "Een spreekwoord is een hele zin.")],
                       "spreekwoorden en gezegden")),
    ]


def g7():
    return [
        I("G", "lijdend-en-meewerkend-voorwerp", "Lijdend en meewerkend voorwerp", "Lijdend en meewerkend voorwerp",
          "Het lijdend voorwerp en het meewerkend voorwerp in een zin vinden.",
          "het lijdend voorwerp en het meewerkend voorwerp vinden",
          "Lijdend voorwerp: wie of wat + gezegde + onderwerp?", "Meewerkend voorwerp: aan of voor wie?",
          ["Zoek eerst de persoonsvorm, het onderwerp en het gezegde.", "Het lijdend voorwerp vind je met: wie of wat + gezegde + onderwerp? Wat geeft Lisa? Een bos bloemen.",
           "Het meewerkend voorwerp vind je met: aan of voor wie? Aan wie geeft Lisa de bloemen? Haar moeder.", "Niet elke zin heeft een lijdend of meewerkend voorwerp."],
          [("Lijdend voorwerp in: Lisa geeft haar moeder een bos bloemen.", ["Wat geeft Lisa?"], "een bos bloemen"),
           ("Meewerkend voorwerp in dezelfde zin?", ["Aan wie geeft Lisa de bloemen?"], "haar moeder")],
          [("Het onderwerp is ook het lijdend voorwerp.", "Het onderwerp doet iets; het lijdend voorwerp ondergaat het."),
           ("Elke zin heeft een meewerkend voorwerp.", "Veel zinnen hebben er geen.")],
          [("Hoe vind ik het lijdend voorwerp?", "Vraag: wie of wat + gezegde + onderwerp? Wat koopt opa? Een nieuwe fiets."),
           ("Kun je 'aan' voor het meewerkend voorwerp zetten?", "Ja, dat is een goede proef: Lisa geeft aan haar moeder bloemen.")],
          lambda K: S5(K, [("Zoek het lijdend voorwerp", [(K.F(G.mark_find, LVMV, LVL, {"lv": "het lijdend voorwerp"}), 20)]),
                           ("Zoek het meewerkend voorwerp", [(K.F(G.mark_find, LVMV, LVL, {"mv": "het meewerkend voorwerp"}), 20)]),
                           ("Welk zinsdeel?", [(K.F(G.mark_name, LVMV, LVL), 20)])],
                       ["Het lijdend voorwerp vind je met wie of wat + gezegde + onderwerp.", "Het meewerkend voorwerp vind je met aan of voor wie.",
                        "Niet elke zin heeft een meewerkend voorwerp.", "Een lijdend voorwerp kan uit meer woorden bestaan."],
                       [("Het lijdend voorwerp vind je met aan wie.", "Dat is het meewerkend voorwerp."), ("Elke zin heeft een meewerkend voorwerp.", "Veel zinnen hebben er geen."),
                        ("Het onderwerp en het lijdend voorwerp zijn hetzelfde.", "Het zijn verschillende zinsdelen."), ("Een zinsdeel is altijd één woord.", "Een zinsdeel kan meer woorden hebben.")],
                       "zinsdelen")),
        I("L", "verwijswoorden", "Verwijswoorden", "Verwijswoorden",
          "Verwijswoorden in een tekst herkennen en begrijpen waarnaar ze verwijzen.",
          "vinden waar een verwijswoord naar verwijst",
          "Hij, het, die, daar …", "Een verwijswoord verwijst naar iets wat eerder in de tekst staat.",
          ["Een verwijswoord voorkomt dat je hetzelfde woord steeds herhaalt: Lisa heeft een hond. Hij heet Max.",
           "Verwijswoorden zijn bijvoorbeeld hij, zij, het, die, dat, daar, toen en daardoor.", "Zoek in de zin ervoor naar iets wat past: is het een persoon, een ding, een plaats of een tijd?"],
          [("Lisa heeft een hond. <b>Hij</b> heet Max. Waar verwijst Hij naar?", ["Wie heet Max?"], "de hond"),
           ("Noor woont in Gouda. <b>Daar</b> is een kaasmarkt.", ["Waar is de markt?"], "in Gouda")],
          [("Hij verwijst altijd naar de eerste persoon in de tekst.", "Kijk wat logisch is: wie heet Max? De hond."),
           ("Daar verwijst naar een persoon.", "Daar verwijst naar een plaats.")],
          [("Waarom gebruik je verwijswoorden?", "Je tekst wordt dan niet saai, omdat je niet steeds hetzelfde woord herhaalt."),
           ("Waar staat het woord waar naar verwezen wordt?", "Meestal ervoor, soms erna.")],
          lambda K: S5(K, [("Waar verwijst het naar?", [(K.F(lambda R: (lambda v: it("%s Waar verwijst ‘%s’ naar?" % (v[0], v[1]), v[2], v[3], "‘%s’ verwijst naar %s." % (v[1], v[2])))(R.choice(VERWIJS))), 16)]),
                           ("Soorten verwijswoorden", {"verwijzen naar een persoon of ding": ["hij", "zij", "het", "die", "dat", "hem", "haar", "ze"],
                                                       "verwijzen naar een plaats": ["daar", "hier", "waar"], "verwijzen naar een tijd": ["toen", "dan", "daarna"]},
                            "Welk woord hoort bij {g}?", "Welk woord hoort NIET bij {g}?"),
                           ("Teksten lezen", [(K.F(lambda R: (lambda v: it("Lees: %s Wat bedoelt de schrijver met ‘%s’?" % (v[0], v[1]), v[2], v[3], "Met ‘%s’ wordt %s bedoeld." % (v[1], v[2])))(R.choice(VERWIJS))), 16)])],
                       ["Hij kan naar een persoon of een dier verwijzen.", "Daar verwijst naar een plaats.", "Toen verwijst naar een tijd.", "Een verwijswoord voorkomt herhaling."],
                       [("Daar verwijst naar een persoon.", "Daar verwijst naar een plaats."), ("Verwijswoorden maken een tekst saaier.", "Ze voorkomen herhaling."),
                        ("Toen verwijst naar een plaats.", "Toen verwijst naar een tijd."), ("Hij verwijst altijd naar een man.", "Hij kan ook naar een dier of een ding verwijzen.")],
                       "verwijswoorden",
                       mix=[(K.F(lambda R: (lambda v: it("%s Naar wie of wat verwijst ‘%s’?" % (v[0], v[1]), v[2], v[3], "‘%s’ = %s." % (v[1], v[2])))(R.choice(VERWIJS))), 14)])),
        I("L", "signaalwoorden", "Signaalwoorden", "Signaalwoorden",
          "Signaalwoorden herkennen en het verband in een tekst begrijpen (opsomming, tegenstelling, oorzaak, gevolg, voorbeeld, tijd, conclusie).",
          "signaalwoorden herkennen en het goede signaalwoord kiezen",
          "Signaalwoorden laten verbanden zien.", "Maar = tegenstelling, omdat = oorzaak, daarom = gevolg, bijvoorbeeld = voorbeeld.",
          ["Signaalwoorden laten zien hoe zinnen of delen van een tekst met elkaar te maken hebben.",
           "Tegenstelling: maar, toch, echter. Oorzaak of reden: omdat, doordat, want. Gevolg: daardoor, daarom.",
           "Opsomming: ten eerste, bovendien, ook. Voorbeeld: bijvoorbeeld, zoals. Conclusie: dus, kortom."],
          [("Het regende hard, ___ gingen we toch naar buiten.", ["Er is een tegenstelling."], "maar"), ("Welk verband: daarom?", ["Er volgt een gevolg."], "gevolg")],
          [("Want en maar betekenen hetzelfde.", "Want geeft een reden, maar een tegenstelling."), ("Bijvoorbeeld geeft een conclusie.", "Bijvoorbeeld geeft een voorbeeld.")],
          [("Waarom zijn signaalwoorden handig?", "Ze helpen je een tekst te begrijpen. Na 'maar' weet je al dat er iets tegengestelds komt."),
           ("Wat is het verschil tussen oorzaak en gevolg?", "De oorzaak gebeurt eerst en maakt dat het gevolg gebeurt: het regent (oorzaak), dus ik word nat (gevolg).")],
          lambda K: S5(K, [("Welk verband?", SIGNAAL, "Welk verband geeft het signaalwoord ‘{k}’ aan?", "Welk signaalwoord geeft een {v} aan?", dict(match=False)),
                           ("Kies het signaalwoord", [(K.F(G.gap, SIGNAAL_GAP), 10), (K.P(SIGNAAL, "Welk verband hoort bij ‘{k}’?", None, match=False), 10)]),
                           ("Signaalwoorden sorteren", {"tegenstelling": ["maar", "toch", "echter", "daarentegen"], "oorzaak of reden": ["omdat", "doordat", "want"],
                                                        "gevolg of conclusie": ["daardoor", "daarom", "dus", "kortom"], "voorbeeld": ["bijvoorbeeld", "zoals"],
                                                        "opsomming": ["ten eerste", "bovendien", "ook"]},
                            "Welk signaalwoord geeft een {g} aan?", "Welk signaalwoord geeft GEEN {g} aan?")],
                       ["Maar geeft een tegenstelling aan.", "Omdat geeft een oorzaak of reden aan.", "Bijvoorbeeld geeft een voorbeeld aan.", "Kortom geeft een conclusie aan."],
                       [("Maar geeft een oorzaak aan.", "Maar geeft een tegenstelling aan."), ("Daarom geeft een voorbeeld aan.", "Daarom geeft een gevolg aan."),
                        ("Ten eerste geeft een tegenstelling aan.", "Ten eerste geeft een opsomming aan."), ("Zoals geeft een conclusie aan.", "Zoals geeft een voorbeeld aan.")],
                       "signaalwoorden")),
        I("L", "tekstsoorten-en-tekstdoelen", "Tekstsoorten en tekstdoelen", "Tekstsoorten",
          "Tekstsoorten herkennen (informatief, instructief, betogend, verhalend) en het doel van de schrijver bepalen.",
          "de soort tekst en het doel van de schrijver herkennen",
          "Wat wil de schrijver?", "Informeren, overtuigen, uitleggen hoe het moet of vermaken.",
          ["Stel jezelf de vraag: waarom heeft de schrijver deze tekst geschreven?",
           "Een informatieve tekst geeft informatie. Een instructieve tekst legt uit hoe je iets doet. Een betogende tekst wil je overtuigen.",
           "Een verhalende tekst vertelt een verhaal om je te vermaken of te ontroeren."],
          [("Een recept is een …", ["Je leest hoe je iets maakt."], "instructieve tekst"), ("Wat is het doel van een reclame?", ["Je moet iets kopen."], "overtuigen")],
          [("Een nieuwsbericht wil je overtuigen.", "Een nieuwsbericht informeert."), ("Een sprookje is een informatieve tekst.", "Een sprookje is een verhalende tekst.")],
          [("Kan een tekst meer doelen hebben?", "Ja. Een reclame kan informeren en overtuigen. Kijk naar het belangrijkste doel."),
           ("Hoe herken ik een betogende tekst?", "De schrijver geeft zijn mening en argumenten en wil dat jij het met hem eens bent.")],
          lambda K: S5(K, [("Welke tekstsoort?", TEKSTSOORT, "Wat voor tekst is {k}?", "Welke tekst is een {v}?"),
                           ("Tekstdoelen", TEKSTDOEL + [("gedicht", "gevoelens of beelden laten zien")], "Wat is het doel van een {k}?", "Welke tekstsoort wil vooral {v}?"),
                           ("Tekstsoorten sorteren", {"teksten die informeren": ["een nieuwsbericht", "een encyclopedie", "een folder met openingstijden", "een weerbericht"],
                                                      "teksten die overtuigen": ["een reclame", "een ingezonden brief", "een verkiezingsposter", "een betoog"],
                                                      "teksten die uitleggen hoe het moet": ["een recept", "een handleiding", "een spelregel", "een routebeschrijving"],
                                                      "teksten die vermaken": ["een sprookje", "een strip", "een mop", "een avonturenboek"]},
                            "Wat hoort bij de {g}?", "Wat hoort NIET bij de {g}?")],
                       ["Een recept is een instructieve tekst.", "Een reclame wil overtuigen.", "Een nieuwsbericht informeert.", "Een sprookje is een verhalende tekst."],
                       [("Een recept is een betogende tekst.", "Een recept is een instructieve tekst."), ("Een reclame wil vooral vermaken.", "Een reclame wil overtuigen."),
                        ("Een nieuwsbericht wil overtuigen.", "Een nieuwsbericht informeert."), ("Een strip is een instructieve tekst.", "Een strip is verhalend.")], "tekstsoorten")),
        I("S", "d-of-t", "D of t: werkwoordspelling", "D of t",
          "Werkwoorden met een d of t in de stam goed schrijven in de tegenwoordige tijd: hij wordt, ik word, word jij.",
          "kiezen tussen d, t en dt bij werkwoorden",
          "Stam + t, ook als de stam op d eindigt.", "Hij wordt (word + t). Word jij? Zonder t.",
          ["Bepaal eerst de stam: worden → word, vinden → vind.", "Bij hij, zij en het komt er een t achter de stam: hij wordt, zij vindt. Zo krijg je dt.",
           "Bij ik alleen de stam: ik word. Staat jij achter de persoonsvorm? Ook alleen de stam: word jij?", "Jij voor de persoonsvorm: wel een t: jij wordt."],
          [("Hij ___ (worden) morgen tien.", ["Stam: word.", "Hij: + t."], "wordt"), ("___ jij later piloot? (worden)", ["Jij achter de persoonsvorm.", "Geen t."], "Word")],
          [("hij word", "hij wordt"), ("ik wordt", "ik word"), ("Wordt jij later piloot?", "Word jij later piloot?")],
          [("Waarom schrijf je dt?", "De stam eindigt op d (word) en bij hij komt er een t achter: wordt."),
           ("Hoe controleer ik het?", "Vervang het werkwoord door lopen: hij loopt → hij wordt; ik loop → ik word; loop jij → word jij.")],
          lambda K: S5(K, [("D, t of dt?", [(K.F(G.ww_dt), 20)]), ("Tegenwoordige tijd", [(K.F(G.ww_pres), 20)]),
                           ("Gemengd", [(K.F(G.ww_dt), 8), (K.F(G.ww_pres), 6), (K.F(G.ww_past), 6)])],
                       ["Hij wordt schrijf je met dt.", "Ik word schrijf je met d.", "Word jij? Zonder t.", "Jij wordt: met dt als jij vooraan staat."],
                       [("Ik wordt morgen tien.", "Ik word: bij ik alleen de stam."), ("Hij word boos.", "Hij wordt: stam + t."),
                        ("Wordt jij ook moe?", "Word jij: jij staat achter de persoonsvorm."), ("Vinden: hij vint.", "Hij vindt: stam vind + t.")], "d en t")),
    ]


def g8():
    return [
        I("S", "werkwoordspelling-alles-op-een-rij", "Werkwoordspelling: alles op een rij", "Werkwoordspelling",
          "Werkwoorden goed schrijven in de tegenwoordige tijd, de verleden tijd, als voltooid deelwoord en als bijvoeglijk naamwoord.",
          "werkwoorden in alle vormen goed schrijven",
          "Eerst kijken welke vorm het is.", "Tegenwoordige tijd, verleden tijd, voltooid deelwoord of bijvoeglijk naamwoord? Dan de regel.",
          ["Bepaal eerst welke vorm je nodig hebt: tegenwoordige tijd (hij fietst), verleden tijd (hij fietste) of voltooid deelwoord (hij heeft gefietst).",
           "Tegenwoordige tijd: stam (+ t). Verleden tijd: ’t kofschip → -te(n) of -de(n). Voltooid deelwoord: ge + stam + t of d.",
           "Een voltooid deelwoord als bijvoeglijk naamwoord krijgt een e: de verbrande taart (verbrand + e)."],
          [("De ___ (verbranden) taart.", ["Voltooid deelwoord: verbrand.", "+ e"], "verbrande"), ("Hij ___ (verhuizen) vorig jaar.", ["Verleden tijd, z: -de."], "verhuisde")],
          [("de verbrandde taart", "de verbrande taart: dat is het voltooid deelwoord + e."), ("hij gebeurde (tegenwoordige tijd)", "het gebeurt: tegenwoordige tijd met t.")],
          [("Wordt of word, gebeurt of gebeurd?", "Gebeurt is tegenwoordige tijd (stam + t). Gebeurd is voltooid deelwoord (is gebeurd)."),
           ("Waarom verbrande met één d?", "Het komt van het voltooid deelwoord verbrand, met een e erachter. Verbrandde is verleden tijd.")],
          lambda K: S5(K, [("Bijvoeglijk gebruikt", [(K.F(adjvd), 20)]), ("Tijden en deelwoorden", [(K.F(G.ww_pres), 6), (K.F(G.ww_past), 7), (K.F(G.ww_vd), 7)]),
                           ("D, t en dt", [(K.F(G.ww_dt), 10), (K.F(G.ww_vd), 10)])],
                       ["De verbrande taart schrijf je met één d.", "Het gebeurt is tegenwoordige tijd.", "Het is gebeurd is een voltooid deelwoord.", "Hij verhuisde schrijf je met -de."],
                       [("De verbrandde taart is goed.", "Goed is: de verbrande taart."), ("Het is gebeurt.", "Het is gebeurd."), ("Hij verhuiste.", "Hij verhuisde."),
                        ("Ik wordt moe.", "Ik word moe.")], "werkwoordspelling",
                       mix=[(K.F(adjvd), 6), (K.F(G.ww_dt), 5), (K.F(G.ww_past), 5), (K.F(G.ww_vd), 4)])),
        I("G", "hoofdzinnen-en-bijzinnen", "Hoofdzinnen, bijzinnen en voegwoorden", "Bijzinnen",
          "Hoofdzinnen en bijzinnen herkennen en het goede onderschikkende voegwoord kiezen.",
          "hoofdzinnen en bijzinnen herkennen en het goede voegwoord kiezen",
          "Een bijzin kan niet alleen staan.", "Een bijzin begint vaak met een voegwoord: omdat, als, terwijl, hoewel.",
          ["Een hoofdzin kan op zichzelf staan: Ik ga naar bed.", "Een bijzin kan niet alleen staan en begint meestal met een voegwoord: omdat ik moe ben.",
           "In een bijzin staat de persoonsvorm meestal achteraan: … omdat ik moe ben.", "Elk voegwoord geeft een verband: omdat (reden), als (voorwaarde), terwijl (tijd), hoewel (toegeving)."],
          [("Kies: Ik ga naar bed ___ ik moe ben.", ["Moe zijn is de reden."], "omdat"), ("Wat is de bijzin: Als het regent, blijven we binnen.", ["Als het regent kan niet alleen staan."], "Als het regent")],
          [("Omdat ik moe ben. (als hele zin)", "Een bijzin kan niet alleen staan: Ik ga slapen, omdat ik moe ben."), ("…, omdat ik ben moe.", "…, omdat ik moe ben: in de bijzin staat de persoonsvorm achteraan.")],
          [("Hoe herken ik een bijzin?", "Hij begint vaak met een voegwoord en de persoonsvorm staat achteraan."),
           ("Zet je een komma tussen hoofdzin en bijzin?", "Vaak wel, vooral als de bijzin vooraan staat: Als het regent, blijven we binnen.")],
          lambda K: S5(K, [("Kies het voegwoord", [(K.F(G.gap, BIJZIN), 12)] + [(K.P(VOEGW, "Welk verband geeft het voegwoord ‘{k}’ aan?", None, match=False), 8)]),
                           ("Hoofdzin of bijzin?", [(K.F(G.mark_name, HZBZ, HZL), 20)]),
                           ("Zoek de bijzin", [(K.F(G.mark_find, HZBZ, HZL, {"bz": "de bijzin"}), 12), (K.F(G.mark_find, HZBZ, HZL, {"hz": "de hoofdzin"}), 8)])],
                       ["Een hoofdzin kan alleen staan.", "Een bijzin begint vaak met een voegwoord.", "In een bijzin staat de persoonsvorm achteraan.", "Omdat geeft een reden aan."],
                       [("Een bijzin kan alleen staan.", "Een bijzin hoort bij een hoofdzin."), ("Hoewel geeft een reden aan.", "Hoewel geeft een toegeving aan."),
                        ("In een bijzin staat de persoonsvorm vooraan.", "Meestal achteraan."), ("Als geeft een tegenstelling aan.", "Als geeft een voorwaarde (of tijd) aan.")],
                       "hoofdzinnen en bijzinnen")),
        I("W", "beeldspraak", "Beeldspraak: vergelijking, metafoor, personificatie", "Beeldspraak",
          "Figuurlijk taalgebruik herkennen: vergelijking, metafoor, personificatie en overdrijving.",
          "vergelijkingen, metaforen, personificaties en overdrijvingen herkennen",
          "Als of zoals? Dan is het een vergelijking.", "Zonder als: metafoor. Een ding doet als een mens: personificatie.",
          ["Een vergelijking gebruikt als of zoals: Hij is zo sterk als een beer.", "Een metafoor noemt iets met een ander woord: Hij heeft een hart van goud.",
           "Bij een personificatie doet een ding of dier iets wat alleen mensen doen: De zon lacht.", "Een overdrijving maakt iets veel groter: Ik sterf van de honger."],
          [("De wind fluit door de bomen.", ["De wind kan niet echt fluiten.", "Een ding doet als een mens."], "personificatie"),
           ("Ze rent als een haas.", ["Met als."], "vergelijking")],
          [("Hij is een rots in de branding is een vergelijking.", "Er staat geen als: het is een metafoor."), ("Ik sterf van de honger is letterlijk.", "Het is een overdrijving.")],
          [("Waarom gebruiken schrijvers beeldspraak?", "Je ziet het beter voor je en de tekst wordt levendiger."),
           ("Wat is het verschil tussen vergelijking en metafoor?", "Een vergelijking heeft als of zoals, een metafoor niet.")],
          lambda K: S5(K, [("Welke beeldspraak?", BEELD, "Welke beeldspraak zit in: {k}", "Welke zin bevat een {v}?"),
                           ("Wat is het?", BEELDDEF, "Wanneer spreek je van een {k}?", "Hoe heet het {v}?"),
                           ("Letterlijk of figuurlijk?", {"figuurlijke zinnen": ["Hij heeft een hart van goud.", "De zon lacht.", "Ik sterf van de honger.", "Het regent pijpenstelen.", "Ze is een ster in rekenen.",
                                                         "De bomen dansen in de wind.", "Hij is zo snel als de bliksem.", "Mijn hoofd ontploft van alle huiswerk."],
                                                         "letterlijke zinnen": ["Hij heeft een gouden ring.", "De zon schijnt.", "Ik heb trek in een boterham.", "Het regent hard.", "Ze haalde een tien voor rekenen.",
                                                         "De bomen bewegen in de wind.", "Hij rent heel snel.", "Ik heb veel huiswerk."]},
                            "Welke zin hoort bij de {g}?", "Welke zin hoort NIET bij de {g}?")],
                       ["Een vergelijking gebruikt als of zoals.", "De zon lacht is een personificatie.", "Ik sterf van de honger is een overdrijving.", "Een metafoor heeft geen als."],
                       [("Een metafoor gebruikt altijd als.", "Een vergelijking gebruikt als."), ("De wind fluit is een vergelijking.", "Het is een personificatie."),
                        ("Beeldspraak is altijd letterlijk.", "Beeldspraak is figuurlijk."), ("Zo sterk als een beer is een metafoor.", "Het is een vergelijking.")], "beeldspraak")),
        I("L", "feit-en-mening", "Feit of mening?", "Feit en mening",
          "Feiten en meningen in teksten van elkaar onderscheiden en argumenten herkennen.",
          "feiten en meningen herkennen",
          "Feit: je kunt het controleren.", "Mening: wat iemand ervan vindt. Woorden als mooi, leuk, beste wijzen vaak op een mening.",
          ["Een feit kun je controleren: het is waar of niet waar. Een jaar heeft twaalf maanden.", "Een mening is wat iemand vindt: winter is het leukste seizoen.",
           "Let op woorden als mooi, lekker, saai, beste, zou moeten en vind ik: die wijzen vaak op een mening."],
          [("Amsterdam is de hoofdstad van Nederland.", ["Je kunt het opzoeken."], "feit"), ("Pannenkoeken zijn lekkerder dan pizza.", ["Lekker is een smaak."], "mening")],
          [("Elke zin in de krant is een feit.", "Ook in kranten staan meningen, bijvoorbeeld in een column."), ("Een mening is altijd fout.", "Een mening is niet goed of fout: het is wat iemand vindt.")],
          [("Waarom is het belangrijk om feit en mening te herkennen?", "Dan laat je je niet zomaar overtuigen en kun je zelf nadenken."),
           ("Kan een feit ook onwaar zijn?", "Een bewering die je kunt controleren, noemen we een feit. Bij controle kan blijken dat ze niet klopt.")],
          lambda K: S5(K, [("Feit of mening?", {"feiten": FEIT, "meningen": MENING}, "Welke zin is een van de {g}?", "Welke zin is GEEN van de {g}?"),
                           ("Zoek de mening", {"meningen": MENING, "feiten": FEIT}, "Welke zin hoort bij de {g}?", "Welke zin hoort NIET bij de {g}?"),
                           ("Signaalwoorden voor meningen", {"woorden die op een mening wijzen": ["mooi", "lekker", "saai", "beste", "vind ik", "zou moeten", "spannend", "gezellig"],
                                                             "woorden die vaak in feiten staan": ["twaalf", "1813", "hoofdstad", "kilometer", "graden", "januari", "acht poten", "zoogdier"]},
                            "Welk woord hoort bij de {g}?", "Welk woord hoort NIET bij de {g}?")],
                       ["Een feit kun je controleren.", "Een mening is wat iemand vindt.", "Lekker wijst vaak op een mening.", "Een jaar heeft twaalf maanden is een feit."],
                       [("Een mening kun je controleren.", "Een feit kun je controleren."), ("Winter is het leukste seizoen is een feit.", "Het is een mening."),
                        ("Feiten zijn altijd meningen.", "Het zijn verschillende dingen."), ("Een spin heeft acht poten is een mening.", "Het is een feit.")], "feiten en meningen")),
        I("W", "voorvoegsels-en-achtervoegsels", "Voorvoegsels en achtervoegsels", "Voor- en achtervoegsels",
          "De betekenis van voorvoegsels en achtervoegsels kennen en gebruiken om nieuwe woorden te begrijpen.",
          "de betekenis van voorvoegsels (on-, her-) en achtervoegsels (-loos, -baar) gebruiken",
          "On- = niet, her- = opnieuw.", "-loos = zonder, -baar = kan. Zo begrijp je ook nieuwe woorden.",
          ["Een voorvoegsel staat voor een woord en verandert de betekenis: onaardig = niet aardig.",
           "Een achtervoegsel staat achter een woord: draadloos = zonder draad, eetbaar = kan gegeten worden.",
           "Ken je de betekenis van het voorvoegsel of achtervoegsel? Dan kun je ook woorden begrijpen die je nog niet kent."],
          [("Wat betekent on- in onmogelijk?", ["onmogelijk = niet mogelijk"], "niet"), ("Wat betekent leesbaar?", ["-baar = kan"], "dat je het kunt lezen")],
          [("Herschrijven betekent niet schrijven.", "Her- betekent opnieuw: opnieuw schrijven."), ("Zorgeloos betekent met veel zorgen.", "-loos betekent zonder: zonder zorgen.")],
          [("Wat is het verschil tussen een voorvoegsel en een achtervoegsel?", "Een voorvoegsel staat vooraan (on-, her-), een achtervoegsel achteraan (-loos, -baar)."),
           ("Is ‘on’ altijd een voorvoegsel?", "Nee. In onder of ons is on geen voorvoegsel. Kijk of er een los woord overblijft: on + aardig.")],
          lambda K: S5(K, [("Wat betekent het?", AFFIX, "Wat betekent ‘{k}’?", "Welk voor- of achtervoegsel betekent: {v}?"),
                           ("Zoek het voor- of achtervoegsel", AFFIXW, "Welk voor- of achtervoegsel zit in ‘{k}’?", "Welk woord heeft ‘{v}’?", dict(match=False)),
                           ("Voor of achter?", {"voorvoegsels": ["on-", "her-", "oud-", "wan-", "mis-", "anti-", "super-", "vice-"],
                                                "achtervoegsels": ["-loos", "-baar", "-heid", "-ster", "-achtig", "-ig", "-tje"]},
                            "Wat hoort bij de {g}?", "Wat hoort NIET bij de {g}?")],
                       ["On- betekent niet.", "Her- betekent opnieuw.", "-loos betekent zonder.", "-baar betekent: het kan."],
                       [("On- betekent opnieuw.", "On- betekent niet."), ("-loos betekent met veel.", "-loos betekent zonder."),
                        ("-heid is een voorvoegsel.", "-heid is een achtervoegsel."), ("Eetbaar betekent dat je het niet kunt eten.", "Eetbaar: je kunt het eten.")],
                       "voor- en achtervoegsels")),
    ]


def UNITS(grade):
    return {"groep-6": g6, "groep-7": g7, "groep-8": g8}[grade]()
