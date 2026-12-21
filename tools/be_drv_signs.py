# -*- coding: utf-8 -*-
"""
Verkeersborden / panneaux pour le theorie-examen / l’examen théorique du permis B en Belgique (drv.py be-vl, be-fr).
Tweetalig: L(nl, fr) kiest de taal die set_lang() heeft ingesteld. Groepen volgens de wegcode (KB 1 december 1975):
A gevaarsborden, B voorrangsborden, C verbodsborden, D gebodsborden, E stilstaan en parkeren, F aanwijzingsborden.
  SIGNS[key]: group, code, name, meaning, action (elk een paar (nl, fr)).  nm(k), mean(k), act(k), sign(k), one(k), board([keys]).
"""
import uk_drv_signs as UK
import de_drv_signs as DE
import nl_drv_signs as NL
from us_dmv_signs import T, rect, circ, path, light

RED, BLU, GRN, BLK, WHT, YEL = UK.RED, UK.BLU, UK.GRN, UK.BLK, UK.WHT, UK.YEL
GRY = "#555"
SIGNS = {}
LANG = ["nl"]


def set_lang(cc):
    LANG[0] = "fr" if cc in ("be-fr", "fr") else "nl"


def L(nl, fr):
    return fr if LANG[0] == "fr" else nl


def S(key, group, code, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, code=code, name=name, meaning=meaning, action=action, draw=draw)


def nm(k):
    return L(*SIGNS[k]["name"])


def mean(k):
    return L(*SIGNS[k]["meaning"])


def act(k):
    return L(*SIGNS[k]["action"])


def uk(k):
    return UK.SIGNS[k]["draw"]


def de(k):
    return DE.SIGNS[k]["draw"]


def nl(k):
    return NL.SIGNS[k]["draw"]


def town(end=False):
    g = rect(2, 24, 96, 52, WHT, BLK, 2.5, 3) + T(50, 57, L("Lier", "Wavre"), 18, BLK)
    if end:
        g += path("M8 70L92 30", RED, 6)
    return g


def zone30(end=False):
    g = DE.SIGNS["zone-30"]["draw"]()
    if end:
        g += path("M10 84L90 16", "#333", 4)
    return g


def woonerf(end=False):
    g = DE.calm()
    if end:
        g += path("M10 84L90 16", RED, 6)
    return g


def bike_street():
    return (rect(4, 6, 92, 88, WHT, GRY, 1.5, 5) + "<g transform='translate(28 10) scale(0.44)'>%s</g>" % uk("cycles-only")()
            + T(50, 74, L("FIETS-", "RUE"), 12, BLK) + T(50, 88, L("STRAAT", "CYCLABLE"), 12, BLK))


def blue_zone():
    return (rect(6, 6, 88, 88, WHT, GRY, 1.5, 5) + rect(14, 14, 34, 34, BLU, r=3) + T(31, 41, "P", 26, WHT)
            + circ(70, 31, 16, BLU) + circ(70, 31, 11, WHT) + path("M70 31V23M70 31L76 35", BLK, 2.5) + T(50, 78, "ZONE", 18, BLU))


def school_street():
    return (rect(4, 6, 92, 88, WHT, GRY, 1.5, 5) + "<g transform='translate(25 8) scale(0.5)'>%s</g>" % uk("no-vehicles")()
            + T(50, 74, L("SCHOOL-", "RUE"), 12, BLK) + T(50, 88, L("STRAAT", "SCOLAIRE"), 12, BLK))


def sq(fill=BLU):
    return rect(6, 6, 88, 88, fill, WHT, 2, 6)


def priority_oncoming():
    return sq() + path("M36 80V30", WHT, 7) + UK.poly([(36, 16), (48, 34), (24, 34)], WHT) + path("M64 20V70", RED, 7) + UK.poly([(64, 84), (52, 66), (76, 66)], RED)


def yield_oncoming():
    return (circ(50, 50, 46, WHT, RED, 9) + path("M38 80V34", BLK, 6) + UK.poly([(38, 22), (48, 38), (28, 38)], BLK)
            + path("M62 20V66", RED, 6) + UK.poly([(62, 78), (52, 62), (72, 62)], RED))


