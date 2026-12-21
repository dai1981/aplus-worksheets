# -*- coding: utf-8 -*-
"""Theorie-examen rijbewijs B (België), deel 1 / examen théorique permis B (Belgique), partie 1:
verkeersborden, lichten, politie en wegmarkeringen (drv.py be-vl verkeersborden / be-fr signalisation)."""
import be_drv_signs as S
import be_drv_q as Q
from be_drv_signs import L
from be_drv_c import U, qa, tf, pairs, ctx, pick3, pick3d, cap, GEN, WX, num, hm, kmh
from sci_common import item
from us_dmv import near

A, B, C, D, E, F = (S.keys(g) for g in "ABCDEF")
ALL = list(S.SIGNS)

# ================================================================ gevaarsborden / signaux de danger
GEF_QA = [
    ("Welke vorm hebben gevaarsborden in België?", "Quelle forme ont les signaux de danger en Belgique ?",
     "Een driehoek met de punt naar boven en een rode rand", "Un triangle pointe en haut avec un bord rouge",
     ["Een ronde schijf met een rode rand", "Een blauw vierkant", "Een achthoek"], ["Un disque avec un bord rouge", "Un carré bleu", "Un octogone"],
     "Gevaarsborden (reeks A) zijn driehoeken met de punt naar boven, een witte achtergrond en een rode rand.",
     "Les signaux de danger (série A) sont des triangles pointe en haut, à fond blanc et bord rouge."),
    ("Op welke afstand staat een gevaarsbord buiten de bebouwde kom meestal voor het gevaar?", "À quelle distance du danger se trouve en général un signal de danger hors agglomération ?",
     "Ongeveer 150 meter", "Environ 150 mètres", ["Ongeveer 15 meter", "Ongeveer 500 meter", "Ongeveer 1 kilometer"], ["Environ 15 mètres", "Environ 500 mètres", "Environ 1 kilomètre"],
     "Buiten de bebouwde kom staan gevaarsborden ongeveer 150 m voor het gevaar. Anders vermeldt een onderbord de afstand.",
     "Hors agglomération, les signaux de danger sont placés à environ 150 m du danger. Sinon, un panneau additionnel indique la distance."),
    ("Wat doe je bij een gevaarsbord?", "Que fais-tu devant un signal de danger ?",
     "Extra opletten en je snelheid aanpassen", "Redoubler d’attention et adapter ma vitesse",
     ["Altijd stoppen", "Toeteren", "Op de linkerstrook gaan rijden"], ["M’arrêter toujours", "Klaxonner", "Me placer sur la bande de gauche"],
     "Een gevaarsbord verplicht niet tot stoppen, maar tot meer aandacht en een aangepaste snelheid.",
     "Un signal de danger n’oblige pas à s’arrêter, mais à plus d’attention et à une vitesse adaptée."),
    ("Wat geeft een onderbord onder een gevaarsbord met „300 m” aan?", "Qu’indique un panneau additionnel « 300 m » sous un signal de danger ?",
     "Dat het gevaar over 300 meter begint", "Que le danger commence dans 300 mètres",
     ["Dat het gevaar 300 meter lang is", "Dat je 300 meter afstand moet houden", "Dat je 300 meter mag inhalen"],
     ["Que le danger s’étend sur 300 mètres", "Qu’il faut garder 300 mètres de distance", "Qu’on peut dépasser sur 300 mètres"],
     "Een afstand zoals „300 m” zegt waar het gevaar begint. Een pijl met afstand geeft de lengte aan.",
     "Une distance comme « 300 m » dit où le danger commence. Une flèche avec une distance indique sa longueur."),
    ("Wat moet je doen als je een overweg nadert en de rode lichten knipperen?", "Que dois-tu faire si tu approches d’un passage à niveau et que les feux rouges clignotent ?",
     "Stoppen voor de overweg", "M’arrêter avant le passage à niveau", ["Snel oversteken voor de slagbomen dalen", "Toeteren en doorrijden", "Alleen vertragen"],
     ["Traverser vite avant que les barrières descendent", "Klaxonner et passer", "Seulement ralentir"],
     "Knipperende rode lichten aan een overweg betekenen: stoppen. Er komt een trein.", "Des feux rouges clignotants à un passage à niveau signifient : stop. Un train arrive."),
    ("Wat betekent een wit knipperlicht aan een overweg?", "Que signifie un feu blanc clignotant à un passage à niveau ?",
     "Je mag oversteken, maar je moet voorzichtig blijven", "Tu peux traverser, mais tu dois rester prudent",
     ["Er komt een trein", "De overweg is buiten dienst", "Je moet stoppen en wachten"], ["Un train arrive", "Le passage à niveau est hors service", "Tu dois t’arrêter et attendre"],
     "Een wit knipperlicht betekent dat de installatie werkt en dat er nu geen trein komt.", "Un feu blanc clignotant signifie que l’installation fonctionne et qu’aucun train n’arrive."),
    ("Welk bord staat vlak voor een overweg zonder slagbomen?", "Quel signal se trouve juste avant un passage à niveau sans barrières ?",
     "Een andreaskruis", "Une croix de Saint-André", ["Een stopbord", "Een voorrangsbord", "Een bord „verboden in te halen”"], ["Un signal stop", "Un signal de priorité", "Un signal d’interdiction de dépasser"],
     "Het andreaskruis staat vlak voor de overweg. De trein heeft altijd voorrang.", "La croix de Saint-André se trouve juste avant le passage à niveau. Le train a toujours la priorité."),
    ("Wie heeft voorrang op een overweg?", "Qui a la priorité à un passage à niveau ?",
     "De trein", "Le train", ["Het verkeer van rechts", "De auto die het eerst aankomt", "Het verkeer op de grootste weg"],
     ["Les usagers venant de droite", "La voiture qui arrive la première", "Les usagers de la plus grande route"],
     "De trein heeft altijd voorrang. Hij kan niet uitwijken en heeft een heel lange remweg.", "Le train a toujours la priorité. Il ne peut pas s’écarter et freine sur une très longue distance."),
    ("Wat doe je bij het bord „overstekend wild” in de schemering?", "Que fais-tu au crépuscule devant le signal « passage de gibier » ?",
     "Langzamer rijden en de bermen in het oog houden", "Rouler plus lentement et surveiller les accotements",
     ["Sneller rijden om het stuk snel voorbij te zijn", "Grootlicht aanlaten als je een dier ziet", "Op de linkerrijstrook gaan rijden"],
     ["Accélérer pour passer vite ce tronçon", "Laisser les feux de route si je vois un animal", "Rouler sur la bande de gauche"],
     "Wild steekt vooral bij schemering over. Rij langzamer en blend af als je een dier ziet, zodat het niet verblind blijft staan.",
     "Le gibier traverse surtout au crépuscule. Roule plus lentement et passe en feux de croisement si tu vois un animal, pour ne pas l’éblouir."),
    ("Een hert staat plots op de weg en je kunt niet meer veilig uitwijken. Wat doe je?", "Un cerf surgit sur la route et tu ne peux plus l’éviter en sécurité. Que fais-tu ?",
     "Krachtig remmen en rechtdoor blijven rijden", "Freiner fort et rester en ligne droite",
     ["Bruusk uitwijken naar links", "Gas geven", "Het stuur loslaten"], ["Donner un brusque coup de volant à gauche", "Accélérer", "Lâcher le volant"],
     "Een bruuske uitwijkmanoeuvre kan zwaardere ongevallen veroorzaken. Rem krachtig en houd je stuur recht.",
     "Un brusque écart peut causer un accident plus grave. Freine fort et garde le volant droit."),
    ("Wat doe je bij het bord „werken”?", "Que fais-tu devant le signal « travaux » ?",
     "Vaart minderen en letten op arbeiders en machines", "Ralentir et faire attention aux ouvriers et aux engins",
     ["Toeteren om de arbeiders te waarschuwen", "Op de pechstrook rijden", "Sneller rijden om geen file te maken"],
     ["Klaxonner pour prévenir les ouvriers", "Rouler sur la bande d’arrêt d’urgence", "Rouler plus vite pour éviter un bouchon"],
     "Bij werken zijn er arbeiders en machines dicht bij de rijbaan. Vertraag en volg de tijdelijke signalisatie.",
     "Lors de travaux, des ouvriers et des engins sont proches de la chaussée. Ralentis et suis la signalisation temporaire."),
    ("Wat is de kleur van de tijdelijke wegmarkeringen bij werken?", "Quelle est la couleur des marquages temporaires lors de travaux ?",
     "Oranje of geel", "Orange ou jaune", ["Blauw", "Groen", "Rood"], ["Bleu", "Vert", "Rouge"],
     "Tijdelijke markeringen bij werken zijn oranje of geel. Ze gaan voor op de witte markeringen.",
     "Les marquages temporaires lors de travaux sont orange ou jaunes. Ils priment sur les marquages blancs."),
]
GEF_TF = [
    ("gevaarsborden zijn [driehoeken met de punt naar boven|ronde schijven met een rode rand|blauwe vierkanten|achthoeken]",
     "les signaux de danger sont des [triangles pointe en haut|disques à bord rouge|carrés bleus|octogones]"),
    ("buiten de bebouwde kom staan gevaarsborden ongeveer [150 meter|15 meter|500 meter|1 kilometer] voor het gevaar",
     "hors agglomération, les signaux de danger sont à environ [150 mètres|15 mètres|500 mètres|1 kilomètre] du danger"),
    ("bij een gevaarsbord moet je [extra opletten|altijd stoppen|toeteren|links gaan rijden]",
     "devant un signal de danger, il faut [redoubler d’attention|toujours s’arrêter|klaxonner|rouler à gauche]"),
    ("op een overweg heeft [de trein|het verkeer van rechts|de grootste auto|wie het eerst aankomt] altijd voorrang",
     "à un passage à niveau, [le train|la droite|la plus grande voiture|le premier arrivé] a toujours la priorité"),
    ("knipperende rode lichten aan een overweg betekenen [stoppen|doorrijden|voorzichtig oversteken|toeteren]",
     "des feux rouges clignotants à un passage à niveau signifient [stop|passez|traversez prudemment|klaxonnez]"),
    ("een wit knipperlicht aan een overweg betekent dat er [geen trein komt|een trein komt|een storing is|een tram komt]",
     "un feu blanc clignotant à un passage à niveau signifie qu’[aucun train n’arrive|un train arrive|il y a une panne|un tram arrive]"),
    ("bij het bord „overstekend wild” rijd je [langzamer|sneller|met grootlicht naar het dier|op de linkerstrook]",
     "devant le signal « passage de gibier », tu roules [plus lentement|plus vite|en feux de route vers l’animal|sur la bande de gauche]"),
    ("bij werken gaan de [oranje of gele|witte|blauwe|groene] markeringen voor",
     "lors de travaux, les marquages [orange ou jaunes|blancs|bleus|verts] priment"),
    ("een onderbord „300 m” onder een gevaarsbord zegt dat het gevaar over [300 meter begint|300 meter ophoudt|3 kilometer begint|30 meter begint]",
     "un panneau additionnel « 300 m » sous un signal de danger dit que le danger [commence dans 300 mètres|finit dans 300 mètres|commence dans 3 kilomètres|commence dans 30 mètres]"),
    ("bij het bord „kinderen” moet je [klaar zijn om te remmen|toeteren|sneller rijden|grootlicht gebruiken]",
     "devant le signal « enfants », il faut [être prêt à freiner|klaxonner|accélérer|utiliser les feux de route]"),
    ("een gevaarsbord heeft een [witte|blauwe|gele|groene] achtergrond",
     "un signal de danger a un fond [blanc|bleu|jaune|vert]"),
]

