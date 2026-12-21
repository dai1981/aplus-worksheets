# -*- coding: utf-8 -*-
"""Theorieprüfung Kategorie B (Schweiz), Teil 1: Signale, Lichtsignale und Markierungen (drv.py ch signale-und-markierungen)."""
import drv
import ch_drv_signs as S
import ch_drv_q as Q
from sci_common import item
from us_dmv import near

GEFAHR, VORSCHRIFT, VORTRITT, HINWEIS = S.keys("gefahr"), S.keys("vorschrift"), S.keys("vortritt"), S.keys("hinweis")
ALL = list(S.SIGNS)
TAGE = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]


def U(*a, **k):
    return drv.U("ch", *a, **k)


def ctx(f, opts):
    def g(R, lv):
        it = f(R, lv)
        if it:
            c = R.choice(opts)
            if c:
                it["q"] = c + " " + it["q"]
        return it
    g.__name__ = f.__name__
    return g


def pick3(R, ws, a):
    w = [x for x in dict.fromkeys(ws) if x != a]
    R.shuffle(w)
    return w[:3] if len(w) >= 3 else None


GEN = ["", "Du fährst mit einem Personenwagen.", "Du hast den Führerausweis auf Probe.", "Du fährst mit zwei Mitfahrern.", "Du fährst ein geliehenes Auto.",
       "Du übst mit deinem Fahrlehrer.", "Du übst mit deiner Fahrlehrerin.", "Du bist auf dem Weg zur Arbeit.", "Du fährst mit Lernfahrausweis und Begleitperson."]
WX = ["", "Es ist Nacht.", "Es regnet.", "Es ist neblig.", "Es ist früh am Morgen.", "Die Sonne blendet."]

# ---------- Ordnungsbussen für Geschwindigkeitsüberschreitungen (Franken), nach Abzug der Toleranz ----------
OB = {"innerorts": [(5, 40), (10, 120), (15, 250)],
      "ausserorts": [(5, 40), (10, 100), (15, 160), (20, 240)],
      "auf der Autobahn": [(5, 20), (10, 60), (15, 120), (20, 180), (25, 260)]}
# Administrativmassnahmen nach der Rechtsprechung: (leicht ab, mittelschwer ab, schwer ab)
MASS = {"innerorts": (16, 21, 25), "ausserorts": (21, 26, 30), "auf der Autobahn": (26, 31, 35)}


def busse(over, wo):
    for lim, chf in OB[wo]:
        if over <= lim:
            return chf
    return None


def stufe(over, wo):
    l, m, s = MASS[wo]
    if over >= s:
        return "schwer"
    if over >= m:
        return "mittelschwer"
    if over >= l:
        return "leicht"
    return None


def fr(x):
    return "%d Franken" % x


# ================================================================ Gefahrensignale
GEF_QA = [
    ("Welche Form haben Gefahrensignale?", "Ein Dreieck mit der Spitze nach oben und rotem Rand",
     ["Ein Kreis mit rotem Rand", "Ein Dreieck mit der Spitze nach unten", "Ein blaues Rechteck"],
     "Gefahrensignale sind Dreiecke mit der Spitze nach oben, weissem Grund und rotem Rand."),
    ("Wie weit vor der Gefahrenstelle stehen Gefahrensignale ausserorts in der Regel?", "Etwa 150 bis 250 Meter", ["Etwa 20 bis 50 Meter", "Etwa 500 bis 800 Meter", "Direkt an der Gefahrenstelle"],
     "Ausserorts stehen Gefahrensignale in der Regel 150 bis 250 Meter vor der Gefahr, innerorts bis 50 Meter davor. Steht die Gefahr weiter weg, zeigt eine Zusatztafel die Distanz."),
    ("Wo stehen Gefahrensignale innerorts in der Regel?", "Bis 50 Meter vor der Gefahrenstelle", ["Etwa 250 Meter vor der Gefahrenstelle", "Immer genau einen Kilometer davor", "Hinter der Gefahrenstelle"],
     "Innerorts stehen Gefahrensignale bis 50 Meter vor der Gefahrenstelle, weil dort langsamer gefahren wird."),
    ("Was verlangt ein Gefahrensignal von dir?", "Erhöhte Aufmerksamkeit und, wenn nötig, eine angepasste Geschwindigkeit",
     ["Sofort anhalten", "Hupen, um andere zu warnen", "Die Nebelschlussleuchte einschalten"],
     "Gefahrensignale verbieten nichts. Sie verlangen, dass du aufmerksam bist und die Geschwindigkeit der Gefahr anpasst."),
    ("Ein Gefahrensignal hat eine Zusatztafel „200 m“. Was bedeutet das?", "Die Gefahrenstelle beginnt in etwa 200 Metern",
     ["Die Gefahr gilt auf den nächsten 200 Metern", "Du darfst höchstens 200 Meter weit fahren", "Der Abstand zum Vorausfahrenden muss 200 Meter betragen"],
     "Eine Distanzangabe unter dem Gefahrensignal zeigt, wie weit die Gefahrenstelle noch entfernt ist."),
    ("Ein Gefahrensignal hat eine Zusatztafel „1.5 km“ mit Pfeilen nach oben und unten. Was bedeutet das?", "Die Gefahrenstrecke ist etwa 1.5 Kilometer lang",
     ["Die Gefahrenstelle kommt erst in 1.5 Kilometern", "Ab hier gilt 15 km/h", "Nach 1.5 Kilometern beginnt die Autobahn"],
     "Eine Längenangabe mit senkrechten Pfeilen zeigt die Länge der Gefahrenstrecke."),
    ("Was bedeutet das Signal „Kinder“ in der Nähe einer Schule?", "Kinder können plötzlich auf die Fahrbahn laufen",
     ["Hier ist ein Spielplatz, die Fahrbahn ist gesperrt", "Kinder haben hier immer Vortritt vor Trams", "Nur Schulbusse dürfen hier fahren"],
     "Das Signal warnt vor Kindern. Du fährst langsamer und bremsbereit."),
    ("Was bedeutet das Signal „Verzweigung mit Rechtsvortritt“?", "An der nächsten Verzweigung haben Fahrzeuge von rechts Vortritt",
     ["Du hast an der nächsten Verzweigung Vortritt", "Du musst an der nächsten Verzweigung immer anhalten", "Rechts abbiegen ist verboten"],
     "Das Signal warnt: An der nächsten Verzweigung gilt der Rechtsvortritt."),
    ("Was bedeutet das Signal „Schleudergefahr“?", "Die Fahrbahn kann bei Nässe oder Schmutz glatt sein",
     ["Hier ist eine Waschanlage", "Hier dürfen nur Fahrzeuge mit Winterreifen fahren", "Hier gilt ein Überholverbot"],
     "Das Signal warnt vor glatter Fahrbahn. Fahre langsamer und vermeide ruckartiges Bremsen und Lenken."),
    ("Was solltest du beim Signal „Wildwechsel“ vor allem in der Dämmerung tun?", "Langsamer fahren und die Fahrbahnränder beobachten",
     ["Mit Fernlicht schneller fahren", "Hupen, damit Tiere fliehen", "Dicht hinter dem Vorausfahrenden bleiben"],
     "Wildtiere sind oft in der Dämmerung unterwegs. Wer langsamer fährt, kann rechtzeitig bremsen."),
    ("Ein Reh springt plötzlich vor dir auf die Fahrbahn. Was ist richtig?", "Kräftig bremsen, das Lenkrad gerade halten und hupen",
     ["Stark ausweichen, egal wohin", "Gas geben, um schnell vorbeizukommen", "Die Augen schliessen und abwarten"],
     "Ausweichmanöver enden oft an einem Baum oder im Gegenverkehr. Besser bremsen, geradeaus bleiben und hupen."),
    ("Du hast ein Reh angefahren. Was musst du tun?", "Die Unfallstelle sichern und sofort die Polizei benachrichtigen",
     ["Das Tier ins Auto laden und mitnehmen", "Weiterfahren, wenn das Auto nicht beschädigt ist", "Nur die Versicherung später informieren"],
     "Wer ein Wildtier anfährt, muss die Polizei sofort benachrichtigen, auch wenn das Tier weggelaufen ist."),
    ("Was bedeutet das Signal „Baustelle“?", "Es folgt eine Baustelle", ["Hier ist ein Industriegebiet", "Hier arbeitet die Polizei", "Hier beginnt eine Umfahrung"],
     "Das Signal warnt vor einer Baustelle. Achte auf Arbeitende, Baumaschinen und schmalere Fahrstreifen."),
    ("Was zeigt das Signal „Andere Gefahren“ mit Ausrufezeichen?", "Eine Gefahr, für die es kein eigenes Signal gibt",
     ["Eine Polizeikontrolle", "Das Ende aller Verbote", "Eine Stelle, an der man nicht halten darf"],
     "Dieses Signal steht für Gefahren ohne eigenes Signal. Oft zeigt eine Zusatztafel die Art der Gefahr, zum Beispiel Steinschlag."),
]
GEF_TF = [
    "Gefahrensignale sind Dreiecke mit der Spitze nach [oben|unten|links|rechts]",
    "ausserorts stehen Gefahrensignale in der Regel [150 bis 250|20 bis 50|500 bis 700|1000 bis 1500] Meter vor der Gefahrenstelle",
    "innerorts stehen Gefahrensignale [bis 50 Meter vor der Gefahrenstelle|250 Meter davor|einen Kilometer davor|hinter der Gefahrenstelle]",
    "das Signal „Verzweigung mit Rechtsvortritt“ bedeutet an der nächsten Verzweigung [Vortritt für Fahrzeuge von rechts|Vortritt für dich|Halt für alle|Wendeverbot]",
    "bei Wildwechsel ist die Gefahr in der [Dämmerung|Mittagszeit|ersten Stunde nach Mitternacht nie|Hauptverkehrszeit am wenigsten] besonders gross",
    "bei Schleudergefahr solltest du [ruckartiges Bremsen und Lenken vermeiden|kräftig beschleunigen|die Kupplung schleifen lassen|dicht auffahren]",
    "vor einem gefährlichen Gefälle wählst du [rechtzeitig einen niedrigeren Gang|den höchsten Gang|den Leerlauf|die Handbremse]",
    "eine Zusatztafel mit einer Distanz zeigt, [wie weit die Gefahrenstelle entfernt ist|wie schnell du fahren darfst|wo du parkieren darfst|wie lang die Ortschaft ist]",
    "nach einem Wildunfall benachrichtigst du [sofort die Polizei|nur den Garagisten|niemanden|erst am nächsten Tag die Gemeinde]",
    ("Gefahrensignale verlangen erhöhte Aufmerksamkeit", "Gefahrensignale verbieten immer das Weiterfahren"),
    ("bei einem Engpass rechnest du mit Gegenverkehr", "bei einem Engpass hast du immer Vortritt"),
]

