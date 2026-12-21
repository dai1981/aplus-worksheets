# -*- coding: utf-8 -*-
"""KNM, deel 4: gezondheid, onderwijs en omgangsvormen (drv.py nl-knm gezondheid-onderwijs-en-omgangsvormen)."""
import drv
import nl_cit_c as C
from sci_common import item


def U(*a, **k):
    return drv.U("nl-knm", *a, **k)


# ================================================================ 1. Gezondheid en zorg
ZORG = [
    ("de huisarts", "de arts die je als eerste bezoekt bij gezondheidsklachten"),
    ("de doktersassistente", "de medewerker van de huisarts die de telefoon aanneemt en afspraken maakt"),
    ("de huisartsenpost", "de plek waar je ’s avonds, ’s nachts en in het weekend terechtkunt als het niet kan wachten"),
    ("de specialist", "een arts in het ziekenhuis, voor wie je meestal een verwijzing van de huisarts nodig hebt"),
    ("de verwijzing", "een brief van de huisarts waarmee je naar een specialist kunt"),
    ("de apotheek", "de plek waar je medicijnen op recept haalt"),
    ("het recept", "een voorschrift van de arts voor medicijnen"),
    ("de basisverzekering", "de zorgverzekering die iedereen in Nederland verplicht moet hebben"),
    ("de aanvullende verzekering", "een extra verzekering, bijvoorbeeld voor de tandarts of fysiotherapie"),
    ("het eigen risico", "het deel van de zorgkosten dat je per jaar zelf betaalt voordat de verzekeraar betaalt"),
    ("het consultatiebureau", "de plek waar baby’s en jonge kinderen worden gewogen, gemeten en gevaccineerd"),
    ("de verloskundige", "de zorgverlener die zwangere vrouwen begeleidt"),
    ("de GGD", "de gemeentelijke gezondheidsdienst die zorgt voor vaccinaties en gezondheid in de regio"),
    ("de wijkverpleegkundige", "de verpleegkundige die mensen thuis verzorgt"),
    ("de mantelzorger", "iemand die onbetaald zorgt voor een zieke partner, ouder of vriend"),
    ("het Rijksvaccinatieprogramma", "het gratis programma met vaccinaties voor kinderen"),
]
SC_ZORG = [
    ("Je hebt al een week hoofdpijn en koorts.", "Je belt de huisarts"),
    ("Het is zaterdagnacht en je kind heeft hoge koorts die niet zakt.", "Je belt de huisartsenpost"),
    ("Iemand op straat is bewusteloos en ademt niet goed.", "Je belt 112"),
    ("Je moet een medicijn ophalen dat de huisarts heeft voorgeschreven.", "Je gaat naar de apotheek"),
    ("Je bent zwanger en wilt begeleiding tijdens de zwangerschap.", "Je neemt contact op met een verloskundige"),
    ("Je baby is drie maanden en moet gewogen en gevaccineerd worden.", "Je gaat naar het consultatiebureau"),
    ("Je hebt pijn aan een kies.", "Je maakt een afspraak bij de tandarts"),
    ("Je voelt je al lange tijd somber en wilt hulp.", "Je bespreekt het met de huisarts"),
]
SC_ZORG_OPTS = [x[1] for x in SC_ZORG]
G_ZORG = {
    "zorg die in de basisverzekering zit": ["een bezoek aan de huisarts", "zorg in het ziekenhuis", "medicijnen op recept", "de verloskundige", "zorg van de wijkverpleegkundige"],
    "zorg waarvoor je vaak een aanvullende verzekering nodig hebt": ["de tandarts voor volwassenen", "een bril of lenzen", "fysiotherapie vanaf de eerste behandeling",
                                                                     "alternatieve geneeswijzen"],
}
GZ_QA = [
    ("Wie moet in Nederland een zorgverzekering hebben?", "Iedereen die in Nederland woont of werkt", ["Alleen mensen met een baan", "Alleen mensen boven de 65",
     "Niemand, het is vrijwillig"], "De basisverzekering is verplicht. Kinderen tot 18 zijn gratis meeverzekerd."),
    ("Bij wie ga je meestal eerst langs als je ziek bent?", "Bij de huisarts", ["Meteen bij de specialist in het ziekenhuis", "Bij de apotheek", "Bij de GGD"],
     "De huisarts verwijst je zo nodig door."),
    ("Wat bel je bij levensgevaar?", "112", ["0900-8844", "Het nummer van de huisarts", "De zorgverzekeraar"], "112 is het alarmnummer voor politie, brandweer en ambulance."),
    ("Waar kun je ’s nachts terecht als het niet kan wachten tot de huisarts weer open is?", "Bij de huisartsenpost", ["Bij de apotheek", "Bij het consultatiebureau",
     "Bij de gemeente"], "Bel eerst, zonder afspraak word je niet geholpen."),
    ("Wat is het eigen risico?", "Het deel van de zorgkosten dat je zelf betaalt voordat de verzekeraar betaalt", ["De premie van je verzekering",
     "Een boete als je te laat bent", "Een korting voor gezonde mensen"], "Voor de huisarts geldt geen eigen risico."),
    ("Moet je voor de huisarts eigen risico betalen?", "Nee, de huisarts valt niet onder het eigen risico", ["Ja, altijd", "Alleen ’s avonds", "Alleen voor kinderen"],
     "Voor medicijnen en het ziekenhuis betaal je wel eigen risico."),
    ("Hoe kom je meestal bij een specialist in het ziekenhuis?", "Met een verwijzing van de huisarts", ["Door zelf naar het ziekenhuis te lopen",
     "Via de gemeente", "Via de apotheek"], "Bij een spoedgeval kun je wel direct naar de spoedeisende hulp."),
    ("Wat doet het consultatiebureau?", "Het volgt de groei en gezondheid van jonge kinderen en geeft vaccinaties", ["Het verkoopt medicijnen",
     "Het regelt de kinderbijslag", "Het geeft rijlessen"], "De bezoeken zijn gratis."),
    ("Wat is een mantelzorger?", "Iemand die onbetaald voor een zieke naaste zorgt", ["Een betaalde verpleegkundige", "Een arts in opleiding",
     "Een medewerker van de zorgverzekeraar"], "Gemeenten bieden ondersteuning aan mantelzorgers."),
    ("Mag een arts zomaar vertellen wat er met jou aan de hand is?", "Nee, een arts heeft een beroepsgeheim", ["Ja, aan iedereen", "Ja, aan je werkgever",
     "Ja, aan je buren"], "Je medische gegevens zijn privé."),
]
GZ_TF = [
    "het alarmnummer bij levensgevaar is [112|0900-8844|911|113]",
    "baby’s worden gevaccineerd en gewogen op [het consultatiebureau|de apotheek|de huisartsenpost|het gemeentehuis]",
    "medicijnen op recept haal je bij [de apotheek|de GGD|de Belastingdienst|de huisartsenpost]",
    "de basisverzekering is in Nederland [verplicht|vrijwillig|alleen voor werkenden|alleen voor ouderen]",
    "kinderen tot [18|12|16|21] jaar zijn gratis meeverzekerd bij hun ouders",
    "’s nachts bel je bij spoed die niet levensbedreigend is [de huisartsenpost|112|de apotheek|de verzekeraar]",
    ("Voor de huisarts betaal je geen eigen risico.", "Elk bezoek aan de huisarts gaat van je eigen risico af."),
    ("Een arts heeft een beroepsgeheim.", "Een arts mag aan je werkgever vertellen welke ziekte je hebt."),
    ("Voor de specialist heb je meestal een verwijzing van de huisarts nodig.", "Iedereen gaat zonder verwijzing naar de specialist."),
    ("Vaccinaties voor kinderen in het Rijksvaccinatieprogramma zijn gratis.", "Ouders betalen zelf voor alle vaccinaties van hun kinderen."),
    ("Bij een niet-dringende vraag bel je de huisarts overdag.", "Voor een kleine vraag bel je het beste 112."),
]

