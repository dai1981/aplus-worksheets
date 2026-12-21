# -*- coding: utf-8 -*-
"""
Signale für die Führerausweis-Theorie in der Schweiz (drv.py ch), gezeichnet in einem 100 x 100 Feld.
Gruppen nach der Signalisationsverordnung (SSV): Gefahrensignale, Vorschriftsignale, Vortrittssignale, Hinweissignale.
Die Zeichnungen kommen meist aus de_drv_signs; Autobahn- und Autostrassensignale sind grün, die Ortstafel auf Hauptstrassen blau.
  SIGNS[key]: group, name, meaning, action.  sign(key), one(key), board([keys]) wie in de_drv_signs.
"""
import de_drv_signs as DE
import uk_drv_signs as UK
from us_dmv_signs import T, poly, rect, circ, path, octagon, person, car, bike, light

RED, BLU, GRN, BLK, WHT, YEL = UK.RED, UK.BLU, UK.GRN, UK.BLK, UK.WHT, UK.YEL
ring, blue, tri = UK.ring, UK.blue, UK.tri
GRY = "#555"

SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


def de(k):
    return DE.SIGNS[k]["draw"]


def uk(k):
    return UK.SIGNS[k]["draw"]


def green(f):
    return lambda: f().replace(BLU, GRN)


def town(main=True, end=False):
    bg, fg = (BLU, WHT) if main else (WHT, BLK)
    g = rect(4, 24, 92, 52, bg, BLK if not main else WHT, 2, 4) + T(50, 50, "Neudorf", 17, fg) + T(50, 66, "Kanton Musterberg", 8, fg)
    if end:
        g += path("M10 72L90 28", RED, 6)
    return g


def zone(txt):
    return (rect(6, 10, 88, 80, WHT, GRY, 1.5, 6) + circ(50, 42, 26, RED) + circ(50, 42, 19, WHT)
            + T(50, 52, txt, 25) + T(50, 84, "ZONE", 15))


def meeting_zone():
    return (rect(6, 8, 88, 84, BLU, WHT, 2, 6) + person(30, 22, 0.7, WHT) + bike(48, 52, 0.55, WHT)
            + car(56, 32, 0.6, WHT, BLU) + circ(50, 74, 11, WHT) + circ(50, 74, 8.5, RED) + circ(50, 74, 6.5, WHT) + T(50, 78, "20", 9))


def postauto():
    return (rect(10, 10, 80, 80, YEL, BLK, 2, 6)
            + path("M22 50C30 38 44 38 50 50S70 62 78 50", BLK, 6) + circ(22, 50, 6, BLK))


def no_parking():
    return circ(50, 50, 46, RED) + circ(50, 50, 37, BLU) + path("M24 24L76 76", RED, 9)


def no_stopping():
    return circ(50, 50, 46, RED) + circ(50, 50, 37, BLU) + path("M24 24L76 76M76 24L24 76", RED, 9)


def end_speed(v):
    return circ(50, 50, 47, WHT, GRY, 1.5) + T(50, 63, str(v), 36 if v < 100 else 28, "#999") + path("M18 78L82 22", "#333", 4)


def end_overtake():
    return (circ(50, 50, 47, WHT, GRY, 1.5) + DE.car_rear(25, 37, "#999") + DE.car_rear(53, 37, "#999")
            + path("M18 78L82 22", "#333", 4))


# ---------------------------------------------------------------- Gefahrensignale
S("gefahrstelle", "gefahr", "Andere Gefahren", "eine Gefahr folgt, für die es kein eigenes Signal gibt; eine Zusatztafel kann sie genauer angeben",
  "Langsamer fahren und auf die angezeigte Gefahr achten.", de("gefahrstelle"))
S("rechtsvortritt", "gefahr", "Verzweigung mit Rechtsvortritt", "an der nächsten Verzweigung gilt der Rechtsvortritt",
  "Langsam heranfahren und Fahrzeugen von rechts den Vortritt lassen.", de("kreuzung-rechts"))
S("kurve-rechts", "gefahr", "Rechtskurve", "es folgt eine Rechtskurve", "Vor der Kurve die Geschwindigkeit verringern.", de("kurve-rechts"))
S("doppelkurve", "gefahr", "Doppelkurve", "es folgen zwei Kurven, die erste nach links", "Rechtzeitig langsamer fahren.", de("doppelkurve"))
S("gefaelle", "gefahr", "Gefährliches Gefälle", "es folgt ein starkes Gefälle", "Vorher einen niedrigeren Gang wählen und die Motorbremse nutzen.", de("gefaelle"))
S("steigung", "gefahr", "Starke Steigung", "es folgt eine starke Steigung", "Rechtzeitig in einen niedrigeren Gang schalten.", de("steigung"))
S("schlechte-fahrbahn", "gefahr", "Unebene Fahrbahn", "die Fahrbahn ist uneben", "Langsamer fahren, damit das Fahrzeug nicht aufsetzt oder springt.",
  de("unebene-fahrbahn"))