# ---------------------------------------------------------------- A gevaarsborden / signaux de danger
S("gevaar", "A", "A51", ("gevaar", "autre danger"), ("er komt een gevaar waarvoor geen eigen bord bestaat", "un danger arrive pour lequel il n’existe pas de signal propre"),
  ("Vaart minderen; een onderbord kan het gevaar aangeven.", "Ralentir ; un panneau additionnel peut préciser le danger."), uk("other-danger"))
S("bocht", "A", "A1a", ("gevaarlijke bocht naar rechts", "virage dangereux à droite"), ("er komt een gevaarlijke bocht naar rechts", "un virage dangereux à droite arrive"),
  ("Voor de bocht vaart minderen.", "Ralentir avant le virage."), uk("bend-right"))
S("dubbele-bocht", "A", "A1c", ("gevaarlijke bochten, eerst naar links", "virages dangereux, le premier à gauche"),
  ("er komen twee gevaarlijke bochten, de eerste naar links", "deux virages dangereux arrivent, le premier vers la gauche"),
  ("Op tijd vaart minderen.", "Ralentir à temps."), uk("double-bend"))
S("daling", "A", "A3", ("gevaarlijke daling", "descente dangereuse"), ("er komt een steile helling naar beneden", "une forte descente arrive"),
  ("Op tijd terugschakelen en op de motor afremmen.", "Rétrograder à temps et utiliser le frein moteur."), uk("steep-hill-down"))
S("versmalling", "A", "A7a", ("rijbaanversmalling", "chaussée rétrécie"), ("de rijbaan wordt smaller", "la chaussée se rétrécit"),
  ("Vaart minderen en letten op tegenliggers.", "Ralentir et faire attention aux conducteurs venant en sens inverse."), uk("road-narrows"))
S("lichten-a", "A", "A9", ("verkeerslichten", "signaux lumineux"), ("er komen verkeerslichten", "des feux de signalisation arrivent"),
  ("Klaar zijn om te stoppen; het licht kan veranderen.", "Être prêt à s’arrêter ; le feu peut changer."), uk("traffic-signals"))
S("hobbelig", "A", "A14", ("verkeersdrempel of hobbelige weg", "dos-d’âne ou chaussée déformée"),
  ("er komt een verkeersdrempel of een oneffen wegdek", "un dos-d’âne ou une chaussée déformée arrive"), ("Vaart minderen.", "Ralentir."), uk("uneven-road"))
S("slipgevaar", "A", "A15", ("slipgevaar", "chaussée glissante"), ("het wegdek kan glad zijn", "la chaussée peut être glissante"),
  ("Langzamer rijden en niet bruusk remmen of sturen.", "Rouler plus lentement et éviter les freinages et coups de volant brusques."), uk("slippery-road"))
S("voetgangers", "A", "A21", ("oversteekplaats voor voetgangers", "passage pour piétons"),
  ("er komt een oversteekplaats voor voetgangers", "un passage pour piétons arrive"),
  ("Vaart minderen en voetgangers laten oversteken.", "Ralentir et laisser traverser les piétons."), uk("pedestrians"))
S("kinderen", "A", "A23", ("kinderen", "endroit fréquenté par des enfants"), ("er kunnen kinderen zijn, bijvoorbeeld bij een school", "des enfants peuvent être présents, par exemple près d’une école"),
  ("Langzaam rijden en klaar zijn om te remmen.", "Rouler lentement et être prêt à freiner."), uk("children"))
S("fietsers", "A", "A25", ("fietsers", "cyclistes"), ("fietsers kunnen de rijbaan oprijden of oversteken", "des cyclistes peuvent traverser ou s’engager sur la chaussée"),
  ("Letten op fietsers en ruimte laten.", "Faire attention aux cyclistes et leur laisser de la place."), uk("cycle-route"))
S("wild", "A", "A27", ("overstekend wild", "passage de gibier"), ("er kan wild de weg oversteken", "du gibier peut traverser la route"),
  ("Langzamer rijden en de bermen in het oog houden, vooral bij schemering.", "Ralentir et surveiller les accotements, surtout au crépuscule."), de("wildwechsel"))
S("werken", "A", "A31", ("werken", "travaux"), ("er wordt aan de weg gewerkt", "des travaux sont en cours sur la route"),
  ("Vaart minderen en letten op arbeiders en machines.", "Ralentir et faire attention aux ouvriers et aux engins."), uk("road-works"))
