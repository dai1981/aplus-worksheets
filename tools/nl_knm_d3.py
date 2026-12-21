# -*- coding: utf-8 -*-
"""KNM, deel 3: werk, inkomen en wonen (drv.py nl-knm werk-inkomen-en-wonen)."""
import drv
import nl_cit_c as C
from sci_common import item


def U(*a, **k):
    return drv.U("nl-knm", *a, **k)


# ================================================================ 1. Werk en arbeidsrecht
WERK = [
    ("de cao", "afspraken tussen werkgevers en vakbonden over loon en werktijden in een sector"),
    ("de vakbond", "een vereniging die opkomt voor de belangen van werknemers"),
    ("de ondernemingsraad", "een groep gekozen werknemers die meepraat over het beleid van het bedrijf"),
    ("de proeftijd", "een periode aan het begin van een contract waarin je makkelijk kunt stoppen"),
    ("de opzegtermijn", "de tijd tussen het moment dat je ontslag neemt en je laatste werkdag"),
    ("het vakantiegeld", "minstens 8 procent van je brutoloon, meestal betaald in mei of juni"),
    ("de loonstrook", "een overzicht van je brutoloon, inhoudingen en nettoloon"),
    ("het minimumloon", "het laagste loon dat een werkgever volgens de wet moet betalen"),
    ("de bedrijfsarts", "een arts die adviseert over werk en ziekte"),
    ("het uitzendbureau", "een bedrijf dat tijdelijk werk zoekt voor werkzoekenden"),
    ("een zzp’er", "iemand die als zelfstandige zonder personeel werkt"),
    ("de Nederlandse Arbeidsinspectie", "de instantie die controleert of bedrijven zich aan de arbeidswetten houden"),
    ("het brutoloon", "je loon voordat belasting en premies eraf gaan"),
    ("het nettoloon", "het loon dat je echt op je rekening krijgt"),
]
G_SOORT = {
    "een uitkering of verzekering bij werk en ziekte": ["de WW", "de Ziektewet", "de WIA", "de Wajong"],
    "een soort arbeidscontract": ["een tijdelijk contract", "een vast contract", "een oproepcontract", "een uitzendcontract"],
    "een soort verlof": ["zwangerschapsverlof", "geboorteverlof", "ouderschapsverlof", "zorgverlof", "calamiteitenverlof"],
}
G_CONTRACT = {
    "een recht van werknemers in Nederland": ["vakantiedagen", "vakantiegeld", "loon doorbetaald krijgen bij ziekte", "zwangerschapsverlof",
                                              "minstens het minimumloon", "een veilige werkplek"],
    "een plicht van werknemers": ["op tijd op het werk komen", "je ziek melden volgens de regels", "het werk goed doen",
                                  "je aan afspraken in het contract houden", "geheim houden wat vertrouwelijk is"],
}
SC_WERK = [
    ("Je bent ziek en kunt vandaag niet werken.", "Je meldt je ziek bij je werkgever, volgens de regels van het bedrijf"),
    ("Je werkgever betaalt je minder dan het minimumloon.", "Je kunt het melden bij de Nederlandse Arbeidsinspectie"),
    ("Je bent ontslagen en hebt geen werk meer.", "Je vraagt een WW-uitkering aan bij het UWV"),
    ("Je wilt als zelfstandige een eigen bedrijf beginnen.", "Je schrijft je in bij de Kamer van Koophandel"),
    ("Je hebt een vraag over je cao en je rechten.", "Je kunt de vakbond om advies vragen"),
    ("Je wilt een nieuwe baan zoeken.", "Je kijkt naar vacatures en stuurt je cv met een brief"),
    ("Je collega wordt op het werk gepest om zijn afkomst.", "Dat is discriminatie; je kunt het melden bij de vertrouwenspersoon"),
    ("Je bent zwanger en wilt weten hoe lang je verlof krijgt.", "Je hebt recht op minstens 16 weken zwangerschaps- en bevallingsverlof"),
]
SC_WERK_OPTS = [x[1] for x in SC_WERK] + ["Je hoeft niets te doen, je werkgever regelt alles"]
WK_QA = [
    ("Hoe lang mag de proeftijd bij een vast contract hoogstens zijn?", "Twee maanden", ["Zes maanden", "Een jaar", "Twee weken"],
     "Bij een contract van zes maanden of korter mag er geen proeftijd zijn."),
    ("Hoeveel vakantiegeld krijg je minstens?", "8 procent van je brutoloon", ["1 procent van je loon", "Een vast bedrag van 100 euro", "Een extra maandsalaris"],
     "Je krijgt het meestal in mei of juni."),
    ("Hoeveel vakantiedagen heb je minstens bij een volledige werkweek van vijf dagen?", "20 dagen per jaar", ["5 dagen per jaar", "10 dagen per jaar", "40 dagen per jaar"],
     "Wettelijk is dat vier keer het aantal dagen dat je per week werkt."),
    ("Wie betaalt je loon door als je ziek bent?", "De werkgever, in principe tot twee jaar en minstens 70 procent", ["Niemand", "Alleen de gemeente",
     "Alleen de zorgverzekeraar"], "Daarna kun je een uitkering van het UWV aanvragen."),
    ("Waar vraag je een WW-uitkering aan?", "Bij het UWV", ["Bij de gemeente", "Bij de SVB", "Bij de Belastingdienst"], "WW is een uitkering als je werkloos wordt."),
    ("Wat is een cao?", "Afspraken tussen werkgevers en vakbonden over loon en werktijden", ["Een uitkering bij ziekte", "Een belasting op loon",
     "Een cursus voor werkzoekenden"], "Cao betekent collectieve arbeidsovereenkomst."),
    ("Vanaf hoeveel werknemers moet een bedrijf een ondernemingsraad hebben?", "Vanaf 50 werknemers", ["Vanaf 5 werknemers", "Vanaf 500 werknemers",
     "Dat is nooit verplicht"], "De ondernemingsraad praat mee over belangrijke besluiten."),
    ("Wat is het verschil tussen bruto en netto?", "Netto is wat overblijft na belasting en premies", ["Bruto is wat je echt krijgt",
     "Er is geen verschil", "Netto is altijd hoger dan bruto"], "Op je loonstrook zie je beide bedragen."),
    ("Wat moet een werkgever bij een tijdelijk contract doen als het niet wordt verlengd?", "Je minstens een maand van tevoren laten weten", ["Niets",
     "De burgemeester informeren", "Je een jaar loon betalen"], "Dat heet de aanzegplicht, bij contracten van zes maanden of langer."),
    ("Mag een werkgever je minder betalen omdat je een vrouw bent?", "Nee, dat is verboden", ["Ja, als het in het contract staat", "Ja, in kleine bedrijven",
     "Alleen bij parttimewerk"], "Gelijk werk betekent gelijk loon."),
    ("Wanneer krijg je in Nederland AOW?", "Als je de AOW-leeftijd bereikt; in 2026 is dat 67 jaar", ["Als je 55 wordt", "Als je 20 jaar hebt gewerkt",
     "Alleen als je weinig geld hebt"], "De AOW wordt betaald door de SVB."),
]
WK_TF = [
    "het vakantiegeld is minstens [8|2|15|25] procent van je brutoloon",
    "een WW-uitkering vraag je aan bij [het UWV|de SVB|de gemeente|de Kamer van Koophandel]",
    "de proeftijd bij een vast contract is hoogstens [twee maanden|zes maanden|een jaar|twee weken]",
    "bij een volledige werkweek heb je minstens [20|10|5|30] vakantiedagen per jaar",
    "een bedrijf met [50|5|10|500] of meer werknemers moet een ondernemingsraad hebben",
    "wie zelfstandig werkt zonder personeel, heet [een zzp’er|een uitzendkracht|een ambtenaar|een stagiair]",
    "de AOW-leeftijd is in 2026 [67|60|65|70] jaar",
    ("Bij ziekte meld je je volgens de regels af bij je werkgever.", "Als je ziek bent, hoef je niemand iets te laten weten."),
    ("Een werkgever moet minstens het minimumloon betalen.", "Een werkgever mag zelf bepalen of hij het minimumloon betaalt."),
    ("Mannen en vrouwen moeten voor gelijk werk gelijk loon krijgen.", "Vrouwen mogen voor hetzelfde werk minder loon krijgen."),
    ("Een vakbond komt op voor de belangen van werknemers.", "Een vakbond is een afdeling van de Belastingdienst."),
    ("Zwarte arbeid, zonder belasting en premies, is verboden.", "Zwart werken is toegestaan als de werkgever het goedvindt."),
]

