# -*- coding: utf-8 -*-
"""
Verkeersborden voor het CBR theorie-examen auto (drv.py nl), getekend in een vak van 100 x 100.
Groepen volgens bijlage 1 van het RVV 1990: waarschuwingsborden (J, witte driehoek met rode rand), voorrangsborden (B),
verbodsborden (C, E, F en A1), gebodsborden (D, G) en informatieborden (H, L, E4).
Rechts rijden: rotonde tegen de klok in. Er is geen rood-geel licht.
  SIGNS[key]: group, nr, name, meaning, action, draw; sign(key), one(key), board([keys]).
"""
import uk_drv_signs as UK
import de_drv_signs as DE
from us_dmv_signs import T, poly, rect, circ, path, arrow, octagon, car, light, n

RED, BLU, GRN, BLK, WHT, YEL = UK.RED, UK.BLU, UK.GRN, UK.BLK, UK.WHT, UK.YEL
GRY = "#555"
ring = UK.ring

SIGNS = {}


def S(key, group, nr, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, nr=nr, name=name, meaning=meaning, action=action, draw=draw)


def uk(k):
    return UK.SIGNS[k]["draw"]


def de(k):
    return DE.SIGNS[k]["draw"]


def speed(v):
    return lambda: ring(T(50, 63, str(v), 36 if v < 100 else 28))


def end_speed(v):
    return lambda: (circ(50, 50, 47, WHT, GRY, 1.5) + T(50, 63, str(v), 34, "#777")
                    + "".join(path("M%d %dL%d %d" % (x1, y1, x2, y2), "#333", 2.2) for x1, y1, x2, y2 in [(20, 74, 74, 20), (25, 79, 79, 25), (30, 84, 84, 30)]))


def give_way():
    return poly([(3, 8), (97, 8), (50, 94)], RED, WHT, 1) + poly([(20, 17), (80, 17), (50, 71)], WHT)


def x_tri():
    return UK.tri(path("M36 44L64 72M64 44L36 72", BLK, 7))


def roundabout_tri():
    return UK.tri("<g transform='translate(50 60) scale(0.7) translate(-50 -52)'>%s</g>" % UK.circ_arrows(BLK, 50, 52, 16, False, 5, 10))


def tram_tri():
    return UK.tri(rect(32, 40, 36, 30, BLK, r=4) + rect(36, 45, 28, 10, WHT, r=1) + path("M50 40V30M42 30H58", BLK, 3))


def square(fill=BLU):
    return rect(6, 6, 88, 88, fill, WHT, 2, 6)


def one_way():
    return square() + arrow("M50 82V34", (50, 18), -90, 12, 22, WHT)


def town(end=False):
    g = rect(2, 26, 96, 48, BLU, WHT, 2, 4) + T(50, 56, "Zandvoorde", 13, WHT)
    if end:
        g += path("M8 70L92 30", RED, 6)
    return g


def motorway(end=False):
    g = square() + path("M30 88C36 60 40 40 44 20M70 88C64 60 60 40 56 20", WHT, 6) + path("M50 86V72M50 60V48M50 38V28", WHT, 3)
    g += rect(36, 14, 28, 6, WHT, r=1)
    if end:
        g += path("M14 86L86 14", RED, 6)
    return g


def car_road(end=False):
    g = square() + car(32, 38, 1.0, WHT, BLU)
    if end:
        g += path("M14 86L86 14", RED, 6)
    return g


def woonerf(end=False):
    g = DE.calm()
    if end:
        g += path("M10 84L90 16", RED, 6)
    return g


def bike_street():
    return (rect(4, 6, 92, 88, WHT, GRY, 1.5, 5) + rect(14, 14, 72, 40, RED, r=4) + T(50, 42, "fietsstraat", 13, WHT)
            + T(50, 76, "auto te gast", 13, BLK))


def zone_end30():
    return DE.SIGNS["zone-30"]["draw"]() + path("M10 84L90 16", "#333", 4)