HAZ = [("gefahrstelle", "Eine Gefahr ohne eigenes Signal"), ("kinder", "Kinder an einer Schule"), ("wildwechsel", "Wildtiere auf der Fahrbahn"),
       ("schleudergefahr", "Glätte bei Nässe oder Schmutz"), ("baustelle", "Eine Baustelle"),
       ("fussgaenger", "Fussgänger auf der Fahrbahn"), ("radfahrer", "Kreuzende Velofahrer"), ("bahnuebergang", "Ein Bahnübergang ohne Schranken"),
       ("bahnuebergang-schranke", "Ein Bahnübergang mit Schranken"), ("gefaelle", "Ein starkes Gefälle"), ("steigung", "Eine starke Steigung"),
       ("engpass", "Eine schmaler werdende Fahrbahn"), ("schlechte-fahrbahn", "Eine unebene Fahrbahn"), ("lichtsignale", "Ein Lichtsignal"),
       ("kurve-rechts", "Eine Rechtskurve"), ("doppelkurve", "Zwei Kurven, die erste nach links"), ("rechtsvortritt", "Eine Verzweigung mit Rechtsvortritt")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "Vor welcher Gefahr warnt dich dieses Signal?", a, w,
                "Das Signal „%s“: %s." % (S.SIGNS[k]["name"], S.SIGNS[k]["meaning"][:1].upper() + S.SIGNS[k]["meaning"][1:]))


DIST = [("ausserorts", "150 bis 250 Meter vor der Gefahrenstelle"), ("innerorts", "bis 50 Meter vor der Gefahrenstelle")]


def gef_dist(R, lv):
    k = R.choice(GEFAHR)
    wo, a = R.choice(DIST)
    z = R.choice([None, 50, 100, 150, 200, 300, 400, 500, 600])
    if z:
        opts = ["Etwa %d Meter nach dem Signal" % x for x in (50, 100, 150, 200, 300, 400, 500, 600) if x != z]
        R.shuffle(opts)
        return item(S.one(k) + "Du fährst %s. Unter diesem Signal steht eine Zusatztafel „%d m“. Wo beginnt die Gefahrenstelle?" % (wo, z),
                    "Etwa %d Meter nach dem Signal" % z, opts[:3],
                    "Die Zusatztafel gibt die Distanz bis zur Gefahrenstelle an: etwa %d Meter." % z)
    w = ["Bis 50 Meter vor der Gefahrenstelle", "150 bis 250 Meter vor der Gefahrenstelle", "Genau an der Gefahrenstelle", "Etwa einen Kilometer vor der Gefahrenstelle"]
    a = a[:1].upper() + a[1:]
    return item(S.one(k) + "Du fährst %s. Eine Zusatztafel gibt es nicht. Wo steht dieses Gefahrensignal in der Regel?" % wo, a, [x for x in w if x != a],
                "Ausserorts stehen Gefahrensignale in der Regel 150 bis 250 Meter vor der Gefahrenstelle, innerorts bis 50 Meter davor.")


def reach(R, lv):
    """Zeit bis zur Gefahrenstelle"""
    v = R.choice([40, 50, 60, 70, 80, 90, 100])
    m = R.choice([100, 150, 180, 200, 250, 300, 400])
    s = round(m / (v / 3.6))
    if s < 3:
        return None
    a = "Etwa %d Sekunden" % s
    w = ["Etwa %d Sekunden" % x for x in sorted({max(1, s - 5), max(1, s - 3), s + 3, s + 6, s * 2}) if x != s]
    R.shuffle(w)
    return item("Du fährst mit %d km/h an einem Gefahrensignal mit der Zusatztafel „%d m“ vorbei. Wie viele Sekunden bleiben dir ungefähr bis zur Gefahrenstelle, "
                "wenn du nicht langsamer wirst?" % (v, m), a, w[:3],
                "%d km/h sind etwa %.1f Meter pro Sekunde (km/h geteilt durch 3.6). %d m ÷ %.1f m/s ≈ %d Sekunden." % (v, v / 3.6, m, v / 3.6, s))