# ================================================================ 2. Onderwijs en opvoeding
ONDW = [
    ("de leerplicht", "de plicht om naar school te gaan vanaf 5 jaar"),
    ("de kwalificatieplicht", "de plicht om tot 18 jaar naar school te gaan als je nog geen diploma havo, vwo of mbo-2 hebt"),
    ("de leerplichtambtenaar", "de medewerker van de gemeente die controleert of kinderen naar school gaan"),
    ("het basisonderwijs", "de school voor kinderen van ongeveer 4 tot 12 jaar"),
    ("het vmbo", "het voorbereidend middelbaar beroepsonderwijs, vier jaar"),
    ("de havo", "het hoger algemeen voortgezet onderwijs, vijf jaar"),
    ("het vwo", "het voorbereidend wetenschappelijk onderwijs, zes jaar"),
    ("het mbo", "het middelbaar beroepsonderwijs, met een opleiding voor een beroep"),
    ("het hbo", "het hoger beroepsonderwijs, aan een hogeschool"),
    ("het wo", "het wetenschappelijk onderwijs, aan een universiteit"),
    ("het schooladvies", "het advies van de basisschool over welke soort middelbare school past"),
    ("de doorstroomtoets", "de toets in groep 8 die naast het schooladvies wordt gebruikt"),
    ("de oudergesprekken", "afspraken tussen ouders en de leerkracht over hoe het met het kind gaat"),
    ("de medezeggenschapsraad", "een raad van ouders en personeel die meepraat over de school"),
    ("de studiefinanciering", "geld van DUO voor studenten in het mbo, hbo of wo"),
    ("de voorschoolse educatie", "een programma voor peuters, bijvoorbeeld met extra aandacht voor taal"),
    ("de kinderopvang", "opvang voor kinderen als de ouders werken"),
    ("de buitenschoolse opvang", "opvang voor schoolkinderen voor en na schooltijd"),
]
G_SCHOOL = {
    "een vorm van voortgezet onderwijs": ["het vmbo", "de havo", "het vwo", "het praktijkonderwijs"],
    "een vorm van hoger onderwijs": ["het hbo", "het wo", "een bachelor aan een hogeschool", "een master aan een universiteit"],
    "een vorm van opvang voor jonge kinderen": ["het kinderdagverblijf", "de gastouder", "de buitenschoolse opvang", "de peuteropvang"],
}
SC_OPV = [
    ("Je kind is vaak zonder reden afwezig op school.", "De school meldt het bij de leerplichtambtenaar"),
    ("Je wilt weten hoe je kind het doet op school.", "Je maakt een afspraak met de leerkracht"),
    ("Je kind van 16 heeft nog geen diploma en wil stoppen met school.", "Dat mag niet; het moet tot 18 jaar naar school vanwege de kwalificatieplicht"),
    ("Je wilt op vakantie in de schoolweken.", "Dat mag alleen in uitzonderingen en met toestemming van de directeur"),
    ("Je hebt vragen over de opvoeding van je kind.", "Je kunt terecht bij het Centrum voor Jeugd en Gezin"),
    ("Je gaat studeren aan een hogeschool en hebt geld nodig.", "Je vraagt studiefinanciering aan bij DUO"),
    ("Je denkt dat een kind thuis wordt mishandeld.", "Je belt Veilig Thuis"),
]
SC_OPV_OPTS = [x[1] for x in SC_OPV]
OW_QA = [
    ("Vanaf welke leeftijd is een kind in Nederland leerplichtig?", "Vanaf 5 jaar", ["Vanaf 4 jaar", "Vanaf 6 jaar", "Vanaf 3 jaar"],
     "De meeste kinderen gaan al vanaf hun vierde naar school."),
    ("Tot welke leeftijd moet je naar school als je nog geen startkwalificatie hebt?", "Tot 18 jaar", ["Tot 12 jaar", "Tot 16 jaar", "Tot 21 jaar"],
     "Een startkwalificatie is een diploma havo, vwo of mbo-2."),
    ("Wat bepaalt vooral naar welk soort middelbare school een kind gaat?", "Het schooladvies van de basisschool", ["De wens van de buren",
     "Het inkomen van de ouders", "De leeftijd van de ouders"], "De doorstroomtoets kan het advies hoger maken."),
    ("Hoe lang duurt de havo?", "Vijf jaar", ["Vier jaar", "Zes jaar", "Drie jaar"], "Met een havodiploma kun je naar het hbo."),
    ("Hoe lang duurt het vwo?", "Zes jaar", ["Vijf jaar", "Vier jaar", "Acht jaar"], "Met een vwo-diploma kun je naar de universiteit."),
    ("Wie geeft studiefinanciering?", "DUO", ["Het UWV", "De SVB", "De gemeente"], "DUO betekent Dienst Uitvoering Onderwijs."),
    ("Wat zijn de taken van ouders bij school?", "Ze zorgen dat het kind naar school gaat en houden contact met de school", ["Ze geven zelf les",
     "Ze bepalen de cijfers", "Ze hebben geen taken"], "Ouders gaan bijvoorbeeld naar oudergesprekken."),
    ("Mag je je kind slaan als straf?", "Nee, dat is in Nederland verboden", ["Ja, als het kind niet luistert", "Ja, thuis wel", "Alleen een beetje"],
     "Sinds 2007 staat in de wet dat ouders geen geweld mogen gebruiken bij de opvoeding."),
    ("Waar kun je terecht met vragen over opvoeden en opgroeien?", "Bij het Centrum voor Jeugd en Gezin", ["Bij de Belastingdienst", "Bij de Kamer van Koophandel",
     "Bij het CJIB"], "In sommige gemeenten heet het anders, bijvoorbeeld het wijkteam."),
    ("Wat is het verschil tussen openbaar en bijzonder onderwijs?", "Bijzondere scholen hebben vaak een godsdienst of levensbeschouwing", ["Openbare scholen kosten veel geld",
     "Bijzondere scholen zijn alleen voor meisjes", "Er is geen verschil"], "Beide worden betaald door de overheid (artikel 23 van de Grondwet)."),
]
OW_TF = [
    "een kind is leerplichtig vanaf [5|4|6|7] jaar",
    "het vwo duurt [zes|vijf|vier|drie] jaar",
    "studiefinanciering krijg je van [DUO|het UWV|de SVB|de gemeente]",
    "of kinderen naar school gaan, wordt gecontroleerd door [de leerplichtambtenaar|de politie|de huisarts|de Belastingdienst]",
    "met een havodiploma kun je verder studeren aan [het hbo|de universiteit|de basisschool|het vmbo]",
    "bij een vermoeden van kindermishandeling kun je bellen met [Veilig Thuis|de Huurcommissie|het CJIB|DUO]",
    ("Ouders mogen hun kinderen niet slaan.", "Ouders mogen hun kinderen slaan als straf."),
    ("Openbare en bijzondere scholen worden allebei door de overheid betaald.", "Alleen openbare scholen worden door de overheid betaald."),
    ("Vakantie buiten de schoolvakanties mag alleen bij uitzondering en met toestemming.", "Ouders mogen hun kind elke week een dag thuishouden."),
    ("Jongens en meisjes krijgen samen les.", "Meisjes mogen in Nederland niet naar de universiteit."),
]