def matrix(kind):
    g = rect(8, 8, 84, 84, "#111", GRY, 2, 4)
    if kind == "kruis":
        g += path("M30 30L70 70M70 30L30 70", RED, 9)
    elif kind == "links":
        g += path("M70 70L38 38", WHT, 7) + poly([(30, 30), (52, 32), (32, 52)], WHT)
    elif kind == "rechts":
        g += path("M30 70L62 38", WHT, 7) + poly([(70, 30), (48, 32), (68, 52)], WHT)
    elif kind == "groen":
        g += path("M50 76V38", "#2ecc40", 8) + poly([(50, 22), (66, 42), (34, 42)], "#2ecc40")
    elif kind == "einde":
        g += path("M28 72L72 28", WHT, 4) + path("M22 66L66 22", WHT, 2) + path("M34 78L78 34", WHT, 2)
    else:
        g += circ(50, 50, 34, "#111", RED, 6) + T(50, 61, str(kind), 30, WHT)
    return g


def stop_sign():
    return octagon() + T(50, 59, "STOP", 25, WHT)


# ---------------------------------------------------------------- waarschuwingsborden (J)
S("bocht-rechts", "J", "J", "bocht naar rechts", "er komt een gevaarlijke bocht naar rechts", "Voor de bocht snelheid minderen.", uk("bend-right"))
S("dubbele-bocht", "J", "J", "dubbele bocht, eerst naar links", "er komen twee bochten, de eerste naar links", "Op tijd langzamer gaan rijden.", uk("double-bend"))
S("kruispunt", "J", "J", "kruispunt", "er komt een gelijkwaardig kruispunt: verkeer van rechts gaat voor", "Snelheid minderen en verkeer van rechts voorrang geven.", x_tri)
S("rotonde-j", "J", "J", "rotonde", "er komt een rotonde", "Snelheid minderen en je voorbereiden op voorrang verlenen.", roundabout_tri)
S("spoor-bomen", "J", "J", "spoorwegovergang met slagbomen", "er komt een overweg met slagbomen", "Snelheid minderen en letten op lichten en bomen.", uk("level-crossing-barrier"))
S("spoor-zonder", "J", "J", "spoorwegovergang zonder slagbomen", "er komt een overweg zonder slagbomen", "Snelheid minderen en goed kijken of er een trein komt.", uk("level-crossing-no-barrier"))
S("versmalling", "J", "J", "rijbaanversmalling", "de rijbaan wordt aan beide kanten smaller", "Snelheid minderen en letten op tegemoetkomend verkeer.", uk("road-narrows"))
S("werk", "J", "J", "werk in uitvoering", "er wordt aan de weg gewerkt", "Snelheid minderen en letten op wegwerkers en machines.", uk("road-works"))
S("slipgevaar", "J", "J", "slipgevaar", "het wegdek kan glad zijn", "Langzamer rijden en niet plotseling remmen of sturen.", uk("slippery-road"))
S("voetgangers", "J", "J", "voetgangers", "er kunnen voetgangers oversteken", "Snelheid minderen en letten op voetgangers.", uk("pedestrians"))
S("kinderen", "J", "J", "kinderen", "er kunnen kinderen zijn, bijvoorbeeld bij een school of speelplaats", "Langzaam rijden en klaar zijn om te remmen.", uk("children"))
S("fietsers", "J", "J", "fietsers en bromfietsers", "fietsers en bromfietsers kunnen oversteken of de rijbaan op komen", "Letten op fietsers en ruimte houden.", uk("cycle-route"))
S("wild", "J", "J", "overstekend wild", "er kan wild de weg oversteken", "Langzamer rijden en de bermen in de gaten houden, vooral bij schemer.", de("wildwechsel"))
S("verkeerslichten-j", "J", "J", "verkeerslichten", "er komen verkeerslichten", "Klaar zijn om te stoppen, het licht kan op rood springen.", uk("traffic-signals"))
S("gevaar", "J", "J", "gevaar", "er komt een gevaar waarvoor geen apart bord bestaat", "Snelheid minderen; een onderbord kan het gevaar aangeven.", uk("other-danger"))
S("helling-af", "J", "J", "gevaarlijke daling", "er komt een steile helling naar beneden", "Op tijd terugschakelen en op de motor afremmen.", uk("steep-hill-down"))
S("drempel", "J", "J", "hobbelige weg of drempel", "het wegdek is oneffen of er komt een verkeersdrempel", "Snelheid minderen.", uk("uneven-road"))
S("tram", "J", "J", "tram", "er komt een tram die de weg kruist", "Snelheid minderen en letten op de tram.", tram_tri)
S("ijzel", "J", "J", "kans op ijzel of sneeuw", "het wegdek kan bevroren zijn", "Heel voorzichtig rijden en meer afstand houden.", uk("ice"))
S("andreaskruis", "J", "J", "andreaskruis", "hier is een overweg zonder slagbomen: de trein heeft voorrang", "Stoppen als er een trein nadert en de trein laten passeren.", de("andreaskreuz"))