S("tram", "A", "A39", ("tramverkeer", "passage de tram"), ("er komt een tram die de weg kruist", "un tram va croiser la route"),
  ("Vaart minderen en de tram voorrang geven.", "Ralentir et céder le passage au tram."), NL.tram_tri)
S("overweg-bomen", "A", "A41", ("overweg met slagbomen", "passage à niveau avec barrières"), ("er komt een overweg met slagbomen", "un passage à niveau avec barrières arrive"),
  ("Vaart minderen en letten op de lichten en de slagbomen.", "Ralentir et faire attention aux feux et aux barrières."), uk("level-crossing-barrier"))
S("overweg-zonder", "A", "A43", ("overweg zonder slagbomen", "passage à niveau sans barrières"), ("er komt een overweg zonder slagbomen", "un passage à niveau sans barrières arrive"),
  ("Vaart minderen en goed kijken of er een trein komt.", "Ralentir et bien regarder si un train arrive."), uk("level-crossing-no-barrier"))
S("andreaskruis", "A", "A45", ("andreaskruis", "croix de Saint-André"), ("hier is een overweg: de trein heeft altijd voorrang", "ici se trouve un passage à niveau : le train a toujours la priorité"),
  ("Stoppen als er een trein nadert en hem laten voorbijrijden.", "S’arrêter si un train approche et le laisser passer."), de("andreaskreuz"))

# ---------------------------------------------------------------- B voorrangsborden / signaux de priorité
S("voorrang-verlenen", "B", "B1", ("voorrang verlenen", "cédez le passage"), ("je moet voorrang verlenen aan het verkeer op de weg die je nadert", "tu dois céder le passage aux usagers de la route que tu vas croiser"),
  ("Vaart minderen, zo nodig stoppen en voorrang verlenen.", "Ralentir, s’arrêter si nécessaire et céder le passage."), NL.give_way)
S("stop", "B", "B5", ("stop", "stop"), ("je moet stoppen en voorrang verlenen", "tu dois t’arrêter et céder le passage"),
  ("Altijd stoppen aan de stopstreep en dan voorrang verlenen.", "Toujours s’arrêter à la ligne d’arrêt, puis céder le passage."), NL.stop_sign)
S("voorrangsweg", "B", "B9", ("voorrangsweg", "route prioritaire"), ("je rijdt op een voorrangsweg en hebt voorrang op kruispunten", "tu roules sur une route prioritaire et tu as la priorité aux carrefours"),
  ("Doorrijden, maar letten op bestuurders die geen voorrang geven.", "Continuer, mais rester attentif aux conducteurs qui ne cèdent pas le passage."), de("vorfahrtstrasse"))
S("einde-voorrangsweg", "B", "B11", ("einde van de voorrangsweg", "fin de route prioritaire"), ("de voorrangsweg houdt op", "la route prioritaire se termine"),
  ("Opletten: daarna geldt vaak weer voorrang van rechts.", "Attention : ensuite, la priorité de droite s’applique souvent à nouveau."), de("ende-vorfahrtstrasse"))
S("voorrang-kruispunt", "B", "B15", ("voorrang op het volgende kruispunt", "priorité au prochain carrefour"),
  ("op het volgende kruispunt heb je voorrang", "tu as la priorité au prochain carrefour"),
  ("Doorrijden, maar letten op verkeer uit de zijwegen.", "Continuer, mais rester attentif au trafic venant des routes latérales."), de("vorfahrt"))
S("voorrang-rechts", "B", "B17", ("kruispunt met voorrang van rechts", "carrefour avec priorité de droite"),
  ("er komt een kruispunt waar het verkeer van rechts voorrang heeft", "un carrefour arrive où les usagers venant de droite ont la priorité"),
  ("Vaart minderen en het verkeer van rechts voorrang geven.", "Ralentir et céder le passage aux usagers venant de droite."), NL.x_tri)
S("tegenliggers-verlenen", "B", "B19", ("voorrang verlenen aan tegenliggers", "céder le passage aux conducteurs venant en sens inverse"),
  ("in de versmalling moet je tegenliggers eerst laten passeren", "dans le passage étroit, tu dois laisser passer d’abord ceux qui viennent en face"),
  ("Wachten tot de tegenliggers voorbij zijn.", "Attendre que les conducteurs venant en sens inverse soient passés."), yield_oncoming)