HAZ = [("Je nadert een gevaarlijke bocht naar rechts op een natte weg.", "Tu approches d’un virage dangereux à droite sur une route mouillée.",
        "Voor de bocht vaart minderen", "Ralentir avant le virage"),
       ("Je ziet het bord „kinderen” vlak bij een school om 8.15 uur.", "Tu vois le signal « enfants » près d’une école à 8 h 15.",
        "Langzaam rijden en klaar zijn om te remmen", "Rouler lentement et être prêt à freiner"),
       ("Het bord „slipgevaar” staat er en het vriest.", "Le signal « chaussée glissante » est là et il gèle.",
        "Langzaam rijden zonder bruusk te remmen of te sturen", "Rouler lentement sans freiner ni braquer brusquement"),
       ("Na het bord „rijbaanversmalling” komt een vrachtwagen je tegemoet.", "Après le signal « chaussée rétrécie », un camion vient en face.",
        "Vertragen en zo nodig wachten", "Ralentir et attendre si nécessaire"),
       ("Je ziet het bord „fietsers” en een groep fietsers rijdt voor je.", "Tu vois le signal « cyclistes » et un groupe de cyclistes roule devant toi.",
        "Achter hen blijven tot je veilig met voldoende afstand kunt inhalen", "Rester derrière jusqu’à pouvoir dépasser en sécurité avec assez d’écart"),
       ("Na het bord „gevaarlijke daling” rijdt je auto steeds sneller.", "Après le signal « descente dangereuse », ta voiture accélère de plus en plus.",
        "Terugschakelen en op de motor afremmen", "Rétrograder et utiliser le frein moteur"),
       ("Je ziet het bord „tramverkeer” en hoort een tram naderen.", "Tu vois le signal « passage de tram » et tu entends un tram approcher.",
        "Vertragen en de tram laten voorgaan", "Ralentir et laisser passer le tram"),
       ("Na het bord „verkeerslichten” zie je het licht oranje worden en ben je nog ver weg.", "Après le signal « signaux lumineux », le feu passe à l’orange et tu es encore loin.",
        "Stoppen voor de stopstreep", "M’arrêter avant la ligne d’arrêt")]


def hazard(R, lv):
    s, a = R.choice(pairs(HAZ))
    w = pick3d(R, [x for _, x in pairs(HAZ)] + [L("Toeteren en doorrijden", "Klaxonner et passer"), L("Gas geven om het gevaar snel voorbij te zijn", "Accélérer pour passer vite le danger")], a)
    return item(s + L(" Wat doe je?", " Que fais-tu ?"), a, w, L("Gevaarsborden vragen extra aandacht en een aangepaste snelheid. %s.", "Les signaux de danger demandent plus d’attention et une vitesse adaptée. %s.") % a)


def haz_time(R, lv):
    v = R.choice([50, 60, 70, 80, 90, 100, 120])
    d = R.choice([100, 150, 200, 250, 300])
    ms = v / 3.6
    s = d / ms
    a = L("Ongeveer %s seconden", "Environ %s secondes") % num(s, 0)
    w = [x for x in dict.fromkeys(L("Ongeveer %s seconden", "Environ %s secondes") % num(x, 0) for x in [s * 2, s / 2, s + 6, max(1, s - 4), s * 3.6, s + 3]) if x != a]
    R.shuffle(w)
    return item(L("Je rijdt %d %s en ziet een gevaarsbord met het onderbord „%d m”. Hoeveel seconden heb je nog tot het gevaar?",
                  "Tu roules à %d %s et tu vois un signal de danger avec le panneau additionnel « %d m ». Combien de secondes te reste-t-il avant le danger ?") % (v, kmh(), d),
                a, w[:3], L("%d %s is %s m per seconde (÷ 3,6). %d ÷ %s ≈ %s seconden.", "%d %s font %s m par seconde (÷ 3,6). %d ÷ %s ≈ %s secondes.") % (v, kmh(), num(ms), d, num(ms), num(s, 0)))


def gamecross(R, lv):
    rows = [(L("de rode lichten knipperen en de slagbomen gaan dicht", "les feux rouges clignotent et les barrières se ferment"), L("Stoppen voor de stopstreep", "M’arrêter avant la ligne d’arrêt")),
            (L("het witte licht knippert", "le feu blanc clignote"), L("Voorzichtig oversteken", "Traverser prudemment")),
            (L("de slagbomen gaan omhoog maar de rode lichten knipperen nog", "les barrières remontent mais les feux rouges clignotent encore"), L("Blijven wachten tot de rode lichten uit zijn", "Attendre que les feux rouges s’éteignent")),
            (L("er is file en je zou op de sporen moeten stoppen", "il y a un bouchon et tu devrais t’arrêter sur les voies"), L("Voor de overweg wachten tot er plaats is", "Attendre avant le passage à niveau qu’il y ait de la place")),
            (L("je auto valt stil op de sporen", "ta voiture cale sur les voies"), L("Iedereen laten uitstappen, weg van de sporen gaan en de noodnummer bellen", "Faire sortir tout le monde, s’éloigner des voies et appeler le numéro d’urgence")),
            (L("er zijn geen slagbomen en geen lichten, alleen een andreaskruis", "il n’y a ni barrières ni feux, seulement une croix de Saint-André"), L("Vertragen, goed kijken en de trein voorrang geven", "Ralentir, bien regarder et céder le passage au train"))]
    s, a = R.choice(rows)
    w = pick3(R, [x for _, x in rows] + [L("Snel oversteken", "Traverser vite"), L("Toeteren", "Klaxonner")], a)
    return item(L("Je nadert een overweg: %s. Wat doe je?", "Tu approches d’un passage à niveau : %s. Que fais-tu ?") % s, a, w,
                L("De trein heeft altijd voorrang. Rode knipperlichten betekenen stoppen; een wit knipperlicht betekent dat je voorzichtig mag oversteken.",
                  "Le train a toujours la priorité. Les feux rouges clignotants signifient stop ; un feu blanc clignotant signifie que tu peux traverser prudemment."))