# ---------------------------------------------------------------- voorrangsborden (B)
S("voorrangsweg", "B", "B1", "voorrangsweg", "je rijdt op een voorrangsweg en hebt voorrang op kruispunten", "Doorrijden, maar letten op bestuurders die geen voorrang geven.", de("vorfahrtstrasse"))
S("einde-voorrangsweg", "B", "B2", "einde voorrangsweg", "de voorrangsweg houdt op", "Opletten: daarna gelden andere voorrangsregels, vaak rechts voor.", de("ende-vorfahrtstrasse"))
S("voorrangskruispunt", "B", "B3", "voorrangskruispunt", "op het volgende kruispunt heb je voorrang", "Doorrijden, maar letten op verkeer uit de zijwegen.", de("vorfahrt"))
S("voorrang-verlenen", "B", "B6", "voorrang verlenen", "je moet voorrang verlenen aan het verkeer op de weg waar je op komt", "Langzamer rijden, zo nodig stoppen en voorrang verlenen.", give_way)
S("stop", "B", "B7", "stop", "je moet stoppen en voorrang verlenen", "Altijd stoppen bij de stopstreep en dan voorrang verlenen.", stop_sign)

# ---------------------------------------------------------------- verbodsborden (A1, C, E, F)
for v in (30, 50, 60, 80):
    S("max-%d" % v, "C", "A1", "maximumsnelheid %d km/h" % v, "je mag niet harder rijden dan %d km/h" % v,
      "Niet harder rijden dan %d km/h en langzamer als dat nodig is." % v, speed(v))
S("einde-max", "C", "A2", "einde maximumsnelheid", "de eerder aangegeven maximumsnelheid houdt op", "Weer de gewone maximumsnelheid aanhouden.", end_speed(50))
S("gesloten", "C", "C1", "gesloten voor voertuigen in beide richtingen", "geen enkel voertuig mag deze weg in", "Niet inrijden; een fiets aan de hand meenemen mag wel.", lambda: ring())
S("inrijverbod", "C", "C2", "inrijden verboden", "je mag de weg vanaf deze kant niet in", "Niet inrijden en een andere route kiezen.", uk("no-entry"))
S("fiets-verbod", "C", "C", "gesloten voor fietsen en bromfietsen", "fietsers en bromfietsers mogen hier niet rijden", "Als fietser afstappen en lopen.", uk("no-cycling"))
S("voetganger-verbod", "C", "C", "gesloten voor voetgangers", "voetgangers mogen hier niet lopen", "Als voetganger een andere route nemen.", uk("no-pedestrians"))
S("links-verbod", "C", "F5", "verbod linksaf te slaan", "je mag op het volgende kruispunt niet linksaf", "Niet linksaf; rechtdoor of rechtsaf rijden.", uk("no-left-turn"))
S("rechts-verbod", "C", "F6", "verbod rechtsaf te slaan", "je mag op het volgende kruispunt niet rechtsaf", "Niet rechtsaf; rechtdoor of linksaf rijden.", uk("no-right-turn"))
S("keerverbod", "C", "F7", "verbod om te keren", "je mag hier niet keren", "Niet keren op deze plek.", uk("no-u-turn"))
S("inhaalverbod", "C", "F1", "inhaalverbod", "motorvoertuigen mogen elkaar niet inhalen; langzame voertuigen zoals fietsers mag je wel inhalen",
  "Achter het motorvoertuig voor je blijven rijden tot het verbod ophoudt.", de("ueberholverbot"))