# ================================================================ Vorschrift- und Vortrittssignale
VOR_QA = [
    ("Was musst du beim Signal „Stop“ tun?", "An der Haltelinie anhalten und den Vortritt gewähren, auch wenn frei ist",
     ["Nur anhalten, wenn ein Fahrzeug kommt", "Langsam weiterrollen, wenn die Strasse frei aussieht", "Hupen und vorsichtig einfahren"],
     "Beim Stop musst du immer anhalten, an der Haltelinie oder dort, wo du die Strasse überblicken kannst."),
    ("Was musst du beim Signal „Kein Vortritt“ tun?", "Den Vortritt gewähren und nur wenn nötig anhalten",
     ["Immer mindestens drei Sekunden anhalten", "Zügig beschleunigen und einbiegen", "Den Verkehr auf der Hauptstrasse durch Hupen warnen"],
     "Bei „Kein Vortritt“ musst du nicht immer anhalten, aber du darfst niemanden auf der Strasse mit Vortritt behindern."),
    ("Welche Form hat das Signal „Kein Vortritt“?", "Ein Dreieck mit der Spitze nach unten", ["Ein Achteck", "Ein Dreieck mit der Spitze nach oben", "Ein gelbes Quadrat auf der Spitze"],
     "„Kein Vortritt“ ist das einzige Dreieck mit der Spitze nach unten."),
    ("Was verbieten runde Signale mit rotem Rand in der Regel?", "Sie verbieten etwas, zum Beispiel die Einfahrt oder eine Geschwindigkeit",
     ["Sie warnen vor einer Gefahr", "Sie zeigen den Weg", "Sie schreiben eine Fahrtrichtung vor"],
     "Runde Signale mit rotem Rand sind Verbote, blaue runde Signale sind Gebote."),
    ("Was bedeuten blaue runde Signale?", "Ein Gebot, zum Beispiel eine vorgeschriebene Fahrtrichtung", ["Ein Verbot", "Eine Gefahr", "Einen Parkplatz"],
     "Blaue runde Signale schreiben etwas vor, etwa die Fahrtrichtung, einen Radweg oder den Kreisverkehrsplatz."),
    ("Darfst du beim Signal „Parkieren verboten“ kurz halten, um jemanden aussteigen zu lassen?", "Ja, kurzes Halten zum Ein- und Aussteigen ist erlaubt",
     ["Nein, jedes Halten ist verboten", "Nur mit eingeschaltetem Warnblinker", "Nur in der Nacht"],
     "„Parkieren verboten“ erlaubt das kurze Halten zum Ein- und Aussteigen und zum Güterumschlag."),
    ("Darfst du beim Signal „Halten verboten“ kurz halten, um jemanden aussteigen zu lassen?", "Nein, freiwilliges Halten ist verboten",
     ["Ja, bis zu drei Minuten", "Ja, wenn das Warnblinklicht an ist", "Ja, wenn du im Auto bleibst"],
     "„Halten verboten“ verbietet jedes freiwillige Halten, auch zum Ein- und Aussteigen."),
    ("Wie gilt ein Überholverbot, wenn kein Endsignal steht?", "Es gilt bis zum Signal „Ende des Überholverbots“ oder bis zur Länge, die eine Zusatztafel angibt",
     ["Nach genau 100 Metern", "Bis zur nächsten Verzweigung, auch ohne Signal", "Bis zum Ortsende, auch ohne Signal"],
     "Ein Überholverbot endet beim Endsignal. Steht eine Zusatztafel mit einer Länge, endet es danach."),
    ("Was bedeutet das Signal „Allgemeines Fahrverbot in beiden Richtungen“?", "Kein Fahrzeug darf hineinfahren; Velos dürfen geschoben werden",
     ["Nur Lastwagen dürfen nicht hineinfahren", "Nur Anwohner dürfen parkieren", "Fahrzeuge dürfen nur mit 30 km/h fahren"],
     "Das Signal ist ein weisser Kreis mit rotem Rand ohne Symbol. Es verbietet Fahrzeuge aller Art."),
    ("Wer hat im Kreisel Vortritt?", "Wer im Kreisel fährt", ["Wer in den Kreisel einfährt", "Wer von rechts kommt", "Wer schneller ist"],
     "Im Kreisverkehrsplatz hat der Verkehr im Kreisel Vortritt. Beim Einfahren blinkst du nicht, beim Ausfahren rechts."),
    ("Wie schnell darfst du in einer Begegnungszone fahren?", "Höchstens 20 km/h", ["Höchstens 30 km/h", "Schrittgeschwindigkeit, also höchstens 5 km/h", "Höchstens 50 km/h"],
     "In der Begegnungszone gilt 20 km/h. Fussgänger dürfen die ganze Fahrbahn benutzen und haben Vortritt."),
    ("Wer hat in einer Begegnungszone Vortritt?", "Die Fussgänger", ["Die Autos", "Wer von rechts kommt", "Die Velofahrer vor den Fussgängern"],
     "In der Begegnungszone haben Fussgänger Vortritt. Sie dürfen die Fahrzeuge aber nicht unnötig behindern."),
    ("Wer hat auf einer Bergpoststrasse Vortritt?", "Die Postautos", ["Immer das kleinere Fahrzeug", "Wer talwärts fährt", "Wer zuerst hupt"],
     "Auf Bergpoststrassen haben Postautos Vortritt. Du folgst ihren Weisungen und denen ihrer Fahrer."),
    ("Was bedeutet das gelbe Quadrat auf der Spitze mit weissem Rand?", "Du bist auf einer Hauptstrasse und hast Vortritt",
     ["Du musst den Vortritt gewähren", "Hier beginnt eine Ortschaft", "Es folgt eine Baustelle"],
     "Das Signal „Hauptstrasse“ zeigt, dass du an den folgenden Verzweigungen Vortritt hast, bis „Ende der Hauptstrasse“ kommt."),
]
VOR_TF = [
    "beim Signal „Stop“ musst du [immer anhalten|nur bei Verkehr anhalten|nie anhalten|nur nachts anhalten]",
    "das Signal „Stop“ ist ein [Achteck|Dreieck|Kreis|Quadrat]",
    "das Signal „Kein Vortritt“ ist ein Dreieck mit der Spitze nach [unten|oben|links|rechts]",
    "runde Signale mit rotem Rand sind [Verbote|Gebote|Warnungen|Wegweiser]",
    "blaue runde Signale sind [Gebote|Verbote|Warnungen|Parkiersignale]",
    "beim Signal „Parkieren verboten“ ist [kurzes Halten zum Ein- und Aussteigen|jedes Halten|keinerlei Anhalten|nur Halten mit Warnblinker] erlaubt",
    "beim Signal „Halten verboten“ ist [jedes freiwillige Halten verboten|Halten bis drei Minuten erlaubt|nur Parkieren verboten|Halten mit Warnblinker erlaubt]",
    "im Kreisel hat Vortritt, wer [im Kreisel fährt|einfährt|von rechts kommt|grösser ist]",
    "beim Einfahren in den Kreisel [blinkst du nicht|blinkst du links|blinkst du rechts|hupst du]",
    "im Kreisel fährst du [im Gegenuhrzeigersinn|im Uhrzeigersinn|beliebig|über die Mitte]",
    "in der Begegnungszone gilt höchstens [20|30|10|40] km/h",
    "in der Tempo-30-Zone gilt in der Regel [der Rechtsvortritt|Vortritt für die breitere Strasse|Vortritt für Lastwagen|Vortritt für Autos vor Velos]",
    "auf Bergpoststrassen haben [die Postautos|die Personenwagen|die Motorräder|die Velos] Vortritt",
    "das Signal „Hauptstrasse“ ist ein [gelbes Quadrat auf der Spitze|rotes Dreieck|blauer Kreis|weisses Rechteck]",
    ("das allgemeine Fahrverbot gilt für Fahrzeuge aller Art, Velos dürfen aber geschoben werden", "das allgemeine Fahrverbot erlaubt Autos, verbietet aber Velos"),
    ("am Ende der Hauptstrasse gilt oft wieder der Rechtsvortritt", "am Ende der Hauptstrasse hast du immer weiter Vortritt"),
]


