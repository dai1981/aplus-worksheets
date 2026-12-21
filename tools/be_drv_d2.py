# -*- coding: utf-8 -*-
"""Theorie-examen rijbewijs B (België), deel 2 / examen théorique permis B (Belgique), partie 2:
voorrang, snelheid en afstand, inhalen en autosnelweg, stilstaan en parkeren (drv.py be-vl verkeersregels / be-fr regles-de-circulation)."""
import be_drv_signs as S
from be_drv_signs import L
from be_drv_c import U, qa, tf, pairs, ctx, pick3, pick3d, cap, GEN, WX, num, kmh, scen
from sci_common import item

# ================================================================ voorrang / priorité
V_QA = [
    ("Wie heeft voorrang op een kruispunt zonder borden of lichten?", "Qui a la priorité à un carrefour sans signaux ni feux ?",
     "Het verkeer van rechts", "Les usagers venant de droite", ["Het verkeer van links", "Het grootste voertuig", "Wie het eerst aankomt"], ["Les usagers venant de gauche", "Le plus grand véhicule", "Le premier arrivé"],
     "Op een kruispunt zonder signalisatie geldt de voorrang van rechts, ook voor fietsers.", "À un carrefour sans signalisation, la priorité de droite s’applique, aussi pour les cyclistes."),
    ("Wie gaat voor op een kruispunt zonder borden: jij of een tram van links?", "Qui passe d’abord à un carrefour sans signaux : toi ou un tram venant de gauche ?",
     "De tram", "Le tram", ["Jij, want de tram komt van links", "Wie het snelst rijdt", "Wie het eerst toetert"], ["Toi, car le tram vient de gauche", "Le plus rapide", "Le premier qui klaxonne"],
     "De tram heeft voorrang op de andere weggebruikers, ook als hij van links komt.", "Le tram a la priorité sur les autres usagers, même s’il vient de gauche."),
    ("Je rijdt een garage of een parkeerplaats uit de weg op. Wie heeft voorrang?", "Tu sors d’un garage ou d’un parking pour rejoindre la route. Qui a la priorité ?",
     "Al het verkeer op de weg, ook voetgangers en fietsers", "Tous les usagers de la route, piétons et cyclistes compris",
     ["Jij, als je van rechts komt", "Alleen de auto’s", "Niemand"], ["Toi, si tu viens de droite", "Seulement les voitures", "Personne"],
     "Wie een manoeuvre uitvoert, zoals een uitrit verlaten, moet voorrang verlenen aan al het andere verkeer.", "Celui qui effectue une manœuvre, comme sortir d’une propriété, doit céder le passage à tous les autres usagers."),
    ("Je slaat rechts af. Op het fietspad rijdt een fietser rechtdoor. Wie gaat voor?", "Tu tournes à droite. Sur la piste cyclable, un cycliste continue tout droit. Qui passe d’abord ?",
     "De fietser", "Le cycliste", ["Jij, want je geeft richting aan", "Wie het eerst komt", "Jij, want je bent sneller"], ["Toi, car tu as mis ton clignotant", "Le premier arrivé", "Toi, car tu es plus rapide"],
     "Wie van richting verandert, moet het rechtdoorgaande verkeer laten voorgaan. Kijk in je spiegel en over je schouder (dode hoek).",
     "Celui qui change de direction laisse passer ceux qui vont tout droit. Regarde dans ton rétroviseur et par-dessus l’épaule (angle mort)."),
    ("Je slaat links af. Een tegenligger rijdt rechtdoor. Wie gaat voor?", "Tu tournes à gauche. Une voiture en face continue tout droit. Qui passe d’abord ?",
     "De tegenligger", "La voiture d’en face", ["Jij, je kwam eerst", "Jij, je geeft richting aan", "Degene van rechts"], ["Toi, tu étais là d’abord", "Toi, tu as mis ton clignotant", "Celui de droite"],
     "Wie links afslaat, laat de tegenliggers die rechtdoor rijden of rechts afslaan voorgaan.", "Pour tourner à gauche, on laisse passer les véhicules d’en face qui vont tout droit ou tournent à droite."),
    ("Wie heeft voorrang op een rotonde met het bord „voorrang verlenen” bij het oprijden?", "Qui a la priorité dans un giratoire avec le signal « cédez le passage » à l’entrée ?",
     "Het verkeer op de rotonde", "Les usagers déjà dans le giratoire", ["Wie de rotonde oprijdt", "Het verkeer van rechts", "Het grootste voertuig"], ["Ceux qui entrent", "Ceux qui viennent de droite", "Le plus grand véhicule"],
     "Bij het bord B1 aan de rotonde moet je voorrang verlenen aan het verkeer dat al op de rotonde rijdt.", "Avec le signal B1 à l’entrée du giratoire, tu cèdes le passage aux usagers déjà dans le giratoire."),
    ("Wanneer geef je richting aan op een rotonde?", "Quand mets-tu ton clignotant dans un giratoire ?",
     "Bij het verlaten van de rotonde, naar rechts", "En quittant le giratoire, à droite", ["Bij het oprijden, naar links", "Nooit", "Altijd beide richtingaanwijzers"],
     ["En entrant, à gauche", "Jamais", "Toujours les deux clignotants"],
     "Bij het verlaten van een rotonde geef je richting aan naar rechts.", "En quittant un giratoire, on met le clignotant à droite."),
    ("Een ambulance met blauw zwaailicht en sirene komt achter je aan. Wat doe je?", "Une ambulance avec feu bleu et sirène arrive derrière toi. Que fais-tu ?",
     "Vrije doorgang laten, zonder anderen in gevaar te brengen", "Lui laisser le passage sans mettre les autres en danger",
     ["Doorrijden, je hebt voorrang", "Midden op de weg stoppen", "Harder rijden"], ["Continuer, tu as la priorité", "T’arrêter au milieu de la route", "Accélérer"],
     "Voor prioritaire voertuigen met blauw zwaailicht en sirene moet je vrije doorgang laten.", "Il faut laisser le passage aux véhicules prioritaires avec feu bleu et sirène."),
    ("Binnen de bebouwde kom geeft een bus aan dat hij van de halte wil vertrekken. Wat doe je?", "En agglomération, un bus indique qu’il veut quitter l’arrêt. Que fais-tu ?",
     "Vertragen en hem laten vertrekken", "Ralentir et le laisser partir", ["Snel voorbijrijden", "Toeteren", "Hem rechts inhalen"], ["Le dépasser vite", "Klaxonner", "Le dépasser par la droite"],
     "Binnen de bebouwde kom laat je een bus die zijn richtingaanwijzer gebruikt om van de halte te vertrekken voorgaan.", "En agglomération, on laisse partir un bus qui met son clignotant pour quitter l’arrêt."),
    ("Wanneer laat je voetgangers voorgaan op een zebrapad?", "Quand laisses-tu passer les piétons sur un passage pour piétons ?",
     "Als ze oversteken of willen oversteken", "S’ils traversent ou veulent traverser", ["Alleen als ze al midden op de weg zijn", "Alleen kinderen", "Nooit"],
     ["Seulement s’ils sont au milieu", "Seulement les enfants", "Jamais"],
     "Je laat voetgangers die het zebrapad op zijn of die willen oversteken voorgaan.", "On laisse passer les piétons engagés sur le passage ou qui veulent traverser."),
    ("Wat gaat voor op een kruispunt: het licht of het verkeersbord?", "Qu’est-ce qui prime à un carrefour : le feu ou le signal ?",
     "Het licht", "Le feu", ["Het verkeersbord", "De voorrang van rechts", "Wat het gunstigst is"], ["Le signal", "La priorité de droite", "Ce qui m’arrange"],
     "De volgorde is: agent, lichten, borden, markeringen, algemene regels.", "L’ordre est : agent, feux, signaux, marquages, règles générales."),
]
V_TF = [
    ("op een kruispunt zonder signalisatie heeft het verkeer van [rechts|links|de grote weg|de snelste auto] voorrang",
     "à un carrefour sans signalisation, la priorité revient [aux usagers venant de droite|aux usagers venant de gauche|à la grande route|à la voiture la plus rapide]"),
    ("een tram heeft voorrang, behalve als [lichten, een agent of borden het anders regelen|hij van links komt|hij traag rijdt|het donker is]",
     "le tram a la priorité, sauf si [des feux, un agent ou des signaux en décident autrement|il vient de gauche|il roule lentement|il fait nuit]"),
    ("wie een uitrit verlaat, moet [voorrang verlenen|voorrang nemen|toeteren|knipperlichten gebruiken]", "en sortant d’une propriété, il faut [céder le passage|prendre la priorité|klaxonner|mettre les feux de détresse]"),
    ("wie rechts afslaat, laat [rechtdoorgaande fietsers|niemand|alleen trams|alleen bussen] voorgaan", "en tournant à droite, on laisse passer [les cyclistes qui vont tout droit|personne|les trams seuls|les bus seuls]"),
    ("wie links afslaat, laat [tegenliggers|niemand|alleen fietsers|alleen voetgangers] voorgaan", "en tournant à gauche, on laisse passer [les véhicules d’en face|personne|les cyclistes seuls|les piétons seuls]"),
    ("bij het verlaten van een rotonde geef je richting aan naar [rechts|links|beide kanten|nergens]", "en quittant un giratoire, on met le clignotant [à droite|à gauche|des deux côtés|d’aucun côté]"),
    ("voor een ambulance met zwaailicht en sirene moet je [vrije doorgang laten|harder rijden|stoppen op de rijbaan|toeteren]",
     "pour une ambulance avec feu bleu et sirène, il faut [laisser le passage|accélérer|s’arrêter sur la chaussée|klaxonner]"),
    ("de volgorde van voorrang is agent, lichten, [borden|markeringen|algemene regels|voorrang van rechts]", "l’ordre de priorité est agent, feux, [signaux|marquages|règles générales|priorité de droite]"),
    ("op een zebrapad laat je voetgangers voorgaan die [oversteken of willen oversteken|al aan de overkant zijn|stilstaan op het voetpad|met de fiets rijden]",
     "sur un passage, on laisse passer les piétons qui [traversent ou veulent traverser|sont déjà de l’autre côté|restent sur le trottoir|roulent à vélo]"),
    ("bij het afslaan kijk je over je schouder om de [dode hoek|motor|kofferbak|navigatie] te controleren", "en tournant, on regarde par-dessus l’épaule pour contrôler [l’angle mort|le moteur|le coffre|le GPS]"),
]

SIDES = [("rechts", "droite"), ("links", "gauche"), ("tegen", "face")]
OTHERS = [("een auto", "une voiture"), ("een fietser", "un cycliste"), ("een bestelwagen", "une camionnette"), ("een motorrijder", "un motard"), ("een vrachtwagen", "un camion")]
MY = [("", "geen borden", "aucun signal"), ("stop", "een stopbord", "un signal stop"), ("b1", "het bord „voorrang verlenen”", "le signal « cédez le passage »"),
      ("b9", "een voorrangsweg (gele ruit)", "une route prioritaire (losange jaune)")]


def xing(R, lv):
    o = R.choice(OTHERS)
    side = R.randrange(2)
    sign = R.choice(MY)
    tram = R.random() < 0.15
    who = L("een tram", "un tram") if tram else L(*o)
    from_ = L("van rechts", "de droite") if side == 0 else L("van links", "de gauche")
    if tram:
        a = L("De tram gaat voor", "Le tram passe d’abord")
    elif sign[0] in ("stop", "b1"):
        a = L("%s gaat voor", "%s passe d’abord") % cap(who)
    elif sign[0] == "b9":
        a = L("Ik ga voor", "Je passe d’abord")
    else:
        a = L("%s gaat voor", "%s passe d’abord") % cap(who) if side == 0 else L("Ik ga voor", "Je passe d’abord")
    w = [L("Ik ga voor", "Je passe d’abord"), L("%s gaat voor", "%s passe d’abord") % cap(who), L("Wie het eerst toetert", "Celui qui klaxonne le premier"),
         L("Het grootste voertuig", "Le plus grand véhicule"), L("Wie het snelst rijdt", "Le plus rapide")]
    w = pick3(R, w, a)
    return item(L("Je rijdt rechtdoor op een kruispunt met %s aan jouw kant. %s komt %s. Wie gaat voor?",
                  "Tu vas tout droit à un carrefour avec %s de ton côté. %s vient %s. Qui passe d’abord ?") % (L(sign[1], sign[2]), cap(who), from_), a, w,
                L("Stop en „voorrang verlenen”: jij wacht. Voorrangsweg: jij gaat voor. Zonder borden: voorrang van rechts. Een tram gaat altijd voor.",
                  "Stop et « cédez le passage » : tu attends. Route prioritaire : tu passes. Sans signaux : priorité de droite. Le tram passe toujours d’abord."))


