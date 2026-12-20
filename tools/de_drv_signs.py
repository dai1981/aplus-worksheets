# -*- coding: utf-8 -*-
"""
Verkehrszeichen für die Führerschein-Theorie (drv.py de), gezeichnet in einem 100 x 100 Feld.
Gruppen nach der StVO: Gefahrzeichen (Anlage 1), Vorschriftzeichen (Anlage 2), Richtzeichen (Anlage 3).
Rechtsverkehr: Kreisverkehr gegen den Uhrzeigersinn, im Überholverbot ist das rote Auto links.
  SIGNS[key]: group (gefahr / vorschrift / richt), nr (Zeichennummer), name, meaning, action.
  sign(key), one(key), board([keys]) wie in uk_drv_signs.
"""
import uk_drv_signs as UK
import ie_drv_signs as IE
from us_dmv_signs import T, poly, rect, circ, path, head, arrow, octagon, person, car, bike, light, n

RED, BLU, GRN, BRN, BLK, WHT, YEL = UK.RED, UK.BLU, UK.GRN, UK.BRN, UK.BLK, UK.WHT, UK.YEL
ring, blue, tri = UK.ring, UK.blue, UK.tri
GRY = "#555"

SIGNS = {}


def S(key, group, nr, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, nr=nr, name=name, meaning=meaning, action=action, draw=draw)


def uk(k):
    return UK.SIGNS[k]["draw"]


def speed(v):
    return lambda: ring(T(50, 63, str(v), 36 if v < 100 else 28))


def mirror(g):
    return "<g transform='translate(100 0) scale(-1 1)'>%s</g>" % g


def car_rear(x, y, col):
    return UK.car_rear(x, y, col)


def square(fill=BLU):
    return rect(6, 6, 88, 88, fill, WHT, 2, 6)


def give_way():
    return poly([(3, 8), (97, 8), (50, 94)], RED, WHT, 1) + poly([(20, 17), (80, 17), (50, 71)], WHT)


def andreas():
    def bar(a):
        return "<g transform='rotate(%d 50 50)'>%s%s</g>" % (a, rect(4, 41, 92, 18, WHT, RED, 3, 1), rect(4, 41, 14, 18, RED, r=0) + rect(82, 41, 14, 18, RED, r=0))
    return bar(40) + bar(-40)


def priority_road(stripes=False):
    g = poly([(50, 2), (98, 50), (50, 98), (2, 50)], WHT, GRY, 1.2) + poly([(50, 14), (86, 50), (50, 86), (14, 50)], YEL)
    if stripes:
        g += path("M20 66L66 20M27 73L73 27M34 80L80 34", BLK, 3)
    return g


def end_all():
    return (circ(50, 50, 47, WHT, GRY, 1.5)
            + "".join(path("M%s %sL%s %s" % (n(x1), n(y1), n(x2), n(y2)), "#333", 2.2)
                      for x1, y1, x2, y2 in [(18, 72, 72, 18), (23, 77, 77, 23), (28, 82, 82, 28), (13, 67, 67, 13), (33, 87, 87, 33)]))


def zone30():
    return (rect(6, 10, 88, 80, WHT, GRY, 1.5, 6) + circ(50, 42, 26, RED) + circ(50, 42, 19, WHT)
            + T(50, 52, "30", 25) + T(50, 84, "ZONE", 15))


def town(end=False):
    g = rect(4, 22, 92, 56, YEL, BLK, 2, 4) + T(50, 50, "Neustadt", 16) + T(50, 66, "Landkreis Musterhof", 8)
    if end:
        g += path("M10 74L90 26", RED, 6)
    return g


def one_way():
    return (rect(4, 30, 92, 40, WHT, BLK, 2, 3)
            + poly([(12, 42), (66, 42), (66, 35), (88, 50), (66, 65), (66, 58), (12, 58)], BLK) + T(42, 53, "Einbahnstraße", 8, WHT))


def kfz_road():
    return square() + car(32, 38, 1.0, WHT, BLU)


def crossing350():
    return (square() + poly([(50, 14), (86, 80), (14, 80)], WHT)
            + "".join(rect(24 + 10 * i, 70, 6, 8, BLK, r=0) for i in range(6)) + person(52, 34, 0.85))


def dead_end():
    return square() + rect(42, 36, 16, 48, WHT, r=0) + rect(24, 22, 52, 16, RED, r=0)