S("voorrang-tegenliggers", "B", "B21", ("voorrang tegenover tegenliggers", "priorité par rapport aux conducteurs venant en sens inverse"),
  ("in de versmalling heb jij voorrang op tegenliggers", "dans le passage étroit, tu as la priorité sur ceux qui viennent en face"),
  ("Voorzichtig doorrijden; tegenliggers moeten wachten.", "Passer prudemment ; ceux qui viennent en face doivent attendre."), priority_oncoming)

# ---------------------------------------------------------------- C verbodsborden / signaux d’interdiction
S("verboden-toegang", "C", "C3", ("verboden toegang in beide richtingen", "accès interdit dans les deux sens"),
  ("geen enkele bestuurder mag deze weg in", "aucun conducteur ne peut s’engager sur cette route"),
  ("Niet inrijden; je fiets aan de hand meenemen mag wel.", "Ne pas s’engager ; conduire son vélo à la main est permis."), lambda: UK.ring())
S("verboden-richting", "C", "C1", ("verboden richting", "sens interdit"), ("je mag de weg langs deze kant niet inrijden", "tu ne peux pas t’engager dans cette route par ce côté"),
  ("Niet inrijden en een andere weg nemen.", "Ne pas s’engager et prendre un autre chemin."), uk("no-entry"))
S("fiets-verbod", "C", "C11", ("verboden toegang voor fietsers", "accès interdit aux cyclistes"), ("fietsers mogen hier niet rijden", "les cyclistes ne peuvent pas circuler ici"),
  ("Als fietser afstappen of een andere weg nemen.", "Comme cycliste, descendre ou prendre un autre chemin."), uk("no-cycling"))
S("voetgangers-verbod", "C", "C19", ("verboden toegang voor voetgangers", "accès interdit aux piétons"), ("voetgangers mogen hier niet komen", "les piétons ne peuvent pas passer ici"),
  ("Als voetganger een andere weg nemen.", "Comme piéton, prendre un autre chemin."), uk("no-pedestrians"))
S("links-verbod", "C", "C31a", ("verboden links af te slaan", "interdiction de tourner à gauche"), ("je mag op het volgende kruispunt niet links afslaan", "tu ne peux pas tourner à gauche au prochain carrefour"),
  ("Niet links afslaan; rechtdoor of rechts rijden.", "Ne pas tourner à gauche ; continuer tout droit ou tourner à droite."), uk("no-left-turn"))
S("rechts-verbod", "C", "C31b", ("verboden rechts af te slaan", "interdiction de tourner à droite"), ("je mag op het volgende kruispunt niet rechts afslaan", "tu ne peux pas tourner à droite au prochain carrefour"),
  ("Niet rechts afslaan; rechtdoor of links rijden.", "Ne pas tourner à droite ; continuer tout droit ou tourner à gauche."), uk("no-right-turn"))
S("keren-verbod", "C", "C33", ("verboden te keren", "interdiction de faire demi-tour"), ("je mag hier niet keren", "tu ne peux pas faire demi-tour ici"),
  ("Niet keren tot het volgende kruispunt.", "Ne pas faire demi-tour jusqu’au prochain carrefour."), uk("no-u-turn"))
S("inhaalverbod", "C", "C35", ("verboden in te halen", "interdiction de dépasser"),
  ("je mag geen motorvoertuigen met meer dan twee wielen inhalen; fietsers en motorfietsen mag je wel inhalen",
   "tu ne peux pas dépasser les véhicules à moteur de plus de deux roues ; les cyclistes et les motos peuvent être dépassés"),
  ("Achter de auto voor je blijven tot het verbod ophoudt.", "Rester derrière la voiture qui te précède jusqu’à la fin de l’interdiction."), de("ueberholverbot"))
for v in (30, 50, 70, 90):
    S("max-%d" % v, "C", "C43", ("maximumsnelheid %d km/u" % v, "vitesse maximale %d km/h" % v),
      ("je mag niet sneller rijden dan %d km/u" % v, "tu ne peux pas rouler plus vite que %d km/h" % v),
      ("Niet sneller rijden dan %d km/u en trager als dat nodig is." % v, "Ne pas dépasser %d km/h et rouler moins vite si nécessaire." % v), NL.speed(v))