TURN = [("Je slaat rechts af. Rechts naast je rijdt een fietser rechtdoor.", "Tu tournes à droite. À ta droite, un cycliste va tout droit.", "De fietser gaat voor", "Le cycliste passe d’abord"),
        ("Je slaat links af. Een tegenligger slaat rechts af.", "Tu tournes à gauche. Une voiture en face tourne à droite.", "De tegenligger gaat voor", "La voiture d’en face passe d’abord"),
        ("Je slaat rechts af en voetgangers steken de straat over waarin je rijdt.", "Tu tournes à droite et des piétons traversent la rue où tu entres.", "De voetgangers gaan voor", "Les piétons passent d’abord"),
        ("Je rijdt een woonerf uit. Van links komt een fietser.", "Tu sors d’une zone résidentielle. Un cycliste vient de gauche.", "De fietser gaat voor", "Le cycliste passe d’abord"),
        ("Je rijdt achteruit uit een parkeerplaats. Een voetganger loopt achter je.", "Tu sors en marche arrière d’un emplacement. Un piéton passe derrière toi.", "De voetganger gaat voor", "Le piéton passe d’abord"),
        ("Je wilt de rotonde oprijden; er staat een B1-bord. Op de rotonde rijdt een bus.", "Tu veux entrer dans le giratoire ; il y a un signal B1. Un bus roule dans le giratoire.", "De bus gaat voor", "Le bus passe d’abord"),
        ("Je slaat links af. Een tram komt je tegemoet en rijdt rechtdoor.", "Tu tournes à gauche. Un tram arrive en face et va tout droit.", "De tram gaat voor", "Le tram passe d’abord")]


def turning(R, lv):
    rows = pairs(TURN)
    s, a = R.choice(rows)
    w = pick3(R, [x for _, x in rows] + [L("Ik ga voor, ik geef richting aan", "Je passe, j’ai mis mon clignotant"), L("Ik ga voor, ik was eerst", "Je passe, j’étais là le premier"),
                                         L("Wie het eerst toetert", "Celui qui klaxonne le premier")], a)
    return item(s + L(" Wie gaat voor?", " Qui passe d’abord ?"), a, w,
                L("Wie van richting verandert of een manoeuvre uitvoert, laat het andere verkeer voorgaan. Op een rotonde met B1 gaat het verkeer op de rotonde voor.",
                  "Celui qui change de direction ou fait une manœuvre laisse passer les autres. Dans un giratoire avec B1, ceux qui y roulent passent d’abord."))


EMERG = [
    ("Een brandweerwagen met blauw zwaailicht en sirene nadert van achter op een smalle weg.", "Un camion de pompiers avec feu bleu et sirène approche par l’arrière sur une route étroite.",
     "Zo ver mogelijk rechts gaan en zo nodig stoppen", "Me serrer le plus à droite possible et m’arrêter si nécessaire",
     ["Gewoon doorrijden, ik heb voorrang", "Midden op de rijbaan stoppen", "Versnellen om voor te blijven", "Links gaan rijden"],
     ["Continuer, j’ai la priorité", "M’arrêter au milieu de la chaussée", "Accélérer pour rester devant", "Me mettre à gauche"]),
    ("Je staat voor een rood licht. Een ziekenwagen met sirene wil achter je door.", "Tu es arrêté au feu rouge. Une ambulance avec sirène veut passer derrière toi.",
     "Voorzichtig opschuiven om ruimte te maken, zonder anderen in gevaar te brengen", "Me décaler prudemment pour faire de la place, sans mettre les autres en danger",
     ["Blijven staan tot het groen wordt", "Snel door het rode licht rijden zonder te kijken", "Achteruitrijden", "Toeteren om de andere te waarschuwen"],
     ["Rester sur place jusqu’au vert", "Griller le feu vite sans regarder", "Reculer", "Klaxonner pour prévenir les autres"]),
    ("Een politiewagen met alleen een blauw zwaailicht, zonder sirene, rijdt achter je.", "Une voiture de police avec seulement un feu bleu, sans sirène, roule derrière toi.",
     "Extra opletten; zonder sirene heeft de wagen geen voorrang", "Être attentif ; sans sirène, le véhicule n’a pas la priorité",
     ["Meteen op de pechstrook gaan staan", "Abrupt remmen", "Hem altijd voorrang geven alsof er een sirene is", "Versnellen"],
     ["Me mettre tout de suite sur la bande d’arrêt d’urgence", "Freiner brusquement", "Lui céder toujours le passage comme avec une sirène", "Accélérer"]),
    ("Op de autosnelweg staat er file. Je rijdt op de linkerstrook.", "Sur l’autoroute, il y a un bouchon. Tu roules sur la bande de gauche.",
     "Zo ver mogelijk naar links gaan om een reddingsstrook te vormen", "Me décaler au maximum à gauche pour former un couloir de secours",
     ["Zo ver mogelijk naar rechts gaan", "In het midden van mijn strook blijven", "Op de pechstrook gaan rijden", "Wachten tot ik een sirene hoor"],
     ["Me décaler au maximum à droite", "Rester au milieu de ma bande", "Rouler sur la bande d’arrêt d’urgence", "Attendre d’entendre une sirène"]),
    ("Op de autosnelweg staat er file. Je rijdt op de rechterstrook.", "Sur l’autoroute, il y a un bouchon. Tu roules sur la bande de droite.",
     "Zo ver mogelijk naar rechts gaan om een reddingsstrook te vormen", "Me décaler au maximum à droite pour former un couloir de secours",
     ["Zo ver mogelijk naar links gaan", "In het midden van mijn strook blijven", "Op de pechstrook gaan rijden", "Wachten tot ik een sirene hoor"],
     ["Me décaler au maximum à gauche", "Rester au milieu de ma bande", "Rouler sur la bande d’arrêt d’urgence", "Attendre d’entendre une sirène"]),
    ("Een ziekenwagen met sirene komt je tegemoet op een smalle weg.", "Une ambulance avec sirène arrive en face sur une route étroite.",
     "Rechts gaan en vertragen of stoppen", "Me serrer à droite et ralentir ou m’arrêter",
     ["Midden op de weg blijven", "Toeteren", "Versnellen om sneller voorbij te zijn", "Links uitwijken"],
     ["Rester au milieu de la route", "Klaxonner", "Accélérer pour passer plus vite", "M’écarter à gauche"]),
]


emergency = scen(EMERG, (" Wat doe je?", " Que fais-tu ?"),
                 ("Met blauw zwaailicht én sirene heeft een prioritair voertuig voorrang. In de file vorm je een reddingsstrook tussen de linkse strook en de andere stroken.",
                  "Avec feu bleu et sirène, un véhicule prioritaire a la priorité. Dans un bouchon, on forme un couloir de secours entre la bande de gauche et les autres."))


# ================================================================ snelheid en afstand / vitesse et distances
SN_QA = [
    ("Hoeveel afstand houd je minstens tot je voorligger?", "Quelle distance gardes-tu au minimum avec le véhicule qui te précède ?",
     "Minstens 2 seconden", "Au moins 2 secondes", ["1 seconde", "10 meter", "Een autolengte"], ["1 seconde", "10 mètres", "Une longueur de voiture"],
     "Houd minstens 2 seconden afstand. Bij regen, mist of gladheid meer.", "Garde au moins 2 secondes de distance. Plus par pluie, brouillard ou verglas."),
    ("Wat gebeurt er met de remafstand als je snelheid verdubbelt?", "Que devient la distance de freinage si ta vitesse double ?",
     "Ze wordt vier keer zo lang", "Elle devient quatre fois plus longue", ["Ze verdubbelt", "Ze blijft gelijk", "Ze wordt drie keer zo lang"], ["Elle double", "Elle reste la même", "Elle triple"],
     "De remafstand groeit met het kwadraat van de snelheid: dubbele snelheid, vier keer de remafstand.", "La distance de freinage croît avec le carré de la vitesse : double vitesse, quadruple distance."),
    ("Wat is de stopafstand?", "Qu’est-ce que la distance d’arrêt ?",
     "De reactieafstand plus de remafstand", "La distance de réaction plus la distance de freinage", ["Alleen de remafstand", "De afstand tot je voorligger", "De reactieafstand min de remafstand"],
     ["Seulement la distance de freinage", "La distance avec le véhicule devant", "La distance de réaction moins la distance de freinage"],
     "Stopafstand = reactieafstand + remafstand.", "Distance d’arrêt = distance de réaction + distance de freinage."),
    ("Hoe lang is de reactietijd van een oplettende bestuurder ongeveer?", "Quel est environ le temps de réaction d’un conducteur attentif ?",
     "Ongeveer 1 seconde", "Environ 1 seconde", ["Ongeveer 0,1 seconde", "Ongeveer 5 seconden", "Ongeveer 10 seconden"], ["Environ 0,1 seconde", "Environ 5 secondes", "Environ 10 secondes"],
     "Een oplettende bestuurder reageert in ongeveer 1 seconde. Vermoeidheid, alcohol en afleiding maken dat langer.", "Un conducteur attentif réagit en environ 1 seconde. Fatigue, alcool et distraction allongent ce temps."),
    ("Wat moet je doen met je snelheid bij regen?", "Que fais-tu de ta vitesse quand il pleut ?",
     "Ze verlagen en meer afstand houden", "La réduire et garder plus de distance", ["Ze verhogen om sneller thuis te zijn", "Niets, de grens is de grens", "Op de pechstrook gaan rijden"],
     ["L’augmenter pour arriver plus vite", "Rien, la limite reste la limite", "Rouler sur la bande d’arrêt d’urgence"],
     "De maximumsnelheid is geen doel. Je past je snelheid altijd aan de omstandigheden aan.", "La vitesse maximale n’est pas un objectif. On adapte toujours sa vitesse aux circonstances."),
    ("Wat is de maximumsnelheid in een schoolomgeving met het bord zone 30?", "Quelle est la vitesse maximale aux abords d’une école signalée par une zone 30 ?",
     "30 km/u", "30 km/h", ["50 km/u", "20 km/u", "40 km/u"], ["50 km/h", "20 km/h", "40 km/h"],
     "Schoolomgevingen zijn meestal zone 30.", "Les abords d’écoles sont le plus souvent en zone 30."),
    ("Wat betekent aquaplaning?", "Qu’est-ce que l’aquaplaning ?",
     "De banden verliezen het contact met de weg door een laag water", "Les pneus perdent le contact avec la route à cause d’une couche d’eau",
     ["De ruitenwissers werken niet meer", "De motor krijgt water binnen", "De remmen worden te warm"], ["Les essuie-glaces ne fonctionnent plus", "L’eau entre dans le moteur", "Les freins chauffent trop"],
     "Bij aquaplaning glijdt de auto op een laagje water. Gas loslaten en rechtdoor sturen.", "Lors d’un aquaplaning, la voiture glisse sur une couche d’eau. Lâcher l’accélérateur et garder le volant droit."),
    ("Wat doe je bij aquaplaning?", "Que fais-tu en cas d’aquaplaning ?",
     "Gas loslaten en het stuur recht houden", "Lâcher l’accélérateur et garder le volant droit", ["Hard remmen", "Snel sturen", "Gas geven"], ["Freiner fort", "Braquer vite", "Accélérer"],
     "Rem niet bruusk en stuur niet. Laat het gas los tot de banden weer grip hebben.", "Ne freine pas brusquement et ne braque pas. Lâche l’accélérateur jusqu’à ce que les pneus adhèrent de nouveau."),
    ("Hoeveel langer is de remafstand op een natte weg ongeveer?", "De combien s’allonge environ la distance de freinage sur route mouillée ?",
     "Ongeveer dubbel zo lang", "Environ le double", ["Even lang", "De helft", "Tien keer zo lang"], ["Pareille", "La moitié", "Dix fois plus longue"],
     "Op een natte weg is de remafstand ongeveer dubbel zo lang, op ijs nog veel langer.", "Sur route mouillée, la distance de freinage est environ doublée, sur verglas encore bien plus."),
    ("Mag je trager rijden dan de andere bestuurders zonder reden?", "Peux-tu rouler beaucoup plus lentement que les autres sans raison ?",
     "Nee, je mag het verkeer niet hinderen door abnormaal traag te rijden", "Non, tu ne peux pas gêner la circulation en roulant anormalement lentement",
     ["Ja, altijd", "Ja, op de autosnelweg", "Alleen met een voorlopig rijbewijs"], ["Oui, toujours", "Oui, sur l’autoroute", "Seulement avec un permis provisoire"],
     "Zonder geldige reden mag je de normale doorstroming niet hinderen.", "Sans raison valable, on ne peut pas gêner le flux normal de la circulation."),
]
SN_TF = [
    ("je houdt minstens [2 seconden|1 seconde|5 meter|een autolengte] afstand tot je voorligger", "on garde au moins [2 secondes|1 seconde|5 mètres|une longueur de voiture] de distance"),
    ("bij dubbele snelheid wordt de remafstand [vier keer|twee keer|drie keer|tien keer] zo lang", "à vitesse double, la distance de freinage est multipliée par [quatre|deux|trois|dix]"),
    ("de stopafstand is reactieafstand plus [remafstand|volgafstand|zichtafstand|de lengte van de auto]", "la distance d’arrêt est la distance de réaction plus la [distance de freinage|distance de suivi|distance de visibilité|longueur de la voiture]"),
    ("de reactietijd is ongeveer [1 seconde|0,1 seconde|5 seconden|10 seconden]", "le temps de réaction est d’environ [1 seconde|0,1 seconde|5 secondes|10 secondes]"),
    ("op een natte weg is de remafstand ongeveer [dubbel zo lang|even lang|half zo lang|tien keer zo lang]", "sur route mouillée, la distance de freinage est environ [doublée|la même|divisée par deux|multipliée par dix]"),
    ("bij aquaplaning laat je [het gas los|de rem hard in|het stuur snel draaien|de motor uitvallen]", "en cas d’aquaplaning, on [lâche l’accélérateur|freine fort|braque vite|coupe le moteur]"),
    ("de maximumsnelheid is [een grens, geen doel|altijd de goede snelheid|een minimum|een advies]", "la vitesse maximale est [une limite, pas un objectif|toujours la bonne vitesse|un minimum|un conseil]"),
    ("schoolomgevingen zijn meestal [zone 30|zone 50|woonerven|autowegen]", "les abords d’écoles sont le plus souvent en [zone 30|zone 50|zone résidentielle|route pour automobiles]"),
    ("alcohol en vermoeidheid maken de reactietijd [langer|korter|niet anders|nul]", "l’alcool et la fatigue rendent le temps de réaction [plus long|plus court|identique|nul]"),
]