def calm():
    return (rect(4, 12, 92, 76, BLU, WHT, 2, 5)
            + poly([(12, 46), (24, 34), (36, 46)], WHT) + rect(15, 46, 18, 16, WHT, r=0)
            + person(52, 38, 0.6, WHT) + circ(70, 52, 4, WHT) + car(56, 66, 0.75, WHT, BLU)
            + path("M8 82H92", WHT, 2))


def green_arrow():
    return rect(20, 26, 60, 48, BLK, GRY, 1, 4) + arrow("M32 50H58", (72, 50), 0, 9, 16, "#2ecc40")


def bake(k):
    g = rect(34, 6, 32, 88, WHT, GRY, 1.2, 2)
    for i in range(k):
        y = 30 + 24 * i
        g += poly([(34, y), (66, y - 14), (66, y - 2), (34, y + 12)], RED)
    return g


def x102():
    return tri(path("M36 44L64 72M64 44L36 72", BLK, 7))


def bar301():
    return tri(rect(46, 36, 8, 40, BLK, r=0) + poly([(42, 76), (58, 76), (54, 50), (46, 50)], BLK) + rect(38, 48, 24, 3.5, BLK, r=0))


def p_sign():
    return square() + T(50, 72, "P", 64, WHT)


# ---------------------------------------------------------------- Gefahrzeichen (Anlage 1)
S("gefahrstelle", "gefahr", "101", "Gefahrstelle", "eine Gefahrstelle folgt; ein Zusatzzeichen kann die Gefahr genauer angeben",
  "Langsamer fahren und auf die angezeigte Gefahr achten.", uk("other-danger"))
S("kreuzung-rechts", "gefahr", "102", "Kreuzung oder Einmündung mit Vorfahrt von rechts",
  "an der nächsten Kreuzung oder Einmündung gilt „rechts vor links“", "Langsam heranfahren und Fahrzeugen von rechts die Vorfahrt lassen.", x102)
S("kurve-rechts", "gefahr", "103", "Kurve (rechts)", "es folgt eine Rechtskurve", "Vor der Kurve die Geschwindigkeit verringern.", uk("bend-right"))
S("doppelkurve", "gefahr", "105", "Doppelkurve (zunächst links)", "es folgen zwei Kurven, die erste nach links", "Rechtzeitig langsamer fahren.", uk("double-bend"))
S("gefaelle", "gefahr", "108", "Gefälle", "es folgt eine starke Gefällstrecke", "Vorher einen niedrigeren Gang wählen und die Motorbremse nutzen.", uk("steep-hill-down"))
S("steigung", "gefahr", "110", "Steigung", "es folgt eine starke Steigung", "Rechtzeitig in einen niedrigeren Gang schalten.", uk("steep-hill-up"))
S("unebene-fahrbahn", "gefahr", "112", "Unebene Fahrbahn", "die Fahrbahn ist uneben", "Langsamer fahren, damit das Fahrzeug nicht aufsetzt oder springt.", uk("uneven-road"))
S("schleudergefahr", "gefahr", "114", "Schleuder- oder Rutschgefahr bei Nässe oder Schmutz", "die Fahrbahn kann bei Nässe oder Schmutz glatt sein",
  "Langsamer fahren und ruckartiges Bremsen, Lenken und Gasgeben vermeiden.", uk("slippery-road"))
S("eisglaette", "gefahr", "101-51", "Schnee- oder Eisglätte", "die Fahrbahn kann durch Schnee oder Eis glatt sein",
  "Sehr vorsichtig fahren und den Abstand deutlich vergrößern.", uk("ice"))
S("verengte-fahrbahn", "gefahr", "120", "Verengte Fahrbahn", "die Fahrbahn wird auf beiden Seiten schmaler", "Langsamer fahren und auf Gegenverkehr achten.", uk("road-narrows"))
S("arbeitsstelle", "gefahr", "123", "Arbeitsstelle", "es folgt eine Baustelle", "Langsamer fahren und auf Arbeitende und Baufahrzeuge achten.", uk("road-works"))
S("ampel", "gefahr", "131", "Lichtzeichenanlage", "eine Ampel folgt", "Bremsbereit fahren; die Ampel kann auf Rot schalten.", uk("traffic-signals"))
S("fussgaenger", "gefahr", "133", "Fußgänger", "Fußgänger können die Fahrbahn betreten oder auf ihr gehen", "Langsamer fahren und auf Fußgänger achten.", uk("pedestrians"))
S("kinder", "gefahr", "136", "Kinder", "Kinder können auf die Fahrbahn laufen, zum Beispiel bei Schulen oder Spielplätzen",
  "Langsamer fahren und bremsbereit sein.", uk("children"))