def speed_scene(R, lv):
    wo = R.choice(["innerorts", "ausserorts", "auf der Autobahn"])
    lim = {"innerorts": R.choice([30, 50, 50]), "ausserorts": R.choice([60, 80, 80]), "auf der Autobahn": R.choice([100, 120, 120])}[wo]
    over = R.choice([2, 4, 6, 8, 9, 12, 14, 17, 19, 22, 23, 24, 27, 29, 32, 33, 36, 38])
    v = lim + over
    k = R.randrange(4)
    if k == 0:
        a = "%d km/h zu schnell" % over
        w = ["%d km/h zu schnell" % x for x in sorted({max(1, over - 3), over + 3, over + 7, max(1, over - 6), over + 10}) if x != over]
        R.shuffle(w)
        return item("Du fährst %s mit %d km/h, erlaubt sind %d km/h. Die Toleranz ist schon abgezogen. Um wie viel bist du zu schnell?" % (wo, v, lim), a, w[:3],
                    "%d − %d = %d km/h." % (v, lim, over))
    if k == 1:
        b = busse(over, wo)
        if b:
            a = fr(b)
            pool = sorted({x[1] for vs in OB.values() for x in vs} - {b})
            w = near(R, [fr(x) for x in pool], a)
            return item("Du wirst %s %d km/h zu schnell gemessen (nach Abzug der Toleranz). Welche Ordnungsbusse bezahlst du?" % (wo, over), a, w,
                        "%s gilt für %d km/h zu schnell eine Ordnungsbusse von %s." % (wo[:1].upper() + wo[1:], over, fr(b)))
        a = "Keine Ordnungsbusse, sondern eine Anzeige mit Strafverfahren"
        w = ["%s Ordnungsbusse" % fr(x) for x in (120, 160, 240, 260)]
        R.shuffle(w)
        return item("Du wirst %s %d km/h zu schnell gemessen (nach Abzug der Toleranz). Was folgt?" % (wo, over), a, w[:3],
                    "Ordnungsbussen gibt es %s nur bis %d km/h zu schnell. Darüber folgt eine Anzeige, und die Behörde prüft eine Massnahme gegen den Führerausweis."
                    % (wo, OB[wo][-1][0]))
    if k == 2:
        st = stufe(over, wo)
        txt = {"schwer": "Eine schwere Widerhandlung: Entzug des Führerausweises für mindestens 3 Monate",
               "mittelschwer": "Eine mittelschwere Widerhandlung: Entzug des Führerausweises für mindestens 1 Monat",
               "leicht": "Eine leichte Widerhandlung: in der Regel eine Verwarnung",
               None: "Nur eine Ordnungsbusse, keine Massnahme gegen den Führerausweis"}
        a = txt[st]
        w = [x for x in txt.values() if x != a]
        R.shuffle(w)
        return item("Du fährst zum ersten Mal %s %d km/h zu schnell (nach Abzug der Toleranz). Was gilt für deinen Führerausweis?" % (wo, over), a, w[:3],
                    "%s: leicht ab %d, mittelschwer ab %d, schwer ab %d km/h zu schnell. Bei %d km/h ist es %s." % (
                        wo[:1].upper() + wo[1:], MASS[wo][0], MASS[wo][1], MASS[wo][2], over, {"schwer": "eine schwere", "mittelschwer": "eine mittelschwere",
                                                                                          "leicht": "eine leichte", None: "keine"}[st] + " Widerhandlung"))
    if lim not in (30, 50, 60, 80, 100):
        return None
    a = "%d km/h zu schnell" % over
    w = ["%d km/h zu schnell" % x for x in sorted({max(1, over - 4), over + 4, over + 8, over + 12}) if x != over]
    R.shuffle(w)
    return item(S.one("tempo-%d" % lim) + "Du fährst mit %d km/h an diesem Signal vorbei. Um wie viel bist du zu schnell?" % v, a, w[:3],
                "%d − %d = %d km/h." % (v, lim, over))


HALT = [("halten-verboten", "Halten verboten"), ("parkieren-verboten", "Parkieren verboten")]
WANT = [("jemanden aussteigen lassen", "aus"), ("eine Kiste in ein Geschäft tragen", "laden"), ("eine Stunde parkieren", 60),
        ("zehn Minuten Brot kaufen", 10), ("ein Kind einsteigen lassen", "aus"), ("eine halbe Stunde auf einen Freund warten", 30),
        ("Getränkekisten ausladen", "laden"), ("über Nacht parkieren", 600)]


def halt_scene(R, lv):
    key, nm = R.choice(HALT)
    want, x = R.choice(WANT)
    if key == "halten-verboten":
        a, why = "Nein", "Beim Signal „Halten verboten“ ist jedes freiwillige Halten verboten, auch zum Ein- und Aussteigen."
    elif x in ("aus", "laden"):
        a, why = "Ja", "Beim Signal „Parkieren verboten“ darfst du kurz halten, um Personen ein- oder aussteigen zu lassen oder Waren umzuladen."
    else:
        a, why = "Nein", "Beim Signal „Parkieren verboten“ darfst du nur kurz halten, zum Ein- und Aussteigen oder zum Güterumschlag, aber nicht parkieren."
    w = {"Ja": ["Nein", "Nur mit Warnblinklicht", "Nur mit Parkscheibe"], "Nein": ["Ja", "Nur mit Warnblinklicht", "Nur mit Parkscheibe"]}[a]
    return item(S.one(key) + "Hier steht dieses Signal. Du möchtest %s. Ist das erlaubt?" % want, a, w, why)


ROUND = [("einfahren", "Nicht blinken und dem Verkehr im Kreisel den Vortritt lassen"),
         ("die erste Ausfahrt nehmen", "Vor der Ausfahrt rechts blinken"),
         ("eine Ausfahrt weiter hinten nehmen", "Im Kreisel nicht blinken und erst vor deiner Ausfahrt rechts blinken"),
         ("einmal ganz herumfahren und zurückfahren", "Im Gegenuhrzeigersinn herumfahren und erst vor der Ausfahrt rechts blinken")]


def roundabout(R, lv):
    i = R.randrange(len(ROUND))
    want, a = ROUND[i]
    w = [x[1] for x in ROUND if x[1] != a] + ["Beim Einfahren links blinken", "Im Kreisel im Uhrzeigersinn fahren"]
    w = pick3(R, w, a)
    return item(S.one("kreisel") + "Du kommst an einen Kreisel mit diesem Signal. Du willst %s. Was ist richtig?" % want,
                a, w, "Im Kreisel hat der Verkehr im Kreisel Vortritt. Beim Einfahren blinkst du nicht, vor dem Ausfahren rechts.")


