# -*- coding: utf-8 -*-
"""
Verkehrszeichen für die Führerschein-Theorie in Österreich (drv.py at), gezeichnet in einem 100 x 100 Feld.
Gruppen nach der StVO 1960: Gefahrenzeichen (§ 50), Vorschriftszeichen (§ 52), Vorrangzeichen (§ 52 lit. c), Hinweiszeichen (§ 53).
Die Zeichnungen kommen aus de_drv_signs, ch_drv_signs und uk_drv_signs.
  SIGNS[key]: group, name, meaning, action.  sign(key), one(key), board([keys]) wie in ch_drv_signs.
"""
import de_drv_signs as DE
import ch_drv_signs as CH
import uk_drv_signs as UK
from us_dmv_signs import T, rect, circ, path, person, light

RED, BLU, GRN, BLK, WHT, YEL = UK.RED, UK.BLU, UK.GRN, UK.BLK, UK.WHT, UK.YEL
GRY = "#555"
SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


def de(k):
    return DE.SIGNS[k]["draw"]


def ch(k):
    return CH.SIGNS[k]["draw"]


def uk(k):
    return UK.SIGNS[k]["draw"]


def wohnstrasse():
    return (rect(6, 8, 88, 84, BLU, WHT, 2, 6) + person(24, 24, 0.7, WHT) + person(70, 28, 0.55, WHT)
            + T(50, 82, "WOHNSTRASSE", 9, WHT).replace("WOHNSTRASSE", "WOHNSTRASSE"))


def kurzparkzone():
    return (rect(6, 8, 88, 84, WHT, GRY, 1.5, 6) + circ(50, 36, 22, RED) + circ(50, 36, 16, BLU)
            + path("M36 22L64 50", RED, 6) + T(50, 72, "KURZPARK", 11) + T(50, 86, "ZONE", 11))


def vorrang_geben():
    return de("vorfahrt-gewaehren")()


# ---------------------------------------------------------------- Gefahrenzeichen
S("gefahr", "gefahr", "Andere Gefahren", "eine Gefahr folgt, für die es kein eigenes Zeichen gibt; eine Zusatztafel kann sie genauer angeben",
  "Langsamer fahren und auf die angezeigte Gefahr achten.", de("gefahrstelle"))
S("kreuzung", "gefahr", "Kreuzung", "es folgt eine Kreuzung; ohne weiteres Zeichen gilt dort die Rechtsregel",
  "Langsam heranfahren und Fahrzeugen von rechts den Vorrang geben.", de("kreuzung-rechts"))
S("kurve", "gefahr", "Kurve", "es folgt eine gefährliche Kurve", "Vor der Kurve die Geschwindigkeit verringern.", de("kurve-rechts"))
S("doppelkurve", "gefahr", "Doppelkurve", "es folgen zwei gefährliche Kurven, die erste nach links", "Rechtzeitig langsamer fahren.", de("doppelkurve"))
S("gefaelle", "gefahr", "Gefährliches Gefälle", "es folgt ein starkes Gefälle", "Vorher einen niedrigeren Gang wählen und die Motorbremse nutzen.", de("gefaelle"))
S("steigung", "gefahr", "Starke Steigung", "es folgt eine starke Steigung", "Rechtzeitig in einen niedrigeren Gang schalten.", de("steigung"))
S("querrinne", "gefahr", "Querrinne oder Aufwölbung", "die Fahrbahn hat eine Querrinne oder Aufwölbung", "Langsamer fahren, damit das Fahrzeug nicht aufsetzt oder springt.",
  de("unebene-fahrbahn"))
S("schleudergefahr", "gefahr", "Schleudergefahr", "die Fahrbahn kann bei Nässe oder Schmutz besonders rutschig sein",
  "Langsamer fahren und ruckartiges Bremsen, Lenken und Gasgeben vermeiden.", de("schleudergefahr"))