# ================================================================ 2. Inkomen, belastingen en toeslagen
GELD = [
    ("de zorgtoeslag", "een bijdrage in de kosten van je zorgverzekering"),
    ("de huurtoeslag", "een bijdrage in de huur als je een laag inkomen hebt"),
    ("de kinderopvangtoeslag", "een bijdrage in de kosten van de kinderopvang als je werkt"),
    ("het kindgebonden budget", "een extra bijdrage voor gezinnen met kinderen en een lager inkomen"),
    ("de kinderbijslag", "een bijdrage van de SVB voor de kosten van kinderen tot 18 jaar"),
    ("de bijstandsuitkering", "een uitkering van de gemeente als je niet genoeg geld hebt om van te leven"),
    ("de WW-uitkering", "een uitkering als je je baan kwijt bent geraakt"),
    ("de AOW", "het basispensioen van de overheid als je de AOW-leeftijd bereikt"),
    ("de btw", "belasting die in de prijs van producten en diensten zit"),
    ("de loonbelasting", "belasting die de werkgever al van je loon inhoudt"),
    ("DigiD", "de inlogcode waarmee je online zaken regelt met de overheid"),
    ("de deurwaarder", "iemand die schulden mag innen als een rechter dat heeft bepaald"),
    ("het CJIB", "de instantie die boetes, zoals verkeersboetes, int"),
    ("de schuldhulpverlening", "hulp van de gemeente als je problemen hebt met schulden"),
]
G_GELD = {
    "een toeslag van de Belastingdienst": ["de zorgtoeslag", "de huurtoeslag", "de kinderopvangtoeslag", "het kindgebonden budget"],
    "een uitkering of regeling van de SVB": ["de AOW", "de kinderbijslag", "de nabestaandenuitkering (Anw)"],
    "een uitkering van het UWV": ["de WW-uitkering", "de WIA-uitkering", "de Ziektewet-uitkering", "de Wajong-uitkering"],
    "iets wat de gemeente regelt": ["de bijstandsuitkering", "de schuldhulpverlening", "de bijzondere bijstand", "de inschrijving in de BRP"],
}
SC_GELD = [
    ("Je hebt een laag inkomen en betaalt veel huur voor een sociale huurwoning.", "De huurtoeslag"),
    ("Je hebt een zorgverzekering, maar je inkomen is laag.", "De zorgtoeslag"),
    ("Je hebt een kind van 3 jaar en betaalt elke maand voor de kinderopvang omdat je werkt.", "De kinderopvangtoeslag"),
    ("Je hebt een kind van 6 jaar en krijgt elk kwartaal geld van de SVB.", "De kinderbijslag"),
    ("Je hebt geen werk, geen WW meer en niet genoeg geld om van te leven.", "De bijstandsuitkering"),
    ("Je bent 67 en woont al je hele leven in Nederland.", "De AOW"),
    ("Je bent net je baan kwijt nadat je drie jaar hebt gewerkt.", "De WW-uitkering"),
    ("Je kunt je rekeningen niet meer betalen en de schulden lopen op.", "De schuldhulpverlening"),
]
SC_GELD_OPTS = [x[1] for x in SC_GELD]
IN_QA = [
    ("Voor welke datum moet je meestal je aangifte inkomstenbelasting doen?", "Voor 1 mei", ["Voor 1 januari", "Voor 31 december", "Voor 5 mei"],
     "Je kunt ook uitstel vragen bij de Belastingdienst."),
    ("Waar vraag je zorgtoeslag of huurtoeslag aan?", "Bij de Belastingdienst (Dienst Toeslagen)", ["Bij de huisarts", "Bij de woningcorporatie", "Bij het UWV"],
     "Je hebt daarvoor DigiD nodig."),
    ("Wat moet je doen als je inkomen verandert terwijl je toeslag krijgt?", "Het snel doorgeven aan de Belastingdienst", ["Niets, dat gaat automatisch",
     "Het pas na vijf jaar melden", "Het alleen aan je buren vertellen"], "Anders moet je misschien veel geld terugbetalen."),
    ("Wie betaalt de kinderbijslag?", "De SVB", ["Het UWV", "De Belastingdienst", "De school"], "Kinderbijslag krijg je voor kinderen tot 18 jaar."),
    ("Waar kun je hulp krijgen bij schulden?", "Bij de gemeente (schuldhulpverlening)", ["Bij de deurwaarder", "Bij het CJIB", "Bij de Huurcommissie"],
     "Hoe eerder je hulp vraagt, hoe beter."),
    ("Wat is btw?", "Belasting die in de prijs van producten en diensten zit", ["Belasting op je huis", "Een premie voor je zorgverzekering", "Een boete van de politie"],
     "Het normale tarief is 21 procent, voor eten en boeken 9 procent."),
    ("Waarvoor gebruik je DigiD?", "Om veilig online zaken te regelen met de overheid", ["Om te betalen in de winkel", "Om je huisdeur te openen",
     "Om te stemmen via internet"], "Geef je DigiD nooit aan iemand anders."),
    ("Welke instantie int verkeersboetes?", "Het CJIB", ["De gemeente", "De SVB", "De Belastingdienst"], "CJIB betekent Centraal Justitieel Incassobureau."),
    ("Wat is een maandbudget?", "Een overzicht van je inkomsten en uitgaven per maand", ["Een lening van de bank", "Een uitkering van de gemeente",
     "Een belasting op je loon"], "Zet eerst de vaste lasten erin, zoals huur en verzekeringen."),
    ("Wat zijn vaste lasten?", "Kosten die elke maand terugkomen, zoals huur en verzekeringen", ["Kosten voor een vakantie", "Geld dat je spaart",
     "Cadeaus voor een verjaardag"], "Betaal vaste lasten op tijd, bijvoorbeeld met automatische incasso."),
]
IN_TF = [
    "zorgtoeslag vraag je aan bij [de Belastingdienst|de zorgverzekeraar|de huisarts|de SVB]",
    "kinderbijslag krijg je van [de SVB|het UWV|de gemeente|de Belastingdienst]",
    "de bijstandsuitkering wordt geregeld door [de gemeente|de SVB|het UWV|de Kamer van Koophandel]",
    "de aangifte inkomstenbelasting moet meestal binnen zijn voor [1 mei|1 januari|1 september|31 december]",
    "het normale btw-tarief is [21|9|6|30] procent",
    "verkeersboetes worden geïnd door [het CJIB|de SVB|de huisarts|DUO]",
    "online inloggen bij de overheid doe je met [DigiD|je pinpas|je bibliotheekpas|je ov-chipkaart]",
    ("Een verandering in je inkomen geef je door aan de Belastingdienst als je toeslag krijgt.", "Een nieuw inkomen hoef je nooit door te geven als je toeslag krijgt."),
    ("Bij schulden kun je hulp vragen bij de gemeente.", "Bij schulden mag je niet om hulp vragen."),
    ("Een deurwaarder kan namens een schuldeiser beslag leggen op je loon.", "Een deurwaarder werkt voor de Belastingdienst als belastinginspecteur."),
    ("De werkgever houdt loonbelasting in op je loon.", "Wie in loondienst werkt, betaalt nooit belasting."),
    ("Je DigiD geef je nooit aan iemand anders.", "Je mag je DigiD gerust aan een vriend geven om dingen te regelen."),
]