S("radverkehr", "gefahr", "138", "Radverkehr", "Radfahrer kreuzen oder fahren auf die Fahrbahn ein", "Auf Radfahrer achten und genug Abstand halten.", uk("cycle-route"))
S("wildwechsel", "gefahr", "142", "Wildwechsel", "Wildtiere können die Fahrbahn überqueren, besonders in der Dämmerung",
  "Langsamer fahren und die Fahrbahnränder beobachten.", lambda: tri("<g transform='translate(50 54) scale(0.62) translate(-50 -50)'>%s</g>" % IE.deer(66, 34)))
S("bahnuebergang-schranke", "gefahr", "150", "Bahnübergang mit Schranken oder Halbschranken", "es folgt ein Bahnübergang mit Schranken",
  "Langsamer fahren und auf die Schranken und das Lichtzeichen achten.", uk("level-crossing-barrier"))
S("bahnuebergang", "gefahr", "151", "Unbeschrankter Bahnübergang", "es folgt ein Bahnübergang ohne Schranken",
  "Langsamer fahren und vor dem Andreaskreuz nach Zügen sehen.", uk("level-crossing-no-barrier"))
S("bake-3", "gefahr", "156-10", "Dreistreifige Bake", "der Bahnübergang ist noch etwa 240 Meter entfernt", "Langsamer werden und auf den Bahnübergang einstellen.",
  lambda: bake(3))
S("bake-1", "gefahr", "162-10", "Einstreifige Bake", "der Bahnübergang ist noch etwa 80 Meter entfernt", "Bremsbereit an den Bahnübergang heranfahren.",
  lambda: bake(1))

# ---------------------------------------------------------------- Vorschriftzeichen (Anlage 2)
S("andreaskreuz", "vorschrift", "201", "Andreaskreuz", "Schienenfahrzeuge haben am Bahnübergang Vorrang",
  "Schienenfahrzeugen den Vorrang lassen und bei Gefahr vor dem Andreaskreuz warten.", andreas)
S("vorfahrt-gewaehren", "vorschrift", "205", "Vorfahrt gewähren!", "du musst den Fahrzeugen auf der kreuzenden Straße Vorfahrt gewähren",
  "Langsam heranfahren, wenn nötig anhalten, und die Vorfahrt gewähren.", give_way)
S("stop", "vorschrift", "206", "Halt. Vorfahrt gewähren!", "du musst an der Haltlinie anhalten und Vorfahrt gewähren",
  "Immer anhalten – an der Haltlinie oder dort, wo man die Straße überblicken kann – und dann Vorfahrt gewähren.",
  lambda: octagon() + T(50, 59, "STOP", 25, WHT))
S("rechts-abbiegen", "vorschrift", "209", "Vorgeschriebene Fahrtrichtung rechts", "du musst nach rechts abbiegen", "Hier nach rechts abbiegen.",
  lambda: mirror(uk("turn-left")()))
S("geradeaus", "vorschrift", "209-30", "Vorgeschriebene Fahrtrichtung geradeaus", "du musst geradeaus fahren", "Geradeaus weiterfahren, nicht abbiegen.", uk("ahead-only"))
S("rechts-vorbei", "vorschrift", "222", "Vorgeschriebene Vorbeifahrt rechts", "du musst rechts an dem Hindernis oder der Insel vorbeifahren",
  "Rechts an dem Zeichen vorbeifahren.", lambda: mirror(uk("keep-left")()))
S("kreisverkehr", "vorschrift", "215", "Kreisverkehr", "es folgt ein Kreisverkehr; wer im Kreis fährt, hat Vorfahrt (zusammen mit Zeichen 205)",
  "Ohne zu blinken einfahren, im Kreis gegen den Uhrzeigersinn fahren und beim Ausfahren rechts blinken.",
  lambda: blue(UK.circ_arrows(WHT, 50, 50, 19, False, 6, 12)))
S("radweg", "vorschrift", "237", "Radweg", "dieser Weg ist ein Radweg; Radfahrer müssen ihn benutzen", "Nicht mit dem Auto auf den Radweg fahren.",
  lambda: blue(bike(30, 64, 1.0, WHT)))