# ================================================================ 3. Omgangsvormen, waarden en feestdagen
FEEST = [
    ("Koningsdag", "27 april"), ("Dodenherdenking", "4 mei"), ("Bevrijdingsdag", "5 mei"), ("Keti Koti", "1 juli"),
    ("Prinsjesdag", "de derde dinsdag van september"), ("Sinterklaas (pakjesavond)", "5 december"), ("Kerstmis", "25 en 26 december"),
    ("Oudejaarsavond", "31 december"), ("Nieuwjaarsdag", "1 januari"), ("Moederdag", "de tweede zondag van mei"), ("Vaderdag", "de derde zondag van juni"),
]
FEEST_W = [
    ("Koningsdag", "de verjaardag van de koning, met vrijmarkten en oranje kleding"),
    ("Dodenherdenking", "twee minuten stilte voor de oorlogsslachtoffers"),
    ("Bevrijdingsdag", "het vieren van de vrijheid met bevrijdingsfestivals"),
    ("Sinterklaas", "een kinderfeest met cadeautjes, gedichten en pepernoten"),
    ("Prinsjesdag", "de koning leest de troonrede voor en de regering presenteert de begroting"),
    ("Keti Koti", "het herdenken en vieren van de afschaffing van de slavernij"),
    ("Oudejaarsavond", "het afscheid van het jaar met oliebollen en vuurwerk om middernacht"),
    ("Pasen", "een christelijk feest, vaak met eieren zoeken voor kinderen"),
    ("het Suikerfeest", "het feest aan het einde van de ramadan"),
    ("het Offerfeest", "een islamitisch feest waarbij families samenkomen en delen met anderen"),
]
OMGANG = [
    ("op tijd komen", "dat je op het afgesproken tijdstip aanwezig bent, ook bij de huisarts of op het werk"),
    ("een afspraak afzeggen", "op tijd laten weten dat je niet kunt komen"),
    ("je mening zeggen", "eerlijk en direct zeggen wat je denkt, ook tegen je baas of leraar"),
    ("de kraamvisite", "het bezoek aan een gezin met een pasgeboren baby"),
    ("de verjaardagskring", "het in een kring zitten op een verjaardag, waarbij je iedereen feliciteert"),
    ("de beschuit met muisjes", "wat je krijgt als er een baby is geboren"),
    ("tutoyeren", "iemand met ‘je’ aanspreken in plaats van ‘u’"),
    ("vousvoyeren", "iemand met ‘u’ aanspreken, bijvoorbeeld een oudere of onbekende"),
    ("de vrijwilliger", "iemand die onbetaald werk doet voor anderen of een vereniging"),
    ("het burenbezoek", "kennismaken met de buren als je net in een nieuwe woning woont"),
]
G_WAARDE = {
    "een belangrijke waarde in Nederland": ["gelijkheid van man en vrouw", "vrijheid van meningsuiting", "vrijheid van godsdienst",
                                            "respect voor andere levenswijzen", "zelfbeschikking over je eigen leven"],
    "iets wat in Nederland verboden is": ["discriminatie", "eerwraak", "huiselijk geweld", "een kind uithuwelijken", "vrouwelijke genitale verminking"],
}
SC_OMG = [
    ("Je hebt om 10.00 uur een afspraak bij de huisarts, maar je kunt niet komen.", "Je zegt de afspraak zo snel mogelijk af"),
    ("Je buurvrouw heeft een baby gekregen.", "Je feliciteert haar en gaat eventueel op kraamvisite na een afspraak"),
    ("Je collega is jarig en heeft taart meegenomen.", "Je feliciteert je collega"),
    ("Je bent uitgenodigd voor een verjaardag om 15.00 uur.", "Je komt ongeveer op de afgesproken tijd"),
    ("Je ziet dat iemand op straat wordt uitgescholden om zijn geloof.", "Dat is discriminatie; je kunt het melden"),
    ("Je wilt je nieuwe buren leren kennen.", "Je stelt je even voor aan de buren"),
    ("Je bent het niet eens met je leidinggevende.", "Je zegt rustig en eerlijk wat je ervan vindt"),
]
SC_OMG_OPTS = [x[1] for x in SC_OMG]
OM_QA = [
    ("Wat doe je meestal als je iemand voor het eerst ontmoet?", "Je geeft een hand en zegt je naam", ["Je geeft een zoen op de mond", "Je zegt niets",
     "Je buigt diep"], "Bij vrienden en familie geven mensen vaak drie zoenen op de wang."),
    ("Wat vinden Nederlanders belangrijk bij afspraken?", "Dat je op tijd bent of op tijd afzegt", ["Dat je altijd een uur later komt", "Dat je nooit afspraken maakt",
     "Dat je zonder afspraak langskomt"], "Vooral bij de huisarts, op school en op het werk."),
    ("Mogen mannen en vrouwen in Nederland hetzelfde werk doen?", "Ja, mannen en vrouwen zijn gelijk", ["Nee, sommige banen zijn alleen voor mannen",
     "Alleen als de man het goedvindt", "Alleen getrouwde vrouwen"], "Dat staat in artikel 1 van de Grondwet."),
    ("Wat betekent de vrijheid van godsdienst?", "Iedereen mag zelf kiezen welk geloof hij heeft, of geen geloof", ["Iedereen moet christen zijn",
     "Geloof is verboden", "De overheid kiest je geloof"], "Je mag ook van geloof veranderen."),
    ("Wie beslist met wie iemand trouwt?", "De persoon zelf", ["De ouders", "De gemeente", "De werkgever"], "Gedwongen huwelijken zijn verboden."),
    ("Mogen twee mannen of twee vrouwen in Nederland met elkaar trouwen?", "Ja, sinds 2001", ["Nee, dat is verboden", "Alleen in Amsterdam", "Alleen in de kerk"],
     "Nederland was het eerste land ter wereld dat dit toestond."),
    ("Wat krijgen bezoekers vaak als er een baby is geboren?", "Beschuit met muisjes", ["Oliebollen", "Pepernoten", "Stroopwafels"],
     "Roze en witte muisjes voor een meisje, blauwe en witte voor een jongen."),
    ("Wat eet je traditioneel met oud en nieuw?", "Oliebollen", ["Pepernoten", "Beschuit met muisjes", "Paaseieren"], "Om middernacht wensen mensen elkaar een gelukkig nieuwjaar."),
    ("Wat is vrijwilligerswerk?", "Werk dat je onbetaald doet voor anderen", ["Werk waarvoor je extra betaald krijgt", "Werk dat verplicht is",
     "Werk in een fabriek"], "Veel Nederlanders doen vrijwilligerswerk, bijvoorbeeld bij een sportclub."),
    ("Hoe spreek je een oudere onbekende meestal aan?", "Met ‘u’", ["Met ‘jij’", "Met een bijnaam", "Met ‘hé jij’"], "Collega’s en vrienden zeggen meestal ‘je’ of ‘jij’."),
]
OM_TF = [
    "Koningsdag is op [27 april|5 mei|4 mei|5 december]",
    "Dodenherdenking is op [4 mei|5 mei|27 april|1 juli]",
    "pakjesavond van Sinterklaas is op [5 december|25 december|31 december|11 november]",
    "op oudejaarsavond eten mensen vaak [oliebollen|pepernoten|beschuit met muisjes|paaseieren]",
    "bij de geboorte van een baby krijg je vaak [beschuit met muisjes|oliebollen|pepernoten|appeltaart]",
    "een oudere onbekende spreek je meestal aan met [u|jij|je|jullie]",
    ("Mannen en vrouwen hebben in Nederland dezelfde rechten.", "Vrouwen hebben in Nederland minder rechten dan mannen."),
    ("Je mag in Nederland zelf kiezen met wie je trouwt.", "Ouders bepalen in Nederland met wie hun kinderen trouwen."),
    ("Discriminatie is in Nederland verboden.", "Discriminatie op grond van afkomst is in Nederland toegestaan."),
    ("Als je niet kunt komen, zeg je een afspraak op tijd af.", "Een afspraak afzeggen is niet nodig, je komt gewoon niet."),
    ("Op Koningsdag dragen veel mensen oranje kleding.", "Op Koningsdag herdenken mensen de oorlogsslachtoffers."),
]