S("schleudergefahr", "gefahr", "Schleudergefahr", "die Fahrbahn kann bei Nässe oder Schmutz glatt sein",
  "Langsamer fahren und ruckartiges Bremsen, Lenken und Gasgeben vermeiden.", de("schleudergefahr"))
S("engpass", "gefahr", "Engpass", "die Fahrbahn wird auf beiden Seiten schmaler", "Langsamer fahren und auf Gegenverkehr achten.", de("verengte-fahrbahn"))
S("baustelle", "gefahr", "Baustelle", "es folgt eine Baustelle", "Langsamer fahren und auf Arbeitende und Baumaschinen achten.", de("arbeitsstelle"))
S("lichtsignale", "gefahr", "Lichtsignale", "ein Lichtsignal folgt", "Bremsbereit fahren; das Lichtsignal kann auf Rot wechseln.", de("ampel"))
S("fussgaenger", "gefahr", "Fussgänger", "Fussgänger können auf die Fahrbahn treten oder auf ihr gehen", "Langsamer fahren und auf Fussgänger achten.",
  de("fussgaenger"))
S("kinder", "gefahr", "Kinder", "Kinder können auf die Fahrbahn laufen, zum Beispiel bei Schulen oder Spielplätzen",
  "Langsamer fahren und bremsbereit sein.", de("kinder"))
S("radfahrer", "gefahr", "Radfahrer", "Radfahrer kreuzen oder fahren auf die Fahrbahn", "Auf Velofahrer achten und genug seitlichen Abstand halten.", de("radverkehr"))
S("wildwechsel", "gefahr", "Wildwechsel", "Wildtiere können die Fahrbahn überqueren, besonders in der Dämmerung",
  "Langsamer fahren und die Fahrbahnränder beobachten.", de("wildwechsel"))
S("bahnuebergang-schranke", "gefahr", "Bahnübergang mit Schranken", "es folgt ein Bahnübergang mit Schranken oder Halbschranken",
  "Langsamer fahren und auf die Schranken und das Lichtsignal achten.", de("bahnuebergang-schranke"))
S("bahnuebergang", "gefahr", "Bahnübergang ohne Schranken", "es folgt ein Bahnübergang ohne Schranken",
  "Langsamer fahren und vor dem Andreaskreuz nach Zügen sehen.", de("bahnuebergang"))

# ---------------------------------------------------------------- Vorschriftsignale
S("fahrverbot", "vorschrift", "Allgemeines Fahrverbot in beiden Richtungen", "Fahrzeuge aller Art dürfen hier nicht fahren",
  "Nicht hineinfahren; Velos dürfen geschoben werden.", de("verbot-fahrzeuge"))
S("einfahrt-verboten", "vorschrift", "Einfahrt verboten", "du darfst aus dieser Richtung nicht in die Strasse einfahren",
  "Nicht einfahren und einen anderen Weg wählen.", de("verbot-einfahrt"))
S("fahrtrichtung-rechts", "vorschrift", "Fahrtrichtung rechts", "du musst nach rechts abbiegen", "Hier nach rechts abbiegen.", de("rechts-abbiegen"))
S("geradeaus", "vorschrift", "Fahrtrichtung geradeaus", "du musst geradeaus fahren", "Geradeaus weiterfahren, nicht abbiegen.", de("geradeaus"))
S("hindernis-rechts", "vorschrift", "Hindernis rechts umfahren", "du musst rechts an der Insel oder dem Hindernis vorbeifahren",
  "Rechts am Signal vorbeifahren.", de("rechts-vorbei"))
S("kreisel", "vorschrift", "Kreisverkehrsplatz", "es folgt ein Kreisel; wer im Kreisel fährt, hat Vortritt",
  "Vor der Einfahrt dem Verkehr im Kreisel den Vortritt lassen, im Gegenuhrzeigersinn fahren und beim Ausfahren rechts blinken.", de("kreisverkehr"))
S("radweg", "vorschrift", "Radweg", "dieser Weg ist ein Radweg; Velofahrer müssen ihn benutzen", "Nicht mit dem Auto auf den Radweg fahren.", de("radweg"))
S("fussweg", "vorschrift", "Fussweg", "dieser Weg ist nur für Fussgänger", "Nicht mit Fahrzeugen auf dem Fussweg fahren.", de("gehweg"))
S("verbot-velo", "vorschrift", "Verbot für Fahrräder und Motorfahrräder", "Velos und Mofas dürfen hier nicht fahren", "Als Velofahrer nicht fahren, sondern schieben.",
  de("verbot-rad"))