# ================================================================ verbodsborden en snelheid / interdiction et vitesse
VER_QA = [
    ("Wat is de maximumsnelheid binnen de bebouwde kom, tenzij borden iets anders zeggen?", "Quelle est la vitesse maximale en agglomération, sauf signal contraire ?",
     "50 km/u", "50 km/h", ["30 km/u", "70 km/u", "90 km/u"], ["30 km/h", "70 km/h", "90 km/h"],
     "In de bebouwde kom geldt 50 km/u. In het Brussels Gewest is de algemene snelheid er 30 km/u.", "En agglomération, la vitesse est de 50 km/h. En Région bruxelloise, la vitesse générale y est de 30 km/h."),
    ("Wat is in Vlaanderen de maximumsnelheid buiten de bebouwde kom op een gewone weg?", "Quelle est en Flandre la vitesse maximale hors agglomération sur une route ordinaire ?",
     "70 km/u", "70 km/h", ["50 km/u", "90 km/u", "120 km/u"], ["50 km/h", "90 km/h", "120 km/h"],
     "Sinds 2017 geldt in Vlaanderen buiten de bebouwde kom 70 km/u, tenzij een bord iets anders aangeeft.", "Depuis 2017, la Flandre applique 70 km/h hors agglomération, sauf signal contraire."),
    ("Wat is in Wallonië de maximumsnelheid buiten de bebouwde kom op een gewone weg?", "Quelle est en Wallonie la vitesse maximale hors agglomération sur une route ordinaire ?",
     "90 km/u", "90 km/h", ["70 km/u", "100 km/u", "120 km/u"], ["70 km/h", "100 km/h", "120 km/h"],
     "In Wallonië en Brussel geldt buiten de bebouwde kom 90 km/u.", "En Wallonie et à Bruxelles, la vitesse hors agglomération est de 90 km/h."),
    ("Wat is de maximumsnelheid op de autosnelweg?", "Quelle est la vitesse maximale sur autoroute ?",
     "120 km/u", "120 km/h", ["130 km/u", "100 km/u", "90 km/u"], ["130 km/h", "100 km/h", "90 km/h"],
     "Op autosnelwegen en op wegen met 2 × 2 rijstroken gescheiden door een middenberm geldt 120 km/u.",
     "Sur autoroute et sur les routes à 2 × 2 bandes séparées par une berme centrale, la vitesse est de 120 km/h."),
    ("Wat is de minimumsnelheid op de autosnelweg?", "Quelle est la vitesse minimale sur autoroute ?",
     "70 km/u", "70 km/h", ["50 km/u", "90 km/u", "Er is geen minimum"], ["50 km/h", "90 km/h", "Il n’y a pas de minimum"],
     "Op de autosnelweg moet je minstens 70 km/u kunnen en mogen rijden, als het verkeer het toelaat.",
     "Sur autoroute, il faut pouvoir et pouvoir légalement rouler à 70 km/h au moins, si la circulation le permet."),
    ("Wat betekent een rode schijf met een rode rand en een witte binnenkant zonder tekening?", "Que signifie un disque blanc à bord rouge sans dessin ?",
     "Verboden toegang voor alle bestuurders in beide richtingen", "Accès interdit à tout conducteur dans les deux sens",
     ["Parkeren verboden", "Einde van alle verboden", "Voorrang verlenen"], ["Stationnement interdit", "Fin de toutes les interdictions", "Céder le passage"],
     "Het bord C3 verbiedt de toegang voor alle bestuurders in beide richtingen.", "Le signal C3 interdit l’accès à tout conducteur dans les deux sens."),
    ("Mag je bij het bord „verboden in te halen” een fietser inhalen?", "Peux-tu dépasser un cycliste malgré le signal « interdiction de dépasser » ?",
     "Ja, als het veilig kan en met voldoende zijafstand", "Oui, si c’est sans danger et avec un écart latéral suffisant",
     ["Nee, nooit", "Alleen binnen de bebouwde kom", "Alleen als hij hand opsteekt"], ["Non, jamais", "Seulement en agglomération", "Seulement s’il lève la main"],
     "Het verbod geldt voor motorvoertuigen met meer dan twee wielen. Tweewielers mag je inhalen.",
     "L’interdiction vise les véhicules à moteur de plus de deux roues. Les deux-roues peuvent être dépassés."),
    ("Tot waar geldt een snelheidsbeperking door een verkeersbord meestal?", "Jusqu’où s’applique en général une limitation de vitesse par signal ?",
     "Tot het eerstvolgende kruispunt, tenzij een onderbord iets anders zegt", "Jusqu’au prochain carrefour, sauf panneau additionnel contraire",
     ["Altijd 1 kilometer", "Tot het einde van de gemeente", "Tot je stopt"], ["Toujours 1 kilomètre", "Jusqu’à la fin de la commune", "Jusqu’à ce que tu t’arrêtes"],
     "Een verbodsbord geldt in principe tot het volgende kruispunt. Een zonebord geldt tot het einde van de zone.",
     "Un signal d’interdiction vaut en principe jusqu’au prochain carrefour. Un signal de zone vaut jusqu’à la fin de la zone."),
    ("Welke kleur heeft een gebodsbord?", "Quelle couleur a un signal d’obligation ?",
     "Een blauwe ronde schijf met een wit symbool", "Un disque bleu avec un symbole blanc",
     ["Een witte schijf met een rode rand", "Een gele ruit", "Een rode achthoek"], ["Un disque blanc à bord rouge", "Un losange jaune", "Un octogone rouge"],
     "Gebodsborden (reeks D) zijn blauwe ronde schijven: ze leggen iets op.", "Les signaux d’obligation (série D) sont des disques bleus : ils imposent quelque chose."),
    ("Wat betekent het bord C43 met „50”?", "Que signifie le signal C43 avec « 50 » ?",
     "Je mag niet sneller rijden dan 50 km/u", "Tu ne peux pas rouler plus vite que 50 km/h",
     ["Je moet minstens 50 km/u rijden", "Aanbevolen snelheid 50 km/u", "Afstand houden van 50 meter"], ["Tu dois rouler au moins à 50 km/h", "Vitesse conseillée 50 km/h", "Garder 50 mètres de distance"],
     "Het bord C43 geeft een maximumsnelheid aan. Het is geen minimum en geen advies.", "Le signal C43 indique une vitesse maximale. Ce n’est ni un minimum ni un conseil."),
    ("Wat is een snelheidsovertreding op het examen?", "Comment est comptée une erreur sur la vitesse à l’examen ?",
     "Een zware fout, die 5 punten kost", "Une faute grave, qui coûte 5 points",
     ["Een gewone fout van 1 punt", "Geen fout als je minder dan 10 km/u te snel bent", "Een fout van 2 punten"], ["Une faute ordinaire de 1 point", "Pas une faute si c’est moins de 10 km/h", "Une faute de 2 points"],
     "Op het theorie-examen telt elke vraag over snelheid als zware fout: 5 punten aftrek.", "À l’examen théorique, chaque question sur la vitesse compte comme faute grave : 5 points de retrait."),
    ("Wat doe je bij een flitscamera als je 4 km/u te snel rijdt?", "Que fais-tu devant un radar si tu roules à 4 km/h de trop ?",
     "Vertragen tot de toegelaten snelheid; ook kleine overschrijdingen worden bestraft", "Ralentir à la vitesse permise ; même les petits excès sont sanctionnés",
     ["Niets, onder 10 km/u gebeurt er niets", "Remmen tot 20 km/u onder de limiet", "Op de linkerstrook gaan rijden"], ["Rien, sous 10 km/h il ne se passe rien", "Freiner à 20 km/h sous la limite", "Passer sur la bande de gauche"],
     "Er is een kleine meettolerantie, maar je moet je altijd aan de maximumsnelheid houden.", "Il existe une petite marge de mesure, mais tu dois toujours respecter la vitesse maximale."),
]
VER_TF = [
    ("binnen de bebouwde kom geldt in principe [50 km/u|30 km/u|70 km/u|90 km/u]", "en agglomération, la vitesse est en principe de [50 km/h|30 km/h|70 km/h|90 km/h]"),
    ("in Vlaanderen geldt buiten de bebouwde kom [70 km/u|90 km/u|50 km/u|100 km/u]", "en Flandre, la vitesse hors agglomération est de [70 km/h|90 km/h|50 km/h|100 km/h]"),
    ("in Wallonië geldt buiten de bebouwde kom [90 km/u|70 km/u|50 km/u|110 km/u]", "en Wallonie, la vitesse hors agglomération est de [90 km/h|70 km/h|50 km/h|110 km/h]"),
    ("op de autosnelweg geldt een maximum van [120 km/u|130 km/u|100 km/u|90 km/u]", "sur autoroute, la vitesse maximale est de [120 km/h|130 km/h|100 km/h|90 km/h]"),
    ("op de autosnelweg is de minimumsnelheid [70 km/u|50 km/u|90 km/u|30 km/u]", "sur autoroute, la vitesse minimale est de [70 km/h|50 km/h|90 km/h|30 km/h]"),
    ("verbodsborden zijn [witte schijven met een rode rand|blauwe schijven|gele ruiten|groene rechthoeken]", "les signaux d’interdiction sont des [disques blancs à bord rouge|disques bleus|losanges jaunes|rectangles verts]"),
    ("gebodsborden zijn [blauwe schijven|witte schijven met een rode rand|rode driehoeken|gele ruiten]", "les signaux d’obligation sont des [disques bleus|disques blancs à bord rouge|triangles rouges|losanges jaunes]"),
    ("een snelheidsbord geldt in principe tot het [volgende kruispunt|einde van de gemeente|volgende tankstation|einde van de dag]",
     "une limitation par signal vaut en principe jusqu’au [prochain carrefour|bout de la commune|prochain poste d’essence|soir]"),
    ("het inhaalverbod C35 geldt niet voor het inhalen van [tweewielers|auto’s|bestelwagens|bussen]", "l’interdiction de dépasser C35 ne vise pas le dépassement des [deux-roues|voitures|camionnettes|bus]"),
    ("op het examen is een vraag over snelheid een [zware fout|gewone fout|vraag zonder punten|bonusvraag]", "à l’examen, une question sur la vitesse est une [faute grave|faute ordinaire|question sans points|question bonus]"),
    ("een zware fout op het examen kost [5|1|2|10] punten", "une faute grave à l’examen coûte [5|1|2|10] points"),
    ("in het Brussels Gewest geldt in de bebouwde kom in principe [30 km/u|50 km/u|20 km/u|70 km/u]", "en Région bruxelloise, la vitesse en agglomération est en principe de [30 km/h|50 km/h|20 km/h|70 km/h]"),
]

GENERAL = [("in een woonerf", "dans une zone résidentielle", "20 km/u", "20 km/h"), ("in een zone 30", "en zone 30", "30 km/u", "30 km/h"),
           ("in een fietsstraat", "dans une rue cyclable", "30 km/u", "30 km/h"), ("binnen de bebouwde kom in Vlaanderen", "en agglomération en Flandre", "50 km/u", "50 km/h"),
           ("buiten de bebouwde kom in Vlaanderen", "hors agglomération en Flandre", "70 km/u", "70 km/h"),
           ("buiten de bebouwde kom in Wallonië", "hors agglomération en Wallonie", "90 km/u", "90 km/h"),
           ("op een autosnelweg", "sur une autoroute", "120 km/u", "120 km/h"),
           ("op een weg met 2 × 2 rijstroken en een middenberm", "sur une route à 2 × 2 bandes avec une berme centrale", "120 km/u", "120 km/h"),
           ("in de meeste straten van de bebouwde kom in Brussel", "dans la plupart des rues de l’agglomération à Bruxelles", "30 km/u", "30 km/h")]


def general(R, lv):
    rows = pairs(GENERAL)
    s, a = R.choice(rows)
    w = pick3(R, [x for _, x in rows] + [L("100 km/u", "100 km/h"), L("130 km/u", "130 km/h")], a)
    return item(L("Wat is de maximumsnelheid %s, als er geen ander bord staat?", "Quelle est la vitesse maximale %s, s’il n’y a pas d’autre signal ?") % s, a, w,
                L("%s geldt %s.", "%s, la limite est de %s.") % (cap(s), a))


def speed_scene(R, lv):
    lim = R.choice([30, 50, 70, 90, 120])
    over = R.choice([3, 6, 9, 12, 15, 18, 22, 26, 31, 35, 38, 44, 48])
    v = lim + over
    a = L("%d km/u te snel", "%d km/h de trop") % over
    w = [L("%d km/u te snel", "%d km/h de trop") % x for x in sorted({max(1, over - 3), over + 4, over + 8, max(1, over - 6), lim}) if x != over]
    R.shuffle(w)
    if lim in (30, 50, 70, 90, 120) and lim != 120 and R.random() < 0.5:
        return item(S.one("max-%d" % lim) + L("Je rijdt %d %s voorbij dit bord. Hoeveel ben je te snel?", "Tu passes ce panneau à %d %s. De combien dépasses-tu la limite ?") % (v, kmh()),
                    a, w[:3], "%d − %d = %d %s." % (v, lim, over, kmh()))
    return item(L("De maximumsnelheid is %d %s en je teller wijst %d %s aan. Hoeveel ben je te snel?",
                  "La vitesse maximale est de %d %s et ton compteur indique %d %s. De combien dépasses-tu la limite ?") % (lim, kmh(), v, kmh()),
                a, w[:3], "%d − %d = %d %s." % (v, lim, over, kmh()))


def ban_scene(R, lv):
    rows = [(L("Je wilt de straat in, maar er staat het bord „verboden richting”.", "Tu veux entrer dans la rue, mais le signal « sens interdit » est placé."),
             L("Niet inrijden en een andere weg nemen", "Ne pas entrer et prendre un autre chemin")),
            (L("Na het bord „verboden in te halen” rijdt een trage bestelwagen voor je.", "Après le signal « interdiction de dépasser », une camionnette lente roule devant toi."),
             L("Achter de bestelwagen blijven", "Rester derrière la camionnette")),
            (L("Na het bord „verboden in te halen” rijdt een fietser voor je en de weg is vrij.", "Après le signal « interdiction de dépasser », un cycliste roule devant toi et la route est libre."),
             L("De fietser inhalen met voldoende zijafstand", "Dépasser le cycliste avec un écart suffisant")),
            (L("Op het kruispunt staat het bord „verboden links af te slaan”.", "Au carrefour se trouve le signal « interdiction de tourner à gauche »."),
             L("Niet links afslaan en ook niet keren", "Ne pas tourner à gauche ni faire demi-tour")),
            (L("Je mist een afslag en ziet het bord „verboden te keren”.", "Tu rates une sortie et vois le signal « interdiction de faire demi-tour »."),
             L("Doorrijden en verderop een andere weg nemen", "Continuer et prendre un autre chemin plus loin")),
            (L("Je ziet een blauw rond bord met een pijl rechtdoor.", "Tu vois un disque bleu avec une flèche tout droit."),
             L("Rechtdoor rijden", "Continuer tout droit")),
            (L("Je ziet een blauw rond bord met een fiets.", "Tu vois un disque bleu avec un vélo."),
             L("Niet met de auto op dat fietspad rijden", "Ne pas rouler en voiture sur cette piste cyclable"))]
    s, a = R.choice(rows)
    w = pick3(R, [x for _, x in rows] + [L("Toeteren en doorrijden", "Klaxonner et passer")], a)
    return item(s + L(" Wat is juist?", " Que faut-il faire ?"), a, w,
                L("Verbodsborden (rode rand) verbieden iets, gebodsborden (blauw) leggen iets op. %s.", "Les signaux d’interdiction (bord rouge) interdisent, les signaux d’obligation (bleus) imposent. %s.") % a)