# ================================================================ Hinweissignale, Parkieren und Zusatztafeln
HIN_QA = [
    ("Welche Höchstgeschwindigkeit gilt nach dem Signal „Ortsbeginn“ für Personenwagen?", "50 km/h, wenn nichts anderes signalisiert ist",
     ["30 km/h", "60 km/h", "80 km/h"], "In Ortschaften gilt die allgemeine Höchstgeschwindigkeit von 50 km/h."),
    ("Ab wo gilt die Höchstgeschwindigkeit innerorts?", "Ab dem Signal „Ortsbeginn“", ["Ab den ersten Häusern", "Ab dem ersten Lichtsignal", "Ab dem Dorfkern"],
     "Die Regeln für Ortschaften gelten ab dem Ortsbeginn-Signal, auch wenn noch keine Häuser zu sehen sind."),
    ("Welche Höchstgeschwindigkeit gilt ausserorts für Personenwagen, wenn nichts signalisiert ist?", "80 km/h", ["100 km/h", "90 km/h", "60 km/h"],
     "Ausserorts gilt die allgemeine Höchstgeschwindigkeit von 80 km/h."),
    ("Welche Höchstgeschwindigkeit gilt auf Autostrassen?", "100 km/h", ["80 km/h", "120 km/h", "110 km/h"],
     "Auf Autostrassen gilt die allgemeine Höchstgeschwindigkeit von 100 km/h."),
    ("Welche Höchstgeschwindigkeit gilt auf Autobahnen?", "120 km/h", ["130 km/h", "100 km/h", "Keine, es gibt nur eine Empfehlung"],
     "Auf Schweizer Autobahnen gilt höchstens 120 km/h, wenn kein Signal etwas anderes anzeigt."),
    ("Welche Fahrzeuge dürfen auf Autobahnen und Autostrassen fahren?", "Motorfahrzeuge, die mindestens 80 km/h fahren können und dürfen",
     ["Alle Fahrzeuge einschliesslich Velos", "Nur Personenwagen ohne Anhänger", "Nur Fahrzeuge, die schneller als 120 km/h fahren können"],
     "Autobahnen und Autostrassen sind Motorfahrzeugen vorbehalten, die mindestens 80 km/h erreichen können und dürfen."),
    ("Was brauchst du, um mit deinem Personenwagen eine Autobahn zu benutzen?", "Eine gültige Autobahnvignette", ["Eine Mautkarte für jede Fahrt", "Eine besondere Bewilligung des Kantons", "Nichts, die Benützung ist gratis"],
     "Für Nationalstrassen (Autobahnen und viele Autostrassen) brauchst du eine Vignette; es gibt sie auch als E-Vignette."),
    ("Welche Farbe haben Wegweiser auf Autobahnen?", "Grün", ["Blau", "Weiss", "Braun"],
     "Autobahn- und Autostrassenwegweiser sind grün, Wegweiser auf Hauptstrassen blau, auf Nebenstrassen weiss."),
    ("Welche Farbe haben Wegweiser auf Hauptstrassen?", "Blau", ["Grün", "Gelb", "Braun"],
     "In der Schweiz sind die Wegweiser auf Hauptstrassen blau. Grün ist für Autobahnen und Autostrassen reserviert."),
    ("Welche Farbe hat die Ortstafel auf einer Hauptstrasse?", "Blau mit weisser Schrift", ["Gelb mit schwarzer Schrift", "Grün mit weisser Schrift", "Braun mit weisser Schrift"],
     "Auf Hauptstrassen ist die Ortstafel blau, auf Nebenstrassen weiss."),
    ("Was regelt eine Zusatztafel?", "Sie ergänzt oder beschränkt das Signal darüber", ["Sie hebt das Signal darüber immer auf", "Sie gilt nur für Fussgänger", "Sie ist nur Werbung"],
     "Zusatztafeln stehen unter einem Signal und gelten nur zusammen mit ihm."),
    ("Wie lange darfst du in der blauen Zone tagsüber parkieren?", "Eine Stunde, mit richtig eingestellter Parkscheibe", ["Zwei Stunden", "Drei Stunden", "So lange du willst"],
     "In der blauen Zone darfst du werktags zwischen 8 und 18 Uhr eine Stunde parkieren. Die Parkscheibe stellst du auf den nächsten Strich nach deiner Ankunft."),
    ("Wie verhältst du dich an einem Fussgängerstreifen, wenn ein Fussgänger erkennbar die Strasse überqueren will?", "Anhalten und ihm das Überqueren ermöglichen",
     ["Hupen und weiterfahren", "Schneller fahren, um vorher vorbei zu sein", "Nur anhalten, wenn er schon auf der Fahrbahn ist"],
     "Vor Fussgängerstreifen musst du Fussgängern, die schon auf dem Streifen sind oder davor warten und erkennbar überqueren wollen, den Vortritt lassen."),
    ("Welche Farbe haben Fussgängerstreifen in der Schweiz?", "Gelb", ["Weiss", "Blau", "Rot"],
     "In der Schweiz sind Fussgängerstreifen gelb markiert."),
]
HIN_TF = [
    "nach dem Signal „Ortsbeginn“ gilt für Personenwagen höchstens [50|30|60|70] km/h",
    "ausserorts gilt für Personenwagen höchstens [80|100|90|70] km/h",
    "auf Autostrassen gilt höchstens [100|80|120|110] km/h",
    "auf Autobahnen gilt höchstens [120|130|100|140] km/h",
    "Autobahnwegweiser haben einen [grünen|blauen|weissen|braunen] Grund",
    "Wegweiser auf Hauptstrassen haben einen [blauen|grünen|gelben|braunen] Grund",
    "Wegweiser zu touristischen Zielen haben einen [braunen|blauen|roten|grünen] Grund",
    "auf Autobahnen dürfen nur Motorfahrzeuge, die mindestens [80|60|100|50] km/h fahren können",
    "in der blauen Zone darfst du werktags tagsüber [eine Stunde|zwei Stunden|drei Stunden|eine halbe Stunde] parkieren",
    "Fussgängerstreifen sind in der Schweiz [gelb|weiss|blau|rot] markiert",
    "eine Zusatztafel gilt nur [zusammen mit dem Signal darüber|für Fussgänger|am Wochenende|für Lastwagen]",
    ("für die Autobahn brauchst du eine gültige Vignette", "die Autobahnen in der Schweiz sind ohne Vignette benützbar"),
    ("die blaue Ortstafel steht auf Hauptstrassen", "die blaue Ortstafel bedeutet, dass die Ortschaft eine Autobahn hat"),
]

ZEIT = [("Mo–Fr 07.00–18.00", (0, 4), (7, 18)), ("Mo–Sa 08.00–19.00", (0, 5), (8, 19)), ("werktags 09.00–17.00", (0, 5), (9, 17)),
        ("Mo–Fr 16.00–19.00", (0, 4), (16, 19)), ("06.00–22.00", (0, 6), (6, 22))]


def zusatz(R, lv):
    txt, (d0, d1), (h0, h1) = R.choice(ZEIT)
    d = R.randrange(7)
    h = R.choice([6, 7, 8, 10, 12, 15, 17, 18, 19, 20, 21, 22, 23])
    m = R.choice([0, 15, 30, 45])
    on = d0 <= d <= d1 and h0 <= h + m / 60.0 < h1
    a = "Nein, das Verbot gilt gerade" if on else "Ja, das Verbot gilt zu dieser Zeit nicht"
    w = ["Nein, das Verbot gilt gerade", "Ja, das Verbot gilt zu dieser Zeit nicht", "Ja, aber nur mit Parkscheibe", "Nein, dort gilt rund um die Uhr ein Verbot"]
    w = [x for x in w if x != a]
    return item(S.one("parkieren-verboten") + "Unter diesem Signal steht „%s“. Es ist %s, %d.%02d Uhr. Darfst du hier eine Stunde parkieren?" % (txt, TAGE[d], h, m),
                a, w, "Die Zusatztafel „%s“ beschränkt das Verbot auf diese Zeiten. %s liegt %s." % (
                    txt, "%s, %d.%02d Uhr" % (TAGE[d], h, m), "innerhalb dieser Zeiten" if on else "ausserhalb dieser Zeiten"))