S("fahrbahnverengung", "gefahr", "Fahrbahnverengung", "die Fahrbahn wird schmaler", "Langsamer fahren und auf Gegenverkehr achten.", de("verengte-fahrbahn"))
S("baustelle", "gefahr", "Baustelle", "es folgt eine Baustelle", "Langsamer fahren und auf Arbeitende und Baumaschinen achten.", de("arbeitsstelle"))
S("ampel", "gefahr", "Ampel", "es folgt eine Ampel (Lichtzeichen)", "Bremsbereit fahren; die Ampel kann auf Gelb oder Rot wechseln.", de("ampel"))
S("fussgaengeruebergang", "gefahr", "Fußgängerübergang", "es folgt ein Schutzweg", "Langsamer fahren und auf Fußgänger achten, die den Schutzweg benützen wollen.",
  de("fussgaenger"))
S("kinder", "gefahr", "Kinder", "Kinder können auf die Fahrbahn laufen, zum Beispiel bei Schulen oder Spielplätzen",
  "Langsamer fahren und bremsbereit sein.", de("kinder"))
S("radfahrer", "gefahr", "Radfahrer kreuzen", "Radfahrer kreuzen die Fahrbahn oder fahren auf sie ein",
  "Auf Radfahrer achten und genug seitlichen Abstand halten.", de("radverkehr"))
S("wildwechsel", "gefahr", "Wildwechsel", "Wildtiere können die Fahrbahn überqueren, besonders in der Dämmerung",
  "Langsamer fahren und die Fahrbahnränder beobachten.", de("wildwechsel"))
S("bahn-schranken", "gefahr", "Eisenbahnkreuzung mit Schranken", "es folgt eine Eisenbahnkreuzung mit Schranken oder Halbschranken",
  "Langsamer fahren und auf die Schranken und das Lichtzeichen achten.", de("bahnuebergang-schranke"))
S("bahn-ohne", "gefahr", "Eisenbahnkreuzung ohne Schranken", "es folgt eine Eisenbahnkreuzung ohne Schranken",
  "Langsamer fahren und vor dem Andreaskreuz nach Zügen sehen.", de("bahnuebergang"))

# ---------------------------------------------------------------- Vorschriftszeichen
S("fahrverbot", "vorschrift", "Fahrverbot in beiden Richtungen", "Fahrzeuge aller Art dürfen hier nicht fahren",
  "Nicht hineinfahren; Fahrräder dürfen geschoben werden.", de("verbot-fahrzeuge"))
S("einfahrt-verboten", "vorschrift", "Einfahrt verboten", "du darfst aus dieser Richtung nicht in die Straße einfahren",
  "Nicht einfahren und einen anderen Weg wählen.", de("verbot-einfahrt"))
S("rechts", "vorschrift", "Vorgeschriebene Fahrtrichtung rechts", "du musst nach rechts fahren", "Hier nach rechts abbiegen.", de("rechts-abbiegen"))
S("geradeaus", "vorschrift", "Vorgeschriebene Fahrtrichtung geradeaus", "du musst geradeaus fahren", "Geradeaus weiterfahren, nicht abbiegen.", de("geradeaus"))
S("rechts-vorbei", "vorschrift", "Vorgeschriebene Fahrtrichtung rechts vorbei", "du musst rechts an der Insel oder dem Hindernis vorbeifahren",
  "Rechts am Zeichen vorbeifahren.", de("rechts-vorbei"))
S("radweg", "vorschrift", "Radweg", "dieser Weg ist ein Radweg", "Nicht mit dem Auto auf den Radweg fahren.", de("radweg"))
S("gehweg", "vorschrift", "Gehweg", "dieser Weg ist nur für Fußgänger", "Nicht mit Fahrzeugen auf dem Gehweg fahren.", de("gehweg"))
S("verbot-rad", "vorschrift", "Fahrverbot für Fahrräder", "Radfahrer dürfen hier nicht fahren", "Als Radfahrer nicht fahren, sondern schieben.", de("verbot-rad"))
for v in (30, 50, 70, 100):
    S("tempo-%d" % v, "vorschrift", "Geschwindigkeitsbeschränkung %d" % v, "du darfst höchstens %d km/h fahren" % v,
      "Nicht schneller als %d km/h fahren und langsamer, wenn es die Verhältnisse verlangen." % v, DE.speed(v))