S("parkeerverbod", "C", "E1", "parkeerverbod", "je mag hier niet parkeren; even stilstaan om in of uit te stappen of te laden mag wel",
  "Niet parkeren; alleen kort stilstaan om mensen in of uit te laten stappen of te laden en lossen.", uk("no-waiting"))
S("stopverbod", "C", "E2", "verbod stil te staan", "je mag hier niet stilstaan en niet parkeren", "Niet stoppen, ook niet even om iemand uit te laten stappen.", uk("no-stopping"))

# ---------------------------------------------------------------- gebodsborden (D, G)
S("rotonde", "D", "D1", "rotonde", "verkeer rijdt hier rond in de richting van de pijlen", "Tegen de klok in om het middeneiland rijden.", de("kreisverkehr"))
S("rechts-houden", "D", "D2", "verplicht rechts aanhouden", "je moet rechts van het bord langs", "Rechts van het bord langs rijden.", de("rechts-vorbei"))
S("rechtdoor", "D", "D", "verplichte rijrichting rechtdoor", "je moet rechtdoor rijden", "Rechtdoor rijden, niet afslaan.", uk("ahead-only"))
S("autosnelweg", "D", "G1", "autosnelweg", "hier begint de autosnelweg", "Alleen met een motorvoertuig dat harder dan 60 km/h kan en mag rijden.", motorway)
S("einde-autosnelweg", "D", "G2", "einde autosnelweg", "de autosnelweg houdt op", "Je voorbereiden op een lagere maximumsnelheid en ander verkeer.", lambda: motorway(True))
S("autoweg", "D", "G3", "autoweg", "hier begint een autoweg", "Alleen met een motorvoertuig dat harder dan 50 km/h kan en mag rijden.", car_road)
S("einde-autoweg", "D", "G4", "einde autoweg", "de autoweg houdt op", "Je voorbereiden op ander verkeer en een lagere snelheid.", lambda: car_road(True))
S("woonerf", "D", "G5", "erf", "hier begint een erf (woonerf): stapvoets rijden, voetgangers mogen de hele weg gebruiken",
  "Stapvoets rijden en alleen parkeren in de vakken met een P.", woonerf)
S("einde-woonerf", "D", "G6", "einde erf", "het erf houdt op", "Weer de gewone regels toepassen, en bij het verlaten van het erf voorrang verlenen.", lambda: woonerf(True))
S("voetpad", "D", "G7", "voetpad", "dit pad is alleen voor voetgangers", "Niet met een voertuig op het voetpad rijden.", de("gehweg"))
S("fietspad", "D", "G11", "verplicht fietspad", "fietsers moeten dit fietspad gebruiken; auto’s mogen er niet op", "Niet met de auto op het fietspad rijden.", de("radweg"))
S("fietsstraat", "D", "", "fietsstraat", "de straat is ingericht voor fietsers en de auto is te gast", "Rustig rijden, fietsers niet opjagen en niet gevaarlijk inhalen.", bike_street)
S("zone-30", "D", "A1", "zone met maximumsnelheid 30 km/h", "in het hele gebied mag je niet harder dan 30 km/h", "In de hele zone niet harder rijden dan 30 km/h.", de("zone-30"))

# ---------------------------------------------------------------- informatieborden (H, L, E4)
S("bebouwde-kom", "H", "H1", "begin bebouwde kom", "hier begint de bebouwde kom; de maximumsnelheid is 50 km/h", "Vaart minderen naar 50 km/h, als er niets anders staat.", town)
S("einde-kom", "H", "H2", "einde bebouwde kom", "de bebouwde kom houdt op", "Buiten de bebouwde kom maximaal 80 km/h, als er niets anders staat.", lambda: town(True))
S("parkeren", "H", "E4", "parkeergelegenheid", "hier mag je parkeren", "Hier mag je parkeren; let op de onderborden.", de("parken"))
S("oversteekplaats", "H", "L2", "voetgangersoversteekplaats", "hier is een zebrapad", "Voetgangers die oversteken of willen oversteken voor laten gaan.", de("fussgaengerueberweg"))
S("doodlopend", "H", "L8", "doodlopende weg", "de weg loopt dood voor auto’s", "Alleen inrijden als je daar moet zijn of wilt keren.", de("sackgasse"))
S("eenrichting", "H", "C3", "eenrichtingsweg", "de weg is alleen in de richting van de pijl te berijden", "Alleen in de richting van de pijl rijden.", one_way)