# ================================================================ voorrang en aanwijzing / priorité et indication
VOR_QA = [
    ("Wat moet je doen bij het bord „stop”?", "Que dois-tu faire devant le signal « stop » ?",
     "Altijd stoppen aan de stopstreep en voorrang verlenen", "Toujours m’arrêter à la ligne d’arrêt et céder le passage",
     ["Alleen stoppen als er verkeer komt", "Vertragen tot 10 km/u", "Toeteren en doorrijden"], ["M’arrêter seulement s’il y a du trafic", "Ralentir à 10 km/h", "Klaxonner et passer"],
     "Bij een stopbord moet je altijd volledig stoppen, ook als de weg vrij lijkt.", "Au signal stop, il faut toujours s’arrêter complètement, même si la voie semble libre."),
    ("Wat moet je doen bij het bord „voorrang verlenen”?", "Que dois-tu faire devant le signal « cédez le passage » ?",
     "Vertragen en zo nodig stoppen om voorrang te verlenen", "Ralentir et s’arrêter si nécessaire pour céder le passage",
     ["Altijd volledig stoppen", "Doorrijden, je hebt voorrang", "Alleen voor trams stoppen"], ["Toujours m’arrêter complètement", "Passer, j’ai la priorité", "M’arrêter seulement pour les trams"],
     "Bij B1 stop je alleen als het nodig is. Je mag het andere verkeer niet hinderen.", "Au B1, on s’arrête seulement si nécessaire. On ne peut pas gêner les autres usagers."),
    ("Wat geldt op een kruispunt zonder borden, lichten of agent?", "Quelle règle vaut à un carrefour sans signal, feux ni agent ?",
     "Voorrang van rechts", "La priorité de droite", ["Voorrang van links", "De grootste weg gaat voor", "Wie het eerst komt"], ["La priorité de gauche", "La plus grande route a priorité", "Le premier arrivé passe"],
     "Zonder signalisatie heeft het verkeer van rechts voorrang.", "Sans signalisation, les usagers venant de droite ont la priorité."),
    ("Welk bord geeft aan dat je op een voorrangsweg rijdt?", "Quel signal indique que tu roules sur une route prioritaire ?",
     "Een geel vierkant op zijn punt met een witte rand", "Un carré jaune sur pointe avec un bord blanc",
     ["Een blauw rond bord", "Een rode achthoek", "Een driehoek met de punt naar beneden"], ["Un disque bleu", "Un octogone rouge", "Un triangle pointe en bas"],
     "Het bord B9 (gele ruit) betekent voorrangsweg. B11 (doorstreept) betekent einde voorrangsweg.", "Le signal B9 (losange jaune) signifie route prioritaire. B11 (barré) signifie fin."),
    ("Wat betekent het bord F1 met de naam van een gemeente?", "Que signifie le signal F1 avec le nom d’une commune ?",
     "Begin van de bebouwde kom, met de snelheidsregels van de bebouwde kom", "Début d’agglomération, avec les règles de vitesse de l’agglomération",
     ["Alleen de naam van de gemeente, zonder gevolg", "Begin van een autosnelweg", "Einde van een zone 30"], ["Seulement le nom de la commune, sans effet", "Début d’autoroute", "Fin de zone 30"],
     "Het bord F1 markeert het begin van de bebouwde kom: daar geldt in principe 50 km/u.", "Le signal F1 marque le début de l’agglomération : la vitesse y est en principe de 50 km/h."),
    ("Wat is de maximumsnelheid in een woonerf?", "Quelle est la vitesse maximale dans une zone résidentielle ?",
     "20 km/u", "20 km/h", ["30 km/u", "10 km/u", "50 km/u"], ["30 km/h", "10 km/h", "50 km/h"],
     "In een woonerf mag je hoogstens 20 km/u rijden. Voetgangers mogen de hele breedte van de weg gebruiken.", "Dans une zone résidentielle, on roule au maximum à 20 km/h. Les piétons peuvent utiliser toute la voie."),
    ("Mag je in een fietsstraat een fietser inhalen?", "Peux-tu dépasser un cycliste dans une rue cyclable ?",
     "Nee", "Non", ["Ja, met 1 meter afstand", "Ja, onder 30 km/u", "Alleen als hij aan de kant gaat"], ["Oui, avec 1 mètre d’écart", "Oui, sous 30 km/h", "Seulement s’il se met de côté"],
     "In een fietsstraat mogen auto’s fietsers niet inhalen en hoogstens 30 km/u rijden.", "Dans une rue cyclable, les voitures ne peuvent pas dépasser les cyclistes et roulent à 30 km/h au maximum."),
    ("Wat doe je als je een woonerf verlaat?", "Que fais-tu en quittant une zone résidentielle ?",
     "Voorrang verlenen aan het andere verkeer", "Céder le passage aux autres usagers", ["Voorrang nemen", "Toeteren", "Altijd stoppen voor een stopstreep"],
     ["Prendre la priorité", "Klaxonner", "Toujours m’arrêter à une ligne d’arrêt"],
     "Wie een woonerf verlaat, moet voorrang verlenen aan het andere verkeer.", "En quittant une zone résidentielle, il faut céder le passage aux autres usagers."),
    ("Wat is een blauwe zone?", "Qu’est-ce qu’une zone bleue ?",
     "Een zone waar je beperkt mag parkeren met een parkeerschijf", "Une zone où le stationnement est limité avec un disque",
     ["Een zone waar parkeren gratis en onbeperkt is", "Een zone voor bussen", "Een zone waar stilstaan verboden is"], ["Une zone où le stationnement est gratuit et illimité", "Une zone pour les bus", "Une zone où l’arrêt est interdit"],
     "In een blauwe zone leg je de parkeerschijf achter je voorruit en parkeer je hoogstens de toegelaten tijd, meestal 2 uur.",
     "En zone bleue, on place le disque derrière le pare-brise et on stationne au maximum la durée permise, souvent 2 heures."),
    ("Hoe stel je de parkeerschijf in?", "Comment règles-tu le disque de stationnement ?",
     "Op het streepje dat volgt op je aankomstuur", "Sur le trait qui suit l’heure d’arrivée",
     ["Op het uur van vertrek", "Op 12 uur", "Op het uur van aankomst min een half uur"], ["Sur l’heure de départ", "Sur midi", "Sur l’heure d’arrivée moins une demi-heure"],
     "Je zet de pijl op het streepje dat volgt op het ogenblik van aankomst. De streepjes staan om het half uur.",
     "On met la flèche sur le trait qui suit le moment d’arrivée. Les traits sont placés toutes les demi-heures."),
    ("Mag je op een autosnelweg rijden met een voertuig dat niet sneller kan dan 60 km/u?", "Peux-tu rouler sur autoroute avec un véhicule qui ne peut pas dépasser 60 km/h ?",
     "Nee", "Non", ["Ja, op de rechterstrook", "Ja, met de knipperlichten aan", "Ja, ’s nachts"], ["Oui, sur la bande de droite", "Oui, avec les feux de détresse", "Oui, la nuit"],
     "Op de autosnelweg zijn alleen motorvoertuigen toegelaten die minstens 70 km/u kunnen en mogen rijden.", "Sur autoroute, seuls les véhicules à moteur pouvant et pouvant légalement rouler à 70 km/h sont admis."),
    ("Wat betekent het bord B19?", "Que signifie le signal B19 ?",
     "Je moet tegenliggers in de versmalling eerst laten passeren", "Tu dois laisser passer d’abord ceux qui viennent en face dans le passage étroit",
     ["Je hebt voorrang op tegenliggers", "Eenrichtingsverkeer", "Einde van de voorrangsweg"], ["Tu as la priorité sur ceux d’en face", "Sens unique", "Fin de route prioritaire"],
     "B19 is een rond bord met een rode rand: voorrang verlenen aan tegenliggers. B21 is het blauwe vierkante bord: jij hebt voorrang.",
     "B19 est un disque à bord rouge : céder le passage à ceux d’en face. B21 est le panneau carré bleu : tu as la priorité."),
]
VOR_TF = [
    ("bij een stopbord moet je [altijd stoppen|alleen stoppen als er verkeer komt|vertragen tot 10 km/u|toeteren]", "au signal stop, il faut [toujours s’arrêter|s’arrêter seulement s’il y a du trafic|ralentir à 10 km/h|klaxonner]"),
    ("zonder borden heeft het verkeer van [rechts|links|de grootste weg|de snelste auto] voorrang", "sans signalisation, la priorité revient [aux usagers venant de droite|aux usagers venant de gauche|à la grande route|à la voiture la plus rapide]"),
    ("een voorrangsweg wordt aangeduid met een [gele ruit|rode achthoek|blauwe schijf|groene rechthoek]", "une route prioritaire est indiquée par un [losange jaune|octogone rouge|disque bleu|rectangle vert]"),
    ("in een woonerf rijd je hoogstens [20 km/u|30 km/u|10 km/u|50 km/u]", "dans une zone résidentielle, on roule au maximum à [20 km/h|30 km/h|10 km/h|50 km/h]"),
    ("in een fietsstraat mogen auto’s fietsers [niet inhalen|inhalen met 1 meter|inhalen onder 30 km/u|altijd inhalen]", "dans une rue cyclable, les voitures [ne peuvent pas dépasser|peuvent dépasser à 1 mètre|peuvent dépasser sous 30 km/h|peuvent toujours dépasser] les cyclistes"),
    ("in een fietsstraat geldt hoogstens [30 km/u|20 km/u|50 km/u|10 km/u]", "dans une rue cyclable, la vitesse maximale est de [30 km/h|20 km/h|50 km/h|10 km/h]"),
    ("wie een woonerf verlaat, moet [voorrang verlenen|voorrang nemen|toeteren|knipperlichten gebruiken]", "en quittant une zone résidentielle, il faut [céder le passage|prendre la priorité|klaxonner|mettre les feux de détresse]"),
    ("in een blauwe zone gebruik je een [parkeerschijf|parkeerticket van de automaat|gsm-app verplicht|sleutel]", "en zone bleue, on utilise [un disque de stationnement|un ticket d’horodateur|une appli obligatoire|un badge]"),
    ("de parkeerschijf zet je op het streepje dat [volgt op je aankomst|voor je aankomst ligt|bij je vertrek hoort|op 12 uur staat]",
     "le disque se règle sur le trait qui [suit l’arrivée|précède l’arrivée|correspond au départ|indique midi]"),
    ("op een autosnelweg mogen alleen voertuigen die minstens [70 km/u|50 km/u|90 km/u|30 km/u] kunnen rijden",
     "sur autoroute, seuls les véhicules pouvant rouler à au moins [70 km/h|50 km/h|90 km/h|30 km/h] sont admis"),
    ("het bord „voorrang verlenen” is een [driehoek met de punt naar beneden|achthoek|ruit|cirkel]", "le signal « cédez le passage » est un [triangle pointe en bas|octogone|losange|cercle]"),
]