def feest_maker(R, lv):
    n, d = R.choice(FEEST)
    if R.random() < 0.5:
        w = [x[1] for x in FEEST if x[0] != n]
        R.shuffle(w)
        return item("Wanneer is %s?" % n, d, w[:3], "%s is op %s." % (n, d))
    w = [x[0] for x in FEEST if x[0] != n]
    R.shuffle(w)
    return item("Welke dag of welk feest valt op %s?" % d, n, w[:3], "Op %s is het %s." % (d, n))


WIE = ["je kind", "je partner", "je moeder", "je buurman", "je dochter van 8", "je zoon van 3", "je vader", "je huisgenoot"]
DAG = [("op dinsdagochtend", 0), ("op woensdagmiddag", 0), ("op vrijdagochtend", 0), ("op maandagmiddag", 0),
       ("op zaterdagnacht", 1), ("op zondagmiddag", 1), ("om drie uur ’s nachts", 1), ("op tweede kerstdag", 1), ("op Koningsdag", 1)]
KLACHT = [("heeft al drie dagen keelpijn", 0), ("heeft een vervelende hoest", 0), ("heeft last van een uitslag op de huid", 0),
          ("heeft hoge koorts die niet zakt", 1), ("heeft een diepe snee in de hand die blijft bloeden", 1), ("is gevallen en de enkel is erg dik", 1),
          ("is plotseling bewusteloos", 2), ("heeft ernstige pijn op de borst", 2), ("krijgt heel moeilijk adem", 2), ("is na een ongeluk zwaargewond", 2)]