def stopcalc(R, lv):
    v = R.choice(range(30, 135, 5))
    k = R.randrange(3)
    reac = v / 10 * 3
    brem = (v / 10) ** 2 / 2
    if k == 0:
        a, val = L("%s meter", "%s mètres") % num(reac), reac
        q = L("Bereken de reactieafstand bij %d km/u met de vuistregel (km/u ÷ 10) × 3.", "Calcule la distance de réaction à %d km/h avec la règle (km/h ÷ 10) × 3.") % v
        e = "(%d ÷ 10) × 3 = %s m." % (v, num(reac))
        alts = [v / 10, reac * 2, brem, v / 10 * 2]
    elif k == 1:
        a, val = L("%s meter", "%s mètres") % num(brem), brem
        q = L("Bereken de remafstand bij %d km/u op een droge weg met de vuistregel (km/u ÷ 10)² ÷ 2.", "Calcule la distance de freinage à %d km/h sur route sèche avec la règle (km/h ÷ 10)² ÷ 2.") % v
        e = "(%d ÷ 10)² ÷ 2 = %s m." % (v, num(brem))
        alts = [(v / 10) ** 2, brem * 2, reac, v / 10 * 3 / 2]
    else:
        tot = reac + brem
        a, val = L("%s meter", "%s mètres") % num(tot), tot
        q = L("Bereken de stopafstand bij %d km/u: reactieafstand (km/u ÷ 10 × 3) plus remafstand ((km/u ÷ 10)² ÷ 2).",
              "Calcule la distance d’arrêt à %d km/h : distance de réaction (km/h ÷ 10 × 3) plus distance de freinage ((km/h ÷ 10)² ÷ 2).") % v
        e = "%s + %s = %s m." % (num(reac), num(brem), num(tot))
        alts = [brem, reac, tot * 2, (v / 10) ** 2 + reac]
    w = [x for x in dict.fromkeys(L("%s meter", "%s mètres") % num(z) for z in alts) if x != a]
    if len(w) < 3:
        return None
    R.shuffle(w)
    return item(q, a, w[:3], e)


def follow(R, lv):
    v = R.choice(range(30, 135, 10))
    sec = R.choice([2, 3, 4])
    ms = v / 3.6
    d = ms * sec
    a = L("Ongeveer %s meter", "Environ %s mètres") % num(d, 0)
    alts = [ms, d * 2, v / 2, v, d / 2]
    w = [x for x in dict.fromkeys(L("Ongeveer %s meter", "Environ %s mètres") % num(z, 0) for z in alts) if x != a]
    R.shuffle(w)
    return item(L("Je rijdt %d km/u en wilt %d seconden afstand houden. Hoeveel meter is dat?", "Tu roules à %d km/h et veux garder %d secondes de distance. Combien de mètres cela fait-il ?") % (v, sec),
                a, w[:3], L("%d km/u ÷ 3,6 = %s m per seconde; × %d = %s m.", "%d km/h ÷ 3,6 = %s m par seconde ; × %d = %s m.") % (v, num(ms), sec, num(d, 0)))


WEATHER = [
    ("Het regent hard en de weg staat vol plassen.", "Il pleut fort et la route est couverte de flaques.", "Langzamer rijden en meer afstand houden", "Rouler plus lentement et garder plus de distance",
     ["De maximumsnelheid aanhouden", "Dichter achter de voorligger rijden", "Het mistachterlicht aanzetten", "Op de pechstrook rijden"],
     ["Garder la vitesse maximale", "Me rapprocher du véhicule devant", "Allumer le feu brouillard arrière", "Rouler sur la bande d’arrêt d’urgence"]),
    ("Het vriest en er ligt ijzel.", "Il gèle et il y a du verglas.", "Heel langzaam rijden en bruuske bewegingen vermijden", "Rouler très lentement et éviter les gestes brusques",
     ["Hard remmen als het glijdt", "Snel optrekken om weg te komen", "Normaal rijden met winterbanden", "Grootlicht aanzetten"],
     ["Freiner fort si ça glisse", "Accélérer vite pour partir", "Rouler normalement avec des pneus hiver", "Allumer les feux de route"]),
    ("Er hangt dichte mist en je ziet minder dan 100 meter ver.", "Il y a un brouillard épais et tu vois à moins de 100 mètres.", "Langzaam rijden, dimlichten en mistachterlicht aanzetten",
     "Rouler lentement, allumer les feux de croisement et le feu brouillard arrière",
     ["Grootlicht aanzetten", "Dicht achter de achterlichten van de voorligger blijven", "Gevarenlichten aanzetten en doorrijden", "De maximumsnelheid aanhouden"],
     ["Allumer les feux de route", "Coller aux feux arrière du véhicule devant", "Mettre les feux de détresse et continuer", "Garder la vitesse maximale"]),
    ("De weg is bedekt met natte bladeren in een bocht.", "La route est couverte de feuilles mouillées dans un virage.", "Voor de bocht vertragen en zacht sturen", "Ralentir avant le virage et braquer doucement",
     ["In de bocht hard remmen", "In de bocht gas geven", "De bocht snijden", "Op de handrem trekken"],
     ["Freiner fort dans le virage", "Accélérer dans le virage", "Couper le virage", "Tirer le frein à main"]),
    ("Er waait een sterke zijwind op een brug.", "Un fort vent latéral souffle sur un pont.", "Vertragen en het stuur stevig vasthouden", "Ralentir et tenir fermement le volant",
     ["Versnellen om sneller over de brug te zijn", "Het stuur loslaten", "Vlak naast een vrachtwagen blijven rijden", "Het mistachterlicht aanzetten"],
     ["Accélérer pour passer vite le pont", "Lâcher le volant", "Rester juste à côté d’un camion", "Allumer le feu brouillard arrière"]),
    ("De zon staat laag en verblindt je.", "Le soleil est bas et t’éblouit.", "Vertragen en de zonneklep gebruiken", "Ralentir et utiliser le pare-soleil",
     ["Grootlicht aanzetten", "Versnellen om uit de zon te zijn", "De ogen even dichtdoen", "Het mistachterlicht aanzetten"],
     ["Allumer les feux de route", "Accélérer pour sortir du soleil", "Fermer les yeux un instant", "Allumer le feu brouillard arrière"]),
    ("Er ligt sneeuw op de weg.", "La route est enneigée.", "Zacht optrekken, zacht remmen en veel afstand houden", "Démarrer en douceur, freiner en douceur et garder beaucoup de distance",
     ["Snel optrekken", "Op de laatste meter remmen", "Dicht achter de sneeuwruimer rijden", "Grootlicht aanzetten"],
     ["Démarrer vite", "Freiner au dernier mètre", "Coller au chasse-neige", "Allumer les feux de route"]),
]


weather = scen(WEATHER, (" Wat doe je?", " Que fais-tu ?"),
               ("Je snelheid moet altijd passen bij het zicht, de weg en het weer. %s.", "Ta vitesse doit toujours convenir à la visibilité, à la route et à la météo. %s."))


def ratio(R, lv):
    v1 = R.choice([20, 25, 30, 35, 40, 45, 50, 60])
    f = R.choice([2, 3])
    v2 = v1 * f
    b1 = (v1 / 10) ** 2 / 2
    a = L("%s meter", "%s mètres") % num(b1 * f * f)
    w = [x for x in dict.fromkeys(L("%s meter", "%s mètres") % num(z) for z in [b1 * f, b1 * f * 3, b1 + v2 - v1, b1 * 2, b1 * f * f + b1, b1 * f + 5]) if x != a]
    R.shuffle(w)
    return item(L("Bij %d km/u is je remafstand %s meter. Hoe lang is hij ongeveer bij %d km/u?", "À %d km/h, ta distance de freinage est de %s mètres. Combien vaut-elle environ à %d km/h ?") % (v1, num(b1), v2),
                a, w[:3], L("%d km/u is %d keer zo snel; de remafstand wordt %d × %d = %d keer zo lang: %s m.", "%d km/h est %d fois plus vite ; la distance est multipliée par %d × %d = %d : %s m.") % (v2, f, f, f, f * f, num(b1 * f * f)))