S("ende-tempo-70", "vorschrift", "Ende der Geschwindigkeitsbeschränkung 70", "die Beschränkung auf 70 km/h endet; es gilt wieder die allgemeine Höchstgeschwindigkeit",
  "Wieder die allgemeine Höchstgeschwindigkeit beachten, zum Beispiel 100 km/h auf Freilandstraßen.", lambda: CH.end_speed(70))
S("ueberholverbot", "vorschrift", "Überholen verboten", "du darfst mehrspurige Kraftfahrzeuge nicht links überholen",
  "Hinter dem vorausfahrenden Fahrzeug bleiben, bis das Verbot endet.", de("ueberholverbot"))
S("ende-ueberholverbot", "vorschrift", "Ende des Überholverbots", "das Überholverbot endet hier",
  "Überholen ist wieder erlaubt, wenn die Sicht frei ist und keine Sperrlinie es verbietet.", CH.end_overtake)
S("halten-parken-verboten", "vorschrift", "Halten und Parken verboten", "du darfst hier weder halten noch parken",
  "Nicht anhalten, außer wenn der Verkehr oder eine Ampel es verlangt.", CH.no_stopping)
S("parken-verboten", "vorschrift", "Parken verboten", "du darfst hier nicht parken; kurzes Halten (höchstens 10 Minuten oder zum Ein- und Aussteigen) ist erlaubt",
  "Nicht parken; nur kurz halten, zum Beispiel um Personen aussteigen zu lassen.", CH.no_parking)
S("zone-30", "vorschrift", "Zonenbeschränkung 30", "in der ganzen Zone darfst du höchstens 30 km/h fahren",
  "In der ganzen Zone höchstens 30 km/h fahren, bis zum Ende der Zone.", lambda: CH.zone("30"))
S("kurzparkzone", "vorschrift", "Kurzparkzone", "in der ganzen Zone darfst du nur für eine begrenzte Zeit parken; oft brauchst du einen Parkschein",
  "Die erlaubte Parkdauer beachten und, wo nötig, einen Parkschein ausfüllen oder lösen.", kurzparkzone)

# ---------------------------------------------------------------- Vorrangzeichen
S("halt", "vorrang", "Halt", "du musst anhalten und Vorrang geben",
  "Immer an der Haltelinie oder an der Kreuzung anhalten und dann den Fahrzeugen im Querverkehr Vorrang geben.", de("stop"))
S("vorrang-geben", "vorrang", "Vorrang geben", "du musst den Fahrzeugen auf der Querstraße Vorrang geben",
  "Langsam heranfahren, wenn nötig anhalten, und Vorrang geben.", vorrang_geben)
S("vorrangstrasse", "vorrang", "Vorrangstraße", "du bist auf einer Vorrangstraße und hast an den folgenden Kreuzungen Vorrang",
  "Weiterfahren und auf Fahrzeuge achten, die den Vorrang nicht beachten.", de("vorfahrtstrasse"))
S("ende-vorrangstrasse", "vorrang", "Ende der Vorrangstraße", "die Vorrangstraße endet; danach gilt oft wieder die Rechtsregel",
  "Mit neuen Vorrangregeln rechnen, oft gilt wieder die Rechtsregel.", de("ende-vorfahrtstrasse"))
S("vorrang-kreuzung", "vorrang", "Kreuzung mit einer Straße ohne Vorrang", "du hast an der nächsten Kreuzung Vorrang",
  "Weiterfahren, aber trotzdem aufmerksam bleiben.", de("vorfahrt"))