WHO = [("Je staat aan een stopbord. De weg lijkt vrij.", "Tu es à un signal stop. La route semble libre.", "Volledig stoppen en dan pas vertrekken", "M’arrêter complètement et ensuite seulement repartir"),
       ("Je nadert een driehoek met de punt naar beneden; van links komt een auto.", "Tu approches d’un triangle pointe en bas ; une voiture vient de gauche.",
        "De auto van links voorrang verlenen", "Céder le passage à la voiture venant de gauche"),
       ("Je rijdt op een weg met een gele ruit. Van rechts komt een auto uit een zijstraat.", "Tu roules sur une route avec un losange jaune. Une voiture sort d’une rue à droite.",
        "Doorrijden, want ik heb voorrang, maar wel opletten", "Continuer, car j’ai la priorité, mais rester attentif"),
       ("Op een kruispunt zonder borden komt een fietser van rechts.", "À un carrefour sans signaux, un cycliste vient de droite.", "De fietser voorrang verlenen", "Céder le passage au cycliste"),
       ("Je rijdt uit een parkeerplaats de weg op.", "Tu sors d’un parking pour rejoindre la route.", "Voorrang verlenen aan het verkeer op de weg", "Céder le passage aux usagers de la route"),
       ("Je verlaat een woonerf en van links komt een auto.", "Tu quittes une zone résidentielle et une voiture vient de gauche.", "De auto voorrang verlenen", "Céder le passage à la voiture"),
       ("Op een kruispunt zonder borden komt een tram van links.", "À un carrefour sans signaux, un tram vient de gauche.", "De tram voorrang verlenen", "Céder le passage au tram"),
       ("In een versmalling staat het bord B19; er komt een auto tegemoet.", "Dans un passage étroit, le signal B19 est placé ; une voiture vient en face.",
        "Wachten tot de tegenligger voorbij is", "Attendre que la voiture d’en face soit passée")]


def who_first(R, lv):
    rows = pairs(WHO)
    s, a = R.choice(rows)
    w = pick3d(R, [x for _, x in rows] + [L("Toeteren zodat de anderen wachten", "Klaxonner pour que les autres attendent"), L("Snel doorrijden", "Passer vite")], a)
    return item(s + L(" Wat is juist?", " Que faut-il faire ?"), a, w,
                L("Stop: altijd stoppen. Voorrang verlenen: stoppen als het nodig is. Voorrangsweg: jij hebt voorrang. Zonder borden: voorrang van rechts, maar trams gaan altijd voor.",
                  "Stop : toujours s’arrêter. Cédez le passage : s’arrêter si nécessaire. Route prioritaire : tu as la priorité. Sans signaux : priorité de droite, mais le tram a toujours la priorité."))