# ================================================================ inhalen en autosnelweg / dépassement et autoroute
I_QA = [
    ("Langs welke kant haal je in principe in?", "Par quel côté dépasses-tu en principe ?",
     "Links", "Par la gauche", ["Rechts", "Langs de kant die vrij is", "Langs beide kanten"], ["Par la droite", "Du côté libre", "Des deux côtés"],
     "Je haalt links in. Een tram en een bestuurder die links afslaat, haal je rechts in.", "On dépasse par la gauche. Un tram et un conducteur qui tourne à gauche se dépassent par la droite."),
    ("Hoe haal je een tram in?", "Comment dépasses-tu un tram ?",
     "Rechts, als er genoeg ruimte is", "Par la droite, s’il y a assez de place", ["Altijd links", "Nooit", "Langs het voetpad"], ["Toujours par la gauche", "Jamais", "Par le trottoir"],
     "Een tram haal je in principe rechts in.", "Un tram se dépasse en principe par la droite."),
    ("Welke zijafstand houd je buiten de bebouwde kom als je een fietser inhaalt?", "Quel écart latéral gardes-tu hors agglomération en dépassant un cycliste ?",
     "Minstens 1,5 meter", "Au moins 1,5 mètre", ["Minstens 50 centimeter", "Minstens 1 meter", "Minstens 3 meter"], ["Au moins 50 centimètres", "Au moins 1 mètre", "Au moins 3 mètres"],
     "Buiten de bebouwde kom houd je minstens 1,5 m zijafstand, binnen de bebouwde kom minstens 1 m.", "Hors agglomération, l’écart est d’au moins 1,5 m, en agglomération d’au moins 1 m."),
    ("Welke zijafstand houd je binnen de bebouwde kom als je een fietser inhaalt?", "Quel écart latéral gardes-tu en agglomération en dépassant un cycliste ?",
     "Minstens 1 meter", "Au moins 1 mètre", ["Minstens 50 centimeter", "Minstens 1,5 meter", "Minstens 2 meter"], ["Au moins 50 centimètres", "Au moins 1,5 mètre", "Au moins 2 mètres"],
     "Binnen de bebouwde kom: minstens 1 m. Buiten de bebouwde kom: minstens 1,5 m.", "En agglomération : au moins 1 m. Hors agglomération : au moins 1,5 m."),
    ("Wanneer vorm je een reddingsstrook?", "Quand formes-tu un couloir de secours ?",
     "Zodra het verkeer vastloopt op een weg met minstens twee rijstroken in jouw richting", "Dès que la circulation est bloquée sur une route à au moins deux bandes dans ton sens",
     ["Alleen als je een sirene hoort", "Alleen op de pechstrook", "Alleen als de politie het vraagt"], ["Seulement si tu entends une sirène", "Seulement sur la bande d’arrêt d’urgence", "Seulement si la police le demande"],
     "De reddingsstrook vorm je meteen bij file, niet pas als de hulpdiensten er zijn.", "Le couloir de secours se forme dès le bouchon, pas seulement quand les secours arrivent."),
    ("Waar ligt de reddingsstrook op een weg met drie rijstroken?", "Où se trouve le couloir de secours sur une route à trois bandes ?",
     "Tussen de linkse en de middelste rijstrook", "Entre la bande de gauche et celle du milieu", ["Op de pechstrook", "Tussen de middelste en de rechtse strook", "Op de linkse strook"],
     ["Sur la bande d’arrêt d’urgence", "Entre la bande du milieu et celle de droite", "Sur la bande de gauche"],
     "De linkse strook gaat naar links, alle andere stroken naar rechts.", "La bande de gauche se décale à gauche, toutes les autres à droite."),
    ("Wanneer mag je op de pechstrook rijden?", "Quand peux-tu rouler sur la bande d’arrêt d’urgence ?",
     "Alleen in noodgevallen of als borden het toelaten", "Seulement en cas d’urgence ou si des signaux le permettent",
     ["Bij file", "Om in te halen", "Om sneller de afrit te nemen"], ["En cas de bouchon", "Pour dépasser", "Pour prendre plus vite la sortie"],
     "Op de pechstrook rijden zonder noodgeval is een overtreding van de derde graad.", "Rouler sur la bande d’arrêt d’urgence sans urgence est une infraction du troisième degré."),
    ("Hoe voeg je in bij een versmalling van twee naar één rijstrook?", "Comment t’insères-tu quand deux bandes se réduisent à une ?",
     "Ritsen: om beurten invoegen vlak voor de versmalling", "Tirette : s’insérer à tour de rôle juste avant le rétrécissement",
     ["Zo vroeg mogelijk invoegen", "De andere niet binnenlaten", "Op de pechstrook doorrijden"], ["S’insérer le plus tôt possible", "Ne pas laisser entrer l’autre", "Continuer sur la bande d’arrêt d’urgence"],
     "In België is ritsen verplicht: je rijdt door tot de versmalling en voegt dan om beurten in.", "En Belgique, la tirette est obligatoire : on avance jusqu’au rétrécissement et on s’insère à tour de rôle."),
    ("Mag je op de autosnelweg achteruitrijden of keren?", "Peux-tu faire marche arrière ou demi-tour sur l’autoroute ?",
     "Nee, nooit", "Non, jamais", ["Ja, als je de afrit gemist hebt", "Ja, op de pechstrook", "Ja, ’s nachts"], ["Oui, si tu as raté la sortie", "Oui, sur la bande d’arrêt d’urgence", "Oui, la nuit"],
     "Op de autosnelweg is achteruitrijden en keren altijd verboden. Gemiste afrit: tot de volgende rijden.", "Sur l’autoroute, la marche arrière et le demi-tour sont toujours interdits. Sortie ratée : aller jusqu’à la suivante."),
    ("Wat trek je aan als je met pech buiten je auto stapt op de autosnelweg?", "Que mets-tu si tu sors de ta voiture en panne sur l’autoroute ?",
     "Een fluohesje", "Un gilet fluorescent", ["Een helm", "Niets", "Een regenjas"], ["Un casque", "Rien", "Un imperméable"],
     "Een fluohesje is verplicht in de auto en trek je aan als je bij pech uitstapt.", "Un gilet fluorescent est obligatoire dans la voiture et se met quand on sort en cas de panne."),
    ("Waar mag je niet inhalen?", "Où ne peux-tu pas dépasser ?",
     "Vlak voor een zebrapad en op een overweg", "Juste avant un passage pour piétons et sur un passage à niveau", ["Op een lange rechte weg", "Op de autosnelweg", "Bij goed zicht"],
     ["Sur une longue ligne droite", "Sur l’autoroute", "Avec une bonne visibilité"],
     "Inhalen is verboden vlak voor een zebrapad, op een overweg, bij een heuveltop of een bocht zonder voldoende zicht.", "Le dépassement est interdit juste avant un passage pour piétons, sur un passage à niveau, au sommet d’une côte ou dans un virage sans visibilité."),
    ("Mag je rechts inhalen op de autosnelweg?", "Peux-tu dépasser par la droite sur l’autoroute ?",
     "Nee, behalve als het verkeer in file rijdt en de rechtse strook vlotter gaat", "Non, sauf en files quand la bande de droite avance plus vite",
     ["Ja, altijd", "Ja, als de linkse strook traag is", "Ja, met de knipperlichten aan"], ["Oui, toujours", "Oui, si la bande de gauche est lente", "Oui, avec les feux de détresse"],
     "Rechts inhalen is verboden. In dicht verkeer in files mag een rechtse strook wel sneller rijden.", "Le dépassement par la droite est interdit. En circulation dense en files, une bande de droite peut avancer plus vite."),
]
I_TF = [
    ("je haalt in principe [links|rechts|langs het voetpad|langs de pechstrook] in", "on dépasse en principe [par la gauche|par la droite|par le trottoir|par la bande d’arrêt d’urgence]"),
    ("een tram haal je in principe [rechts|links|nooit|langs het voetpad] in", "un tram se dépasse en principe [par la droite|par la gauche|jamais|par le trottoir]"),
    ("buiten de bebouwde kom houd je bij het inhalen van een fietser minstens [1,5 meter|0,5 meter|1 meter|3 meter] afstand",
     "hors agglomération, on garde au moins [1,5 mètre|0,5 mètre|1 mètre|3 mètres] en dépassant un cycliste"),
    ("binnen de bebouwde kom houd je bij het inhalen van een fietser minstens [1 meter|0,5 meter|1,5 meter|2 meter] afstand",
     "en agglomération, on garde au moins [1 mètre|0,5 mètre|1,5 mètre|2 mètres] en dépassant un cycliste"),
    ("de reddingsstrook vorm je [zodra het verkeer vastloopt|pas als je een sirene hoort|alleen ’s nachts|op de pechstrook]",
     "le couloir de secours se forme [dès que la circulation est bloquée|seulement à l’arrivée d’une sirène|seulement la nuit|sur la bande d’arrêt d’urgence]"),
    ("bij een versmalling voeg je in door te [ritsen|zo vroeg mogelijk in te voegen|de pechstrook te nemen|te toeteren]",
     "à un rétrécissement, on s’insère [en tirette|le plus tôt possible|par la bande d’arrêt d’urgence|en klaxonnant]"),
    ("op de autosnelweg is achteruitrijden [altijd verboden|toegelaten op de pechstrook|toegelaten bij een gemiste afrit|toegelaten ’s nachts]",
     "sur l’autoroute, la marche arrière est [toujours interdite|permise sur la bande d’arrêt d’urgence|permise après une sortie ratée|permise la nuit]"),
    ("bij pech op de autosnelweg trek je een [fluohesje|helm|regenjas|handschoenen] aan", "en panne sur l’autoroute, on met un [gilet fluorescent|casque|imperméable|gant]"),
    ("vlak voor een zebrapad is inhalen [verboden|toegelaten|verplicht|aanbevolen]", "juste avant un passage pour piétons, dépasser est [interdit|permis|obligatoire|conseillé]"),
    ("op de pechstrook rijden zonder noodgeval is een overtreding van de [derde|eerste|vierde|tweede] graad", "rouler sur la bande d’arrêt d’urgence sans urgence est une infraction du [troisième|premier|quatrième|deuxième] degré"),
]

OV = [
    ("Voor je wil een auto links afslaan en staat links opgesteld.", "Devant toi, une voiture veut tourner à gauche et s’est placée à gauche.",
     "Rechts voorbijrijden als dat veilig kan", "La dépasser par la droite si c’est sans danger",
     ["Links voorbijrijden", "Toeteren tot hij vertrekt", "Over de doorlopende streep links voorbijrijden", "Over het voetpad rijden"],
     ["La dépasser par la gauche", "Klaxonner jusqu’à ce qu’elle parte", "La dépasser à gauche par-dessus la ligne continue", "Rouler sur le trottoir"]),
    ("Je nadert een heuveltop en ziet niet wat erachter komt; voor je rijdt een trage wagen.", "Tu approches du sommet d’une côte sans voir ce qui suit ; une voiture lente roule devant toi.",
     "Niet inhalen", "Ne pas dépasser", ["Snel inhalen voor de top", "Inhalen met grootlicht aan", "Inhalen als ik toeter"], ["Dépasser vite avant le sommet", "Dépasser avec les feux de route", "Dépasser en klaxonnant"]),
    ("Een trage trekker rijdt voor je; de middenstreep is onderbroken en de weg is vrij.", "Un tracteur lent roule devant toi ; la ligne médiane est discontinue et la route est libre.",
     "Inhalen na spiegel, richtingaanwijzer en dode hoek te controleren", "Dépasser après rétroviseur, clignotant et contrôle de l’angle mort",
     ["Rechts inhalen", "Inhalen zonder richting aan te geven", "Achter hem blijven tot hij stopt, inhalen is verboden"], ["Dépasser par la droite", "Dépasser sans clignotant", "Rester derrière jusqu’à ce qu’il s’arrête, dépasser est interdit"]),
    ("Je wordt ingehaald door een andere auto.", "Une autre voiture te dépasse.", "Rechts blijven en niet versnellen", "Rester à droite et ne pas accélérer",
     ["Versnellen", "Naar links gaan", "Grootlicht geven"], ["Accélérer", "Me décaler à gauche", "Faire un appel de phares"]),
    ("Een fietser rijdt voor je in een fietsstraat.", "Un cycliste roule devant toi dans une rue cyclable.", "Achter de fietser blijven", "Rester derrière le cycliste",
     ["Inhalen met 1 meter afstand", "Toeteren zodat hij opzij gaat", "Inhalen aan 30 km/u"], ["Le dépasser avec 1 mètre d’écart", "Klaxonner pour qu’il se range", "Le dépasser à 30 km/h"]),
    ("Je nadert een overweg en voor je rijdt een trage bestelwagen.", "Tu approches d’un passage à niveau et une camionnette lente roule devant toi.",
     "Niet inhalen op of vlak voor de overweg", "Ne pas dépasser sur ou juste avant le passage à niveau",
     ["Snel inhalen voor de spoorweg", "Inhalen als de bomen open zijn", "Rechts inhalen"], ["Dépasser vite avant la voie ferrée", "Dépasser si les barrières sont ouvertes", "Dépasser par la droite"]),
    ("Een tram rijdt voor je in het midden van de straat; rechts is er plaats genoeg.", "Un tram roule devant toi au milieu de la rue ; il y a assez de place à droite.",
     "Rechts inhalen", "Le dépasser par la droite", ["Links inhalen", "Toeteren", "Op de tramsporen links voorbijrijden"], ["Le dépasser par la gauche", "Klaxonner", "Le dépasser à gauche sur les rails"]),
]