S("einde-max", "C", "C45", ("einde van de snelheidsbeperking", "fin de la limitation de vitesse"),
  ("de eerder aangeduide snelheidsbeperking houdt op", "la limitation de vitesse indiquée plus tôt prend fin"),
  ("Weer de algemene maximumsnelheid volgen.", "Respecter à nouveau la vitesse maximale générale."), NL.end_speed(50))

# ---------------------------------------------------------------- D gebodsborden / signaux d’obligation
S("rechtdoor", "D", "D1", ("verplicht rechtdoor", "obligation d’aller tout droit"), ("je moet rechtdoor rijden", "tu dois continuer tout droit"),
  ("Rechtdoor rijden, niet afslaan.", "Continuer tout droit, sans tourner."), uk("ahead-only"))
S("rechts-houden", "D", "D1", ("verplicht rechts voorbijrijden", "contournement obligatoire par la droite"),
  ("je moet rechts van het bord voorbijrijden", "tu dois passer à droite du signal"), ("Rechts van het bord voorbijrijden.", "Passer à droite du signal."), de("rechts-vorbei"))
S("rotonde", "D", "D5", ("rotonde", "carrefour giratoire"), ("je rijdt in de richting van de pijlen rond het middeneiland", "tu tournes autour de l’îlot central dans le sens des flèches"),
  ("In tegenwijzerzin rond het middeneiland rijden.", "Tourner autour de l’îlot dans le sens inverse des aiguilles d’une montre."), de("kreisverkehr"))
S("fietspad", "D", "D7", ("verplicht fietspad", "piste cyclable obligatoire"), ("fietsers moeten dit fietspad volgen; auto’s mogen er niet op", "les cyclistes doivent suivre cette piste ; les voitures ne peuvent pas y rouler"),
  ("Niet met de auto op het fietspad rijden.", "Ne pas rouler en voiture sur la piste cyclable."), de("radweg"))
S("voetpad", "D", "D11", ("voorbehouden aan voetgangers", "chemin réservé aux piétons"), ("deze weg is alleen voor voetgangers", "ce chemin est réservé aux piétons"),
  ("Niet met een voertuig op dit pad rijden.", "Ne pas rouler sur ce chemin avec un véhicule."), de("gehweg"))

# ---------------------------------------------------------------- E stilstaan en parkeren / arrêt et stationnement
S("parkeerverbod", "E", "E1", ("parkeren verboden", "stationnement interdit"),
  ("je mag hier niet parkeren; even stilstaan om in of uit te stappen of te laden mag wel", "tu ne peux pas stationner ici ; un bref arrêt pour embarquer, débarquer ou charger est permis"),
  ("Niet parkeren; alleen kort stilstaan.", "Ne pas stationner ; seulement un arrêt bref."), uk("no-waiting"))
S("stilstaanverbod", "E", "E3", ("stilstaan en parkeren verboden", "arrêt et stationnement interdits"),
  ("je mag hier niet stilstaan en niet parkeren", "tu ne peux ni t’arrêter ni stationner ici"),
  ("Niet stoppen, ook niet even om iemand te laten uitstappen.", "Ne pas s’arrêter, même pour déposer quelqu’un."), uk("no-stopping"))
S("parking", "E", "E9a", ("parkeren toegelaten", "stationnement autorisé"), ("hier mag je parkeren", "ici tu peux stationner"),
  ("Parkeren mag; let op de onderborden.", "Le stationnement est permis ; regarde les panneaux additionnels."), de("parken"))
S("blauwe-zone", "E", "E9a", ("blauwe zone", "zone bleue"), ("hier mag je beperkt parkeren met een parkeerschijf", "ici le stationnement est limité et le disque est obligatoire"),
  ("De parkeerschijf achter de voorruit leggen en de toegelaten tijd respecteren.", "Placer le disque derrière le pare-brise et respecter la durée permise."), blue_zone)