def disc(R, lv):
    arr = R.choice(range(8 * 60 + 2, 17 * 60, 7))
    dur = R.choice([60, 90, 120, 180])
    setp = (arr // 30 + 1) * 30
    end = setp + dur
    if R.random() < 0.5:
        a = hm(setp)
        w = [hm(x) for x in dict.fromkeys([arr, setp - 30, setp + 30, arr - arr % 30]) if x != setp][:3]
        if len(w) < 3:
            return None
        return item(L("Je komt om %s aan in een blauwe zone. Op welk uur zet je de parkeerschijf?", "Tu arrives à %s dans une zone bleue. Sur quelle heure règles-tu le disque ?") % hm(arr),
                    a, w, L("De pijl komt op het streepje dat volgt op je aankomst: %s.", "La flèche se place sur le trait qui suit l’arrivée : %s.") % a)
    a = hm(end)
    w = [hm(x) for x in dict.fromkeys([arr + dur, end - 30, end + 30, setp + dur // 2]) if x != end][:3]
    if len(w) < 3:
        return None
    return item(L("Je komt om %s aan in een blauwe zone waar je %d minuten mag parkeren. Tot wanneer mag je blijven staan?",
                  "Tu arrives à %s dans une zone bleue où l’on peut stationner %d minutes. Jusqu’à quelle heure peux-tu rester ?") % (hm(arr), dur), a, w,
                L("Je zet de schijf op %s (het volgende streepje). %s + %d minuten = %s.", "Tu règles le disque sur %s (le trait suivant). %s + %d minutes = %s.") % (hm(setp), hm(setp), dur, a))


# ================================================================ lichten, politie, markeringen / feux, police, marquages
MARK_QA = [
    ("Mag je in België rechts afslaan bij rood licht als er geen groene pijl brandt?", "Peux-tu en Belgique tourner à droite au feu rouge sans flèche verte ?",
     "Nee", "Non", ["Ja, na even te stoppen", "Ja, altijd", "Alleen ’s nachts"], ["Oui, après un bref arrêt", "Oui, toujours", "Seulement la nuit"],
     "Bij rood moet je stoppen. Alleen een groene pijl geeft een richting vrij.", "Au rouge, il faut s’arrêter. Seule une flèche verte autorise une direction."),
    ("Wat doe je bij een vast oranje licht?", "Que fais-tu à un feu orange fixe ?",
     "Stoppen, tenzij je niet meer veilig kunt stoppen", "M’arrêter, sauf si je ne peux plus le faire en sécurité",
     ["Versnellen om nog door te rijden", "Altijd doorrijden", "Midden op het kruispunt stoppen"], ["Accélérer pour passer", "Toujours passer", "M’arrêter au milieu du carrefour"],
     "Oranje betekent stoppen, behalve als je al zo dichtbij bent dat je niet meer veilig kunt stoppen.", "L’orange signifie stop, sauf si tu es trop près pour t’arrêter en sécurité."),
    ("Wat betekent een knipperend oranje licht?", "Que signifie un feu orange clignotant ?",
     "Voorzichtig doorrijden; borden en gewone voorrangsregels gelden", "Passer prudemment ; les signaux et les règles de priorité habituelles s’appliquent",
     ["Stoppen en wachten op groen", "Je hebt altijd voorrang", "De weg is afgesloten"], ["S’arrêter et attendre le vert", "Tu as toujours la priorité", "La route est fermée"],
     "Bij een knipperend oranje licht gelden de verkeersborden en, als die er niet zijn, de voorrang van rechts.",
     "Avec un feu orange clignotant, les signaux s’appliquent et, à défaut, la priorité de droite."),
    ("Wat gaat voor: een agent of een verkeerslicht?", "Qu’est-ce qui prime : un agent ou un feu ?",
     "De agent", "L’agent", ["Het verkeerslicht", "Het verkeersbord", "Wie het eerst komt"], ["Le feu", "Le signal routier", "Le premier arrivé"],
     "De bevelen van een bevoegd persoon gaan voor op lichten, borden, markeringen en voorrangsregels.", "Les injonctions d’un agent priment sur les feux, signaux, marquages et règles de priorité."),
    ("Wat betekent een verticaal opgestoken arm van een agent?", "Que signifie le bras levé verticalement d’un agent ?",
     "Stoppen voor alle naderende weggebruikers", "Arrêt pour tous les usagers qui approchent", ["Doorrijden", "Vertragen", "Rechts afslaan"], ["Passer", "Ralentir", "Tourner à droite"],
     "Een opgestoken arm betekent stoppen, behalve voor wie al te dicht is om veilig te stoppen.", "Un bras levé signifie l’arrêt, sauf pour ceux qui sont trop près pour s’arrêter en sécurité."),
    ("Mag je een doorlopende witte streep overschrijden?", "Peux-tu franchir une ligne blanche continue ?",
     "Nee", "Non", ["Ja, om in te halen", "Ja, als er niemand komt", "Ja, buiten de bebouwde kom"], ["Oui, pour dépasser", "Oui, si personne ne vient", "Oui, hors agglomération"],
     "Een doorlopende witte streep mag je niet overschrijden. Overschrijden is een overtreding van de derde graad.",
     "Une ligne blanche continue ne peut pas être franchie. La franchir est une infraction du troisième degré."),
    ("Wat betekent een gele onderbroken streep langs de rand van de rijbaan?", "Que signifie une ligne jaune discontinue le long du bord de la chaussée ?",
     "Parkeren verboden", "Stationnement interdit", ["Stilstaan en parkeren verboden", "Fietspad", "Busstrook"], ["Arrêt et stationnement interdits", "Piste cyclable", "Bande bus"],
     "Een gele onderbroken streep: parkeren verboden. Een gele doorlopende streep: stilstaan en parkeren verboden.",
     "Ligne jaune discontinue : stationnement interdit. Ligne jaune continue : arrêt et stationnement interdits."),
    ("Wat betekent een gele doorlopende streep langs de rand van de rijbaan?", "Que signifie une ligne jaune continue le long du bord de la chaussée ?",
     "Stilstaan en parkeren verboden", "Arrêt et stationnement interdits", ["Alleen parkeren verboden", "Parkeren voor bewoners", "Snelheidsbeperking"],
     ["Seulement stationnement interdit", "Stationnement pour riverains", "Limitation de vitesse"],
     "Langs een gele doorlopende streep mag je niet stilstaan en niet parkeren.", "Le long d’une ligne jaune continue, on ne peut ni s’arrêter ni stationner."),
    ("Wat betekenen witte driehoeken (haaientanden) op de weg?", "Que signifient des triangles blancs (dents de requin) sur la route ?",
     "Voorrang verlenen", "Céder le passage", ["Stoppen verplicht", "Voorrangsweg", "Zebrapad"], ["Arrêt obligatoire", "Route prioritaire", "Passage pour piétons"],
     "Haaientanden geven aan waar je voorrang moet verlenen.", "Les dents de requin indiquent où il faut céder le passage."),
    ("Mag je rijden op een verdrijvingsvlak (witte schuine strepen)?", "Peux-tu rouler sur une zone d’évitement (stries blanches obliques) ?",
     "Nee", "Non", ["Ja, om in te halen", "Ja, om te parkeren", "Ja, als er file is"], ["Oui, pour dépasser", "Oui, pour stationner", "Oui, en cas de bouchon"],
     "Op een verdrijvingsvlak mag je niet rijden, stilstaan of parkeren.", "Sur une zone d’évitement, on ne peut ni rouler, ni s’arrêter, ni stationner."),
    ("Wat doe je bij groen licht als je rechts afslaat en voetgangers steken over?", "Que fais-tu au vert si tu tournes à droite et que des piétons traversent ?",
     "De voetgangers laten oversteken", "Laisser traverser les piétons", ["Doorrijden, want ik heb groen", "Toeteren", "Tussen hen door rijden"], ["Passer, car j’ai le vert", "Klaxonner", "Passer entre eux"],
     "Ook bij groen moet je bij het afslaan voetgangers en fietsers die rechtdoor gaan voorrang verlenen.", "Même au vert, en tournant, tu dois céder le passage aux piétons et cyclistes qui vont tout droit."),
    ("Mag je op een busstrook rijden met je auto?", "Peux-tu rouler sur une bande bus avec ta voiture ?",
     "Nee, alleen om af te slaan op de plaats waar dat mag", "Non, seulement pour tourner là où c’est permis",
     ["Ja, altijd", "Ja, als er file is", "Ja, ’s avonds"], ["Oui, toujours", "Oui, en cas de bouchon", "Oui, le soir"],
     "Een busstrook is voor bussen (en soms taxi’s en fietsers). Andere bestuurders mogen ze alleen kruisen om af te slaan.",
     "Une bande bus est réservée aux bus (et parfois aux taxis et cyclistes). Les autres conducteurs ne peuvent la traverser que pour tourner."),
]
MARK_TF = [
    ("in België volgt na groen het [oranje|rood en oranje samen|knipperend groen|rood] licht", "en Belgique, après le vert vient le feu [orange|rouge et orange ensemble|vert clignotant|rouge]"),
    ("bij een vast oranje licht moet je [stoppen als het veilig kan|versnellen|altijd doorrijden|toeteren]", "au feu orange fixe, il faut [s’arrêter si c’est sans danger|accélérer|toujours passer|klaxonner]"),
    ("bij een knipperend oranje licht gelden [de borden en de gewone voorrangsregels|geen regels|alleen de lichten|de regels van de autosnelweg]",
     "avec un feu orange clignotant, ce sont [les signaux et les règles de priorité habituelles|aucune règle|les feux seuls|les règles de l’autoroute] qui s’appliquent"),
    ("de bevelen van een agent gaan voor op [lichten en borden|niemand|alleen markeringen|alleen gevaarsborden]", "les injonctions d’un agent priment sur [les feux et les signaux|rien|les marquages seuls|les signaux de danger seuls]"),
    ("een doorlopende witte streep mag je [niet|altijd|’s nachts|buiten de kom] overschrijden", "une ligne blanche continue [ne peut jamais être franchie|peut toujours être franchie|peut être franchie la nuit|peut être franchie hors agglomération]"),
    ("een gele onderbroken streep langs de rand betekent [parkeren verboden|stilstaan verboden|fietspad|busstrook]", "une ligne jaune discontinue au bord signifie [stationnement interdit|arrêt interdit|piste cyclable|bande bus]"),
    ("een gele doorlopende streep langs de rand betekent [stilstaan en parkeren verboden|alleen parkeren verboden|laden en lossen|taxistandplaats]",
     "une ligne jaune continue au bord signifie [arrêt et stationnement interdits|stationnement interdit seulement|livraisons|station de taxis]"),
    ("haaientanden op de weg betekenen [voorrang verlenen|voorrangsweg|zebrapad|stopverbod]", "des dents de requin sur la route signifient [céder le passage|route prioritaire|passage pour piétons|arrêt interdit]"),
    ("op een verdrijvingsvlak mag je [niet rijden|rijden om in te halen|parkeren|stilstaan]", "sur une zone d’évitement, on ne peut [pas rouler|rouler que pour dépasser|que stationner|que s’arrêter]"),
    ("een opgestoken arm van een agent betekent [stoppen|doorrijden|vertragen|links afslaan]", "un bras levé d’un agent signifie [arrêt|passage|ralentir|tourner à gauche]"),
    ("ook bij groen moet je bij het afslaan [voetgangers laten oversteken|toeteren|versnellen|stoppen op het zebrapad]", "même au vert, en tournant, il faut [laisser traverser les piétons|klaxonner|accélérer|s’arrêter sur le passage]"),
]

POL = [("Een agent steekt een arm verticaal op.", "Un agent lève un bras verticalement.", "Stoppen", "M’arrêter"),
       ("Een agent staat met zijn zijkant naar je toe en strekt beide armen horizontaal.", "Un agent se tient de profil et tend les deux bras horizontalement.",
        "Doorrijden in de richting van de armen", "Passer dans le sens des bras"),
       ("Een agent staat met zijn borst naar je toe en strekt de armen horizontaal.", "Un agent te fait face et tend les bras horizontalement.", "Stoppen", "M’arrêter"),
       ("Het licht is groen, maar een agent geeft een stopteken.", "Le feu est vert, mais un agent fait signe de s’arrêter.", "Stoppen, want de agent gaat voor", "M’arrêter, car l’agent prime"),
       ("Het licht is rood, maar een agent wenkt je door.", "Le feu est rouge, mais un agent te fait signe de passer.", "Voorzichtig doorrijden, want de agent gaat voor", "Passer prudemment, car l’agent prime"),
       ("Een agent zwaait een rood licht heen en weer naar jou.", "Un agent agite une lumière rouge vers toi.", "Stoppen", "M’arrêter")]


def police(R, lv):
    rows = pairs(POL)
    s, a = R.choice(rows)
    w = pick3d(R, [x for _, x in rows] + [L("Toeteren en wachten", "Klaxonner et attendre"), L("Knipperlichten aanzetten", "Mettre les feux de détresse")], a, 1)
    return item(s + L(" Wat doe je?", " Que fais-tu ?"), a, w,
                L("De bevelen van de agent gaan voor op lichten en borden. Arm omhoog: stoppen. Zijkant naar je toe: doorrijden. Borst of rug naar je toe: stoppen.",
                  "Les injonctions de l’agent priment sur les feux et les signaux. Bras levé : arrêt. Agent de profil : passage. Agent de face ou de dos : arrêt."))


AMP = [("Het licht wordt oranje. Je bent 5 meter voor de stopstreep en rijdt 50 km/u.", "Le feu passe à l’orange. Tu es à 5 mètres de la ligne d’arrêt et tu roules à 50 km/h.",
        "Doorrijden, want veilig stoppen kan niet meer", "Passer, car je ne peux plus m’arrêter en sécurité"),
       ("Het licht wordt oranje. Je bent nog 60 meter van de stopstreep.", "Le feu passe à l’orange. Tu es encore à 60 mètres de la ligne d’arrêt.",
        "Stoppen voor de stopstreep", "M’arrêter avant la ligne d’arrêt"),
       ("Het licht knippert oranje. Aan jouw kant staat een stopbord.", "Le feu clignote à l’orange. De ton côté se trouve un signal stop.",
        "Stoppen en voorrang verlenen", "M’arrêter et céder le passage"),
       ("Het verkeerslicht werkt niet. Er staan geen borden.", "Le feu ne fonctionne pas. Il n’y a pas de signaux.",
        "Voorrang van rechts toepassen", "Appliquer la priorité de droite"),
       ("Het licht is rood, er brandt een groene pijl naar rechts.", "Le feu est rouge et une flèche verte vers la droite est allumée.",
        "Rechts afslaan en voorrang verlenen aan voetgangers en fietsers", "Tourner à droite en cédant le passage aux piétons et cyclistes"),
       ("Het licht is groen, maar achter het kruispunt staat een file.", "Le feu est vert, mais il y a un bouchon après le carrefour.",
        "Voor het kruispunt wachten tot er plaats is", "Attendre avant le carrefour qu’il y ait de la place")]


def ampel(R, lv):
    rows = pairs(AMP)
    s, a = R.choice(rows)
    w = pick3d(R, [x for _, x in rows] + [L("Versnellen om nog door te rijden", "Accélérer pour passer"), L("Midden op het kruispunt stoppen", "M’arrêter au milieu du carrefour")], a)
    return item(s + L(" Wat is juist?", " Que faut-il faire ?"), a, w,
                L("Oranje: stoppen als het veilig kan. Knipperend oranje: borden en voorrang van rechts. Je mag een kruispunt niet oprijden als je er niet af kunt.",
                  "Orange : s’arrêter si c’est possible en sécurité. Orange clignotant : signaux et priorité de droite. On ne s’engage pas dans un carrefour si on ne peut pas en sortir."))


MARKS = [("een gele onderbroken streep langs de rand", "une ligne jaune discontinue le long du bord", "Parkeren verboden", "Stationnement interdit"),
         ("een gele doorlopende streep langs de rand", "une ligne jaune continue le long du bord", "Stilstaan en parkeren verboden", "Arrêt et stationnement interdits"),
         ("witte driehoeken dwars over je rijstrook", "des triangles blancs en travers de ta bande", "Voorrang verlenen", "Céder le passage"),
         ("witte schuine strepen in een omlijnd vlak", "des stries blanches obliques dans une zone encadrée", "Verdrijvingsvlak, niet oprijden", "Zone d’évitement, ne pas y rouler"),
         ("een brede witte streep dwars voor het licht", "une large ligne blanche en travers avant le feu", "Stopstreep", "Ligne d’arrêt"),
         ("brede witte strepen evenwijdig met de rijbaan", "de larges bandes blanches parallèles à la chaussée", "Oversteekplaats voor voetgangers", "Passage pour piétons"),
         ("oranje of gele strepen bij werken", "des lignes orange ou jaunes lors de travaux", "Tijdelijke markering die voorgaat op de witte", "Marquage temporaire qui prime sur le blanc")]


def mark(R, lv):
    rows = pairs(MARKS)
    s, a = R.choice(rows)
    w = pick3(R, [x for _, x in rows], a)
    return item(L("Op de weg zie je %s. Wat betekent dat?", "Sur la route, tu vois %s. Que cela signifie-t-il ?") % s, a, w, "%s : %s." % (cap(s), a) if S.LANG[0] == "fr" else "%s: %s." % (cap(s), a))


def amber_calc(R, lv):
    v = R.choice([30, 40, 50, 60, 70])
    d = R.choice([6, 8, 10, 12, 15, 18, 20, 25, 30, 35, 40, 45, 50, 60])
    reac = v / 10 * 3
    brem = (v / 10) ** 2 / 2
    tot = reac + brem
    ok = tot <= d
    A1 = L("Stoppen, want de stopafstand is kort genoeg", "M’arrêter, car la distance d’arrêt suffit")
    A2 = L("Doorrijden, want veilig stoppen lukt niet meer", "Passer, car je ne peux plus m’arrêter en sécurité")
    a = A1 if ok else A2
    w = [x for x in [A1, A2, L("Versnellen zodat ik er voor rood door ben", "Accélérer pour passer avant le rouge"), L("Midden op het kruispunt stoppen", "M’arrêter au milieu du carrefour")] if x != a]
    return item(L("Het licht wordt oranje. Je rijdt %d km/u en bent nog %d meter van de stopstreep. Je stopafstand is ongeveer de reactieafstand (km/u ÷ 10 × 3) "
                  "plus de remafstand ((km/u ÷ 10)² ÷ 2). Wat doe je?",
                  "Le feu passe à l’orange. Tu roules à %d km/h et tu es à %d mètres de la ligne d’arrêt. Ta distance d’arrêt vaut environ la distance de réaction (km/h ÷ 10 × 3) "
                  "plus la distance de freinage ((km/h ÷ 10)² ÷ 2). Que fais-tu ?") % (v, d), a, w,
                L("%s m + %s m = %s m. %s", "%s m + %s m = %s m. %s") % (num(reac), num(brem), num(tot),
                  L("Dat is hoogstens %d m: je kunt veilig stoppen." % d, "C’est au plus %d m : tu peux t’arrêter en sécurité." % d) if ok
                  else L("Dat is meer dan %d m: veilig stoppen kan niet." % d, "C’est plus que %d m : tu ne peux pas t’arrêter en sécurité." % d)))


# lichtsituaties: (licht nl, fr, richting nl, fr, mag?)
LSTATE = [("rood", "rouge", 0), ("oranje", "orange", 1), ("groen", "vert", 2), ("knipperend oranje", "orange clignotant", 3)]
LDIR = [("rechtdoor rijden", "continuer tout droit"), ("rechts afslaan", "tourner à droite"), ("links afslaan", "tourner à gauche")]
LEXTRA = [("", "", 0), ("Er steken voetgangers over in de straat waar je in rijdt.", "Des piétons traversent la rue dans laquelle tu t’engages.", 1),
          ("Rechts van je rijdt een fietser rechtdoor.", "À ta droite, un cycliste continue tout droit.", 2),
          ("Er komt een tegenligger die rechtdoor rijdt.", "Une voiture en face continue tout droit.", 3),
          ("Er brandt ook een groene pijl naar rechts.", "Une flèche verte vers la droite est aussi allumée.", 4),
          ("Achter het kruispunt staat een file.", "Il y a un bouchon après le carrefour.", 5)]


def light_scene(R, lv):
    st, di, ex = R.choice(LSTATE), R.randrange(3), R.choice(LEXTRA)
    k = st[2]
    if k == 0:
        if ex[2] == 4 and di == 1:
            a = L("Rechts afslaan en voetgangers en fietsers voorrang verlenen", "Tourner à droite en cédant le passage aux piétons et cyclistes")
        else:
            a = L("Stoppen voor de stopstreep en wachten", "M’arrêter avant la ligne d’arrêt et attendre")
    elif k == 1:
        a = L("Stoppen, tenzij ik niet meer veilig kan stoppen", "M’arrêter, sauf si je ne peux plus le faire en sécurité")
    elif ex[2] == 5:
        a = L("Voor het kruispunt wachten tot ik er af kan", "Attendre avant le carrefour jusqu’à pouvoir le dégager")
    elif k == 2:
        if ex[2] == 1 and di != 0:
            a = L("Afslaan, maar eerst de voetgangers laten oversteken", "Tourner, mais laisser d’abord traverser les piétons")
        elif ex[2] == 2 and di == 1:
            a = L("De fietser eerst rechtdoor laten rijden en dan afslaan", "Laisser d’abord passer le cycliste, puis tourner")
        elif ex[2] == 3 and di == 2:
            a = L("De tegenligger eerst laten passeren en dan links afslaan", "Laisser passer la voiture d’en face, puis tourner à gauche")
        else:
            a = L("Doorrijden als de weg vrij is", "Passer si la voie est libre")
    else:
        a = L("Voorzichtig rijden en de borden of de voorrang van rechts volgen", "Passer prudemment en suivant les signaux ou la priorité de droite")
    pool = [L("Stoppen voor de stopstreep en wachten", "M’arrêter avant la ligne d’arrêt et attendre"), L("Doorrijden als de weg vrij is", "Passer si la voie est libre"),
            L("Versnellen om het kruispunt snel te verlaten", "Accélérer pour quitter vite le carrefour"),
            L("Stoppen, tenzij ik niet meer veilig kan stoppen", "M’arrêter, sauf si je ne peux plus le faire en sécurité"),
            L("Toeteren zodat de anderen wachten", "Klaxonner pour que les autres attendent"),
            L("Voorzichtig rijden en de borden of de voorrang van rechts volgen", "Passer prudemment en suivant les signaux ou la priorité de droite"),
            L("Afslaan, want ik heb groen en dus voorrang", "Tourner, car j’ai le vert et donc la priorité")]
    w = pick3(R, pool, a)
    q = L("Het licht is %s en je wilt %s. %s Wat doe je?", "Le feu est %s et tu veux %s. %s Que fais-tu ?") % (L(st[0], st[1]), L(*LDIR[di]), L(ex[0], ex[1]))
    return item(q.replace("  ", " "), a, w,
                L("Rood: stoppen (rechts afslaan alleen met groene pijl). Oranje: stoppen als het veilig kan. Groen: doorrijden, maar wie afslaat laat voetgangers, "
                  "rechtdoorgaande fietsers en tegenliggers voorgaan. Rij nooit een kruispunt op als je er niet af kunt.",
                  "Rouge : arrêt (tourner à droite seulement avec une flèche verte). Orange : arrêt si c’est possible. Vert : passage, mais en tournant on laisse passer "
                  "les piétons, les cyclistes qui vont tout droit et les véhicules d’en face. Ne t’engage jamais dans un carrefour si tu ne peux pas en sortir."))


MK = [("een gele onderbroken streep langs de rand", "une ligne jaune discontinue le long du bord", (0, 1, None)),
      ("een gele doorlopende streep langs de rand", "une ligne jaune continue le long du bord", (0, 0, None)),
      ("een witte doorlopende streep in het midden", "une ligne blanche continue au milieu", (None, None, 0)),
      ("een witte onderbroken streep in het midden", "une ligne blanche discontinue au milieu", (None, None, 1)),
      ("een verdrijvingsvlak met witte schuine strepen", "une zone d’évitement à stries blanches obliques", (0, 0, 0)),
      ("een zebrapad", "un passage pour piétons", (0, 0, None)),
      ("een parkeervak afgebakend met witte strepen", "un emplacement délimité par des lignes blanches", (1, 1, None))]
ACT = [("er parkeren", "y stationner"), ("er even stilstaan om iemand te laten uitstappen", "m’y arrêter un instant pour déposer quelqu’un"),
       ("erover rijden om in te halen", "passer dessus pour dépasser")]


def mark_action(R, lv):
    s1, s2, rule = R.choice(MK)
    ai = R.choice([i for i in range(3) if rule[i] is not None])
    ok = rule[ai]
    act = L(*ACT[ai])
    if ai < 2 and s1.startswith("een witte"):
        return None
    YES = L("Ja, dat mag", "Oui, c’est permis")
    NO = L("Nee, dat mag niet", "Non, c’est interdit")
    a = YES if ok else NO
    w = [NO if ok else YES, L("Alleen met de knipperlichten aan", "Seulement avec les feux de détresse"), L("Alleen ’s nachts", "Seulement la nuit"),
         L("Alleen als ik binnen 1 minuut vertrek", "Seulement si je repars dans la minute")]
    R.shuffle(w)
    return item(L("Op de weg is %s. Je wilt %s. Mag dat?", "Sur la route, il y a %s. Tu veux %s. Est-ce permis ?") % (L(s1, s2), act), a, w[:3],
                L("Gele onderbroken streep: parkeren verboden, stilstaan mag. Gele doorlopende streep en zebrapad: stilstaan en parkeren verboden. "
                  "Een doorlopende witte streep en een verdrijvingsvlak mag je niet overschrijden; een onderbroken witte streep wel, als het veilig is.",
                  "Ligne jaune discontinue : stationnement interdit, arrêt permis. Ligne jaune continue et passage pour piétons : arrêt et stationnement interdits. "
                  "On ne franchit ni une ligne blanche continue ni une zone d’évitement ; une ligne blanche discontinue oui, si c’est sans danger."))


def units(cc):
    S.set_lang(cc)
    U_ = lambda *a, **k: U(cc, *a, **k)
    G, W = GEN, WX
    return [
        U_(L("gevaarsborden", "signaux-de-danger"), 1,
           L("Gevaarsborden: vorm, afstand en juist gedrag", "Signaux de danger : forme, distance et bon comportement"), L("Gevaarsborden", "Signaux de danger"),
           L("Theorie-examen rijbewijs B België: gevaarsborden, afstand 150 m, onderborden, overwegen, wild en werken. 1000 oefenvragen met antwoorden.",
             "Examen théorique permis B Belgique : signaux de danger, distance de 150 m, panneaux additionnels, passages à niveau, gibier et travaux. 1000 questions corrigées."),
           L("Driehoek met rode rand: let op, gevaar", "Triangle à bord rouge : attention, danger"),
           L("Gevaarsborden herkennen, afstand tot het gevaar, onderborden, overwegen, wild en werken.", "Reconnaître les signaux de danger, distance du danger, panneaux additionnels, passages à niveau, gibier et travaux."),
           L("Gevaarsborden (reeks A) van de wegcode", "Signaux de danger (série A) du Code de la route"),
           [L("Gevaarsborden zijn <b>driehoeken met een rode rand</b>. Ze vragen extra aandacht en een aangepaste snelheid, niet stoppen.",
              "Les signaux de danger sont des <b>triangles à bord rouge</b>. Ils demandent plus d’attention et une vitesse adaptée, pas l’arrêt."),
            L("Buiten de bebouwde kom staan ze ongeveer <b>150 m</b> voor het gevaar. Een onderbord kan de afstand of de lengte aangeven.",
              "Hors agglomération, ils sont placés à environ <b>150 m</b> du danger. Un panneau additionnel peut indiquer la distance ou la longueur."),
            L("Aan een <b>overweg</b> heeft de trein altijd voorrang. Rode knipperlichten: stoppen.", "À un <b>passage à niveau</b>, le train a toujours la priorité. Feux rouges clignotants : stop.")],
           [(L("Je rijdt 90 km/u en ziet een gevaarsbord met „150 m”. Hoeveel seconden tot het gevaar?", "Tu roules à 90 km/h et vois un signal de danger avec « 150 m ». Combien de secondes avant le danger ?"),
             [L("90 km/u = 25 m per seconde", "90 km/h = 25 m par seconde"), "150 ÷ 25 = 6"], L("Ongeveer 6 seconden", "Environ 6 secondes"))],
           [L("Bij elk gevaarsbord volledig remmen.", "Freiner à fond devant chaque signal de danger."), L("Wild met grootlicht verblinden.", "Éblouir le gibier avec les feux de route."),
            L("Bij werken de witte markeringen volgen in plaats van de gele.", "Suivre les marquages blancs au lieu des jaunes lors de travaux.")],
           [(L("Moet ik bij een gevaarsbord stoppen?", "Dois-je m’arrêter devant un signal de danger ?"),
             L("Nee. Een gevaarsbord vraagt extra aandacht en zo nodig een lagere snelheid.", "Non. Un signal de danger demande plus d’attention et, si nécessaire, une vitesse plus basse.")),
            (L("Wanneer mag ik een overweg oversteken?", "Quand puis-je traverser un passage à niveau ?"),
             L("Als de rode lichten niet knipperen en de slagbomen open zijn. Een wit knipperlicht betekent dat er geen trein komt.", "Quand les feux rouges ne clignotent pas et que les barrières sont ouvertes. Un feu blanc clignotant signifie qu’aucun train n’arrive."))],
           dict(qa=qa(GEF_QA), tf=tf(GEF_TF), topic=L("gevaarsborden", "les signaux de danger")),
           [(14, ctx(Q.meaning(A), G)), (10, ctx(Q.action(A), G)), (8, ctx(Q.name(A), G)), (12, Q.pick(A, ALL)), (8, Q.odd_kind(A, ALL)),
            (6, Q.pair(A)), (12, ctx(hazard, W)), (12, haz_time), (12, ctx(gamecross, W)), (4, Q.shape)]),
        U_(L("verbodsborden-en-snelheid", "interdictions-et-vitesse"), 2,
           L("Verbods- en gebodsborden en maximumsnelheden", "Signaux d’interdiction, d’obligation et vitesses maximales"), L("Verboden en snelheid", "Interdictions et vitesse"),
           L("Theorie-examen rijbewijs B België: verbodsborden, gebodsborden, 50/70/90/120 km/u, zone 30, woonerf, inhaalverbod. 1000 oefenvragen.",
             "Examen théorique permis B Belgique : signaux d’interdiction et d’obligation, 50/70/90/120 km/h, zone 30, zone résidentielle, interdiction de dépasser. 1000 questions."),
           L("50 – 70 / 90 – 120 km/u", "50 – 70 / 90 – 120 km/h"),
           L("Verbodsborden en gebodsborden, snelheden per gewest, inhaalverbod en waarom snelheid op het examen een zware fout is.",
             "Signaux d’interdiction et d’obligation, vitesses selon la Région, interdiction de dépasser et pourquoi la vitesse est une faute grave à l’examen."),
           L("Verbodsborden (reeks C), gebodsborden (reeks D) en maximumsnelheden van de wegcode", "Signaux d’interdiction (série C), d’obligation (série D) et vitesses maximales du Code de la route"),
           [L("<b>Rode rand</b>: iets is verboden. <b>Blauwe schijf</b>: iets is verplicht.", "<b>Bord rouge</b> : quelque chose est interdit. <b>Disque bleu</b> : quelque chose est obligatoire."),
            L("Bebouwde kom <b>50 km/u</b> (Brussel meestal 30), buiten de kom <b>70 km/u in Vlaanderen</b> en <b>90 km/u in Wallonië en Brussel</b>, autosnelweg <b>120 km/u</b>.",
              "En agglomération <b>50 km/h</b> (Bruxelles surtout 30), hors agglomération <b>70 km/h en Flandre</b> et <b>90 km/h en Wallonie et à Bruxelles</b>, autoroute <b>120 km/h</b>."),
            L("Op het examen is elke fout over snelheid een <b>zware fout (5 punten)</b>.", "À l’examen, chaque erreur sur la vitesse est une <b>faute grave (5 points)</b>.")],
           [(L("Je rijdt 68 km/u voorbij een bord „50”. Hoeveel ben je te snel?", "Tu passes un panneau « 50 » à 68 km/h. De combien dépasses-tu ?"),
             ["68 − 50 = 18"], L("18 km/u te snel", "18 km/h de trop"))],
           [L("Denken dat in heel België buiten de kom 90 km/u geldt.", "Croire que 90 km/h vaut partout en Belgique hors agglomération."),
            L("Bij een inhaalverbod ook geen fietser inhalen.", "Ne pas dépasser un cycliste malgré un écart suffisant, à cause du C35."),
            L("Een snelheidsbord voorbij het volgende kruispunt laten gelden.", "Appliquer une limitation au-delà du carrefour suivant.")],
           [(L("Welke snelheid geldt buiten de bebouwde kom?", "Quelle vitesse vaut hors agglomération ?"),
             L("In Vlaanderen 70 km/u, in Wallonië en Brussel 90 km/u, tenzij borden iets anders zeggen.", "70 km/h en Flandre, 90 km/h en Wallonie et à Bruxelles, sauf signal contraire.")),
            (L("Waarom kost een snelheidsvraag 5 punten?", "Pourquoi une question de vitesse coûte-t-elle 5 points ?"),
             L("Snelheid hoort bij de zware fouten van het examen, omdat te snel rijden een van de grootste oorzaken van ongevallen is.",
               "La vitesse fait partie des fautes graves de l’examen, parce que la vitesse excessive est une des premières causes d’accidents."))],
           dict(qa=qa(VER_QA), tf=tf(VER_TF), topic=L("verbodsborden en snelheden", "les interdictions et les vitesses")),
           [(12, ctx(Q.meaning(C + D), G)), (10, ctx(Q.action(C + D), G)), (6, Q.name(C + D)), (10, Q.pick(C + D, ALL)), (6, Q.odd_kind(C + D, ALL)),
            (18, ctx(speed_scene, G)), (12, ctx(general, G)), (14, ctx(ban_scene, G))]),
        U_(L("voorrang-en-aanwijzingsborden", "priorite-et-indication"), 3,
           L("Voorrangsborden, aanwijzingsborden, woonerf en blauwe zone", "Priorité, signaux d’indication, zone résidentielle et zone bleue"),
           L("Voorrang en aanwijzing", "Priorité et indication"),
           L("Theorie-examen rijbewijs B België: stop, voorrang verlenen, voorrangsweg, voorrang van rechts, woonerf 20 km/u, fietsstraat, autosnelweg, blauwe zone. 1000 vragen.",
             "Examen théorique permis B Belgique : stop, cédez le passage, route prioritaire, priorité de droite, zone résidentielle 20 km/h, rue cyclable, autoroute, zone bleue. 1000 questions."),
           L("Stop betekent altijd stoppen", "Stop veut dire toujours s’arrêter"),
           L("Voorrangsborden, voorrang van rechts, woonerf, fietsstraat, autosnelweg en de parkeerschijf in de blauwe zone.",
             "Signaux de priorité, priorité de droite, zone résidentielle, rue cyclable, autoroute et disque en zone bleue."),
           L("Voorrangsborden (reeks B) en aanwijzingsborden (reeks F) van de wegcode", "Signaux de priorité (série B) et d’indication (série F) du Code de la route"),
           [L("Bij <b>stop</b> stop je altijd, bij <b>voorrang verlenen</b> alleen als het nodig is. Op een <b>voorrangsweg</b> (gele ruit) heb je voorrang.",
              "Au <b>stop</b>, on s’arrête toujours ; au <b>cédez le passage</b>, seulement si nécessaire. Sur une <b>route prioritaire</b> (losange jaune), tu as la priorité."),
            L("Zonder borden: <b>voorrang van rechts</b>. Woonerf: <b>20 km/u</b>. Fietsstraat: <b>30 km/u</b> en fietsers niet inhalen.",
              "Sans signaux : <b>priorité de droite</b>. Zone résidentielle : <b>20 km/h</b>. Rue cyclable : <b>30 km/h</b> et pas de dépassement des cyclistes."),
            L("In de <b>blauwe zone</b> zet je de parkeerschijf op het streepje na je aankomst.", "En <b>zone bleue</b>, tu règles le disque sur le trait qui suit ton arrivée.")],
           [(L("Je komt om 9.10 uur aan in een blauwe zone van 2 uur. Tot wanneer mag je blijven?", "Tu arrives à 9 h 10 dans une zone bleue de 2 heures. Jusqu’à quand peux-tu rester ?"),
             [L("Schijf op 9.30 uur", "Disque sur 9 h 30"), L("9.30 uur + 2 uur", "9 h 30 + 2 heures")], L("Tot 11.30 uur", "Jusqu’à 11 h 30"))],
           [L("Bij een stopbord alleen langzaam doorrollen.", "Au stop, seulement rouler au pas."), L("Een fietser inhalen in een fietsstraat.", "Dépasser un cycliste dans une rue cyclable."),
            L("De parkeerschijf op het exacte aankomstuur zetten.", "Régler le disque sur l’heure exacte d’arrivée.")],
           [(L("Geldt voorrang van rechts ook voor fietsers?", "La priorité de droite vaut-elle aussi pour les cyclistes ?"),
             L("Ja. Ook een fietser van rechts heeft op een kruispunt zonder borden voorrang.", "Oui. Un cycliste venant de droite a aussi la priorité à un carrefour sans signaux.")),
            (L("Hoelang mag ik in een blauwe zone parkeren?", "Combien de temps puis-je stationner en zone bleue ?"),
             L("Zo lang als het onderbord aangeeft, meestal 2 uur.", "Aussi longtemps que l’indique le panneau, le plus souvent 2 heures."))],
           dict(qa=qa(VOR_QA), tf=tf(VOR_TF), topic=L("voorrangs- en aanwijzingsborden", "les signaux de priorité et d’indication")),
           [(10, ctx(Q.meaning(B + E + F), G)), (8, ctx(Q.action(B + E + F), G)), (6, Q.name(B + E + F)), (8, Q.pick(B + E + F, ALL)),
            (5, Q.odd_kind(B + E + F, ALL)), (5, Q.pair(B + F)), (6, Q.group_of(ALL)), (14, ctx(who_first, G)), (12, disc), (5, Q.shape)]),
        U_(L("lichten-politie-en-wegmarkeringen", "feux-police-et-marquages"), 4,
           L("Verkeerslichten, bevelen van de politie en wegmarkeringen", "Feux, injonctions de la police et marquages routiers"),
           L("Lichten en markeringen", "Feux et marquages"),
           L("Theorie-examen rijbewijs B België: groen, oranje, rood, knipperend oranje, groene pijl, armgebaren van de agent, witte en gele strepen, haaientanden. 1000 vragen.",
             "Examen théorique permis B Belgique : vert, orange, rouge, orange clignotant, flèche verte, gestes de l’agent, lignes blanches et jaunes, dents de requin. 1000 questions."),
           L("De agent gaat voor op het licht", "L’agent prime sur le feu"),
           L("Lichten, knipperend oranje, groene pijl, armgebaren van de agent, witte en gele strepen en haaientanden.",
             "Feux, orange clignotant, flèche verte, gestes de l’agent, lignes blanches et jaunes et dents de requin."),
           L("Verkeerslichten, bevelen van bevoegde personen en wegmarkeringen van de wegcode", "Feux de signalisation, injonctions des agents et marquages routiers du Code de la route"),
           [L("De volgorde is <b>groen, oranje, rood</b>. Bij oranje stop je als het veilig kan. Rechts afslaan bij rood mag alleen met een <b>groene pijl</b>.",
              "L’ordre est <b>vert, orange, rouge</b>. À l’orange, on s’arrête si c’est possible. Tourner à droite au rouge n’est permis qu’avec une <b>flèche verte</b>."),
            L("De <b>agent</b> gaat voor op lichten, borden en markeringen. Knipperend oranje: borden en voorrang van rechts.",
              "L’<b>agent</b> prime sur les feux, signaux et marquages. Orange clignotant : signaux et priorité de droite."),
            L("<b>Gele onderbroken streep</b>: parkeren verboden. <b>Gele doorlopende streep</b>: stilstaan en parkeren verboden.",
              "<b>Ligne jaune discontinue</b> : stationnement interdit. <b>Ligne jaune continue</b> : arrêt et stationnement interdits.")],
           [(L("Het licht is groen, een agent steekt zijn arm op. Wat geldt?", "Le feu est vert, un agent lève le bras. Que faut-il faire ?"),
             [L("De agent gaat voor", "L’agent prime"), L("Arm omhoog = stoppen", "Bras levé = arrêt")], L("Stoppen", "S’arrêter"))],
           [L("Bij rood zonder pijl rechts afslaan.", "Tourner à droite au rouge sans flèche."), L("Bij oranje versnellen.", "Accélérer à l’orange."),
            L("Een doorlopende witte streep overschrijden om in te halen.", "Franchir une ligne blanche continue pour dépasser.")],
           [(L("Mag ik bij oranje nog doorrijden?", "Puis-je encore passer à l’orange ?"),
             L("Alleen als je niet meer veilig kunt stoppen voor de stopstreep.", "Seulement si tu ne peux plus t’arrêter en sécurité avant la ligne d’arrêt.")),
            (L("Wat als het verkeerslicht niet werkt?", "Et si le feu ne fonctionne pas ?"),
             L("Dan gelden de verkeersborden en, zonder borden, de voorrang van rechts.", "Alors les signaux s’appliquent et, sans signaux, la priorité de droite."))],
           dict(qa=qa(MARK_QA), tf=tf(MARK_TF), topic=L("lichten en markeringen", "les feux et les marquages")),
           [(12, ctx(Q.lights, G)), (6, ctx(Q.sequence, G)), (16, ctx(Q.centre, G)), (12, ctx(police, G)), (12, ctx(ampel, W)), (10, ctx(mark, G)), (16, amber_calc), (30, ctx(light_scene, G)), (20, ctx(mark_action, G))]),
    ]