overtake = scen(OV, (" Wat doe je?", " Que fais-tu ?"),
                ("Inhalen mag alleen als het veilig kan en niet verboden is. Wie ingehaald wordt, blijft rechts en versnelt niet. %s.",
                 "On ne dépasse que si c’est sans danger et permis. Celui qui est dépassé reste à droite et n’accélère pas. %s."))


def lanes(R, lv):
    n = R.choice([2, 3, 4])
    me = R.randrange(n)
    names = {2: L(["linkse rijstrook", "rechtse rijstrook"], ["bande de gauche", "bande de droite"]), 3: L(["linkse rijstrook", "middelste rijstrook", "rechtse rijstrook"], ["bande de gauche", "bande du milieu", "bande de droite"]),
             4: L(["linkse rijstrook", "tweede rijstrook van links", "derde rijstrook van links", "rechtse rijstrook"], ["bande de gauche", "deuxième bande en partant de la gauche", "troisième bande en partant de la gauche", "bande de droite"])}[n]
    a = L("Naar links", "Vers la gauche") if me == 0 else L("Naar rechts", "Vers la droite")
    w = [L("Naar links", "Vers la gauche"), L("Naar rechts", "Vers la droite"), L("Blijven staan in het midden van mijn strook", "Rester au milieu de ma bande"),
         L("Op de pechstrook gaan staan", "Me mettre sur la bande d’arrêt d’urgence"), L("Achter mijn voorligger kruipen", "Coller le véhicule devant")]
    w = pick3(R, w, a)
    return item(L("Op een autosnelweg met %d rijstroken loopt het verkeer vast. Je rijdt op de %s. Waarheen schuif je op voor de reddingsstrook?",
                  "Sur une autoroute à %d bandes, la circulation est bloquée. Tu roules sur la %s. De quel côté te décales-tu pour le couloir de secours ?") % (n, names[me]), a, w,
                L("De linkse strook schuift naar links, alle andere stroken naar rechts. Zo ontstaat de reddingsstrook tussen de linkse en de tweede strook.",
                  "La bande de gauche se décale vers la gauche, toutes les autres vers la droite. Le couloir naît ainsi entre la première et la deuxième bande."))


def cyclist_gap(R, lv):
    inside = R.random() < 0.5
    need = 1.0 if inside else 1.5
    have = R.choice([0.5, 0.8, 1.0, 1.2, 1.5, 1.8, 2.0])
    ok = have >= need
    YES, NO = L("Ja, de zijafstand is voldoende", "Oui, l’écart est suffisant"), L("Nee, de zijafstand is te klein", "Non, l’écart est trop petit")
    a = YES if ok else NO
    w = [NO if ok else YES, L("Ja, als ik eerst toeter", "Oui, si je klaxonne d’abord"), L("Alleen als de fietser stopt", "Seulement si le cycliste s’arrête")]
    where = L("binnen de bebouwde kom", "en agglomération") if inside else L("buiten de bebouwde kom", "hors agglomération")
    return item(L("Je haalt %s een fietser in met %s meter zijafstand. De weg is vrij. Mag dat?",
                  "Tu dépasses un cycliste %s avec un écart de %s m. La route est libre. Est-ce permis ?") % (where, num(have)),
                a, w, L("Minimum: %s m (binnen de kom 1 m, buiten de kom 1,5 m). Je hebt %s m.", "Minimum : %s m (1 m en agglomération, 1,5 m hors agglomération). Tu as %s m.") % (num(need), num(have)))


# ================================================================ stilstaan en parkeren / arrêt et stationnement
P_QA = [
    ("Wat is het verschil tussen stilstaan en parkeren?", "Quelle est la différence entre l’arrêt et le stationnement ?",
     "Stilstaan duurt alleen zo lang als nodig om personen of goederen in of uit te laden", "L’arrêt dure seulement le temps d’embarquer ou de débarquer des personnes ou des choses",
     ["Stilstaan is altijd korter dan 10 minuten", "Er is geen verschil", "Parkeren mag alleen ’s nachts"], ["L’arrêt dure toujours moins de 10 minutes", "Il n’y a pas de différence", "Le stationnement n’est permis que la nuit"],
     "Stilstaan: de tijd die nodig is om in of uit te stappen of te laden. Langer is parkeren.", "Arrêt : le temps d’embarquer, débarquer ou charger. Au-delà, c’est du stationnement."),
    ("Aan welke kant parkeer je op een weg met verkeer in beide richtingen?", "De quel côté stationnes-tu sur une route à double sens ?",
     "Rechts, in de rijrichting", "À droite, dans le sens de la marche", ["Links", "Aan beide kanten, in elke richting", "Midden op de weg"], ["À gauche", "Des deux côtés, dans n’importe quel sens", "Au milieu de la route"],
     "Op een weg met tweerichtingsverkeer parkeer je rechts in de rijrichting. In een eenrichtingsstraat mag het aan beide kanten.", "Sur une route à double sens, on stationne à droite dans le sens de la marche. En sens unique, des deux côtés."),
    ("Mag je stilstaan op een zebrapad?", "Peux-tu t’arrêter sur un passage pour piétons ?",
     "Nee, en ook niet binnen 5 meter ervoor", "Non, ni à moins de 5 mètres avant", ["Ja, heel even", "Ja, met de knipperlichten aan", "Ja, ’s nachts"], ["Oui, un instant", "Oui, avec les feux de détresse", "Oui, la nuit"],
     "Stilstaan en parkeren zijn verboden op een zebrapad en binnen 5 m ervoor.", "L’arrêt et le stationnement sont interdits sur un passage pour piétons et à moins de 5 m avant."),
    ("Hoe ver van een kruispunt moet je minstens blijven om stil te staan of te parkeren?", "À quelle distance minimale d’un carrefour dois-tu rester pour t’arrêter ou stationner ?",
     "5 meter", "5 mètres", ["1 meter", "15 meter", "50 meter"], ["1 mètre", "15 mètres", "50 mètres"],
     "Binnen 5 m van een kruispunt mag je niet stilstaan en niet parkeren.", "Il est interdit de s’arrêter ou de stationner à moins de 5 m d’un carrefour."),
    ("Hoe ver van een bushalte mag je niet parkeren?", "À quelle distance d’un arrêt de bus ne peux-tu pas stationner ?",
     "Binnen 15 meter van het bord van de halte", "À moins de 15 mètres du signal de l’arrêt", ["Binnen 1 meter", "Binnen 5 meter", "Binnen 100 meter"], ["À moins d’1 mètre", "À moins de 5 mètres", "À moins de 100 mètres"],
     "Aan weerskanten van het bord van een bushalte mag je over 15 m niet parkeren.", "On ne stationne pas à moins de 15 m de part et d’autre du signal d’un arrêt de bus."),
    ("Mag je stilstaan op een fietspad?", "Peux-tu t’arrêter sur une piste cyclable ?",
     "Nee", "Non", ["Ja, heel even", "Ja, als er geen fietsers zijn", "Ja, met de knipperlichten aan"], ["Oui, un instant", "Oui, s’il n’y a pas de cyclistes", "Oui, avec les feux de détresse"],
     "Op een fietspad mag je niet stilstaan en niet parkeren, ook niet even.", "Sur une piste cyclable, on ne peut ni s’arrêter ni stationner, même un instant."),
    ("Mag je parkeren voor de inrit van een garage?", "Peux-tu stationner devant l’entrée d’un garage ?",
     "Nee", "Non", ["Ja, voor 15 minuten", "Ja, als het je eigen garage is en er geen nummerplaat op staat", "Ja, ’s nachts"],
     ["Oui, 15 minutes", "Oui, si c’est ton garage et sans plaque", "Oui, la nuit"],
     "Parkeren voor een in- of uitrit is verboden (behalve met je eigen voertuig voor je eigen inrit als die aangeduid is met je nummerplaat).",
     "Il est interdit de stationner devant une entrée de garage (sauf avec ton véhicule devant ta propre entrée signalée avec ta plaque)."),
    ("Mag je op het voetpad parkeren?", "Peux-tu stationner sur le trottoir ?",
     "Nee, tenzij borden of markeringen het toelaten", "Non, sauf si des signaux ou marquages le permettent", ["Ja, met twee wielen", "Ja, altijd", "Ja, buiten de bebouwde kom"],
     ["Oui, avec deux roues", "Oui, toujours", "Oui, hors agglomération"],
     "Parkeren op het voetpad is verboden, behalve waar het uitdrukkelijk is toegelaten.", "Stationner sur le trottoir est interdit, sauf là où c’est expressément permis."),
    ("Wat doe je voor je uitstapt aan de kant van de weg?", "Que fais-tu avant de sortir côté circulation ?",
     "In de spiegel en over je schouder kijken of er geen fietser aankomt", "Regarder dans le rétroviseur et par-dessus l’épaule s’il n’arrive pas de cycliste",
     ["Snel de deur openen", "Toeteren", "De knipperlichten aanzetten en uitstappen"], ["Ouvrir vite la portière", "Klaxonner", "Mettre les feux de détresse et sortir"],
     "Open je deur pas als het veilig is. Met de Dutch reach (rechterhand) draai je vanzelf je schouder.", "N’ouvre ta portière que si c’est sans danger. Avec la main éloignée (Dutch reach), tu tournes naturellement l’épaule."),
    ("Mag je parkeren op een plaats voor personen met een handicap zonder kaart?", "Peux-tu stationner sur une place pour personnes handicapées sans carte ?",
     "Nee", "Non", ["Ja, voor 5 minuten", "Ja, ’s avonds", "Ja, als er nog andere plaatsen vrij zijn"], ["Oui, 5 minutes", "Oui, le soir", "Oui, s’il reste d’autres places libres"],
     "Die plaatsen zijn voorbehouden aan wie de speciale parkeerkaart heeft.", "Ces places sont réservées aux titulaires de la carte de stationnement spéciale."),
    ("Mag je parkeren op een autosnelweg?", "Peux-tu stationner sur une autoroute ?",
     "Nee, alleen op de aangeduide parkings", "Non, seulement sur les parkings prévus", ["Ja, op de pechstrook", "Ja, op de rechtse strook", "Ja, bij vermoeidheid op de pechstrook"],
     ["Oui, sur la bande d’arrêt d’urgence", "Oui, sur la bande de droite", "Oui, en cas de fatigue sur la bande d’arrêt d’urgence"],
     "Op de autosnelweg mag je alleen stilstaan of parkeren op de aangeduide parkeerplaatsen. De pechstrook is voor noodgevallen.",
     "Sur l’autoroute, on ne s’arrête ou ne stationne que sur les parkings prévus. La bande d’arrêt d’urgence sert aux urgences."),
]
P_TF = [
    ("stilstaan duurt alleen zo lang als nodig om [in of uit te laden|te telefoneren|een boodschap te doen|te tanken]", "l’arrêt dure le temps d’[embarquer ou débarquer|un coup de fil|une course|un plein]"),
    ("op een weg met tweerichtingsverkeer parkeer je [rechts|links|aan beide kanten|in het midden]", "sur une route à double sens, on stationne à [droite|gauche|deux côtés|au milieu]"),
    ("op een zebrapad en binnen [5 meter|1 meter|15 meter|50 meter] ervoor mag je niet stilstaan", "sur un passage pour piétons et à moins de [5 mètres|1 mètre|15 mètres|50 mètres] avant, l’arrêt est interdit"),
    ("binnen [5 meter|1 meter|15 meter|30 meter] van een kruispunt mag je niet stilstaan of parkeren", "à moins de [5 mètres|1 mètre|15 mètres|30 mètres] d’un carrefour, l’arrêt et le stationnement sont interdits"),
    ("binnen [15 meter|5 meter|1 meter|50 meter] van het bord van een bushalte mag je niet parkeren", "à moins de [15 mètres|5 mètres|1 mètre|50 mètres] du signal d’un arrêt de bus, le stationnement est interdit"),
    ("op een fietspad mag je [niet stilstaan|even stilstaan|parkeren|laden en lossen]", "sur une piste cyclable, on ne peut [pas s’arrêter|que s’arrêter un instant|que stationner|que charger]"),
    ("op het voetpad parkeren is [verboden tenzij het toegelaten is|altijd toegelaten|toegelaten met twee wielen|toegelaten ’s nachts]",
     "stationner sur le trottoir est [interdit sauf autorisation|toujours permis|permis avec deux roues|permis la nuit]"),
    ("in een eenrichtingsstraat mag je parkeren aan [beide kanten|alleen links|alleen rechts|geen enkele kant]", "dans une rue à sens unique, on peut stationner [des deux côtés|à gauche seulement|à droite seulement|nulle part]"),
    ("voor je uitstapt kijk je in de spiegel en [over je schouder|naar de radio|naar je gsm|naar de passagier]", "avant de sortir, on regarde dans le rétroviseur et [par-dessus l’épaule|vers la radio|vers son téléphone|vers le passager]"),
    ("op de autosnelweg mag je alleen parkeren [op de aangeduide parkings|op de pechstrook|op de rechtse strook|in de middenberm]",
     "sur l’autoroute, on ne stationne que [sur les parkings prévus|sur la bande d’arrêt d’urgence|sur la bande de droite|sur la berme centrale]"),
]