# ---------------------------------------------------------------- F aanwijzingsborden / signaux d’indication
S("bebouwde-kom", "F", "F1", ("begin van een bebouwde kom", "début d’agglomération"),
  ("hier begint de bebouwde kom; de maximumsnelheid is er 50 km/u", "ici commence l’agglomération ; la vitesse maximale y est de 50 km/h"),
  ("Vaart minderen tot 50 km/u, tenzij een bord iets anders zegt.", "Ralentir à 50 km/h, sauf si un signal indique autre chose."), town)
S("einde-kom", "F", "F3", ("einde van de bebouwde kom", "fin d’agglomération"), ("de bebouwde kom houdt op", "l’agglomération se termine"),
  ("Daarna geldt de maximumsnelheid buiten de bebouwde kom.", "Ensuite s’applique la vitesse maximale hors agglomération."), lambda: town(True))
S("zone-30", "F", "F4a", ("zone 30", "zone 30"), ("in de hele zone mag je niet sneller dan 30 km/u", "dans toute la zone, tu ne peux pas dépasser 30 km/h"),
  ("In de hele zone hoogstens 30 km/u rijden.", "Rouler au maximum à 30 km/h dans toute la zone."), zone30)
S("einde-zone-30", "F", "F4b", ("einde van zone 30", "fin de zone 30"), ("de zone 30 houdt op", "la zone 30 se termine"),
  ("Weer de gewone maximumsnelheid volgen.", "Respecter à nouveau la vitesse maximale habituelle."), lambda: zone30(True))
S("autosnelweg", "F", "F5", ("autosnelweg", "autoroute"), ("hier begint de autosnelweg", "ici commence l’autoroute"),
  ("Alleen met een motorvoertuig dat minstens 70 km/u mag en kan rijden.", "Seulement avec un véhicule à moteur qui peut et peut légalement rouler à 70 km/h au moins."), NL.motorway)
S("einde-autosnelweg", "F", "F7", ("einde van de autosnelweg", "fin d’autoroute"), ("de autosnelweg houdt op", "l’autoroute se termine"),
  ("Je voorbereiden op een lagere snelheid en ander verkeer.", "Se préparer à une vitesse plus basse et à d’autres usagers."), lambda: NL.motorway(True))
S("autoweg", "F", "F9", ("autoweg", "route pour automobiles"), ("hier begint een autoweg", "ici commence une route pour automobiles"),
  ("Alleen met een motorvoertuig; fietsers en voetgangers mogen er niet op.", "Seulement avec un véhicule à moteur ; cyclistes et piétons n’y ont pas accès."), NL.car_road)
S("woonerf", "F", "F12a", ("woonerf", "zone résidentielle"),
  ("hier begint een woonerf: hoogstens 20 km/u en voetgangers mogen de hele weg gebruiken", "ici commence une zone résidentielle : 20 km/h au maximum et les piétons peuvent utiliser toute la largeur de la voie"),
  ("Hoogstens 20 km/u rijden en alleen parkeren waar het mag.", "Rouler à 20 km/h au maximum et stationner seulement aux endroits prévus."), woonerf)
S("einde-woonerf", "F", "F12b", ("einde van het woonerf", "fin de zone résidentielle"), ("het woonerf houdt op", "la zone résidentielle se termine"),
  ("Bij het verlaten van het woonerf voorrang verlenen.", "En quittant la zone résidentielle, céder le passage."), lambda: woonerf(True))
S("eenrichting", "F", "F19", ("eenrichtingsweg", "sens unique"), ("de weg is alleen in de richting van de pijl berijdbaar", "la route n’est ouverte que dans le sens de la flèche"),
  ("Alleen in de richting van de pijl rijden.", "Rouler seulement dans le sens de la flèche."), NL.one_way)
S("doodlopend", "F", "F45", ("doodlopende weg", "voie sans issue"), ("de weg loopt dood", "la voie n’a pas d’issue"),
  ("Alleen inrijden als je daar moet zijn.", "N’y entrer que si tu dois y aller."), de("sackgasse"))
S("oversteekplaats", "F", "F49", ("oversteekplaats voor voetgangers", "passage pour piétons"), ("hier is een zebrapad", "ici se trouve un passage pour piétons"),
  ("Voetgangers die oversteken of willen oversteken laten voorgaan.", "Laisser passer les piétons qui traversent ou veulent traverser."), de("fussgaengerueberweg"))