OPT = ["Een afspraak maken bij de huisarts", "De huisartsenpost bellen", "112 bellen", "Wachten tot volgende week"]


def zorg_maker(R, lv):
    w = R.choice(WIE)
    d, nacht = R.choice(DAG)
    k, ernst = R.choice(KLACHT)
    if ernst == 2:
        a, e = OPT[2], "Bij levensgevaar bel je altijd meteen 112, op elk moment van de dag."
    elif ernst == 1 and nacht:
        a, e = OPT[1], "Het kan niet wachten en de huisarts is dicht, dus je belt de huisartsenpost."
    elif ernst == 1:
        a, e = "De huisarts direct bellen", "Overdag bel je bij spoed de huisarts; die maakt dezelfde dag tijd."
    elif nacht:
        a, e = "Wachten tot de huisarts weer open is", "Het is niet dringend, dus je belt de huisarts op de eerstvolgende werkdag."
    else:
        a, e = OPT[0], "Het is niet dringend en de huisarts is open: je maakt een afspraak."
    alts = [x for x in OPT + ["De huisarts direct bellen", "Wachten tot de huisarts weer open is"] if x != a]
    R.shuffle(alts)
    return item("Het is %s. %s %s. Wat doe je?" % (d, w[0].upper() + w[1:], k), a, alts[:3], e)