S("gehweg", "vorschrift", "239", "Gehweg", "dieser Weg ist nur für Fußgänger", "Nicht mit Fahrzeugen auf dem Gehweg fahren.",
  lambda: blue(person(52, 22, 1.1, WHT)))
S("verbot-fahrzeuge", "vorschrift", "250", "Verbot für Fahrzeuge aller Art", "Fahrzeuge aller Art dürfen hier nicht fahren",
  "Nicht einfahren; Fahrräder dürfen geschoben werden.", lambda: ring())
S("verbot-rad", "vorschrift", "254", "Verbot für Radverkehr", "Radfahrer dürfen hier nicht fahren", "Als Radfahrer nicht fahren, sondern schieben.", uk("no-cycling"))
S("verbot-fussgaenger", "vorschrift", "259", "Verbot für Fußgänger", "Fußgänger dürfen hier nicht gehen", "Als Fußgänger einen anderen Weg wählen.", uk("no-pedestrians"))
S("verbot-einfahrt", "vorschrift", "267", "Verbot der Einfahrt", "du darfst aus dieser Richtung nicht in die Straße einfahren",
  "Nicht einfahren und einen anderen Weg wählen.", uk("no-entry"))
for v in (30, 50, 70, 100):
    S("tempo-%d" % v, "vorschrift", "274", "Zulässige Höchstgeschwindigkeit %d km/h" % v, "du darfst höchstens %d km/h fahren" % v,
      "Nicht schneller als %d km/h fahren und langsamer, wenn es die Verhältnisse verlangen." % v, speed(v))
S("ueberholverbot", "vorschrift", "276", "Überholverbot für Kraftfahrzeuge aller Art", "du darfst mehrspurige Kraftfahrzeuge und Krafträder mit Beiwagen nicht überholen",
  "Hinter dem vorausfahrenden Fahrzeug bleiben, bis das Verbot endet.", lambda: ring(car_rear(25, 37, RED) + car_rear(53, 37, BLK)))
S("ende-verbote", "vorschrift", "282", "Ende sämtlicher Streckenverbote", "alle Streckenverbote wie Höchstgeschwindigkeit und Überholverbot enden hier",
  "Wieder die allgemeinen Regeln beachten, zum Beispiel 100 km/h außerorts.", end_all)
S("haltverbot", "vorschrift", "283", "Absolutes Haltverbot", "du darfst hier auf der Fahrbahn nicht halten", "Nicht halten, auch nicht kurz zum Ein- oder Aussteigen.",
  uk("no-stopping"))
S("eingeschraenktes-haltverbot", "vorschrift", "286", "Eingeschränktes Haltverbot", "du darfst hier höchstens drei Minuten halten, außer zum Ein- oder Aussteigen oder Be- oder Entladen",
  "Nicht länger als drei Minuten halten, außer zum Ein- oder Aussteigen oder zum Be- oder Entladen.", uk("no-waiting"))
S("zone-30", "vorschrift", "274.1", "Beginn einer Tempo-30-Zone", "in der ganzen Zone darfst du höchstens 30 km/h fahren; meist gilt rechts vor links",
  "In der ganzen Zone höchstens 30 km/h fahren und mit „rechts vor links“ rechnen.", zone30)

# ---------------------------------------------------------------- Richtzeichen (Anlage 3)
S("vorfahrt", "richt", "301", "Vorfahrt", "du hast an der nächsten Kreuzung oder Einmündung Vorfahrt", "Weiterfahren, aber trotzdem aufmerksam bleiben.", bar301)
S("vorfahrtstrasse", "richt", "306", "Vorfahrtstraße", "du bist auf einer Vorfahrtstraße und hast an allen folgenden Kreuzungen Vorfahrt",
  "Weiterfahren und auf Fahrzeuge achten, die die Vorfahrt nicht beachten.", priority_road)
S("ende-vorfahrtstrasse", "richt", "307", "Ende der Vorfahrtstraße", "die Vorfahrtstraße endet hier", "Mit neuen Vorfahrtregeln rechnen, oft gilt wieder rechts vor links.",
  lambda: priority_road(True))
S("ortstafel", "richt", "310", "Ortstafel (Anfang)", "hier beginnt eine geschlossene Ortschaft; es gilt höchstens 50 km/h",
  "Auf höchstens 50 km/h abbremsen.", town)
S("ortsende", "richt", "311", "Ortstafel (Ende)", "hier endet die geschlossene Ortschaft; außerorts gilt höchstens 100 km/h",
  "Außerorts höchstens 100 km/h fahren, wenn nichts anderes angezeigt ist.", lambda: town(True))