# ================================================================ 3. Wonen en huren
WONEN = [
    ("de woningcorporatie", "een organisatie die sociale huurwoningen verhuurt"),
    ("de sociale huurwoning", "een huurwoning met een lagere huur voor mensen met een lager inkomen"),
    ("de wachtlijst", "de lijst waarop je staat tot je een sociale huurwoning kunt krijgen"),
    ("de borg", "geld dat je aan het begin betaalt en terugkrijgt als je de woning netjes achterlaat"),
    ("het huurcontract", "de afspraken tussen huurder en verhuurder"),
    ("de Huurcommissie", "de instantie die beslist bij een conflict over huur of onderhoud"),
    ("de hypotheek", "een lening om een huis te kopen"),
    ("de notaris", "maakt de akte bij het kopen van een huis"),
    ("de makelaar", "helpt bij het kopen of verkopen van een huis"),
    ("de WOZ-waarde", "de waarde van een huis die de gemeente elk jaar vaststelt"),
    ("de VvE", "de vereniging van eigenaren van appartementen in één gebouw"),
    ("de buurtbemiddeling", "hulp om ruzie met de buren samen op te lossen"),
    ("het grof vuil", "grote spullen zoals meubels die je apart laat ophalen of wegbrengt"),
    ("de rookmelder", "een apparaat dat piept bij rook; verplicht op elke verdieping"),
]
G_AFVAL = {
    "afval voor de GFT-bak": ["schillen van groente en fruit", "theezakjes", "gemaaid gras", "etensresten", "dorre bladeren"],
    "afval voor de papierbak": ["oude kranten", "kartonnen dozen", "folders", "eierdozen van karton", "tijdschriften"],
    "afval voor de glasbak": ["lege wijnflessen", "lege jampotten", "glazen sausflessen"],
    "afval voor PMD (plastic, metaal en drinkpakken)": ["lege plastic flessen", "conservenblikjes", "lege melkpakken", "plastic verpakkingen van vlees"],
}
G_ONDERHOUD = {
    "meestal een taak van de huurder": ["een lamp vervangen", "een kapotte deurbel repareren", "de tuin bijhouden", "het putje van de douche schoonmaken",
                                        "een kraanleertje vervangen"],
    "meestal een taak van de verhuurder": ["een lekkend dak repareren", "de cv-ketel vervangen", "de buitenmuren schilderen", "kapotte leidingen in de muur vernieuwen",
                                           "de fundering herstellen"],
}
WO_QA = [
    ("Wie verhuurt sociale huurwoningen?", "Een woningcorporatie", ["De gemeente zelf", "De Belastingdienst", "De Huurcommissie"],
     "Vaak sta je eerst op een wachtlijst."),
    ("Hoeveel borg mag een verhuurder hoogstens vragen?", "Twee keer de kale maandhuur", ["Een jaar huur", "Tien keer de maandhuur", "Zoveel als hij wil"],
     "Dat staat in de Wet goed verhuurderschap."),
    ("Waar ga je naartoe als je het met je verhuurder oneens bent over de huurprijs of onderhoud?", "Naar de Huurcommissie", ["Naar de politie",
     "Naar de Kamer van Koophandel", "Naar de SVB"], "De Huurcommissie doet een uitspraak."),
    ("Wat doe je met grote oude meubels?", "Je laat ze ophalen als grof vuil of brengt ze naar de milieustraat", ["Je zet ze op straat waar je wilt",
     "Je gooit ze in de papierbak", "Je verbrandt ze in de tuin"], "De gemeente bepaalt de regels."),
    ("Wat is een hypotheek?", "Een lening om een huis te kopen", ["Een huurcontract", "Een verzekering tegen brand", "Een belasting voor huurders"],
     "De lening loopt vaak 30 jaar."),
    ("Wie maakt de akte als je een huis koopt?", "De notaris", ["De makelaar", "De Huurcommissie", "De burgemeester"], "Daarna wordt het huis ingeschreven bij het Kadaster."),
    ("Wat moet je doen als je verhuist?", "Je nieuwe adres binnen vijf dagen doorgeven aan de gemeente", ["Niets", "Alleen de buren inlichten",
     "Het pas na een jaar melden"], "De gemeente zet je adres in de BRP."),
    ("Wat kun je doen bij een langdurige ruzie met de buren?", "Buurtbemiddeling vragen", ["Meteen de deur van de buren forceren", "De muziek nog harder zetten",
     "Naar de Belastingdienst gaan"], "Vrijwilligers helpen je samen een oplossing te vinden."),
    ("Waar moet een rookmelder hangen?", "Op elke verdieping van de woning", ["Alleen in de keuken", "Alleen in de schuur", "Nergens, het is niet verplicht"],
     "Dat is sinds 2022 verplicht."),
    ("Wat is huurtoeslag?", "Een bijdrage in de huur bij een laag inkomen", ["Een boete voor te late huur", "Extra huur voor een groot huis",
     "Een korting op energie"], "Je vraagt het aan bij de Belastingdienst."),
]
WO_TF = [
    "sociale huurwoningen worden verhuurd door [woningcorporaties|de SVB|het UWV|de Kamer van Koophandel]",
    "bij een conflict over de huurprijs kun je naar [de Huurcommissie|het CJIB|DUO|de Raad van State]",
    "lege jampotten gooi je in [de glasbak|de GFT-bak|de papierbak|het restafval]",
    "schillen van groente en fruit horen in [de GFT-bak|de glasbak|de papierbak|de PMD-zak]",
    "de akte bij de koop van een huis wordt gemaakt door [de notaris|de makelaar|de woningcorporatie|de huisarts]",
    "een verhuurder mag hoogstens [twee|zes|twaalf|vier] keer de kale maandhuur als borg vragen",
    "een rookmelder is verplicht [op elke verdieping|alleen in de keuken|alleen in de slaapkamer|alleen in de schuur]",
    ("Een lekkend dak is meestal de verantwoordelijkheid van de verhuurder.", "Een lekkend dak moet de huurder altijd zelf repareren."),
    ("Afval scheiden is in Nederland normaal.", "In Nederland gooit iedereen al het afval in één zak."),
    ("Na 22.00 uur houd je rekening met de nachtrust van de buren.", "Je mag ’s nachts zo veel lawaai maken als je wilt."),
    ("Huurtoeslag vraag je aan bij de Belastingdienst.", "Huurtoeslag vraag je aan bij de verhuurder."),
    ("Een hypotheek is een lening om een huis te kopen.", "Een hypotheek is een contract voor een huurwoning."),
]