for v in (30, 50, 60, 80, 100):
    S("tempo-%d" % v, "vorschrift", "Höchstgeschwindigkeit %d" % v, "du darfst höchstens %d km/h fahren" % v,
      "Nicht schneller als %d km/h fahren und langsamer, wenn es die Verhältnisse verlangen." % v, DE.speed(v))
S("ende-tempo-80", "vorschrift", "Ende der Höchstgeschwindigkeit 80", "die Höchstgeschwindigkeit 80 endet; es gilt wieder die allgemeine Höchstgeschwindigkeit",
  "Wieder die allgemeine Höchstgeschwindigkeit beachten, zum Beispiel 80 km/h ausserorts.", lambda: end_speed(80))
S("ueberholverbot", "vorschrift", "Überholen verboten", "du darfst Motorwagen nicht überholen",
  "Hinter dem vorausfahrenden Motorwagen bleiben, bis das Verbot endet.", de("ueberholverbot"))
S("ende-ueberholverbot", "vorschrift", "Ende des Überholverbots", "das Überholverbot endet hier",
  "Überholen ist wieder erlaubt, wenn die Sicht frei ist und keine Linie es verbietet.", end_overtake)
S("halten-verboten", "vorschrift", "Halten verboten", "du darfst hier nicht halten, auch nicht kurz zum Ein- oder Aussteigen",
  "Nicht anhalten, ausser im Stau oder wenn ein Lichtsignal oder die Polizei es verlangt.", no_stopping)
S("parkieren-verboten", "vorschrift", "Parkieren verboten", "du darfst hier nicht parkieren; kurzes Halten zum Ein- und Aussteigen oder Güterumschlag ist erlaubt",
  "Nicht parkieren; nur kurz halten, um Personen ein- oder aussteigen zu lassen oder Waren ein- oder auszuladen.", no_parking)
S("zone-30", "vorschrift", "Tempo-30-Zone", "in der ganzen Zone darfst du höchstens 30 km/h fahren; meist gilt der Rechtsvortritt",
  "In der ganzen Zone höchstens 30 km/h fahren und mit dem Rechtsvortritt rechnen.", lambda: zone("30"))
S("begegnungszone", "vorschrift", "Begegnungszone", "Fussgänger dürfen die ganze Fahrbahn benutzen und haben Vortritt; es gilt höchstens 20 km/h",
  "Höchstens 20 km/h fahren, Fussgängern den Vortritt lassen und nur auf markierten Feldern parkieren.", meeting_zone)
S("postautostrasse", "vorschrift", "Bergpoststrasse", "auf dieser Bergstrasse musst du den Weisungen der Postautos folgen",
  "Den Postautos und den Weisungen ihrer Fahrer folgen; Postautos haben Vortritt.", postauto)

# ---------------------------------------------------------------- Vortrittssignale
S("stop", "vortritt", "Stop", "du musst anhalten und den Vortritt gewähren",
  "Immer an der Haltelinie anhalten und dann den Fahrzeugen auf der Strasse mit Vortritt den Vortritt lassen.", de("stop"))
S("kein-vortritt", "vortritt", "Kein Vortritt", "du musst den Fahrzeugen auf der kreuzenden Strasse den Vortritt gewähren",
  "Langsam heranfahren, wenn nötig anhalten, und den Vortritt gewähren.", de("vorfahrt-gewaehren"))
S("hauptstrasse", "vortritt", "Hauptstrasse", "du bist auf einer Hauptstrasse und hast an den folgenden Verzweigungen Vortritt",
  "Weiterfahren und auf Fahrzeuge achten, die den Vortritt nicht beachten.", de("vorfahrtstrasse"))
S("ende-hauptstrasse", "vortritt", "Ende der Hauptstrasse", "die Hauptstrasse endet; danach gelten andere Vortrittsregeln, oft der Rechtsvortritt",
  "Mit neuen Vortrittsregeln rechnen, oft gilt wieder der Rechtsvortritt.", de("ende-vorfahrtstrasse"))
S("verzweigung-nebenstrasse", "vortritt", "Verzweigung mit Strasse ohne Vortritt", "du hast an der nächsten Verzweigung Vortritt",
  "Weiterfahren, aber trotzdem aufmerksam bleiben.", de("vorfahrt"))
S("andreaskreuz", "vortritt", "Andreaskreuz", "Schienenfahrzeuge haben am Bahnübergang Vortritt",
  "Den Zügen den Vortritt lassen und bei Gefahr vor dem Andreaskreuz warten.", de("andreaskreuz"))