S("parken", "richt", "314", "Parken", "hier ist das Parken erlaubt", "Hier parken und Zusatzzeichen, etwa zur Parkdauer, beachten.", p_sign)
S("autobahn", "richt", "330.1", "Autobahn", "hier beginnt die Autobahn", "Nur mit einem Fahrzeug weiterfahren, das schneller als 60 km/h fahren kann und darf.", uk("start-motorway"))
S("ende-autobahn", "richt", "330.2", "Ende der Autobahn", "hier endet die Autobahn", "Mit Gegenverkehr und neuen Geschwindigkeitsregeln rechnen.", uk("end-motorway"))
S("kraftfahrstrasse", "richt", "331.1", "Kraftfahrstraße", "hier beginnt eine Kraftfahrstraße", "Nur mit Kraftfahrzeugen über 60 km/h Höchstgeschwindigkeit befahren.", kfz_road)
S("fussgaengerueberweg", "richt", "350", "Fußgängerüberweg", "hier ist ein Fußgängerüberweg (Zebrastreifen)",
  "Mit mäßiger Geschwindigkeit heranfahren und Fußgängern das Überqueren ermöglichen.", crossing350)
S("sackgasse", "richt", "357", "Sackgasse", "die Straße ist für Fahrzeuge eine Sackgasse", "Nur hineinfahren, wenn du dort wenden willst oder ein Ziel hast.", dead_end)
S("verkehrsberuhigt", "richt", "325.1", "Beginn eines verkehrsberuhigten Bereichs", "hier gilt Schrittgeschwindigkeit; Fußgänger dürfen die ganze Straße benutzen",
  "Mit Schrittgeschwindigkeit fahren und Fußgänger nicht behindern.", calm)
S("einbahnstrasse", "vorschrift", "220", "Einbahnstraße", "die Straße darf nur in Pfeilrichtung befahren werden", "Nur in Pfeilrichtung fahren.", one_way)
S("gruenpfeil", "andere", "720", "Grünpfeil", "du darfst bei Rot nach dem Anhalten rechts abbiegen",
  "Bei Rot an der Haltlinie anhalten, dann nur ohne Behinderung anderer rechts abbiegen.", green_arrow)

GROUP_NAMES = {"gefahr": "ein Gefahrzeichen", "vorschrift": "ein Vorschriftzeichen", "richt": "ein Richtzeichen"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='Verkehrszeichen'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='vier Verkehrszeichen A bis D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


# ---------- Ampeln ----------
LIGHTS = [
    ("rot", ["on", None, None], "Rot", "Vor der Haltlinie anhalten und warten."),
    ("rot-gelb", ["on", "on", None], "Rot und Gelb zugleich", "Stehen bleiben; gleich kommt Grün, aber noch nicht losfahren."),
    ("gruen", [None, None, "on"], "Grün", "Fahren, wenn der Weg frei ist, und beim Abbiegen auf Fußgänger und Radfahrer achten."),
    ("gelb", [None, "on", None], "Gelb", "Vor der Kreuzung auf das nächste Zeichen warten, wenn das ohne Gefahr möglich ist."),
    ("rot-pfeil", ["on", None, "right"], "Rot mit grünem Pfeil nach rechts (Lichtpfeil)", "Nach rechts abbiegen ist erlaubt; der Pfeil gibt diese Richtung frei."),
]


def light_svg(states):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='Ampel'>%s</svg></div>" % light(states, False)


# ---------- Fahrbahnmarkierungen (Rechtsverkehr, du fährst rechts nach oben) ----------
CENTRE = {
    "durchgezogen": ("eine durchgezogene Linie (Fahrstreifenbegrenzung)", "S", False),
    "doppelt": ("eine doppelte durchgezogene Linie", "SS", False),
    "unterbrochen": ("eine unterbrochene Linie (Leitlinie)", "B", True),
    "einseitig-leit": ("eine einseitige Fahrstreifenbegrenzung, auf deiner Seite unterbrochen", "BS", True),
    "einseitig-voll": ("eine einseitige Fahrstreifenbegrenzung, auf deiner Seite durchgezogen", "SB", False),
}


def centre_svg(kind):
    """Zweispurige Straße von oben; du fährst rechts nach oben (blaues Auto). pat[0] = Linie auf deiner (rechten) Seite."""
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
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='Straße von oben mit Mittelmarkierung'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