def vak_maker(R, lv):
    d = R.randint(2, 5)
    h = R.choice([4, 6, 7, 8, 9])
    k = R.random()
    if k < 0.5:
        a = 4 * d
        return item("Je werkt %d dagen per week. Hoeveel vakantiedagen heb je volgens de wet minstens per jaar?" % d, "%d dagen" % a,
                    ["%d dagen" % x for x in (d, 2 * d, 4 * d + 10) if x != a][:3], "Wettelijk is het minimum vier keer het aantal werkdagen per week: 4 × %d = %d." % (d, a))
    b = R.choice(range(1800, 4200, 100))
    a = b * 12 * 8 // 100
    return item("Je brutoloon is %d euro per maand. Hoeveel vakantiegeld krijg je minstens per jaar?" % b, "%d euro" % a,
                ["%d euro" % b, "%d euro" % (b * 12 // 100), "%d euro" % (a * 2)], "Vakantiegeld is minstens 8%% van het brutoloon over een jaar: 12 × %d × 0,08 = %d euro." % (b, a))


UNITS = [
    U("werk-en-arbeidsrecht", 1, "Werk en arbeidsrecht: KNM-examen", "Werk en arbeidsrecht",
      "Oefenvragen voor het KNM-examen over werk: contract en proeftijd, cao en vakbond, vakantiegeld en vakantiedagen, ziekte, ontslag en WW.",
      "8% vakantiegeld, 20 vakantiedagen", "Contract, proeftijd, cao, vakbond, ondernemingsraad, ziek melden, minimumloon, UWV en zelfstandig ondernemen.",
      "Werk zoeken en werken in Nederland: rechten en plichten",
      ["Een <b>arbeidscontract</b> is tijdelijk of vast. Bij een vast contract is de <b>proeftijd</b> hoogstens twee maanden.",
       "Je hebt recht op minstens het <b>minimumloon</b>, <b>8% vakantiegeld</b> en vier keer je wekelijkse werkdagen aan <b>vakantiedagen</b> (20 bij vijf dagen per week).",
       "Bij <b>ziekte</b> meld je je af bij je werkgever. Raak je je baan kwijt, dan vraag je een <b>WW-uitkering</b> aan bij het <b>UWV</b>."],
      [("Hoeveel vakantiedagen heb je minstens als je vier dagen per week werkt?", ["Wettelijk: vier keer je werkdagen per week", "4 × 4 = 16"], "16 dagen")],
      ["Denken dat het UWV de AOW betaalt; dat doet de SVB.", "Bruto en netto door elkaar halen.", "Vergeten je volgens de regels ziek te melden."],
      [("Mag ik naast mijn uitkering werken?", "Dat moet je altijd eerst melden bij het UWV of de gemeente; anders kun je een boete krijgen."),
       ("Wat doet een vakbond?", "Een vakbond onderhandelt met werkgevers over de cao en helpt leden bij problemen op het werk.")],
      dict(qa=WK_QA, tf=WK_TF, topic="werk", w_roman=1, w_count=1),
      [C.pr(WERK, "Wat betekent ‘%s’?", "Hoe noem je dit: %s?", 22), (16, C.scen(SC_WERK, SC_WERK_OPTS, "Wat doe je? %s")), (30, vak_maker)]
      + C.grp(G_CONTRACT, 14, 8) + C.grp(G_SOORT, 12, 6)),
    U("inkomen-belastingen-en-toeslagen", 2, "Inkomen, belastingen en toeslagen: KNM-examen", "Inkomen en toeslagen",
      "Oefenvragen voor het KNM-examen over inkomen: belastingaangifte, toeslagen, kinderbijslag, uitkeringen, DigiD, budget en hulp bij schulden.",
      "Toeslagen: Belastingdienst", "Zorgtoeslag, huurtoeslag, kinderopvangtoeslag, kinderbijslag (SVB), bijstand (gemeente), btw, DigiD en schulden.",
      "Inkomen, belastingen, toeslagen en omgaan met geld",
      ["<b>Toeslagen</b> (zorg, huur, kinderopvang, kindgebonden budget) regel je bij de <b>Belastingdienst</b>. Geef wijzigingen in je inkomen snel door.",
       "<b>Kinderbijslag</b> en <b>AOW</b> komen van de <b>SVB</b>, <b>WW</b> van het <b>UWV</b>, <b>bijstand</b> van de <b>gemeente</b>.",
       "Maak een <b>budget</b>: zet je inkomsten en vaste lasten op een rij. Heb je schulden, vraag dan op tijd hulp bij de gemeente."],
      [("Je inkomen gaat omhoog en je krijgt huurtoeslag. Wat doe je?", ["Toeslag hangt af van je inkomen", "Geef het door aan de Belastingdienst"],
        "Het meteen doorgeven")],
      ["Denken dat de zorgverzekeraar de zorgtoeslag betaalt; dat doet de Belastingdienst.", "Je DigiD aan een ander geven.",
       "Wachten met hulp vragen tot de deurwaarder komt."],
      [("Wat gebeurt er als ik te veel toeslag heb gekregen?", "Dan moet je het te veel ontvangen bedrag terugbetalen. Geef wijzigingen daarom snel door."),
       ("Moet ik belastingaangifte doen?", "Als je een brief van de Belastingdienst krijgt, moet je aangifte doen, meestal voor 1 mei. Ook zonder brief kan aangifte geld opleveren.")],
      dict(qa=IN_QA, tf=IN_TF, topic="inkomen en toeslagen", w_roman=3, w_count=1),
      [C.pr(GELD, "Wat is ‘%s’?", "Hoe heet dit: %s?", 22), (16, C.scen(SC_GELD, SC_GELD_OPTS, "Welke regeling past hierbij? %s"))] + C.grp(G_GELD, 16, 10)),
    U("wonen-en-huren", 3, "Wonen en huren: KNM-examen", "Wonen en huren",
      "Oefenvragen voor het KNM-examen over wonen: sociale huur, borg, Huurcommissie, onderhoud, afval scheiden, buren, verhuizen en een huis kopen.",
      "Huur, borg en Huurcommissie", "Woningcorporatie, huurcontract, borg, onderhoud door huurder of verhuurder, afval scheiden, buren en hypotheek.",
      "Wonen in Nederland: huren, kopen en samenleven in de buurt",
      ["Sociale huurwoningen verhuurt een <b>woningcorporatie</b>; vaak sta je eerst op een wachtlijst. De <b>borg</b> is hoogstens twee keer de kale maandhuur.",
       "Klein onderhoud doet de <b>huurder</b>, groot onderhoud de <b>verhuurder</b>. Bij een conflict kun je naar de <b>Huurcommissie</b>.",
       "<b>Afval scheiden</b> is normaal: GFT, papier, glas en PMD apart. Een verhuizing geef je binnen vijf dagen door aan de gemeente."],
      [("De cv-ketel is kapot. Wie moet hem vervangen?", ["Dat is groot onderhoud", "Groot onderhoud is voor de verhuurder"], "De verhuurder")],
      ["Glas in de papierbak gooien of grof vuil zomaar op straat zetten.", "Denken dat de verhuurder elk klein onderhoud moet doen.",
       "Vergeten een verhuizing door te geven aan de gemeente."],
      [("Hoe kom ik aan een sociale huurwoning?", "Schrijf je in bij de woningcorporaties in je regio. Hoe langer je ingeschreven staat, hoe meer kans je hebt."),
       ("Wat doe ik bij overlast van de buren?", "Praat eerst rustig met ze. Helpt dat niet, vraag dan buurtbemiddeling; bij gevaar bel je de politie.")],
      dict(qa=WO_QA, tf=WO_TF, topic="wonen", w_roman=3, w_count=1),
      [C.pr(WONEN, "Wat is ‘%s’?", "Hoe noem je dit: %s?", 22)] + C.grp(G_AFVAL, 18, 10) + C.grp(G_ONDERHOUD, 14, 8)),
]