# ---------------------------------------------------------------- Hinweiszeichen
S("autobahn", "hinweis", "Autobahn", "hier beginnt die Autobahn; es gilt höchstens 130 km/h, und du brauchst eine Vignette",
  "Nur mit einem Kraftfahrzeug weiterfahren, das mehr als 60 km/h fahren kann und darf.", uk("start-motorway"))
S("ende-autobahn", "hinweis", "Ende der Autobahn", "hier endet die Autobahn", "Mit Gegenverkehr und niedrigeren Geschwindigkeiten rechnen.", uk("end-motorway"))
S("parken", "hinweis", "Parken erlaubt", "hier ist das Parken erlaubt", "Hier parken und Zusatztafeln, etwa zur Parkdauer, beachten.", de("parken"))
S("schutzweg", "hinweis", "Kennzeichnung eines Schutzweges", "hier ist ein Schutzweg",
  "Besonders vorsichtig heranfahren und Fußgängern das ungehinderte Überqueren ermöglichen.", de("fussgaengerueberweg"))
S("sackgasse", "hinweis", "Sackgasse", "die Straße ist für Fahrzeuge eine Sackgasse", "Nur hineinfahren, wenn du dort ein Ziel hast oder wenden willst.",
  de("sackgasse"))
S("einbahnstrasse", "hinweis", "Einbahnstraße", "die Straße darf nur in Pfeilrichtung befahren werden", "Nur in Pfeilrichtung fahren.", DE.one_way)
S("wohnstrasse", "hinweis", "Wohnstraße", "Fußgänger dürfen die ganze Fahrbahn benützen; Fahrzeuge dürfen nur im Schritttempo fahren",
  "Nur zu- oder abfahren, Schritttempo fahren und Fußgänger nicht behindern.", wohnstrasse)
S("begegnungszone", "hinweis", "Begegnungszone", "alle teilen sich die Fahrbahn; es gilt höchstens 20 km/h, wenn nicht 30 km/h erlaubt ist",
  "Höchstens 20 km/h fahren und Fußgänger weder gefährden noch behindern.", CH.meeting_zone)

GROUP_NAMES = {"gefahr": "ein Gefahrenzeichen", "vorschrift": "ein Vorschriftszeichen", "vorrang": "ein Vorrangzeichen", "hinweis": "ein Hinweiszeichen"}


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


LIGHTS = [
    ("rot", ["on", None, None], "Rot", "Vor der Haltelinie anhalten und warten."),
    ("gelb", [None, "on", None], "Gelb", "Anhalten, wenn das noch sicher möglich ist; sonst die Kreuzung zügig räumen."),
    ("gruen", [None, None, "on"], "Grün", "Fahren, wenn der Weg frei ist, und beim Abbiegen auf Fußgänger und Radfahrer achten."),
    ("rot-pfeil", ["on", None, "right"], "Rot mit grünem Pfeil nach rechts", "Nach rechts abbiegen ist erlaubt; der grüne Pfeil gibt nur diese Richtung frei."),
]


def light_svg(states):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='Ampel'>%s</svg></div>" % light(states, False)


CENTRE = {
    "sperrlinie": ("eine Sperrlinie (durchgezogen)", "S", False),
    "doppelt": ("eine doppelte Sperrlinie", "SS", False),
    "leitlinie": ("eine Leitlinie (unterbrochen)", "B", True),
    "einseitig-leit": ("eine Sperrlinie mit Leitlinie, auf deiner Seite unterbrochen", "BS", True),
    "einseitig-voll": ("eine Sperrlinie mit Leitlinie, auf deiner Seite durchgezogen", "SB", False),
}


def centre_svg(kind):
    old = DE.CENTRE
    DE.CENTRE = {kind: CENTRE[kind]}
    try:
        return DE.centre_svg(kind).replace("Mittelmarkierung", "Bodenmarkierung")
    finally:
        DE.CENTRE = old


def may_cross(kind):
    return CENTRE[kind][2]