SPOT = [("op 3 meter van een kruispunt", "à 3 mètres d’un carrefour", 0, 0), ("op 8 meter van een kruispunt zonder borden", "à 8 mètres d’un carrefour sans signaux", 1, 1),
        ("op 2 meter voor een zebrapad", "à 2 mètres avant un passage pour piétons", 0, 0), ("op 10 meter voor een zebrapad, zonder borden", "à 10 mètres avant un passage pour piétons, sans signaux", 1, 1),
        ("op 10 meter van het bord van een bushalte", "à 10 mètres du signal d’un arrêt de bus", 1, 0), ("op 20 meter van het bord van een bushalte", "à 20 mètres du signal d’un arrêt de bus", 1, 1),
        ("op een fietspad", "sur une piste cyclable", 0, 0), ("langs een gele onderbroken streep", "le long d’une ligne jaune discontinue", 1, 0),
        ("langs een gele doorlopende streep", "le long d’une ligne jaune continue", 0, 0), ("voor de inrit van de garage van een buur", "devant l’entrée du garage d’un voisin", 1, 0),
        ("links in een straat met tweerichtingsverkeer", "à gauche dans une rue à double sens", 0, 0), ("links in een eenrichtingsstraat", "à gauche dans une rue à sens unique", 1, 1),
        ("op een overweg", "sur un passage à niveau", 0, 0), ("op de pechstrook van de autosnelweg, zonder noodgeval", "sur la bande d’arrêt d’urgence, sans urgence", 0, 0),
        ("op een parkeerplaats voor personen met een handicap, zonder kaart", "sur une place pour personnes handicapées, sans carte", 1, 0)]


def spot(R, lv):
    s1, s2, stop_ok, park_ok = R.choice(SPOT)
    what = R.randrange(2)
    ok = (stop_ok, park_ok)[what]
    act = L(["even stilstaan om een passagier te laten uitstappen", "een uur parkeren"], ["t’arrêter un instant pour déposer un passager", "stationner une heure"])[what]
    a = L("Ja", "Oui") if ok else L("Nee", "Non")
    w = [L("Nee", "Non") if ok else L("Ja", "Oui"), L("Alleen met de knipperlichten aan", "Seulement avec les feux de détresse"), L("Alleen ’s nachts", "Seulement la nuit"),
         L("Alleen als ik in de auto blijf zitten", "Seulement si je reste dans la voiture")]
    R.shuffle(w)
    return item(L("Mag je %s %s?", "Peux-tu %s %s ?") % (act, L(s1, s2)), a, w[:3],
                L("Niet stilstaan: zebrapad en 5 m ervoor, 5 m van een kruispunt, fietspad, gele doorlopende streep, overweg, pechstrook. Niet parkeren: ook 15 m van een bushalte, "
                  "langs een gele onderbroken streep, voor een inrit en op plaatsen voor personen met een handicap. Bij tweerichtingsverkeer parkeer je rechts.",
                  "Arrêt interdit : passage pour piétons et 5 m avant, 5 m d’un carrefour, piste cyclable, ligne jaune continue, passage à niveau, bande d’arrêt d’urgence. "
                  "Stationnement interdit en plus : 15 m d’un arrêt de bus, ligne jaune discontinue, devant une entrée, places pour personnes handicapées. À double sens, on stationne à droite."))


def react_dist(R, lv):
    v = R.choice(range(30, 135, 10))
    t = R.choice([1, 1.5, 2, 2.5, 3])
    d = v / 3.6 * t
    a = L("Ongeveer %s meter", "Environ %s mètres") % num(d, 0)
    alts = [v / 3.6, d * 2, v * t, d / 2, v / 10 * 3]
    w = [x for x in dict.fromkeys(L("Ongeveer %s meter", "Environ %s mètres") % num(z, 0) for z in alts) if x != a]
    R.shuffle(w)
    why = R.choice(L(["Je kijkt even naar je gsm", "Je bent moe", "Je hebt een glas alcohol gedronken", "Je praat met je passagier"],
                     ["Tu regardes un instant ton téléphone", "Tu es fatigué", "Tu as bu un verre d’alcool", "Tu parles avec ton passager"]))
    return item(L("%s en je reageert pas na %s seconden. Je rijdt %d km/u. Hoeveel meter rijd je nog zonder te remmen?",
                  "%s et tu ne réagis qu’après %s secondes. Tu roules à %d km/h. Combien de mètres parcours-tu encore sans freiner ?") % (why, num(t), v),
                a, w[:3], L("%d ÷ 3,6 = %s m/s; × %s s = %s m.", "%d ÷ 3,6 = %s m/s ; × %s s = %s m.") % (v, num(v / 3.6), num(t), num(d, 0)))


def mins(z):
    t = num(z, 1)
    return L("Ongeveer %s minuten", "Environ %s minute" + ("s" if z >= 2 else "")) % t if S.LANG[0] == "fr" else L("Ongeveer %s minuten", "") % t


def time_saved(R, lv):
    d = R.choice([10, 15, 20, 25, 30, 40])
    v1, v2 = R.choice([(50, 60), (70, 90), (90, 100), (100, 120), (30, 50), (70, 80)])
    t1, t2 = d / v1 * 60, d / v2 * 60
    gain = t1 - t2
    a = mins(gain)
    alts = [gain * 2, gain / 2, t1, t2, v2 - v1]
    w = [x for x in dict.fromkeys(mins(z) for z in alts) if x != a]
    R.shuffle(w)
    return item(L("Je rijdt %d km. Hoeveel minuten win je als je %d km/u rijdt in plaats van %d km/u?", "Tu parcours %d km. Combien de minutes gagnes-tu en roulant à %d km/h au lieu de %d km/h ?") % (d, v2, v1),
                a, w[:3], L("%d ÷ %d × 60 = %s min; %d ÷ %d × 60 = %s min; verschil %s min. Sneller rijden levert weinig tijd op.",
                            "%d ÷ %d × 60 = %s min ; %d ÷ %d × 60 = %s min ; différence %s min. Rouler plus vite fait gagner peu de temps.") % (d, v1, num(t1, 1), d, v2, num(t2, 1), num(gain, 1)))


def wet_brake(R, lv):
    v = R.choice(range(30, 125, 10))
    b = (v / 10) ** 2 / 2
    k = R.choice([2, 2, 3])
    a = L("Ongeveer %s meter", "Environ %s mètres") % num(b * k)
    alts = [b, b * k * 2, b + 10, b * (k + 1)]
    w = [x for x in dict.fromkeys(L("Ongeveer %s meter", "Environ %s mètres") % num(z) for z in alts) if x != a]
    R.shuffle(w)
    road = L("nat", "mouillée") if k == 2 else L("bedekt met sneeuw", "enneigée")
    return item(L("Op een droge weg is je remafstand bij %d km/u ongeveer %s meter. Hoe lang is hij ongeveer als de weg %s is (%d keer zo lang)?",
                  "Sur route sèche, ta distance de freinage à %d km/h est d’environ %s mètres. Combien vaut-elle environ si la route est %s (%d fois plus longue) ?") % (v, num(b), road, k),
                a, w[:3], "%s × %d = %s m." % (num(b), k, num(b * k)))


ORDER = [("de agent", "l’agent"), ("de verkeerslichten", "les feux"), ("de verkeersborden", "les signaux"), ("de wegmarkeringen", "les marquages"), ("de algemene voorrangsregels", "les règles générales de priorité")]


def order(R, lv):
    i, j = sorted(R.sample(range(5), 2))
    x, y = L(*ORDER[i]), L(*ORDER[j])
    if R.random() < 0.5:
        x, y = y, x
    a = cap(L(*ORDER[i]))
    w = [cap(L(*ORDER[j])), L("Wat het gunstigst is voor mij", "Ce qui m’arrange le mieux"), L("Allebei evenveel", "Les deux autant")]
    return item(L("Wat gaat voor als ze iets anders zeggen: %s of %s?", "Qu’est-ce qui prime s’ils disent autre chose : %s ou %s ?") % (x, y), a, w,
                L("Volgorde: agent, lichten, borden, markeringen, algemene regels. %s gaat dus voor.", "Ordre : agent, feux, signaux, marquages, règles générales. %s prime donc.") % a)


def three(R, lv):
    veh = [L(*x) for x in OTHERS]
    A, B = R.sample(veh, 2)
    a = L("Eerst %s van rechts, daarna ik, daarna %s", "D’abord %s de droite, puis moi, puis %s") % (A, B)
    w = [L("Eerst ik, daarna %s, daarna %s", "D’abord moi, puis %s, puis %s") % (A, B), L("Eerst %s van links, daarna %s, daarna ik", "D’abord %s de gauche, puis %s, puis moi") % (B, A),
         L("Eerst %s van links, daarna ik, daarna %s", "D’abord %s de gauche, puis moi, puis %s") % (B, A)]
    return item(L("Op een kruispunt zonder borden komen drie bestuurders tegelijk aan en rijden allemaal rechtdoor: jij, %s van rechts en %s van links. In welke volgorde rijden jullie?",
                  "À un carrefour sans signaux, trois conducteurs arrivent en même temps et vont tout droit : toi, %s de droite et %s de gauche. Dans quel ordre passez-vous ?") % (A, B),
                a, w, L("Voorrang van rechts: %s komt van rechts en rijdt eerst. Daarna jij, want %s komt van links van jou.", "Priorité de droite : %s vient de droite et passe d’abord. Puis toi, car %s vient de ta gauche.") % (A, B))