GROUP_NAMES = {"J": "waarschuwingsborden", "B": "voorrangsborden", "C": "verbodsborden", "D": "gebodsborden", "H": "informatieborden"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='verkeersbord'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='vier verkeersborden A–D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


MATRIX = {"kruis": ("rood kruis", "Deze rijstrook is dicht; je mag er niet (meer) op rijden.", "Op tijd en veilig naar een andere rijstrook gaan."),
          "links": ("witte pijl schuin naar links", "Deze rijstrook houdt verderop op.", "Op tijd naar de rijstrook links gaan."),
          "rechts": ("witte pijl schuin naar rechts", "Deze rijstrook houdt verderop op.", "Op tijd naar de rijstrook rechts gaan."),
          "groen": ("groene pijl", "Deze rijstrook is open, bijvoorbeeld een spitsstrook.", "Je mag deze rijstrook gebruiken."),
          "einde": ("witte schuine strepen", "De eerder aangegeven beperking houdt op.", "Weer de gewone maximumsnelheid aanhouden."),
          "70": ("70 in een rode ring", "Op deze rijstrook mag je niet harder dan 70 km/h.", "Je snelheid verlagen tot hoogstens 70 km/h."),
          "50": ("50 in een rode ring", "Op deze rijstrook mag je niet harder dan 50 km/h.", "Je snelheid verlagen tot hoogstens 50 km/h."),
          "90": ("90 in een rode ring", "Op deze rijstrook mag je niet harder dan 90 km/h.", "Je snelheid verlagen tot hoogstens 90 km/h.")}


def matrix_svg(kind):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='matrixbord boven de rijstrook'>%s</svg></div>" % matrix(kind)


# ---------- verkeerslicht (geen rood-geel in Nederland) ----------
LIGHTS = [
    ("rood", ["on", None, None], "rood licht", "Stoppen voor de stopstreep en wachten."),
    ("groen", [None, None, "on"], "groen licht", "Doorrijden als de weg vrij is; bij afslaan voetgangers en fietsers voor laten gaan."),
    ("geel", [None, "on", None], "geel licht", "Stoppen, tenzij je niet meer veilig kunt stoppen."),
    ("geel-knipper", [None, "flash", None], "knipperend geel licht", "Voorzichtig rijden; de borden en de gewone voorrangsregels gelden."),
]


def light_svg(states):
    fl = "flash" in states
    st = ["on" if s == "flash" else s for s in states]
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='verkeerslicht'>%s</svg></div>" % light(st, fl)


# ---------- strepen op de weg (je rijdt rechts naar boven) ----------
CENTRE = {
    "doorgetrokken": ("doorgetrokken streep", "S", False),
    "dubbel": ("dubbele doorgetrokken streep", "SS", False),
    "onderbroken": ("onderbroken streep", "B", True),
    "half-onder": ("doorgetrokken en onderbroken streep naast elkaar, aan jouw kant onderbroken", "BS", True),
    "half-door": ("doorgetrokken en onderbroken streep naast elkaar, aan jouw kant doorgetrokken", "SB", False),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, WHT, 3)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>" % (x, WHT)
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#a0522d", r=3)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='weg van bovenaf gezien'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]


def teeth_svg():
    g = rect(0, 0, 160, 120, "#5b5f63", r=0) + rect(0, 0, 160, 44, "#5b5f63", r=0) + path("M0 44H160", WHT, 2)
    g += "".join(poly([(14 + 22 * i, 52), (30 + 22 * i, 52), (22 + 22 * i, 66)], WHT) for i in range(6))
    g += rect(52, 78, 24, 36, "#2b6cb0", r=5) + rect(55, 84, 18, 9, "#cfe3ff", r=2)
    return "<div class='qfig'><svg viewBox='0 0 160 120' width='160' role='img' aria-label='witte driehoeken op de weg'>%s</svg></div>" % g