# ---------------------------------------------------------------- Hinweissignale
S("autobahn", "hinweis", "Autobahn", "hier beginnt die Autobahn; es gilt höchstens 120 km/h, und du brauchst eine Vignette",
  "Nur mit einem Motorfahrzeug weiterfahren, das mindestens 80 km/h fahren kann und darf.", green(uk("start-motorway")))
S("ende-autobahn", "hinweis", "Ende der Autobahn", "hier endet die Autobahn", "Mit Gegenverkehr und tieferen Geschwindigkeiten rechnen.", green(uk("end-motorway")))
S("autostrasse", "hinweis", "Autostrasse", "hier beginnt eine Autostrasse; es gilt höchstens 100 km/h",
  "Nur mit einem Motorfahrzeug weiterfahren, das mindestens 80 km/h fahren kann und darf.", green(de("kraftfahrstrasse")))
S("ortsbeginn", "hinweis", "Ortsbeginn auf Hauptstrassen", "hier beginnt eine Ortschaft; es gilt höchstens 50 km/h",
  "Auf höchstens 50 km/h abbremsen.", lambda: town(True))
S("ortsende", "hinweis", "Ortsende auf Hauptstrassen", "hier endet die Ortschaft; ausserorts gilt höchstens 80 km/h",
  "Ausserorts höchstens 80 km/h fahren, wenn nichts anderes signalisiert ist.", lambda: town(True, True))
S("ortsbeginn-neben", "hinweis", "Ortsbeginn auf Nebenstrassen", "hier beginnt eine Ortschaft auf einer Nebenstrasse; es gilt höchstens 50 km/h",
  "Auf höchstens 50 km/h abbremsen.", lambda: town(False))
S("parkieren", "hinweis", "Parkieren gestattet", "hier ist das Parkieren erlaubt", "Hier parkieren und Zusatztafeln, etwa zur Parkdauer, beachten.", de("parken"))
S("fussgaengerstreifen", "hinweis", "Standort eines Fussgängerstreifens", "hier ist ein Fussgängerstreifen",
  "Besonders vorsichtig heranfahren und Fussgängern das Überqueren ermöglichen.", de("fussgaengerueberweg"))
S("sackgasse", "hinweis", "Sackgasse", "die Strasse ist für Fahrzeuge eine Sackgasse", "Nur hineinfahren, wenn du dort wenden willst oder ein Ziel hast.",
  de("sackgasse"))
S("einbahnstrasse", "hinweis", "Einbahnstrasse", "die Strasse darf nur in Pfeilrichtung befahren werden", "Nur in Pfeilrichtung fahren.",
  lambda: DE.one_way().replace("Einbahnstraße", "Einbahnstrasse"))

GROUP_NAMES = {"gefahr": "ein Gefahrensignal", "vorschrift": "ein Vorschriftsignal", "vortritt": "ein Vortrittssignal", "hinweis": "ein Hinweissignal"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='Signal'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='vier Signale A bis D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


LIGHTS = [
    ("rot", ["on", None, None], "Rot", "Vor der Haltelinie anhalten und warten."),
    ("rot-gelb", ["on", "on", None], "Rot und Gelb zugleich", "Stehen bleiben; gleich kommt Grün, aber noch nicht losfahren."),
    ("gruen", [None, None, "on"], "Grün", "Fahren, wenn der Weg frei ist, und beim Abbiegen auf Fussgänger und Velofahrer achten."),
    ("gelb", [None, "on", None], "Gelb", "Anhalten, wenn das noch sicher möglich ist; sonst die Verzweigung zügig räumen."),
    ("rot-pfeil", ["on", None, "right"], "Rot mit grünem Pfeil nach rechts", "Nach rechts abbiegen ist erlaubt; der grüne Pfeil gibt diese Richtung frei."),
]


def light_svg(states):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='Lichtsignal'>%s</svg></div>" % light(states, False)


CENTRE = {
    "sicherheitslinie": ("eine Sicherheitslinie (durchgezogen)", "S", False),
    "doppelt": ("eine doppelte Sicherheitslinie", "SS", False),
    "leitlinie": ("eine Leitlinie (unterbrochen)", "B", True),
    "einseitig-leit": ("eine Sicherheitslinie mit Leitlinie, auf deiner Seite unterbrochen", "BS", True),
    "einseitig-voll": ("eine Sicherheitslinie mit Leitlinie, auf deiner Seite durchgezogen", "SB", False),
}


def centre_svg(kind):
    old = DE.CENTRE
    DE.CENTRE = {k: v for k, v in [(kind, CENTRE[kind])]}
    try:
        return DE.centre_svg(kind).replace("Mittelmarkierung", "Mittellinie")
    finally:
        DE.CENTRE = old


def may_cross(kind):
    return CENTRE[kind][2]