MW = [
    ("Je hebt de afrit gemist.", "Tu as raté la sortie.", "Doorrijden tot de volgende afrit", "Continuer jusqu’à la sortie suivante",
     ["Achteruitrijden op de pechstrook", "Keren in de middenberm", "Op de pechstrook stoppen en wachten"], ["Reculer sur la bande d’arrêt d’urgence", "Faire demi-tour par la berme centrale", "M’arrêter sur la bande d’arrêt d’urgence et attendre"]),
    ("Je auto valt stil op de autosnelweg.", "Ta voiture tombe en panne sur l’autoroute.", "Op de pechstrook, gevarenlichten en fluohesje aan, achter de vangrail wachten",
     "Sur la bande d’arrêt d’urgence, feux de détresse et gilet, attendre derrière la glissière",
     ["In de auto blijven zitten op de rijstrook", "Te voet naar de volgende afrit gaan langs de rijbaan", "De auto op de linkse strook laten staan"],
     ["Rester dans la voiture sur la bande", "Marcher jusqu’à la sortie le long de la chaussée", "Laisser la voiture sur la bande de gauche"]),
    ("Je rijdt op de invoegstrook en de rechtse strook is druk.", "Tu es sur la bande d’accélération et la bande de droite est chargée.",
     "Snelheid aanpassen en invoegen in een opening, met voorrang voor het verkeer op de autosnelweg", "Adapter ma vitesse et m’insérer dans un créneau, en cédant le passage aux usagers de l’autoroute",
     ["Stoppen aan het begin van de invoegstrook en wachten", "Invoegen zonder te kijken, ik heb voorrang", "Over de pechstrook verder rijden"],
     ["M’arrêter au début de la bande d’accélération et attendre", "M’insérer sans regarder, j’ai la priorité", "Continuer sur la bande d’arrêt d’urgence"]),
    ("Je bent moe op de autosnelweg.", "Tu es fatigué sur l’autoroute.", "De volgende parking nemen en rusten", "Prendre le prochain parking et me reposer",
     ["Op de pechstrook een dutje doen", "Het raam openzetten en doorrijden", "Sneller rijden om eerder thuis te zijn"], ["Faire une sieste sur la bande d’arrêt d’urgence", "Ouvrir la fenêtre et continuer", "Rouler plus vite pour arriver plus tôt"]),
    ("Op de radio hoor je dat er een spookrijder op jouw autosnelweg rijdt.", "À la radio, tu entends qu’un conducteur roule à contresens sur ton autoroute.",
     "Rechts blijven, vertragen en niet inhalen", "Rester à droite, ralentir et ne pas dépasser",
     ["Links gaan rijden om hem te zien", "Keren en terugrijden", "Op de pechstrook stoppen en uitstappen"], ["Rouler à gauche pour le voir", "Faire demi-tour", "M’arrêter sur la bande d’arrêt d’urgence et descendre"]),
    ("Een rijstrook eindigt over 300 meter door werken.", "Une bande se termine dans 300 mètres à cause de travaux.", "Doorrijden tot de versmalling en dan ritsen", "Avancer jusqu’au rétrécissement puis faire la tirette",
     ["Meteen invoegen en niemand binnenlaten", "Op de pechstrook verder rijden", "Stoppen tot de strook vrij is"], ["M’insérer tout de suite et ne laisser entrer personne", "Continuer sur la bande d’arrêt d’urgence", "M’arrêter jusqu’à ce que la bande soit libre"]),
    ("Je bent op de linkse strook klaar met inhalen.", "Tu as fini de dépasser sur la bande de gauche.", "Zo snel mogelijk weer naar rechts gaan als het veilig kan", "Revenir à droite dès que c’est possible sans danger",
     ["Op de linkse strook blijven rijden", "Meteen voor de ingehaalde auto naar rechts snijden", "Vertragen op de linkse strook"], ["Rester sur la bande de gauche", "Me rabattre juste devant la voiture dépassée", "Ralentir sur la bande de gauche"]),
]


motorway = scen(MW, (" Wat doe je?", " Que fais-tu ?"),
                ("Op de autosnelweg rijd je rechts, keer je niet en rijd je niet achteruit. De pechstrook is alleen voor noodgevallen. %s.",
                 "Sur l’autoroute, on roule à droite, on ne fait ni demi-tour ni marche arrière. La bande d’arrêt d’urgence sert aux urgences. %s."))


def dist_rule(R, lv):
    kind = R.randrange(3)
    x = R.choice([1, 2, 3, 4, 6, 7, 8, 10, 12, 14, 16, 18, 20, 25])
    if kind == 0:
        place = L("een kruispunt", "un carrefour")
        act = R.choice(L(["stilstaan", "parkeren"], ["t’arrêter", "stationner"]))
        ok = x >= 5
        rule = L("binnen 5 m van een kruispunt: niet stilstaan en niet parkeren", "à moins de 5 m d’un carrefour : ni arrêt ni stationnement")
    elif kind == 1:
        place = L("een zebrapad (ervoor)", "un passage pour piétons (avant)")
        act = R.choice(L(["stilstaan", "parkeren"], ["t’arrêter", "stationner"]))
        ok = x >= 5
        rule = L("binnen 5 m voor een zebrapad: niet stilstaan en niet parkeren", "à moins de 5 m avant un passage : ni arrêt ni stationnement")
    else:
        place = L("het bord van een bushalte", "le signal d’un arrêt de bus")
        act = L("parkeren", "stationner")
        ok = x >= 15
        rule = L("binnen 15 m van een bushalte: niet parkeren", "à moins de 15 m d’un arrêt de bus : pas de stationnement")
    if x in (5, 15):
        return None
    a = L("Ja", "Oui") if ok else L("Nee", "Non")
    w = [L("Nee", "Non") if ok else L("Ja", "Oui"), L("Alleen met de knipperlichten aan", "Seulement avec les feux de détresse"), L("Alleen ’s nachts", "Seulement la nuit")]
    return item(L("Je staat %d meter van %s. Mag je daar %s?", "Tu es à %d mètres de %s. Peux-tu %s là ?") % (x, place, act), a, w, L("Regel: %s. Jij staat op %d m.", "Règle : %s. Tu es à %d m.") % (rule, x))


STOPS = [("je laat een vriend uitstappen", "tu déposes un ami", 1), ("je laadt een zware kast uit je auto", "tu décharges une lourde armoire de ta voiture", 1),
         ("je gaat even een brood kopen in de bakkerij", "tu vas vite acheter un pain à la boulangerie", 0), ("je wacht in de auto op een vriend die boodschappen doet", "tu attends dans la voiture un ami qui fait des courses", 0),
         ("je stopt om op je gsm een bericht te lezen", "tu t’arrêtes pour lire un message sur ton téléphone", 0), ("je laat je grootmoeder instappen met haar rolstoel", "tu fais monter ta grand-mère avec son fauteuil roulant", 1),
         ("je zet de auto neer en gaat naar de bank", "tu laisses la voiture et vas à la banque", 0), ("je laadt boodschappen in de koffer en vertrekt meteen", "tu charges les courses dans le coffre et repars tout de suite", 1)]


def stop_or_park(R, lv):
    s1, s2, stop = R.choice(STOPS)
    m = R.choice([2, 3, 5, 8, 10, 15, 20])
    a = L("Stilstaan", "Un arrêt") if stop else L("Parkeren", "Du stationnement")
    w = [L("Parkeren", "Du stationnement") if stop else L("Stilstaan", "Un arrêt"), L("Geen van beide", "Ni l’un ni l’autre"), L("Het hangt alleen af van de tijd", "Cela dépend seulement du temps")]
    return item(L("Je staat %d minuten stil: %s. Is dat stilstaan of parkeren?", "Tu restes immobile %d minutes : %s. Est-ce un arrêt ou du stationnement ?") % (m, L(s1, s2)), a, w,
                L("Stilstaan is de tijd die nodig is om personen of zaken in of uit te laden. Al het andere is parkeren, ook als het kort is.",
                  "L’arrêt est le temps nécessaire pour embarquer ou débarquer des personnes ou des choses. Tout le reste est du stationnement, même bref."))