def er_maker(R, lv):
    er = R.choice([385, 400, 500, 600, 885])
    k = R.choice(range(60, 1500, 15))
    a = min(er, k)
    return item("Stel dat je eigen risico %d euro is en nog helemaal niet gebruikt. Je krijgt een rekening van %d euro voor zorg uit de basisverzekering (niet de huisarts). Hoeveel betaal je zelf?" % (er, k),
                "%d euro" % a, ["%d euro" % x for x in sorted({0, k, er, k // 2, er + k, abs(k - er)} - {a})][:3],
                "Je betaalt zelf tot het eigen risico op is: het kleinste van %d en %d is %d euro." % (er, k, a))


def leer_maker(R, lv):
    n = R.randint(3, 20)
    dipl = R.random() < 0.4 and n >= 16
    if n < 5:
        a, e = "Nee, het kind is nog niet leerplichtig", "De leerplicht begint op 5 jaar."
    elif n < 16:
        a, e = "Ja, het kind is leerplichtig", "Tot en met het schooljaar waarin het kind 16 wordt, geldt de leerplicht."
    elif n < 18 and not dipl:
        a, e = "Ja, door de kwalificatieplicht", "Zonder diploma havo, vwo of mbo-2 moet je tot 18 jaar naar school."
    else:
        a, e = "Nee, er is geen plicht meer", ("Met een startkwalificatie vervalt de kwalificatieplicht." if dipl else "Vanaf 18 jaar is er geen leer- of kwalificatieplicht meer.")
    alts = [x for x in ["Nee, het kind is nog niet leerplichtig", "Ja, het kind is leerplichtig", "Ja, door de kwalificatieplicht", "Nee, er is geen plicht meer"] if x != a]
    who = R.choice(["Sara", "Mohamed", "Daan", "Fatima", "Noah", "Emma", "Yusuf", "Lotte"])
    q = "%s is %d jaar%s. Moet %s naar school?" % (who, n, " en heeft een havodiploma" if dipl else (" en heeft nog geen diploma" if n >= 16 else ""), who)
    return item(q, a, alts, e)


PERS = [("de huisarts, die je nog niet kent", "u"), ("een oudere vrouw bij de bushalte", "u"), ("de burgemeester", "u"), ("een agent die je aanspreekt", "u"),
        ("de onbekende man van het gemeenteloket", "u"), ("je nieuwe buurman van 80", "u"), ("de directeur bij een sollicitatiegesprek", "u"),
        ("je beste vriend", "je"), ("je klasgenoot op de taalcursus", "je"), ("je broer", "je"), ("een kind van 6 in de speeltuin", "je"),
        ("je collega met wie je al jaren werkt", "je"), ("je dochter", "je"), ("een jongen van je sportclub", "je")]


def u_maker(R, lv):
    p, a = R.choice(PERS)
    return item("Spreek je %s meestal aan met ‘u’ of met ‘je’?" % p, "Met ‘%s’" % a, ["Met ‘%s’" % ("je" if a == "u" else "u"), "Met ‘jullie’", "Met de achternaam zonder ‘u’ of ‘je’"],
                "Ouderen, onbekenden en mensen in een formele situatie spreek je meestal aan met ‘u’; vrienden, familie, collega’s en kinderen met ‘je’.")


import datetime as _dt
MND = ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober", "november", "december"]
WD = ["maandag", "dinsdag", "woensdag", "donderdag", "vrijdag", "zaterdag", "zondag"]


def _nth(y, m, wd, n):
    d = _dt.date(y, m, 1)
    d += _dt.timedelta((wd - d.weekday()) % 7 + 7 * (n - 1))
    return d


def _fd(d):
    return "%s %d %s" % (WD[d.weekday()], d.day, MND[d.month - 1])


def datum_maker(R, lv):
    y = R.randint(2027, 2060)
    k = R.choice(["kd", "md", "vd", "pd"])
    if k == "kd":
        d = _dt.date(y, 4, 27)
        if d.weekday() == 6:
            d = _dt.date(y, 4, 26)
        q, e = "Op welke dag valt Koningsdag in %d?" % y, "Koningsdag is op 27 april; valt dat op een zondag, dan is het op zaterdag 26 april."
        wr = [_dt.date(y, 4, 27) + _dt.timedelta(x) for x in (-1, 1, 8, 0)] + [_dt.date(y, 5, 5)]
    elif k == "md":
        d = _nth(y, 5, 6, 2)
        q, e = "Op welke datum valt Moederdag in %d?" % y, "Moederdag is de tweede zondag van mei."
        wr = [_nth(y, 5, 6, 1), _nth(y, 5, 6, 3), _nth(y, 6, 6, 2)]
    elif k == "vd":
        d = _nth(y, 6, 6, 3)
        q, e = "Op welke datum valt Vaderdag in %d?" % y, "Vaderdag is de derde zondag van juni."
        wr = [_nth(y, 6, 6, 2), _nth(y, 6, 6, 4), _nth(y, 5, 6, 3)]
    else:
        d = _nth(y, 9, 1, 3)
        q, e = "Op welke datum is Prinsjesdag in %d?" % y, "Prinsjesdag is de derde dinsdag van september."
        wr = [_nth(y, 9, 1, 2), _nth(y, 9, 1, 4), _nth(y, 9, 3, 3)]
    ws = []
    for w in wr:
        if w != d and _fd(w) not in ws:
            ws.append(_fd(w))
    return item(q, _fd(d), ws[:3], e)


DIPL = [("een vmbo-diploma (theoretische leerweg)", "Naar het mbo of naar de havo"), ("een havodiploma", "Naar het hbo"),
        ("een vwo-diploma", "Naar het wo (universiteit) of het hbo"), ("een mbo-4-diploma", "Naar het hbo"),
        ("een mbo-2-diploma", "Gaan werken of een mbo-opleiding op niveau 3 of 4 doen"), ("een hbo-bachelor", "Gaan werken of een master doen")]
DOPT = sorted({x[1] for x in DIPL})


def dipl_maker(R, lv):
    d, a = R.choice(DIPL)
    who = R.choice(["Sara", "Mohamed", "Daan", "Fatima", "Noah", "Emma", "Yusuf", "Lotte", "Amira", "Tim"])
    w = [x for x in DOPT if x != a]
    R.shuffle(w)
    return item("%s heeft %s. Wat kan %s daarna doen?" % (who, d, who), a, w[:3], "Na %s: %s." % (d, a[0].lower() + a[1:]))


def groep_maker(R, lv):
    g = R.randint(1, 8)
    a = g + 3
    return item("Een kind zit in groep %d van de basisschool. Hoe oud is het ongeveer?" % g, "%d jaar" % a,
                ["%d jaar" % x for x in sorted({a - 2, a + 2, a + 4, a + 6} - {a})][:3],
                "In groep 1 zijn kinderen ongeveer 4 jaar; elk jaar gaan ze een groep verder: groep %d is dus ongeveer %d jaar." % (g, a))


def lp_maker(R, lv):
    y = R.randint(2019, 2024)
    m = R.randint(1, 12)
    d = R.randint(1, 28)
    m2, y2 = (m + 1, y + 5) if m < 12 else (1, y + 6)
    a = "1 %s %d" % (MND[m2 - 1], y2)
    w = ["%d %s %d" % (d, MND[m - 1], y + 5), "1 %s %d" % (MND[m2 - 1], y2 - 1), "1 september %d" % (y + 6 if m2 > 8 else y + 5)]
    w = [x for x in w if x != a]
    if len(w) < 3:
        w.append("1 januari %d" % (y + 7))
    who = R.choice(["Sara", "Mohamed", "Daan", "Fatima", "Noah", "Emma", "Yusuf", "Lotte", "Amira", "Tim"])
    return item("%s is geboren op %d %s %d. Vanaf welke datum is %s leerplichtig?" % (who, d, MND[m - 1], y, who), a, w[:3],
                "De leerplicht begint op de eerste dag van de maand nadat een kind 5 jaar is geworden: %s wordt 5 in %s %d, dus vanaf %s." % (who, MND[m - 1], y + 5, a))


def tijd_maker(R, lv):
    h = R.randint(8, 17)
    mm = R.choice([0, 15, 30, 45])
    dlt = R.choice([-20, -15, -10, -5, 0, 0, 5, 10, 15, 20, 25])
    t0 = h * 60 + mm
    t1 = t0 + dlt
    plek = R.choice(["bij de huisarts", "bij de tandarts", "op je werk", "op de taalcursus", "bij het gemeenteloket", "voor een sollicitatiegesprek"])
    def f(t):
        return "%d.%02d uur" % (t // 60, t % 60)
    if dlt == 0:
        a = "Precies op tijd"
    elif dlt < 0:
        a = "%d minuten te vroeg" % -dlt
    else:
        a = "%d minuten te laat" % dlt
    w = sorted({"Precies op tijd", "%d minuten te laat" % abs(dlt or 10), "%d minuten te vroeg" % abs(dlt or 10), "%d minuten te laat" % (abs(dlt) + 10), "%d minuten te vroeg" % (abs(dlt) + 15)} - {a})
    return item("Je afspraak %s is om %s. Je komt om %s binnen. Hoe ben je?" % (plek, f(t0), f(t1)), a, w[:3],
                "In Nederland vinden mensen het belangrijk om op tijd te zijn. Ben je te laat, laat het dan van tevoren weten.")


WENS = [("is jarig", "Gefeliciteerd!"), ("heeft net een baby gekregen", "Gefeliciteerd met de geboorte!"), ("is ziek", "Beterschap!"),
        ("heeft net zijn of haar vader verloren", "Gecondoleerd."), ("gaat morgen examen doen", "Succes!"), ("gaat met vakantie", "Fijne vakantie!"),
        ("niest", "Gezondheid!"), ("gaat net aan tafel eten", "Eet smakelijk!"), ("is net geslaagd voor het rijexamen", "Gefeliciteerd met je rijbewijs!")]
WENS_O = sorted({w for _, w in WENS})


def wens_maker(R, lv):
    who = R.choice(["Je collega", "Je buurvrouw", "Je vriend", "Je klasgenoot", "Je zus", "De leerkracht van je kind", "Je huisgenoot", "Je teamleider"])
    s_, a = R.choice(WENS)
    w = [x for x in WENS_O if x != a]
    R.shuffle(w)
    return item("%s %s. Wat zeg je?" % (who, s_), a, w[:3], "Bij deze situatie past: %s" % a)


UNITS = [
    U("gezondheid-en-zorg", 1, "Gezondheid en zorg: KNM-examen", "Gezondheid en zorg",
      "Oefenvragen voor het KNM-examen over de gezondheidszorg: huisarts en huisartsenpost, 112, zorgverzekering en eigen risico, apotheek, consultatiebureau en GGD.",
      "Eerst naar de huisarts", "Huisarts, verwijzing, huisartsenpost, 112, apotheek, basisverzekering, eigen risico, consultatiebureau en beroepsgeheim.",
      "De gezondheidszorg in Nederland",
      ["Bij klachten ga je eerst naar de <b>huisarts</b>. Voor een specialist heb je meestal een <b>verwijzing</b> nodig.",
       "Na sluitingstijd bel je de <b>huisartsenpost</b>; bij levensgevaar bel je <b>112</b>.",
       "Iedereen moet een <b>basisverzekering</b> hebben. Voor veel zorg betaal je eerst je <b>eigen risico</b>, maar niet voor de huisarts."],
      [("Je kind heeft op zondagnacht hoge koorts. Wie bel je?", ["Geen levensgevaar: niet 112", "De huisarts is dicht: huisartsenpost"], "De huisartsenpost")],
      ["Bij elke klacht meteen naar het ziekenhuis gaan zonder verwijzing.", "112 bellen voor een vraag die geen spoed heeft.",
       "Denken dat de huisarts onder het eigen risico valt."],
      [("Wat kost een bezoek aan de huisarts?", "De huisarts zit in de basisverzekering en valt niet onder het eigen risico, dus je betaalt meestal niets extra."),
       ("Hoe vind ik een huisarts?", "Schrijf je zo snel mogelijk na je verhuizing in bij een huisarts in de buurt. Vraag de gemeente of buren om tips.")],
      dict(qa=GZ_QA, tf=GZ_TF, topic="de gezondheidszorg", w_roman=1, w_count=1),
      [(30, zorg_maker), (4, er_maker), C.pr(ZORG, "Wat is ‘%s’?", "Hoe noem je dit: %s?", 24), (18, C.scen(SC_ZORG, SC_ZORG_OPTS, "Wat doe je? %s"))] + C.grp(G_ZORG, 14, 8)),
    U("onderwijs-en-opvoeding", 2, "Onderwijs en opvoeding: KNM-examen", "Onderwijs en opvoeding",
      "Oefenvragen voor het KNM-examen over onderwijs en opvoeding: leerplicht vanaf 5, kwalificatieplicht, vmbo, havo en vwo, mbo, hbo en wo, DUO en opvoedhulp.",
      "Leerplichtig vanaf 5 jaar", "Basisschool en schooladvies, vmbo, havo, vwo, mbo, hbo, wo, leerplicht, DUO, kinderopvang en opvoeden zonder geweld.",
      "Het onderwijssysteem en de opvoeding in Nederland",
      ["Kinderen zijn <b>leerplichtig vanaf 5 jaar</b>. Zonder diploma havo, vwo of mbo-2 moet je tot <b>18 jaar</b> naar school.",
       "Na de basisschool volgt het <b>vmbo</b> (4 jaar), de <b>havo</b> (5 jaar) of het <b>vwo</b> (6 jaar). Daarna het <b>mbo</b>, <b>hbo</b> of <b>wo</b>.",
       "Ouders houden contact met school. <b>Geweld</b> bij de opvoeding is verboden; voor vragen is er het Centrum voor Jeugd en Gezin."],
      [("Lisa heeft een havodiploma. Waar kan ze verder studeren?", ["Havo bereidt voor op het hoger beroepsonderwijs", "Dus: een hogeschool"], "Het hbo")],
      ["Havo en vwo verwarren (5 en 6 jaar).", "Denken dat leerplicht pas bij 6 jaar begint.", "Denken dat het UWV studiefinanciering geeft; dat is DUO."],
      [("Mag mijn kind een dag vrij krijgen voor een familiefeest?", "Voor bijzondere gebeurtenissen kan de directeur verlof geven; vraag het op tijd aan."),
       ("Wat is het schooladvies?", "In groep 8 geeft de basisschool een advies voor de middelbare school, op basis van de ontwikkeling van het kind.")],
      dict(qa=OW_QA, tf=OW_TF, topic="onderwijs en opvoeding", w_roman=1, w_count=1),
      [(28, lp_maker), (16, leer_maker), (16, dipl_maker), (8, groep_maker), C.pr(ONDW, "Wat is ‘%s’?", "Hoe noem je dit: %s?", 26), (16, C.scen(SC_OPV, SC_OPV_OPTS, "Wat gebeurt er of wat doe je? %s"))] + C.grp(G_SCHOOL, 14, 8)),
    U("omgangsvormen-waarden-en-feestdagen", 3, "Omgangsvormen, waarden en feestdagen: KNM-examen", "Omgangsvormen en feestdagen",
      "Oefenvragen voor het KNM-examen over omgangsvormen en waarden: op tijd komen, u en je, gelijkheid, vrijheid, discriminatie en de feestdagen van het jaar.",
      "Op tijd komen, gelijk behandelen", "Afspraken, groeten, u en je, gelijkheid van man en vrouw, vrijheid van godsdienst, Koningsdag, 4 en 5 mei, Sinterklaas.",
      "Omgangsvormen, kernwaarden en feestdagen in Nederland",
      ["Nederlanders maken veel <b>afspraken</b> en vinden het belangrijk dat je <b>op tijd</b> komt of op tijd afzegt.",
       "Belangrijke waarden: <b>gelijkheid</b> van man en vrouw, <b>vrijheid</b> van meningsuiting en godsdienst, en zelf kiezen met wie je trouwt. <b>Discriminatie</b> is verboden.",
       "Feestdagen: <b>Koningsdag</b> (27 april), <b>4 en 5 mei</b>, <b>Sinterklaas</b> (5 december) en oud en nieuw met oliebollen."],
      [("Je kunt niet naar je afspraak bij de tandarts. Wat doe je?", ["Afspraken zijn belangrijk", "Bel op tijd om af te zeggen"], "Op tijd afzeggen")],
      ["Koningsdag en Bevrijdingsdag door elkaar halen.", "Denken dat je zonder afspraak bij iemand thuis kunt langskomen voor een lang bezoek.",
       "Directheid opvatten als onbeleefdheid; eerlijk je mening zeggen is gewoon."],
      [("Waarom zeggen Nederlanders zo direct wat ze denken?", "Eerlijkheid en openheid worden gewaardeerd. Het is meestal niet onbeleefd bedoeld."),
       ("Moet ik op Koningsdag vrij zijn?", "Koningsdag is een nationale feestdag; veel mensen zijn vrij, maar dat hangt af van je werk en de cao.")],
      dict(qa=OM_QA, tf=OM_TF, topic="omgangsvormen en feestdagen", w_roman=1, w_count=1),
      [(14, u_maker), (24, datum_maker), (6, tijd_maker), (22, wens_maker), (26, feest_maker), C.pr(FEEST_W, "Wat gebeurt er bij ‘%s’?", "Welk feest of welke dag is dit: %s?", 18), C.pr(OMGANG, "Wat betekent ‘%s’?", "Hoe noem je dit: %s?", 18),
       (14, C.scen(SC_OMG, SC_OMG_OPTS, "Wat is gebruikelijk? %s"))] + C.grp(G_WAARDE, 12, 6)),
]