S("fietsstraat", "F", "F111", ("fietsstraat", "rue cyclable"),
  ("fietsers mogen de hele rijbaan gebruiken; auto’s mogen er hoogstens 30 km/u en mogen fietsers niet inhalen",
   "les cyclistes peuvent utiliser toute la chaussée ; les voitures y roulent à 30 km/h au maximum et ne peuvent pas dépasser les cyclistes"),
  ("Achter de fietsers blijven en hoogstens 30 km/u rijden.", "Rester derrière les cyclistes et rouler à 30 km/h au maximum."), bike_street)
S("schoolstraat", "F", "C3", ("schoolstraat", "rue scolaire"),
  ("rond de schooluren mag er geen gemotoriseerd verkeer de straat in", "aux heures d’école, la rue est fermée à la circulation motorisée"),
  ("Op de aangeduide uren de straat niet inrijden.", "Aux heures indiquées, ne pas entrer dans la rue."), school_street)

GROUP_NAMES = {"A": ("een gevaarsbord", "un signal de danger"), "B": ("een voorrangsbord", "un signal de priorité"),
               "C": ("een verbodsbord", "un signal d’interdiction"), "D": ("een gebodsbord", "un signal d’obligation"),
               "E": ("een bord voor stilstaan en parkeren", "un signal d’arrêt et de stationnement"), "F": ("een aanwijzingsbord", "un signal d’indication")}


def gname(g):
    return L(*GROUP_NAMES[g])


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='%s'>%s</svg></div>" % (size, L("verkeersbord", "panneau"), sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='%s' data-pf='xl'>%s</svg></div>"
            % (W, L("vier verkeersborden A tot D", "quatre panneaux A à D"), "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


# (key, lampen, naam nl/fr, gedrag nl/fr)
LIGHTS = [
    ("rood", ["on", None, None], ("rood licht", "feu rouge"), ("Stoppen voor de stopstreep en wachten.", "S’arrêter avant la ligne d’arrêt et attendre.")),
    ("oranje", [None, "on", None], ("oranje licht", "feu orange"),
     ("Stoppen, tenzij je niet meer veilig kunt stoppen.", "S’arrêter, sauf si tu ne peux plus le faire en sécurité.")),
    ("groen", [None, None, "on"], ("groen licht", "feu vert"),
     ("Doorrijden als de weg vrij is; bij afslaan voetgangers en fietsers voorrang geven.", "Passer si la voie est libre ; en tournant, céder le passage aux piétons et aux cyclistes.")),
    ("knipper", [None, "flash", None], ("knipperend oranje licht", "feu orange clignotant"),
     ("Voorzichtig doorrijden; de borden en de gewone voorrangsregels gelden.", "Passer prudemment ; les signaux et les règles de priorité habituelles s’appliquent.")),
]


def light_svg(states):
    fl = "flash" in states
    st = ["on" if s == "flash" else s for s in states]
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='%s'>%s</svg></div>" % (L("verkeerslicht", "feu"), light(st, fl))


CENTRE = {
    "doorlopend": (("een doorlopende witte streep", "une ligne blanche continue"), "S", False),
    "dubbel": (("een dubbele doorlopende witte streep", "une double ligne blanche continue"), "SS", False),
    "onderbroken": (("een onderbroken witte streep", "une ligne blanche discontinue"), "B", True),
    "half-onder": (("een doorlopende en een onderbroken streep naast elkaar, aan jouw kant onderbroken", "une ligne continue et une ligne discontinue côte à côte, discontinue de ton côté"), "BS", True),
    "half-door": (("een doorlopende en een onderbroken streep naast elkaar, aan jouw kant doorlopend", "une ligne continue et une ligne discontinue côte à côte, continue de ton côté"), "SB", False),
}


def centre_name(k):
    return L(*CENTRE[k][0])


def centre_svg(kind):
    old = NL.CENTRE
    NL.CENTRE = {kind: (centre_name(kind), CENTRE[kind][1], CENTRE[kind][2])}
    try:
        return NL.centre_svg(kind).replace("weg van bovenaf gezien", L("weg van bovenaf gezien", "route vue d’en haut"))
    finally:
        NL.CENTRE = old


def may_cross(kind):
    return CENTRE[kind][2]