def units(cc):
    S.set_lang(cc)
    U_ = lambda *a, **k: U(cc, *a, **k)
    G, W = GEN, WX
    return [
        U_(L("voorrang-en-kruispunten", "priorite-et-carrefours"), 1, L("Voorrang op kruispunten, rotondes en bij manoeuvres", "Priorité aux carrefours, dans les giratoires et lors des manœuvres"),
           L("Voorrang", "Priorité"),
           L("Theorie-examen rijbewijs B België: voorrang van rechts, trams, afslaan, rotonde, uitrit, prioritaire voertuigen en zebrapad. 1000 oefenvragen met antwoorden.",
             "Examen théorique permis B Belgique : priorité de droite, trams, tourner, giratoire, sortie de propriété, véhicules prioritaires et passage pour piétons. 1000 questions corrigées."),
           L("Zonder borden: voorrang van rechts", "Sans signaux : priorité de droite"),
           L("Voorrang van rechts, trams, afslaan en dode hoek, rotondes, manoeuvres, prioritaire voertuigen en reddingsstrook.",
             "Priorité de droite, trams, changement de direction et angle mort, giratoires, manœuvres, véhicules prioritaires et couloir de secours."),
           L("Voorrangsregels van de wegcode (artikel 12) en prioritaire voertuigen", "Règles de priorité du Code de la route (article 12) et véhicules prioritaires"),
           [L("De volgorde is: <b>agent, lichten, borden, markeringen, algemene regels</b>. Zonder signalisatie geldt de <b>voorrang van rechts</b>. Een <b>tram</b> gaat voor.",
              "L’ordre est : <b>agent, feux, signaux, marquages, règles générales</b>. Sans signalisation, c’est la <b>priorité de droite</b>. Le <b>tram</b> passe d’abord."),
            L("Wie <b>afslaat</b> of een <b>manoeuvre</b> uitvoert (uitrit, parkeerplaats, woonerf), laat de anderen voorgaan. Controleer de dode hoek.",
              "Celui qui <b>tourne</b> ou fait une <b>manœuvre</b> (sortie, emplacement, zone résidentielle) laisse passer les autres. Contrôle l’angle mort."),
            L("Voor <b>blauw zwaailicht en sirene</b> maak je ruim baan.", "Pour un <b>feu bleu avec sirène</b>, on laisse le passage.")],
           [(L("Je rijdt rechtdoor op een kruispunt zonder borden. Een fietser komt van rechts, een auto van links. Wie gaat eerst?",
               "Tu vas tout droit à un carrefour sans signaux. Un cycliste vient de droite, une voiture de gauche. Qui passe en premier ?"),
             [L("Zonder borden: voorrang van rechts", "Sans signaux : priorité de droite"), L("De fietser komt van rechts", "Le cycliste vient de droite")], L("De fietser", "Le cycliste"))],
           [L("Denken dat een auto voorgaat op een fietser van rechts.", "Croire qu’une voiture passe avant un cycliste venant de droite."),
            L("Bij het afslaan de dode hoek vergeten.", "Oublier l’angle mort en tournant."), L("Op een rotonde richting aangeven bij het oprijden in plaats van bij het verlaten.", "Mettre le clignotant en entrant dans le giratoire au lieu d’en sortant.")],
           [(L("Heeft een tram altijd voorrang?", "Le tram a-t-il toujours la priorité ?"),
             L("Een tram heeft voorrang op de andere weggebruikers, behalve als lichten, een agent of borden het anders regelen.", "Le tram a la priorité sur les autres usagers, sauf si des feux, un agent ou des signaux règlent autrement.")),
            (L("Wie heeft voorrang op een rotonde?", "Qui a la priorité dans un giratoire ?"),
             L("Meestal staat bij het oprijden het bord „voorrang verlenen”: dan gaat het verkeer op de rotonde voor.", "Le plus souvent, le signal « cédez le passage » est placé à l’entrée : ceux qui sont dans le giratoire passent d’abord."))],
           dict(qa=qa(V_QA), tf=tf(V_TF), topic=L("voorrang", "la priorité")),
           [(30, ctx(xing, G)), (14, ctx(turning, G)), (12, ctx(emergency, W)), (14, ctx(order, G)), (16, ctx(three, G))]),
        U_(L("snelheid-en-afstand", "vitesse-et-distances"), 2, L("Snelheid aanpassen, volgafstand en stopafstand", "Adapter sa vitesse, distance de sécurité et distance d’arrêt"),
           L("Snelheid en afstand", "Vitesse et distances"),
           L("Theorie-examen rijbewijs B België: 2-secondenregel, reactieafstand, remafstand, stopafstand, aquaplaning, regen, ijzel en mist. 1000 oefenvragen.",
             "Examen théorique permis B Belgique : règle des 2 secondes, distance de réaction, de freinage et d’arrêt, aquaplaning, pluie, verglas et brouillard. 1000 questions."),
           L("Minstens 2 seconden afstand", "Au moins 2 secondes de distance"),
           L("Volgafstand, reactie- en remafstand berekenen, snelheid aanpassen aan regen, ijs, mist en wind.", "Distance de sécurité, calcul des distances de réaction et de freinage, vitesse adaptée à la pluie, au verglas, au brouillard et au vent."),
           L("Snelheid en afstand in de wegcode (artikelen 10 en 18)", "Vitesse et distances dans le Code de la route (articles 10 et 18)"),
           [L("Houd minstens <b>2 seconden</b> afstand. <b>Stopafstand = reactieafstand + remafstand</b>.", "Garde au moins <b>2 secondes</b> de distance. <b>Distance d’arrêt = distance de réaction + distance de freinage</b>."),
            L("Vuistregels: reactieafstand ≈ (km/u ÷ 10) × 3, remafstand ≈ (km/u ÷ 10)² ÷ 2. Dubbele snelheid: <b>vier keer</b> de remafstand.",
              "Règles pratiques : réaction ≈ (km/h ÷ 10) × 3, freinage ≈ (km/h ÷ 10)² ÷ 2. Vitesse double : <b>quatre fois</b> la distance de freinage."),
            L("De maximumsnelheid is een grens, geen doel: pas je snelheid aan het weer en het zicht aan.", "La vitesse maximale est une limite, pas un objectif : adapte ta vitesse à la météo et à la visibilité.")],
           [(L("Hoe lang is de stopafstand bij 50 km/u?", "Quelle est la distance d’arrêt à 50 km/h ?"), ["5 × 3 = 15 m", "5² ÷ 2 = 12,5 m", "15 + 12,5 = 27,5 m"], L("27,5 meter", "27,5 mètres"))],
           [L("Denken dat de remafstand verdubbelt bij dubbele snelheid.", "Croire que la distance de freinage double à vitesse double."),
            L("Bij aquaplaning hard remmen.", "Freiner fort en cas d’aquaplaning."), L("Bij regen dezelfde afstand houden als bij droog weer.", "Garder par pluie la même distance que par temps sec.")],
           [(L("Hoe meet ik 2 seconden afstand?", "Comment mesurer 2 secondes de distance ?"),
             L("Kies een vast punt. Als je voorligger het passeert, tel je „eenentwintig, tweeëntwintig”. Ben je het punt al voorbij, dan zit je te dichtbij.",
               "Choisis un repère fixe. Quand le véhicule devant le passe, compte « un-et-un, un-et-deux ». Si tu passes le repère avant, tu es trop près.")),
            (L("Waarom is snelheid zo gevaarlijk?", "Pourquoi la vitesse est-elle si dangereuse ?"),
             L("De remafstand en de kracht van een botsing groeien met het kwadraat van de snelheid.", "La distance de freinage et la force d’un choc croissent avec le carré de la vitesse."))],
           dict(qa=qa(SN_QA), tf=tf(SN_TF), topic=L("snelheid en afstand", "la vitesse et les distances")),
           [(26, ctx(stopcalc, G)), (16, ctx(follow, G)), (12, ctx(weather, G)), (10, ctx(ratio, G)), (16, react_dist), (12, ctx(time_saved, G)), (12, ctx(wet_brake, G))]),
        U_(L("inhalen-en-autosnelweg", "depassement-et-autoroute"), 3, L("Inhalen, ritsen, reddingsstrook en de autosnelweg", "Dépassement, tirette, couloir de secours et autoroute"),
           L("Inhalen en autosnelweg", "Dépassement et autoroute"),
           L("Theorie-examen rijbewijs B België: links inhalen, tram rechts, fietsers 1 en 1,5 meter, ritsen, reddingsstrook, pechstrook en fluohesje. 1000 oefenvragen.",
             "Examen théorique permis B Belgique : dépasser à gauche, tram à droite, cyclistes 1 et 1,5 mètre, tirette, couloir de secours, bande d’arrêt d’urgence et gilet. 1000 questions."),
           L("Links inhalen, ritsen bij versmalling", "Dépasser à gauche, tirette au rétrécissement"),
           L("Veilig inhalen, zijafstand tot fietsers, ritsen, reddingsstrook, pechstrook en gedrag op de autosnelweg.",
             "Dépasser en sécurité, écart avec les cyclistes, tirette, couloir de secours, bande d’arrêt d’urgence et comportement sur autoroute."),
           L("Inhalen (artikel 16 en 17), autosnelwegen (artikel 21) en reddingsstrook in de wegcode", "Dépassement (articles 16 et 17), autoroutes (article 21) et couloir de secours dans le Code de la route"),
           [L("Je haalt <b>links</b> in. Een tram en wie links afslaat, haal je <b>rechts</b> in. Fietsers: <b>1 m</b> binnen, <b>1,5 m</b> buiten de bebouwde kom.",
              "On dépasse par la <b>gauche</b>. Un tram et celui qui tourne à gauche se dépassent par la <b>droite</b>. Cyclistes : <b>1 m</b> en agglomération, <b>1,5 m</b> hors agglomération."),
            L("Bij een versmalling <b>rits</b> je vlak voor het einde van de strook. Bij file vorm je meteen een <b>reddingsstrook</b>.",
              "À un rétrécissement, on fait la <b>tirette</b> juste avant la fin de la bande. Dans un bouchon, on forme tout de suite un <b>couloir de secours</b>."),
            L("Op de autosnelweg: niet keren, niet achteruit, de <b>pechstrook</b> alleen bij nood, en een <b>fluohesje</b> bij pech.",
              "Sur l’autoroute : pas de demi-tour ni de marche arrière, la <b>bande d’arrêt d’urgence</b> seulement en cas d’urgence, et un <b>gilet fluorescent</b> en panne.")],
           [(L("Op een autosnelweg met 3 stroken staat file. Je rijdt in het midden. Waarheen?", "Sur une autoroute à 3 bandes, il y a un bouchon. Tu es au milieu. Où vas-tu ?"),
             [L("De linkse strook gaat naar links", "La bande de gauche va à gauche"), L("Alle andere stroken naar rechts", "Toutes les autres à droite")], L("Naar rechts", "Vers la droite"))],
           [L("Te vroeg invoegen bij een versmalling.", "S’insérer trop tôt à un rétrécissement."), L("De reddingsstrook pas vormen als de sirene te horen is.", "Former le couloir seulement quand on entend la sirène."),
            L("Een fietser rakelings voorbijrijden.", "Frôler un cycliste en le dépassant.")],
           [(L("Is ritsen verplicht?", "La tirette est-elle obligatoire ?"),
             L("Ja. Je rijdt door tot waar de strook eindigt en dan voegen de bestuurders om beurten in.", "Oui. On avance jusqu’à la fin de la bande, puis les conducteurs s’insèrent à tour de rôle.")),
            (L("Wat doe ik als ik mijn afrit mis?", "Que faire si je rate ma sortie ?"),
             L("Doorrijden tot de volgende afrit. Keren of achteruitrijden is op de autosnelweg altijd verboden.", "Continuer jusqu’à la sortie suivante. Le demi-tour et la marche arrière sont toujours interdits sur l’autoroute."))],
           dict(qa=qa(I_QA), tf=tf(I_TF), topic=L("inhalen en de autosnelweg", "le dépassement et l’autoroute")),
           [(26, ctx(overtake, G)), (18, ctx(lanes, G)), (20, ctx(cyclist_gap, W)), (12, ctx(emergency, G)), (30, ctx(motorway, G)), (16, ctx(three, G))]),
        U_(L("stilstaan-en-parkeren", "arret-et-stationnement"), 4, L("Stilstaan en parkeren: waar het mag en waar niet", "Arrêt et stationnement : où c’est permis et où pas"),
           L("Stilstaan en parkeren", "Arrêt et stationnement"),
           L("Theorie-examen rijbewijs B België: verschil stilstaan en parkeren, 5 meter van kruispunt en zebrapad, 15 meter van bushalte, fietspad, voetpad en blauwe zone. 1000 vragen.",
             "Examen théorique permis B Belgique : différence arrêt et stationnement, 5 mètres d’un carrefour et d’un passage, 15 mètres d’un arrêt de bus, piste cyclable, trottoir. 1000 questions."),
           L("5 m van kruispunt en zebrapad", "5 m d’un carrefour et d’un passage"),
           L("Verschil tussen stilstaan en parkeren, de afstanden van 5 en 15 meter, fietspaden, voetpaden en uitstappen zonder gevaar.",
             "Différence entre arrêt et stationnement, distances de 5 et 15 mètres, pistes cyclables, trottoirs et sortir sans danger."),
           L("Stilstaan en parkeren in de wegcode (artikelen 23 tot 27)", "Arrêt et stationnement dans le Code de la route (articles 23 à 27)"),
           [L("<b>Stilstaan</b> = zo lang als nodig om in of uit te stappen of te laden. Langer is <b>parkeren</b>.",
              "<b>Arrêt</b> = le temps d’embarquer, de débarquer ou de charger. Au-delà, c’est du <b>stationnement</b>."),
            L("Niet stilstaan op en binnen <b>5 m</b> voor een zebrapad en binnen <b>5 m</b> van een kruispunt. Niet parkeren binnen <b>15 m</b> van een bushalte.",
              "Pas d’arrêt sur un passage et à moins de <b>5 m</b> avant, ni à moins de <b>5 m</b> d’un carrefour. Pas de stationnement à moins de <b>15 m</b> d’un arrêt de bus."),
            L("Bij tweerichtingsverkeer parkeer je <b>rechts</b>. Kijk over je schouder voor je de deur opent.", "À double sens, on stationne à <b>droite</b>. Regarde par-dessus l’épaule avant d’ouvrir la portière.")],
           [(L("Je wilt 30 minuten parkeren 10 meter na het bord van een bushalte. Mag dat?", "Tu veux stationner 30 minutes à 10 mètres après le signal d’un arrêt de bus. Est-ce permis ?"),
             [L("Grens: 15 m aan weerskanten", "Limite : 15 m de part et d’autre"), L("10 m is minder dan 15 m", "10 m est moins que 15 m")], L("Nee", "Non"))],
           [L("Even stilstaan op een fietspad.", "S’arrêter un instant sur une piste cyclable."), L("Links parkeren bij tweerichtingsverkeer.", "Stationner à gauche à double sens."),
            L("De deur openen zonder te kijken.", "Ouvrir la portière sans regarder.")],
           [(L("Mag ik even stoppen op een gele onderbroken streep?", "Puis-je m’arrêter un instant le long d’une ligne jaune discontinue ?"),
             L("Ja, stilstaan mag daar. Parkeren niet.", "Oui, l’arrêt y est permis. Le stationnement non.")),
            (L("Mag ik op het voetpad parkeren als er plaats genoeg is?", "Puis-je stationner sur le trottoir s’il y a assez de place ?"),
             L("Nee, alleen als borden of markeringen het uitdrukkelijk toelaten.", "Non, seulement si des signaux ou des marquages le permettent expressément."))],
           dict(qa=qa(P_QA), tf=tf(P_TF), topic=L("stilstaan en parkeren", "l’arrêt et le stationnement")),
           [(34, ctx(spot, G)), (24, ctx(dist_rule, G)), (16, ctx(stop_or_park, G))]),
    ]