def hm(t):
    return "%d.%02d Uhr" % (t // 60, t % 60)


def blue_zone(R, lv):
    """Blaue Zone: Parkscheibe auf den nächsten Strich (halbe Stunde) nach der Ankunft, dann eine Stunde."""
    k = R.random()
    if k < 0.6:
        arr = R.choice(range(8 * 60 + 1, 11 * 60)) if R.random() < 0.6 else R.choice(range(13 * 60 + 31, 17 * 60))
        if arr % 30 == 0:
            arr += 7
        disc = (arr // 30 + 1) * 30
        end = disc + 60
        if R.random() < 0.5:
            a = hm(disc)
            w = [hm(x) for x in (arr, disc - 30, disc + 30, (arr // 60) * 60) if x != disc]
            w = list(dict.fromkeys(w))[:3]
            if len(w) < 3:
                return None
            return item("Du kommst an einem Dienstag um %s in einer blauen Zone an. Worauf stellst du die Parkscheibe?" % hm(arr), a, w,
                        "Die Parkscheibe stellst du auf den nächsten Strich nach der Ankunft, also auf %s." % hm(disc))
        a = hm(end)
        w = [hm(x) for x in (arr + 60, end + 30, end - 30, disc + 120) if x != end]
        w = list(dict.fromkeys(w))[:3]
        return item("Du kommst an einem Mittwoch um %s in einer blauen Zone an und stellst die Parkscheibe richtig ein. Bis wann darfst du parkieren?" % hm(arr), a, w,
                    "Parkscheibe auf den nächsten Strich: %s. Dazu eine Stunde: %s." % (hm(disc), hm(end)))
    if k < 0.8:
        arr = R.choice(range(11 * 60 + 31, 13 * 60 + 30))
        a = "14.30 Uhr"
        w = [hm(x) for x in (arr + 60, ((arr // 30) + 1) * 30 + 60, 18 * 60) if x != 14 * 60 + 30]
        w = list(dict.fromkeys(w))[:3]
        if len(w) < 3:
            return None
        return item("Du kommst an einem Freitag um %s in einer blauen Zone an. Bis wann darfst du mit der Parkscheibe parkieren?" % hm(arr), a, w,
                    "Wer zwischen 11.30 und 13.30 Uhr ankommt, darf bis 14.30 Uhr parkieren.")
    arr = R.choice(range(18 * 60 + 5, 23 * 60))
    a = "Bis 9.00 Uhr am nächsten Morgen"
    w = [hm(arr + 60), "Bis 8.00 Uhr am nächsten Morgen", "Bis 19.00 Uhr am gleichen Abend", "Bis 12.00 Uhr am nächsten Tag"]
    w = [x if x.startswith("Bis") else "Bis " + x for x in w][:3]
    return item("Du kommst an einem Montag um %s in einer blauen Zone an. Wie lange darfst du parkieren?" % hm(arr), a, w,
                "Wer zwischen 18.00 und 8.00 Uhr ankommt, darf bis 9.00 Uhr am Morgen parkieren.")


WEG = [("auf der Autobahn", "Grün"), ("auf einer Hauptstrasse", "Blau"), ("zu einem Schloss als Sehenswürdigkeit", "Braun"),
       ("auf einer Nebenstrasse", "Weiss"), ("auf einer Autostrasse", "Grün")]


def wegweiser(R, lv):
    wo, a = R.choice(WEG)
    w = pick3(R, ["Blau", "Gelb", "Braun", "Grün", "Weiss", "Rot"], a)
    return item("Welche Farbe hat in der Schweiz ein Wegweiser %s?" % wo, a, w,
                "Autobahnen und Autostrassen: grün. Hauptstrassen: blau. Nebenstrassen: weiss. Touristische Ziele: braun.")


ORT = [("ortsbeginn", "Höchstens 50 km/h"), ("ortsbeginn-neben", "Höchstens 50 km/h"), ("ortsende", "Höchstens 80 km/h"), ("zone-30", "Höchstens 30 km/h in der ganzen Zone"),
       ("begegnungszone", "Höchstens 20 km/h"), ("autobahn", "Höchstens 120 km/h"), ("autostrasse", "Höchstens 100 km/h")]


def ort_speed(R, lv):
    k, a = R.choice(ORT)
    w = pick3(R, [x[1] for x in ORT] + ["Höchstens 60 km/h", "Höchstens 130 km/h"], a)
    return item(S.one(k) + "Du fährst mit einem Personenwagen ohne Anhänger an diesem Signal vorbei. Welche Geschwindigkeit gilt danach, wenn kein anderes Signal etwas anderes anzeigt?",
                a, w, "Nach dem Signal „%s“ gilt: %s." % (S.SIGNS[k]["name"], a))


PARKFARBE = [("weiss markierten Feldern", "Parkieren nach den Angaben vor Ort, oft gebührenpflichtig mit Parkuhr"),
             ("blau markierten Feldern", "Parkieren mit Parkscheibe nach den Regeln der blauen Zone"),
             ("gelb markierten Feldern", "Parkieren nur für die angegebenen Berechtigten, zum Beispiel Taxis oder Lieferwagen"),
             ("einer gelben durchgezogenen Linie am Fahrbahnrand", "Halten ist dort verboten"),
             ("einer gelben unterbrochenen Linie am Fahrbahnrand", "Parkieren ist dort verboten, kurzes Halten ist erlaubt"),
             ("einer gelben Zickzacklinie", "Halten ist dort verboten, zum Beispiel bei einer Bushaltestelle")]


def parkfarbe(R, lv):
    where, a = R.choice(PARKFARBE)
    w = near(R, [x[1] for x in PARKFARBE if x[1] != a], a)
    return item("Was gilt bei %s?" % where, a, w,
                "Weiss: Parkieren nach den Angaben vor Ort. Blau: blaue Zone mit Parkscheibe. Gelbe Felder: reserviert. Gelbe Linie durchgezogen: Halteverbot, unterbrochen: Parkverbot.")


# ================================================================ Lichtsignale, Polizei und Markierungen
MARK_QA = [
    ("Was bedeutet Gelb am Lichtsignal?", "Anhalten, wenn das noch sicher möglich ist", ["Schnell noch über die Verzweigung fahren", "Gleich kommt Grün, langsam anfahren", "Nur Abbiegen ist erlaubt"],
     "Gelb heisst: Halt, wenn du noch sicher anhalten kannst. Wer nicht mehr sicher anhalten kann, fährt weiter."),
    ("Was bedeutet Rot und Gelb gleichzeitig?", "Gleich kommt Grün, aber du musst noch stehen bleiben", ["Du darfst sofort losfahren", "Das Lichtsignal ist defekt", "Nur Rechtsabbiegen ist erlaubt"],
     "Rot und Gelb kündigt Grün an. Losfahren darfst du erst bei Grün."),
    ("Was bedeutet ein gelb blinkendes Licht?", "Besondere Vorsicht; es gelten die Signale und die allgemeinen Vortrittsregeln",
     ["Du hast immer Vortritt", "Du musst immer anhalten", "Gleich kommt Rot"],
     "Gelbes Blinklicht warnt. Dann regeln die Signale oder der Rechtsvortritt den Vortritt."),
    ("Welche Rangfolge gilt?", "Zeichen der Polizei vor Lichtsignalen, Lichtsignale vor Signalen, Signale vor den allgemeinen Regeln",
     ["Lichtsignale vor den Zeichen der Polizei", "Signale vor Lichtsignalen", "Rechtsvortritt vor allen Signalen"],
     "Zeichen und Weisungen der Polizei gehen allen anderen vor, dann folgen Lichtsignale, dann Signale und Markierungen."),
    ("Darfst du eine Sicherheitslinie überfahren?", "Nein", ["Ja, zum Überholen", "Ja, wenn kein Gegenverkehr kommt", "Ja, nachts"],
     "Eine Sicherheitslinie (durchgezogen) darfst du nicht überfahren, auch nicht teilweise."),
    ("Darfst du eine Leitlinie überfahren?", "Ja, wenn der Verkehr dadurch nicht gefährdet wird", ["Nein, nie", "Nur nachts", "Nur mit Warnblinker"],
     "Eine Leitlinie (unterbrochen) darfst du überfahren, zum Beispiel zum Überholen, wenn es sicher ist."),
    ("Was bedeutet eine Sperrfläche (weisse schräge Streifen)?", "Sie darf nicht befahren werden", ["Sie ist ein Parkplatz", "Sie ist ein Radstreifen", "Sie darf zum Überholen benützt werden"],
     "Sperrflächen dürfen von Fahrzeugen nicht befahren werden, auch nicht zum Halten."),
    ("Was zeigt eine Haltelinie an?", "Wo du beim Stop, beim Lichtsignal oder bei der Polizei anhalten musst",
     ["Wo ein Parkfeld beginnt", "Wo der Radweg endet", "Wo du überholen darfst"],
     "An der Haltelinie hältst du, wenn ein Signal, ein Lichtsignal oder die Polizei das verlangt."),
    ("Was bedeutet eine Wartelinie (unterbrochene Querlinie)?", "Du musst dort den Vortritt gewähren, wenn nötig anhalten", ["Du musst immer anhalten", "Hier beginnt ein Parkfeld", "Hier endet die Ortschaft"],
     "Die Wartelinie gehört zum Signal „Kein Vortritt“: Du gewährst den Vortritt und hältst nur, wenn es nötig ist."),
    ("Was zeigt ein Radstreifen auf der Fahrbahn?", "Einen Streifen für Velofahrer, abgetrennt mit einer gelben Linie",
     ["Einen Streifen für Busse", "Einen Parkstreifen für Motorräder", "Einen Pannenstreifen"],
     "Radstreifen sind mit gelben Linien und dem Velosymbol markiert."),
]
MARK_TF = [
    "am Lichtsignal folgt auf Grün [Gelb|Rot|Rot und Gelb|gelbes Blinklicht]",
    "am Lichtsignal folgt auf Rot [Rot und Gelb|Grün|Gelb|gelbes Blinklicht]",
    "Zeichen der Polizei gehen [allen anderen Regeln|nur den Signalen|nur dem Rechtsvortritt|keinen anderen Regeln] vor",
    "eine Sicherheitslinie ist eine [durchgezogene|unterbrochene|gelbe gepunktete|rote] Linie",
    "eine Leitlinie darfst du [überfahren, wenn es sicher ist|niemals überfahren|nur nachts überfahren|nur mit Warnblinker überfahren]",
    "Sperrflächen dürfen [nicht befahren werden|befahren werden|zum Parkieren benützt werden|nur von Personenwagen befahren werden]",
    "bei gelbem Blinklicht regeln [die Signale und Vortrittsregeln|die Farben des Lichtsignals|nur Fussgänger|die Hupe] den Vortritt",
    "an der Haltelinie hältst du [vor der Linie|auf der Linie|hinter der Linie|irgendwo davor]",
    "eine gelbe durchgezogene Linie am Fahrbahnrand bedeutet [Halteverbot|Parkieren erlaubt|blaue Zone|Radweg]",
    "eine gelbe Zickzacklinie bedeutet [Halteverbot|Parkieren für Taxis|Fussgängerstreifen|Ortsbeginn]",
    ("bei Gelb fährt weiter, wer nicht mehr sicher anhalten kann", "bei Gelb muss man immer beschleunigen"),
    ("ein grüner Pfeil im Lichtsignal gibt eine Richtung frei", "ein grüner Pfeil im Lichtsignal gilt nur für Velofahrer"),
]

POLICE = [("hebt einen Arm senkrecht nach oben", "Vor der Verzweigung anhalten", "Der hochgehobene Arm bedeutet Halt für alle, die sich der Verzweigung nähern."),
          ("hält beide Arme seitlich ausgestreckt; du fährst auf seine Brust zu", "Halt, warten", "Wer auf die Brust des Polizisten zufährt, muss halten."),
          ("hält beide Arme seitlich ausgestreckt; du fährst auf seinen Rücken zu", "Halt, warten", "Wer auf den Rücken des Polizisten zufährt, muss halten."),
          ("hält beide Arme seitlich ausgestreckt; du fährst parallel zu seinen Armen", "Fahren, wenn der Weg frei ist",
           "Der Verkehr in Richtung der ausgestreckten Arme darf fahren."),
          ("hält einen Arm seitlich ausgestreckt; du fährst auf seine Brust zu", "Halt, warten", "Auch bei einem ausgestreckten Arm muss halten, wer auf Brust oder Rücken zufährt.")]


def police(R, lv):
    pose, a, why = R.choice(POLICE)
    lamp = R.choice(["", " Das Lichtsignal zeigt Grün.", " Das Lichtsignal zeigt Rot.", " An deiner Strasse steht ein Stop-Signal.", " Du bist auf einer Hauptstrasse."])
    w = pick3(R, ["Vor der Verzweigung anhalten", "Halt, warten", "Fahren, wenn der Weg frei ist", "Nach dem Lichtsignal richten", "Nur rechts abbiegen"], a)
    return item("An der Verzweigung regelt ein Polizist den Verkehr. Er %s.%s Was gilt für dich?" % (pose, lamp), a, w,
                "Zeichen der Polizei gehen Lichtsignalen und Signalen vor. %s" % why)


def yellow_scene(R, lv):
    v = R.choice([30, 40, 50, 60])
    d = R.choice([5, 10, 15, 20, 30, 40, 50, 60])
    reac = v / 10 * 3
    brake = (v / 10) ** 2 / 2
    stop = reac + brake
    if abs(d - stop) < 4:
        return None
    can = d > stop
    a = "Anhalten, denn ich kann vor der Haltelinie sicher halten" if can else "Weiterfahren, denn ich kann nicht mehr sicher anhalten"
    w = ["Anhalten, denn ich kann vor der Haltelinie sicher halten", "Weiterfahren, denn ich kann nicht mehr sicher anhalten",
         "Stark beschleunigen, um noch bei Gelb durchzukommen", "Mitten auf der Verzweigung stehen bleiben"]
    w = [x for x in w if x != a]
    return item("Du fährst mit %d km/h. Das Lichtsignal wechselt auf Gelb, als du noch %d Meter von der Haltelinie entfernt bist. "
                "Dein Anhalteweg bei einer Notbremsung beträgt etwa %d Meter. Was tust du?" % (v, d, round(stop)), a, w,
                "Kannst du vor der Haltelinie sicher anhalten, musst du bei Gelb halten. Ist der Anhalteweg (%d m) länger als die Strecke bis zur Linie (%d m), fährst du weiter."
                % (round(stop), d))


VORNE = ["einem langsamen Traktor", "einem Lastwagen", "einem Velofahrer", "einem Mähdrescher", "einem Postauto", "einem Wohnmobil", "einem Pferdefuhrwerk"]
ZIEL = [("überholen", "Überholen"), ("links in eine Einfahrt abbiegen", "Linksabbiegen"), ("wenden", "Wenden")]


def lane(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    want, nm = R.choice(ZIEL)
    v = R.choice(VORNE)
    a = "Ja, wenn es sicher möglich ist" if ok else "Nein, ich darf die Linie nicht überfahren"
    w = [x for x in ["Ja, wenn es sicher möglich ist", "Nein, ich darf die Linie nicht überfahren",
                     "Ja, aber nur mit Warnblinklicht", "Ja, wenn ich vorher hupe"] if x != a]
    return item(S.centre_svg(k) + "Du fährst im blauen Auto hinter %s. In der Mitte der Fahrbahn ist %s. Du willst %s. Darfst du dafür über die Linie fahren?"
                % (v, S.CENTRE[k][0], want), a, w,
                "Eine Leitlinie (unterbrochen) darfst du überfahren, wenn es sicher ist. Eine Sicherheitslinie (durchgezogen) darfst du auch zum %s nicht überfahren; "
                "bei einer Sicherheitslinie mit Leitlinie gilt die Linie auf deiner Seite." % nm)


UNITS = [
    U("gefahrensignale", 1, "Gefahrensignale: Kurven, Verzweigungen, Bahnübergänge und Wildwechsel", "Gefahrensignale",
      "Theorieprüfung Kategorie B (Schweiz): Gefahrensignale erkennen – Kurven, Rechtsvortritt, Glätte, Kinder, Wildwechsel, Baustellen und Bahnübergänge. 1000 Übungsfragen mit Lösungen.",
      "Dreiecke warnen: aufmerksam und langsamer", "Gefahrensignale erkennen, wo sie stehen, was Zusatztafeln sagen und wie du bei Glätte, Wild und Bahnübergängen richtig reagierst.",
      "Gefahrensignale nach der Signalisationsverordnung (SSV), ihre Bedeutung und das richtige Verhalten",
      ["<b>Gefahrensignale</b> sind Dreiecke mit der Spitze nach oben und rotem Rand. Sie verbieten nichts, aber sie verlangen <b>erhöhte Aufmerksamkeit</b>.",
       "Ausserorts stehen sie in der Regel <b>150 bis 250 Meter</b> vor der Gefahr, innerorts <b>bis 50 Meter</b> davor. Eine Zusatztafel kann eine andere Distanz angeben.",
       "Rechne die Zeit bis zur Gefahr aus: <b>km/h ÷ 3.6 = Meter pro Sekunde</b>."],
      [("Du fährst 90 km/h an einem Gefahrensignal mit „250 m“ vorbei. Wie viele Sekunden sind es bis zur Gefahrenstelle?",
        ["90 km/h ÷ 3.6 = 25 m/s", "250 m ÷ 25 m/s = 10 s"], "Etwa 10 Sekunden")],
      ["Ein Gefahrensignal nicht beachten, weil die Gefahr noch nicht zu sehen ist.", "Bei Wildwechsel stark ausweichen statt bremsen.",
       "Nach einem Wildunfall weiterfahren, ohne die Polizei zu benachrichtigen."],
      [("Muss ich bei einem Gefahrensignal anhalten?", "Nein. Gefahrensignale verlangen erhöhte Aufmerksamkeit und, wenn nötig, eine angepasste Geschwindigkeit."),
       ("Was mache ich nach einem Wildunfall?", "Warnblinker einschalten, die Unfallstelle mit dem Pannendreieck sichern und sofort die Polizei benachrichtigen. Das Tier nimmst du nicht mit.")],
      dict(qa=GEF_QA, tf=GEF_TF, topic="Gefahrensignale"),
      [(14, ctx(Q.meaning(GEFAHR), GEN)), (10, ctx(Q.action(GEFAHR), GEN)), (8, ctx(Q.name(GEFAHR), GEN)), (12, Q.pick(GEFAHR, ALL)), (8, Q.odd_kind(GEFAHR, ALL)),
       (6, Q.pair(GEFAHR)), (8, ctx(hazard, WX)), (12, ctx(gef_dist, GEN)), (12, ctx(reach, GEN))]),
    U("vorschrift-und-vortrittssignale", 2, "Vorschrift- und Vortrittssignale: Stop, Verbote und Tempolimiten",
      "Vorschrift- und Vortrittssignale",
      "Theorieprüfung Kategorie B (Schweiz): Stop, Kein Vortritt, Hauptstrasse, Verbote, Gebote, Halten und Parkieren verboten, Kreisel, Begegnungszone, Ordnungsbussen. 1000 Übungsfragen.",
      "Rot umrandet verbietet, blau gebietet", "Stop und Kein Vortritt, Halten und Parkieren verboten, Kreisel, Begegnungszone und was zu schnelles Fahren kostet.",
      "Vorschrift- und Vortrittssignale nach der SSV, Höchstgeschwindigkeiten, Ordnungsbussen und Massnahmen bei Geschwindigkeitsüberschreitungen",
      ["<b>Runde Signale mit rotem Rand</b> verbieten etwas, <b>blaue runde Signale</b> schreiben etwas vor.",
       "<b>Stop</b> heisst immer anhalten. Bei <b>„Kein Vortritt“</b> hältst du nur, wenn es nötig ist.",
       "<b>Halten verboten</b>: gar nicht halten. <b>Parkieren verboten</b>: kurz halten zum Ein- und Aussteigen oder Umladen ist erlaubt.",
       "Kleine Überschreitungen kosten eine <b>Ordnungsbusse</b>. Wer stärker zu schnell fährt, wird angezeigt und riskiert den <b>Führerausweis</b>."],
      [("Du fährst innerorts 62 km/h, erlaubt sind 50 km/h (Toleranz schon abgezogen). Was zahlst du?", ["62 − 50 = 12 km/h zu schnell", "Innerorts 11–15 km/h: 250 Franken"],
        "250 Franken Ordnungsbusse")],
      ["Beim Stop nur langsam weiterrollen.", "Bei „Halten verboten“ kurz jemanden aussteigen lassen.", "Beim Einfahren in den Kreisel links blinken."],
      [("Was ist der Unterschied zwischen Halten und Parkieren?", "Halten ist ein kurzer Halt, zum Beispiel zum Ein- und Aussteigen. Parkieren ist das Abstellen des Fahrzeugs darüber hinaus."),
       ("Ab wann verliere ich den Führerausweis wegen zu schnellen Fahrens?", "Innerorts ab 21 km/h zu schnell (mindestens 1 Monat), ausserorts ab 26 km/h, auf der Autobahn ab 31 km/h, jeweils nach Abzug der Toleranz.")],
      dict(qa=VOR_QA, tf=VOR_TF, topic="Vorschrift- und Vortrittssignale"),
      [(12, ctx(Q.meaning(VORSCHRIFT + VORTRITT), GEN)), (10, ctx(Q.action(VORSCHRIFT + VORTRITT), GEN)), (6, Q.name(VORSCHRIFT + VORTRITT)),
       (10, Q.pick(VORSCHRIFT + VORTRITT, ALL)), (5, Q.odd_kind(VORSCHRIFT + VORTRITT, ALL)), (5, Q.pair(VORSCHRIFT + VORTRITT)),
       (4, Q.group_of(GEFAHR + VORSCHRIFT + VORTRITT + HINWEIS)), (4, Q.shape), (26, ctx(speed_scene, GEN)), (12, ctx(halt_scene, GEN)), (6, ctx(roundabout, GEN))]),
    U("hinweissignale-und-parkieren", 3, "Hinweissignale und Parkieren: Ortstafel, Autobahn, blaue Zone", "Hinweissignale und Parkieren",
      "Theorieprüfung Kategorie B (Schweiz): Ortstafel, Autobahn und Autostrasse, Vignette, Wegweiser, Fussgängerstreifen, blaue Zone und Parkscheibe, Parkfelder und Zusatztafeln. 1000 Übungsfragen.",
      "50 – 80 – 100 – 120 km/h", "Ortsbeginn und 50 km/h, ausserorts 80, Autostrasse 100, Autobahn 120 mit Vignette, Wegweiserfarben, blaue Zone und Zusatztafeln.",
      "Hinweissignale nach der SSV, allgemeine Höchstgeschwindigkeiten, Markierungen für das Parkieren und die blaue Zone",
      ["Nach dem <b>Ortsbeginn</b> gilt 50 km/h, ausserorts 80, auf <b>Autostrassen</b> 100 und auf <b>Autobahnen</b> 120 km/h.",
       "Wegweiser: <b>grün</b> auf Autobahnen, <b>blau</b> auf Hauptstrassen, <b>weiss</b> auf Nebenstrassen.",
       "In der <b>blauen Zone</b> stellst du die Parkscheibe auf den <b>nächsten Strich</b> nach der Ankunft und darfst dann eine Stunde parkieren."],
      [("Du kommst um 9.10 Uhr in der blauen Zone an. Bis wann darfst du parkieren?", ["Parkscheibe auf den nächsten Strich: 9.30 Uhr", "9.30 Uhr + 1 Stunde"],
        "Bis 10.30 Uhr")],
      ["Erst ab den ersten Häusern 50 km/h fahren statt ab dem Ortsbeginn.", "Die Parkscheibe auf die genaue Ankunftszeit stellen.",
       "Ohne Vignette auf die Autobahn fahren."],
      [("Gibt es auf Schweizer Autobahnen nur eine empfohlene Richtgeschwindigkeit?", "Nein. Auf Schweizer Autobahnen gilt eine feste Höchstgeschwindigkeit von 120 km/h, wenn nichts anderes signalisiert ist."),
       ("Was gilt über Mittag in der blauen Zone?", "Wer zwischen 11.30 und 13.30 Uhr ankommt, darf bis 14.30 Uhr parkieren.")],
      dict(qa=HIN_QA, tf=HIN_TF, topic="Hinweissignale"),
      [(10, ctx(Q.meaning(HINWEIS), GEN)), (8, ctx(Q.action(HINWEIS), GEN)), (6, Q.name(HINWEIS)), (8, Q.pick(HINWEIS, ALL)), (5, Q.odd_kind(HINWEIS, ALL)), (5, Q.pair(HINWEIS)),
       (5, Q.shape), (16, ctx(zusatz, GEN)), (20, blue_zone), (8, ctx(wegweiser, GEN)), (10, ctx(ort_speed, GEN)), (8, parkfarbe)]),
    U("lichtsignale-polizei-und-markierungen", 4, "Lichtsignale, Zeichen der Polizei und Markierungen", "Lichtsignale und Markierungen",
      "Theorieprüfung Kategorie B (Schweiz): Lichtsignale und Gelb, Zeichen der Polizei, Haltelinie, Wartelinie, Sicherheitslinie, Leitlinie, Sperrfläche und gelbe Markierungen. 1000 Fragen.",
      "Grün, Gelb, Rot, Rot-Gelb, Grün", "Lichtsignale und Gelb, Zeichen der Polizei und Rangfolge, Sicherheits- und Leitlinien, Sperrflächen und gelbe Markierungen.",
      "Lichtsignale, Zeichen der Polizei, Markierungen und die Rangfolge der Regeln",
      ["Das Lichtsignal wechselt <b>Grün – Gelb – Rot – Rot und Gelb – Grün</b>. Bei Gelb hältst du, wenn du noch sicher anhalten kannst.",
       "<b>Rangfolge</b>: Zeichen der Polizei vor Lichtsignalen, Lichtsignale vor Signalen und Markierungen, diese vor den allgemeinen Regeln wie dem Rechtsvortritt.",
       "<b>Sicherheitslinie</b> (durchgezogen): nicht überfahren. <b>Leitlinie</b> (unterbrochen): überfahren, wenn es sicher ist."],
      [("Das Lichtsignal zeigt Grün, ein Polizist hebt den Arm senkrecht nach oben. Was gilt?", ["Zeichen der Polizei gehen dem Lichtsignal vor", "Der hochgehobene Arm bedeutet Halt"],
        "Vor der Verzweigung anhalten")],
      ["Bei Rot und Gelb schon losfahren.", "Bei Gelb beschleunigen, obwohl man sicher anhalten könnte.", "Eine Sicherheitslinie zum Überholen eines Traktors überfahren."],
      [("Darf ich bei Gelb noch fahren?", "Nur wenn du nicht mehr sicher vor der Haltelinie anhalten kannst."),
       ("Was gilt, wenn Lichtsignal und Polizei sich widersprechen?", "Die Zeichen der Polizei gehen dem Lichtsignal vor.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="Lichtsignale und Markierungen"),
      [(12, ctx(Q.lights, GEN)), (6, ctx(Q.sequence, GEN)), (22, ctx(lane, GEN)), (16, ctx(police, GEN)), (16, ctx(yellow_scene, GEN)), (10, parkfarbe)]),
]
