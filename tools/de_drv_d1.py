# -*- coding: utf-8 -*-
"""Führerschein-Theorie Klasse B, Teil 1: Verkehrszeichen, Zusatzzeichen, Ampeln und Markierungen (drv.py de verkehrszeichen)."""
import drv
import de_drv_signs as S
import de_drv_q as Q
from sci_common import item
from us_dmv import near

GEFAHR, VORSCHRIFT, RICHT = S.keys("gefahr"), S.keys("vorschrift"), S.keys("richt")
ALL = list(S.SIGNS)
TAGE = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]


def U(*a, **k):
    return drv.U("de", *a, **k)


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


GEN = ["", "Du fährst mit einem Pkw.", "Du bist noch in der Probezeit.", "Du fährst mit zwei Mitfahrern.", "Du fährst ein geliehenes Auto.",
       "Du übst mit deiner Fahrlehrerin.", "Du übst mit deinem Fahrlehrer.", "Du bist auf dem Weg zur Arbeit."]
WX = ["", "Es ist Nacht.", "Es regnet.", "Es ist neblig.", "Es ist früh am Morgen.", "Die Sonne blendet."]


# ---------- Bußgeldkatalog für Pkw: Geschwindigkeit (Euro, Punkte, Monate Fahrverbot) ----------
INNER = [(10, 30, 0, 0), (15, 50, 0, 0), (20, 70, 0, 0), (25, 115, 1, 0), (30, 180, 1, 0), (40, 260, 2, 1), (50, 400, 2, 1),
         (60, 560, 2, 2), (70, 700, 2, 3), (999, 800, 2, 3)]
OUTER = [(10, 20, 0, 0), (15, 40, 0, 0), (20, 60, 0, 0), (25, 100, 1, 0), (30, 150, 1, 0), (40, 200, 1, 0), (50, 320, 2, 1),
         (60, 480, 2, 1), (70, 600, 2, 2), (999, 700, 2, 3)]


def fine(over, inner):
    for lim, eur, pts, mon in (INNER if inner else OUTER):
        if over <= lim:
            return eur, pts, mon


def euro(x):
    return "%d €" % x


def pkt(p):
    return "kein Punkt" if p == 0 else ("1 Punkt" if p == 1 else "%d Punkte" % p)


# ================================================================ Gefahrzeichen
GEF_QA = [
    ("Welche Form haben Gefahrzeichen?", "Ein Dreieck mit der Spitze nach oben und rotem Rand",
     ["Ein Kreis mit rotem Rand", "Ein Dreieck mit der Spitze nach unten", "Ein blaues Rechteck"],
     "Gefahrzeichen sind Dreiecke mit der Spitze nach oben, weißem Grund und rotem Rand."),
    ("Wie weit vor der Gefahrstelle stehen Gefahrzeichen außerorts in der Regel?", "Etwa 150 bis 250 Meter", ["Etwa 20 bis 50 Meter", "Etwa 500 bis 800 Meter", "Direkt an der Gefahrstelle"],
     "Außerorts stehen Gefahrzeichen meist 150 bis 250 Meter vor der Gefahr, innerorts kurz davor. Steht die Gefahr weiter weg, zeigt ein Zusatzzeichen die Entfernung."),
    ("Wo stehen Gefahrzeichen innerorts in der Regel?", "Kurz vor der Gefahrstelle", ["Etwa 250 Meter vor der Gefahrstelle", "Immer genau einen Kilometer davor", "Hinter der Gefahrstelle"],
     "Innerorts stehen Gefahrzeichen kurz vor der Gefahrstelle, weil dort langsamer gefahren wird."),
    ("Was verlangt ein Gefahrzeichen von dir?", "Erhöhte Aufmerksamkeit und, wenn nötig, eine angepasste Geschwindigkeit",
     ["Sofort anhalten", "Hupen, um andere zu warnen", "Das Fahrlicht einschalten"],
     "Gefahrzeichen mahnen zu besonderer Vorsicht. Du stellst dich mit Aufmerksamkeit und Geschwindigkeit auf die Gefahr ein."),
    ("Ein Gefahrzeichen hat ein Zusatzzeichen „200 m“. Was bedeutet das?", "Die Gefahrstelle beginnt in etwa 200 Metern",
     ["Die Gefahr gilt auf den nächsten 200 Metern", "Du darfst höchstens 200 Meter weit fahren", "Der Abstand zum Vorausfahrenden muss 200 Meter betragen"],
     "Eine Entfernungsangabe unter dem Gefahrzeichen zeigt, wie weit die Gefahrstelle noch entfernt ist."),
    ("Ein Gefahrzeichen hat ein Zusatzzeichen „1,5 km“ mit Pfeilen nach oben und unten. Was bedeutet das?", "Die Gefahrstrecke ist etwa 1,5 Kilometer lang",
     ["Die Gefahrstelle kommt erst in 1,5 Kilometern", "Ab hier gilt 15 km/h", "Nach 1,5 Kilometern beginnt die Autobahn"],
     "Eine Längenangabe mit senkrechten Pfeilen zeigt die Länge der Gefahrstrecke."),
    ("Was bedeutet das Zeichen „Kinder“ in der Nähe einer Schule?", "Kinder können plötzlich auf die Fahrbahn laufen",
     ["Hier ist ein Spielplatz für Kinder, die Fahrbahn ist gesperrt", "Kinder haben hier immer Vorfahrt", "Nur Schulbusse dürfen hier fahren"],
     "Das Zeichen warnt vor Kindern. Du fährst langsamer und bremsbereit."),
    ("Was bedeutet das Zeichen „Kreuzung oder Einmündung mit Vorfahrt von rechts“?", "An der nächsten Kreuzung gilt rechts vor links",
     ["Du hast an der nächsten Kreuzung Vorfahrt", "Du musst an der nächsten Kreuzung immer anhalten", "Rechts abbiegen ist verboten"],
     "Zeichen 102 warnt: An der nächsten Kreuzung oder Einmündung hat der Verkehr von rechts Vorfahrt."),
    ("Wie weit ist ein Bahnübergang bei einer dreistreifigen Bake etwa noch entfernt?", "Etwa 240 Meter", ["Etwa 80 Meter", "Etwa 160 Meter", "Etwa 400 Meter"],
     "Die Baken stehen etwa 240, 160 und 80 Meter vor dem Bahnübergang (drei, zwei und ein Streifen)."),
    ("Was bedeutet das Zeichen „Schleuder- oder Rutschgefahr“?", "Die Fahrbahn kann bei Nässe oder Schmutz glatt sein",
     ["Hier ist eine Waschanlage", "Hier dürfen nur Fahrzeuge mit Winterreifen fahren", "Hier gilt ein Überholverbot"],
     "Das Zeichen warnt vor glatter Fahrbahn. Fahre langsamer und vermeide ruckartiges Bremsen und Lenken."),
    ("Was solltest du beim Zeichen „Wildwechsel“ vor allem in der Dämmerung tun?", "Langsamer fahren und die Fahrbahnränder beobachten",
     ["Mit Fernlicht schneller fahren", "Hupen, damit Tiere fliehen", "Dicht hinter dem Vorausfahrenden bleiben"],
     "Wild ist oft in der Dämmerung unterwegs. Wer langsamer fährt, kann rechtzeitig bremsen."),
    ("Ein Reh springt plötzlich vor dir auf die Fahrbahn. Was ist richtig?", "Kräftig bremsen, das Lenkrad gerade halten und hupen",
     ["Stark ausweichen, egal wohin", "Gas geben, um schnell vorbeizukommen", "Die Augen schließen und abwarten"],
     "Ausweichmanöver enden oft am Baum oder im Gegenverkehr. Besser bremsen, geradeaus bleiben und hupen."),
    ("Was bedeutet das Zeichen „Arbeitsstelle“?", "Es folgt eine Baustelle", ["Hier ist ein Gewerbegebiet", "Hier arbeiten Polizisten", "Ab hier ist Feierabendverkehr"],
     "Zeichen 123 warnt vor einer Baustelle. Achte auf Arbeitende, Baufahrzeuge und verengte Fahrstreifen."),
    ("Was zeigt das Zeichen „Gefahrstelle“ mit Ausrufezeichen ohne Zusatzzeichen?", "Eine Gefahr, für die es kein eigenes Gefahrzeichen gibt",
     ["Eine Polizeikontrolle", "Das Ende aller Verbote", "Eine Stelle, an der man nicht halten darf"],
     "Zeichen 101 steht für Gefahren ohne eigenes Zeichen. Oft zeigt ein Zusatzzeichen die Art der Gefahr."),
]
GEF_TF = [
    "Gefahrzeichen sind Dreiecke mit der Spitze nach [oben|unten|links|rechts]",
    "außerorts stehen Gefahrzeichen meist [150 bis 250|20 bis 50|500 bis 700|1000 bis 1500] Meter vor der Gefahrstelle",
    "innerorts stehen Gefahrzeichen [kurz vor der Gefahrstelle|250 Meter davor|einen Kilometer davor|hinter der Gefahrstelle]",
    "die dreistreifige Bake steht etwa [240|80|160|400] Meter vor dem Bahnübergang",
    "die einstreifige Bake steht etwa [80|240|160|20] Meter vor dem Bahnübergang",
    "die zweistreifige Bake steht etwa [160|80|240|400] Meter vor dem Bahnübergang",
    "Zeichen 102 bedeutet an der nächsten Kreuzung [rechts vor links|Vorfahrt für dich|Halt für alle|Wendeverbot]",
    "bei Wildwechsel ist das Risiko in der [Dämmerung|Mittagszeit|ersten Stunde nach Mitternacht nie|Hauptverkehrszeit am wenigsten] besonders hoch",
    "bei Schleuder- oder Rutschgefahr solltest du [ruckartiges Bremsen und Lenken vermeiden|kräftig beschleunigen|die Kupplung schleifen lassen|dicht auffahren]",
    "vor einem Gefälle wählst du [rechtzeitig einen niedrigeren Gang|den höchsten Gang|den Leerlauf|die Parkbremse]",
    "ein Zusatzzeichen mit einer Entfernung zeigt, [wie weit die Gefahrstelle entfernt ist|wie schnell du fahren darfst|wo du parken darfst|wie lang die Ortschaft ist]",
    "bei einem Wildunfall sicherst du die Unfallstelle und [rufst die Polizei|fährst sofort weiter|nimmst das Tier mit|räumst die Fahrbahn nie]",
    ("Gefahrzeichen mahnen zu erhöhter Aufmerksamkeit", "Gefahrzeichen verbieten immer das Weiterfahren"),
    ("auf einer verengten Fahrbahn rechnest du mit Gegenverkehr", "auf einer verengten Fahrbahn hast du immer Vorrang"),
]

HAZ = [("gefahrstelle", "Eine Gefahrstelle unbekannter Art"), ("kinder", "Kinder an einer Schule"), ("wildwechsel", "Wildtiere auf der Fahrbahn"),
       ("schleudergefahr", "Glätte bei Nässe oder Schmutz"), ("eisglaette", "Schnee- oder Eisglätte"), ("arbeitsstelle", "Eine Baustelle"),
       ("fussgaenger", "Fußgänger auf der Fahrbahn"), ("radverkehr", "Kreuzende Radfahrer"), ("bahnuebergang", "Ein Bahnübergang ohne Schranken"),
       ("bahnuebergang-schranke", "Ein Bahnübergang mit Schranken"), ("gefaelle", "Eine starke Gefällstrecke"), ("steigung", "Eine starke Steigung"),
       ("verengte-fahrbahn", "Eine schmaler werdende Fahrbahn"), ("unebene-fahrbahn", "Eine unebene Fahrbahn"), ("ampel", "Eine Ampel"),
       ("kurve-rechts", "Eine Rechtskurve"), ("doppelkurve", "Zwei Kurven, die erste nach links"), ("kreuzung-rechts", "Eine Kreuzung mit rechts vor links")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "Vor welcher Gefahr warnt dich dieses Zeichen?", a, w,
                "Zeichen %s „%s“: %s." % (S.SIGNS[k]["nr"], S.SIGNS[k]["name"], S.SIGNS[k]["meaning"][:1].upper() + S.SIGNS[k]["meaning"][1:]))


DIST = [("außerorts", "150 bis 250 Meter vor der Gefahrstelle"), ("innerorts", "kurz vor der Gefahrstelle")]


def gef_dist(R, lv):
    k = R.choice(GEFAHR[:17])
    wo, a = R.choice(DIST)
    z = R.choice([None, 50, 100, 150, 200, 300, 400, 500, 600])
    if z:
        opts = ["etwa %d Meter hinter dem Zeichen" % x for x in (50, 100, 150, 200, 300, 400, 500, 600) if x != z]
        R.shuffle(opts)
        return item(S.one(k) + "Du fährst %s. Unter diesem Zeichen steht ein Zusatzzeichen „%d m“. Wo beginnt die Gefahrstelle?" % (wo, z),
                    "Etwa %d Meter hinter dem Zeichen" % z, [o[:1].upper() + o[1:] for o in opts[:3]],
                    "Das Zusatzzeichen gibt die Entfernung bis zur Gefahrstelle an: etwa %d Meter." % z)
    w = ["Kurz vor der Gefahrstelle", "150 bis 250 Meter vor der Gefahrstelle", "Genau an der Gefahrstelle", "Etwa einen Kilometer vor der Gefahrstelle"]
    a = a[:1].upper() + a[1:]
    return item(S.one(k) + "Du fährst %s. Ein Zusatzzeichen gibt es nicht. Wo steht dieses Gefahrzeichen in der Regel?" % wo, a, [x for x in w if x != a],
                "Außerorts stehen Gefahrzeichen meist 150 bis 250 Meter vor der Gefahrstelle, innerorts kurz davor.")


BAKE = [(3, 240), (2, 160), (1, 80)]


def bake(R, lv):
    k, m = R.choice(BAKE)
    v = R.choice([60, 70, 80, 90, 100])
    sec = m / (v / 3.6)
    t = R.random() < 0.5
    if t:
        a = "Etwa %d Meter" % m
        w = ["Etwa %d Meter" % x for x in (40, 80, 120, 160, 200, 240, 320) if x != m]
        R.shuffle(w)
        return item("Du fährst mit %d km/h auf einer Landstraße und siehst rechts eine Bake mit %d roten Streifen. Wie weit ist der Bahnübergang etwa noch entfernt?" % (v, k),
                    a, w[:3], "Die Baken haben drei, zwei und einen Streifen und stehen etwa 240, 160 und 80 Meter vor dem Bahnübergang.")
    s = round(sec)
    a = "Etwa %d Sekunden" % s
    w = ["Etwa %d Sekunden" % x for x in sorted({max(1, s - 4), max(1, s - 2), s + 2, s + 4, s * 2}) if x != s]
    R.shuffle(w)
    return item("Du fährst mit %d km/h und kommst an der Bake mit %d Streifen vorbei (etwa %d Meter vor dem Bahnübergang). "
                "Wie viele Sekunden brauchst du ungefähr bis zum Bahnübergang, wenn du nicht langsamer wirst?" % (v, k, m),
                a, w[:3], "%d km/h sind etwa %.1f Meter pro Sekunde (km/h geteilt durch 3,6). %d m ÷ %.1f m/s ≈ %d Sekunden."
                % (v, v / 3.6, m, v / 3.6, s))


# ================================================================ Vorschriftzeichen
VOR_QA = [
    ("Was musst du an einem Stoppschild tun?", "An der Haltlinie anhalten und Vorfahrt gewähren, auch wenn frei ist",
     ["Nur anhalten, wenn ein Fahrzeug kommt", "Langsam weiterrollen, wenn die Straße frei aussieht", "Hupen und vorsichtig einfahren"],
     "Bei Zeichen 206 musst du immer anhalten, an der Haltlinie oder dort, wo du die Straße überblicken kannst."),
    ("Was musst du bei „Vorfahrt gewähren!“ tun?", "Vorfahrt gewähren und nur wenn nötig anhalten",
     ["Immer mindestens drei Sekunden anhalten", "Zügig beschleunigen und einfädeln", "Den Verkehr auf der Hauptstraße durch Hupen warnen"],
     "Bei Zeichen 205 musst du nicht immer anhalten, aber du darfst niemanden auf der Vorfahrtstraße behindern."),
    ("Welche Form hat das Zeichen „Vorfahrt gewähren!“?", "Ein Dreieck mit der Spitze nach unten", ["Ein Achteck", "Ein Dreieck mit der Spitze nach oben", "Eine gelbe Raute"],
     "Zeichen 205 ist das einzige Dreieck mit der Spitze nach unten."),
    ("Was verbieten Zeichen mit rotem Rand und weißem Grund in der Regel?", "Sie verbieten etwas, zum Beispiel die Einfahrt oder eine Geschwindigkeit",
     ["Sie warnen vor einer Gefahr", "Sie zeigen den Weg", "Sie schreiben eine Fahrtrichtung vor"],
     "Runde Zeichen mit rotem Rand sind Verbote, blaue runde Zeichen sind Gebote."),
    ("Was zeigen blaue runde Zeichen?", "Ein Gebot, zum Beispiel eine vorgeschriebene Fahrtrichtung", ["Ein Verbot", "Eine Gefahr", "Einen Parkplatz"],
     "Blaue runde Zeichen schreiben etwas vor, etwa die Fahrtrichtung, einen Radweg oder den Kreisverkehr."),
    ("Wie lange darfst du im eingeschränkten Haltverbot höchstens halten?", "Drei Minuten, außer zum Ein- und Aussteigen oder Be- und Entladen",
     ["Gar nicht, auch nicht kurz", "Eine Stunde mit Parkscheibe", "Unbegrenzt, solange du im Auto sitzt"],
     "Im eingeschränkten Haltverbot (Zeichen 286) darfst du bis zu drei Minuten halten; Ein- und Aussteigen sowie Laden sind auch länger erlaubt."),
    ("Darfst du im absoluten Haltverbot kurz halten, um jemanden aussteigen zu lassen?", "Nein, Halten ist auf der Fahrbahn verboten",
     ["Ja, bis zu drei Minuten", "Ja, wenn das Warnblinklicht an ist", "Ja, wenn du im Auto bleibst"],
     "Zeichen 283 verbietet jedes Halten auf der Fahrbahn, auch zum Ein- und Aussteigen."),
    ("Wo gilt ein Halt- oder Parkverbot-Zeichen?", "Ab dem Zeichen bis zur nächsten Kreuzung oder Einmündung auf derselben Straßenseite, wenn nichts anderes angezeigt ist",
     ["Nur genau neben dem Zeichen", "Auf beiden Straßenseiten bis zum Ortsende", "Nur 10 Meter hinter dem Zeichen"],
     "Haltverbote gelten auf der Straßenseite, auf der sie stehen, bis zur nächsten Kreuzung oder Einmündung, sofern kein Ende angezeigt ist."),
    ("Wo endet ein Überholverbot (Zeichen 276), wenn kein Ende-Zeichen und kein Zusatzzeichen steht?", "Es gilt bis zu einem Ende-Zeichen oder dem Zeichen „Ende sämtlicher Streckenverbote“",
     ["Nach genau 100 Metern", "An der nächsten Kreuzung", "Am Ortsschild, auch ohne Zeichen"],
     "Streckenverbote enden mit einem Ende-Zeichen oder Zeichen 282. Steht ein Zusatzzeichen mit Länge, endet es danach."),
    ("Was bedeutet das Zeichen „Verbot für Fahrzeuge aller Art“?", "Kein Fahrzeug darf einfahren; Fahrräder dürfen geschoben werden",
     ["Nur Lkw dürfen nicht einfahren", "Nur Anlieger dürfen parken", "Fahrzeuge dürfen nur mit 30 km/h fahren"],
     "Zeichen 250 ist ein weißer Kreis mit rotem Rand ohne Symbol. Es verbietet Fahrzeuge aller Art."),
    ("Was bedeutet das Zeichen „Kreisverkehr“ zusammen mit „Vorfahrt gewähren!“?", "Wer im Kreisverkehr fährt, hat Vorfahrt",
     ["Wer in den Kreisverkehr einfährt, hat Vorfahrt", "Es gilt rechts vor links", "Du musst im Kreis nach links blinken"],
     "Mit Zeichen 215 und 205 hat der Verkehr im Kreis Vorfahrt. Beim Einfahren blinkst du nicht, beim Ausfahren rechts."),
    ("Was bedeutet das Zeichen „Ende sämtlicher Streckenverbote“?", "Alle vorher angeordneten Streckenverbote wie Tempolimit und Überholverbot enden",
     ["Ab hier gibt es keine Verkehrsregeln mehr", "Die Autobahn endet", "Ab hier gilt rechts vor links"],
     "Nach Zeichen 282 gelten wieder die allgemeinen Regeln, zum Beispiel 100 km/h außerorts."),
    ("Darfst du in einer Tempo-30-Zone schneller fahren, wenn die Straße frei ist?", "Nein, 30 km/h gilt in der ganzen Zone", ["Ja, bis 50 km/h", "Ja, nachts", "Ja, auf Hauptstraßen in der Zone"],
     "Das Zeichen gilt bis zum Ende der Zone. An jeder Einfahrt in die Zone steht es erneut."),
]
VOR_TF = [
    "beim Stoppschild musst du [immer anhalten|nur bei Verkehr anhalten|nie anhalten|nur nachts anhalten]",
    "das Stoppschild ist ein [Achteck|Dreieck|Kreis|Quadrat]",
    "Zeichen 205 „Vorfahrt gewähren!“ ist ein Dreieck mit der Spitze nach [unten|oben|links|rechts]",
    "runde Zeichen mit rotem Rand sind [Verbote|Gebote|Warnungen|Wegweiser]",
    "blaue runde Zeichen sind [Gebote|Verbote|Warnungen|Parkzeichen]",
    "im eingeschränkten Haltverbot darfst du bis zu [drei|zehn|fünf|dreißig] Minuten halten",
    "im absoluten Haltverbot ist [jedes Halten auf der Fahrbahn verboten|Halten bis drei Minuten erlaubt|nur Parken verboten|Halten mit Warnblinker erlaubt]",
    "im Kreisverkehr mit Zeichen 205 hat Vorfahrt, wer [im Kreis fährt|einfährt|von rechts kommt|größer ist]",
    "beim Einfahren in den Kreisverkehr [blinkst du nicht|blinkst du links|blinkst du rechts|hupst du]",
    "im Kreisverkehr fährst du [gegen den Uhrzeigersinn|im Uhrzeigersinn|beliebig|über die Mitte]",
    "das Überholverbot Zeichen 276 gilt für das Überholen von [mehrspurigen Kraftfahrzeugen|Fußgängern|Radfahrern ohne Ausnahme|parkenden Autos]",
    "nach Zeichen 282 gilt außerorts für Pkw wieder höchstens [100|80|130|120] km/h",
    "Haltverbote gelten auf der Seite, auf der sie stehen, bis zur [nächsten Kreuzung oder Einmündung|nächsten Ortschaft|nächsten Ampel|nächsten Tankstelle]",
    "auf einem Radweg mit Zeichen 237 dürfen [Radfahrer|Autos|Motorräder|Lkw] fahren",
    ("Zeichen 250 verbietet Fahrzeuge aller Art, Fahrräder dürfen aber geschoben werden", "Zeichen 250 erlaubt Autos, verbietet aber Fahrräder"),
    ("in einer Tempo-30-Zone gilt meist rechts vor links", "in einer Tempo-30-Zone hast du immer Vorfahrt"),
]

SPEEDS = [30, 50, 70, 100]


def speed_scene(R, lv):
    lim = R.choice(SPEEDS)
    inner = lim <= 50 and R.random() < 0.8
    over = R.choice([3, 6, 8, 12, 14, 17, 19, 22, 24, 27, 29, 33, 38, 44, 48, 53, 58, 64, 75])
    v = lim + over
    k = R.randrange(4)
    wo = "innerorts" if inner else "außerorts"
    eur, pts, mon = fine(over, inner)
    if k == 0:
        a = "%d km/h zu schnell" % over
        w = ["%d km/h zu schnell" % x for x in sorted({max(1, over - 3), over + 3, over + 7, max(1, over - 6), over + 10}) if x != over]
        R.shuffle(w)
        return item(S.one("tempo-%d" % lim) + "Du fährst mit %d km/h an diesem Zeichen vorbei. Um wie viel bist du zu schnell?" % v, a, w[:3],
                    "%d − %d = %d km/h." % (v, lim, over))
    if k == 1:
        a = euro(eur)
        pool = sorted({x[1] for x in (INNER + OUTER)} - {eur})
        w = near(R, [euro(x) for x in pool], a)
        return item("Du wirst %s mit einem Pkw %d km/h zu schnell gemessen (nach Toleranzabzug). Welches Bußgeld sieht der Bußgeldkatalog vor?" % (wo, over), a, w,
                    "Für %d km/h zu schnell %s: %s, %s%s." % (over, wo, euro(eur), pkt(pts), ", %d Monat%s Fahrverbot" % (mon, "e" if mon > 1 else "") if mon else ""))
    if k == 2:
        a = pkt(pts)
        a = a[:1].upper() + a[1:]
        w = [x[:1].upper() + x[1:] for x in ["kein Punkt", "1 Punkt", "2 Punkte", "3 Punkte"] if x != pkt(pts)]
        return item("Du fährst %s %d km/h statt der erlaubten %d km/h (nach Toleranzabzug). Wie viele Punkte in Flensburg gibt es dafür?" % (wo, v, lim), a, w,
                    "%d km/h zu schnell %s: %s und %s." % (over, wo, euro(eur), pkt(pts)))
    a = "Ja, %d Monat%s" % (mon, "e" if mon > 1 else "") if mon else "Nein, nur Bußgeld" + (" und Punkte" if pts else "")
    opts = ["Nein, nur Bußgeld", "Nein, nur Bußgeld und Punkte", "Ja, 1 Monat", "Ja, 2 Monate", "Ja, 3 Monate", "Ja, 6 Monate"]
    w = [x for x in opts if x != a]
    R.shuffle(w)
    return item("Du bist zum ersten Mal %s %d km/h zu schnell (nach Toleranzabzug). Gibt es ein Fahrverbot?" % (wo, over), a, w[:3],
                "Für %d km/h zu schnell %s: %s, %s%s." % (over, wo, euro(eur), pkt(pts), ", %d Monat%s Fahrverbot" % (mon, "e" if mon > 1 else "") if mon else ", kein Fahrverbot"))


HALT = [("haltverbot", "Absolutes Haltverbot"), ("eingeschraenktes-haltverbot", "Eingeschränktes Haltverbot")]
WANT = [("jemanden aussteigen lassen", "aus"), ("zwei Minuten auf einen Freund warten", 2), ("eine Kiste in ein Geschäft tragen und entladen", "laden"),
        ("fünf Minuten auf einen Freund warten", 5), ("eine Stunde parken", 60), ("kurz telefonieren, etwa eine Minute", 1),
        ("ein Kind einsteigen lassen", "aus"), ("zehn Minuten Brötchen kaufen", 10)]


def halt_scene(R, lv):
    key, nm = R.choice(HALT)
    want, x = R.choice(WANT)
    if key == "haltverbot":
        a, why = "Nein", "Im absoluten Haltverbot ist jedes Halten auf der Fahrbahn verboten."
    elif x in ("aus", "laden") or (isinstance(x, int) and x <= 3):
        a, why = "Ja", "Im eingeschränkten Haltverbot darfst du bis zu drei Minuten halten; Ein- und Aussteigen sowie Be- und Entladen sind auch länger erlaubt."
    else:
        a, why = "Nein", "Im eingeschränkten Haltverbot darfst du nur bis zu drei Minuten halten, außer zum Ein- und Aussteigen oder Be- und Entladen."
    w = {"Ja": ["Nein", "Nur mit Warnblinklicht", "Nur mit Parkscheibe"], "Nein": ["Ja", "Nur mit Warnblinklicht", "Nur mit Parkscheibe"]}[a]
    return item(S.one(key) + "Hier steht dieses Zeichen. Du möchtest %s. Ist das erlaubt?" % want, a, w, why)


ROUND = [("einfahren", "Nicht blinken und dem Verkehr im Kreis Vorfahrt gewähren"),
         ("die erste Ausfahrt nehmen", "Beim Ausfahren rechts blinken"),
         ("eine Ausfahrt weiter hinten nehmen", "Im Kreis nicht blinken und erst vor deiner Ausfahrt rechts blinken"),
         ("wenden, also einmal ganz herumfahren", "Gegen den Uhrzeigersinn herumfahren und erst vor der Ausfahrt rechts blinken")]


def roundabout(R, lv):
    i = R.randrange(len(ROUND))
    want, a = ROUND[i]
    w = [x[1] for x in ROUND if x[1] != a] + ["Beim Einfahren links blinken", "Im Kreis im Uhrzeigersinn fahren"]
    w = pick3(R, w, a)
    return item(S.one("kreisverkehr") + "Du kommst an einen Kreisverkehr mit diesem Zeichen und „Vorfahrt gewähren!“. Du willst %s. Was ist richtig?" % want,
                a, w, "Im Kreisverkehr (Zeichen 215) hat der Verkehr im Kreis Vorfahrt. Beim Einfahren blinkst du nicht, beim Ausfahren rechts.")


# ================================================================ Richtzeichen und Zusatzzeichen
RICHT_QA = [
    ("Was bedeutet eine gelbe Raute mit weißem Rand?", "Du bist auf einer Vorfahrtstraße", ["Du musst Vorfahrt gewähren", "Hier beginnt eine Ortschaft", "Es folgt eine Baustelle"],
     "Zeichen 306 zeigt die Vorfahrtstraße. Du hast an allen folgenden Kreuzungen Vorfahrt, bis Zeichen 307 kommt."),
    ("Was gilt nach der Ortstafel (Zeichen 310) für Pkw?", "Höchstens 50 km/h, wenn nichts anderes angezeigt ist", ["Höchstens 30 km/h", "Höchstens 70 km/h", "Richtgeschwindigkeit 60 km/h"],
     "Innerhalb geschlossener Ortschaften gilt für alle Kraftfahrzeuge höchstens 50 km/h."),
    ("Ab wo gilt die Höchstgeschwindigkeit innerorts?", "Ab der gelben Ortstafel", ["Ab den ersten Häusern", "Ab der ersten Ampel", "Ab dem Ortskern"],
     "Die Regeln für geschlossene Ortschaften gelten ab der Ortstafel, auch wenn noch keine Häuser zu sehen sind."),
    ("Welche Fahrzeuge dürfen auf die Autobahn?", "Kraftfahrzeuge, die schneller als 60 km/h fahren können und dürfen",
     ["Alle Fahrzeuge einschließlich Fahrräder", "Nur Pkw ohne Anhänger", "Nur Fahrzeuge, die schneller als 100 km/h fahren können"],
     "Autobahnen und Kraftfahrstraßen sind für Kraftfahrzeuge mit einer bauartbedingten Höchstgeschwindigkeit von mehr als 60 km/h."),
    ("Wie schnell darfst du in einem verkehrsberuhigten Bereich fahren?", "Mit Schrittgeschwindigkeit", ["Höchstens 30 km/h", "Höchstens 20 km/h", "Höchstens 50 km/h"],
     "Im verkehrsberuhigten Bereich (Zeichen 325.1) gilt Schrittgeschwindigkeit. Fußgänger dürfen die ganze Straße benutzen."),
    ("Wo darfst du in einem verkehrsberuhigten Bereich parken?", "Nur auf den dafür gekennzeichneten Flächen", ["Überall am Fahrbahnrand", "Auf dem Gehweg", "Nirgends, auch nicht zum Ein- und Aussteigen"],
     "Parken ist im verkehrsberuhigten Bereich nur auf markierten Flächen erlaubt. Ein- und Aussteigen und Be- und Entladen sind zulässig."),
    ("Welche Richtgeschwindigkeit gilt auf Autobahnen?", "130 km/h", ["100 km/h", "120 km/h", "150 km/h"],
     "Auf Autobahnen gilt eine Richtgeschwindigkeit von 130 km/h. Sie ist eine Empfehlung, kein Limit, wenn kein Zeichen ein Limit anzeigt."),
    ("Welche Farbe haben Wegweiser auf Autobahnen?", "Blau", ["Gelb", "Grün", "Braun"],
     "Autobahnwegweiser sind blau, Wegweiser an Bundes- und Landstraßen gelb, touristische Hinweise braun."),
    ("Welche Farbe haben Wegweiser auf Bundesstraßen außerorts?", "Gelb", ["Blau", "Weiß", "Braun"],
     "Außerhalb der Autobahn sind die Wegweiser gelb. Die Nummer der Bundesstraße steht auf gelbem Grund."),
    ("Was zeigen gelbe Verkehrszeichen an einer Baustelle?", "Vorübergehende Regeln, die den weißen Zeichen und Markierungen vorgehen",
     ["Nur Empfehlungen ohne Bedeutung", "Dass die Baustelle beendet ist", "Den Weg zur nächsten Tankstelle"],
     "Gelbe Markierungen und Baustellenzeichen gelten vorübergehend und haben Vorrang vor den weißen."),
    ("Was regelt ein Zusatzzeichen?", "Es ergänzt oder beschränkt das Verkehrszeichen darüber", ["Es hebt das Zeichen darüber immer auf", "Es gilt nur für Fußgänger", "Es ist nur eine Werbung"],
     "Zusatzzeichen stehen unter einem Verkehrszeichen und gelten nur zusammen mit ihm."),
    ("Was bedeutet das Zeichen „Sackgasse“?", "Die Straße ist für Fahrzeuge eine Sackgasse", ["Die Straße ist eine Einbahnstraße", "Hier ist ein Parkhaus", "Hier ist das Ende der Autobahn"],
     "Zeichen 357 zeigt eine Sackgasse. Ein Zusatz kann zeigen, dass Fußgänger oder Radfahrer durchkommen."),
    ("Wie verhältst du dich an einem Fußgängerüberweg, wenn ein Fußgänger erkennbar die Straße überqueren will?", "Anhalten und ihm das Überqueren ermöglichen",
     ["Hupen und weiterfahren", "Schneller fahren, um vorher vorbei zu sein", "Nur anhalten, wenn er schon auf der Fahrbahn ist"],
     "Am Fußgängerüberweg (Zeichen 350) musst du Fußgängern, die erkennbar überqueren wollen, das Überqueren ermöglichen."),
    ("Darfst du vor einem Fußgängerüberweg überholen?", "Nein, Überholen ist dort verboten", ["Ja, wenn kein Fußgänger zu sehen ist", "Ja, mit Hupen", "Ja, nur Lkw"],
     "Vor Fußgängerüberwegen ist das Überholen von Kraftfahrzeugen verboten."),
]
RICHT_TF = [
    "die Vorfahrtstraße wird durch eine [gelbe Raute mit weißem Rand|rote Raute|blaue Raute|weiße Raute ohne Rand] gekennzeichnet",
    "nach der Ortstafel gilt für Pkw höchstens [50|30|60|70] km/h",
    "auf der Autobahn gilt eine Richtgeschwindigkeit von [130|100|120|150] km/h",
    "Autobahnwegweiser haben einen [blauen|gelben|grünen|braunen] Grund",
    "touristische Hinweise haben einen [braunen|blauen|roten|grünen] Grund",
    "im verkehrsberuhigten Bereich gilt [Schrittgeschwindigkeit|30 km/h|20 km/h|50 km/h]",
    "auf Autobahnen dürfen nur Kraftfahrzeuge, die schneller als [60|30|80|100] km/h fahren können",
    "gelbe Baustellenmarkierungen gehen den [weißen Markierungen|Ampeln|Polizeibeamten|Verkehrsregeln für Fußgänger] vor",
    "am Fußgängerüberweg musst du Fußgängern [das Überqueren ermöglichen|durch Hupen Bescheid geben|Vorrang nur nachts geben|keinen Vorrang geben]",
    "vor einem Fußgängerüberweg darfst du [nicht überholen|immer überholen|nur rechts überholen|mit Warnblinker überholen]",
    "das Zeichen „Ende der Vorfahrtstraße“ zeigt die gelbe Raute mit [schwarzen Streifen|rotem Kreuz|grünem Rand|blauem Punkt]",
    "ein Zusatzzeichen gilt nur [zusammen mit dem Zeichen darüber|für Fußgänger|am Wochenende|für Lkw]",
    ("im verkehrsberuhigten Bereich darfst du nur auf markierten Flächen parken", "im verkehrsberuhigten Bereich darfst du überall am Rand parken"),
    ("die Richtgeschwindigkeit ist eine Empfehlung und kein festes Limit", "die Richtgeschwindigkeit ist ein festes Limit mit Bußgeld ab 131 km/h"),
]

ZEIT = [("Mo–Fr 7–18 h", (0, 4), (7, 18)), ("Mo–Sa 8–20 h", (0, 5), (8, 20)), ("werktags 9–19 h", (0, 5), (9, 19)), ("Mo–Fr 16–19 h", (0, 4), (16, 19)),
        ("6–22 h", (0, 6), (6, 22))]


def zusatz(R, lv):
    """Eingeschränktes Haltverbot mit Zeitangabe: parken erlaubt?"""
    txt, (d0, d1), (h0, h1) = R.choice(ZEIT)
    d = R.randrange(7)
    h = R.choice([6, 7, 8, 10, 12, 15, 17, 18, 19, 20, 21, 22, 23])
    m = R.choice([0, 15, 30, 45])
    on = d0 <= d <= d1 and h0 <= h + m / 60.0 < h1
    a = "Nein, das Haltverbot gilt gerade" if on else "Ja, das Haltverbot gilt zu dieser Zeit nicht"
    w = ["Nein, das Haltverbot gilt gerade", "Ja, das Haltverbot gilt zu dieser Zeit nicht", "Ja, aber nur mit Parkscheibe", "Nein, dort gilt rund um die Uhr Haltverbot"]
    w = [x for x in w if x != a]
    return item(S.one("eingeschraenktes-haltverbot") + "Unter diesem Zeichen steht „%s“. Es ist %s, %d.%02d Uhr. Darfst du hier eine Stunde parken?" % (txt, TAGE[d], h, m),
                a, w, "Das Zusatzzeichen „%s“ beschränkt das Haltverbot auf diese Zeiten. %s liegt %s." % (
                    txt, "%s, %d.%02d Uhr" % (TAGE[d], h, m), "innerhalb dieser Zeiten" if on else "außerhalb dieser Zeiten"))


NAESSE = [50, 60, 70, 80, 90, 100]


def naesse(R, lv):
    lim = R.choice([60, 70, 80, 100])
    wet = R.random() < 0.5
    road = R.choice(["Landstraße", "Autobahn"])
    a = "%d km/h" % lim if wet else ("Höchstens 100 km/h" if road == "Landstraße" else "Keine Höchstgeschwindigkeit, die Richtgeschwindigkeit ist 130 km/h")
    if not wet:
        opts = ["%d km/h" % lim, "Höchstens 100 km/h", "Keine Höchstgeschwindigkeit, die Richtgeschwindigkeit ist 130 km/h",
                "Keine Höchstgeschwindigkeit aus diesem Zeichen", "Höchstens 80 km/h"]
    else:
        opts = ["%d km/h" % x for x in NAESSE if x != lim] + ["Keine Höchstgeschwindigkeit aus diesem Zeichen"]
    w = pick3(R, opts, a)
    return item(S.one("tempo-%d" % (lim if lim in (70, 100) else 70)).replace(">70<", ">%d<" % lim) + "Auf einer %s steht dieses Zeichen mit dem Zusatzzeichen „bei Nässe“. Die Fahrbahn ist %s. "
                "Welche Höchstgeschwindigkeit gilt für deinen Pkw?" % (road, "nass" if wet else "trocken"), a, w,
                "„Bei Nässe“ bedeutet: Das Limit gilt nur, wenn die Fahrbahn nass ist. Sonst gelten die allgemeinen Regeln (Landstraße 100 km/h, Autobahn Richtgeschwindigkeit 130 km/h).")


WEG = [("auf der Autobahn", "Blau"), ("auf einer Bundesstraße außerorts", "Gelb"), ("zu einem Schloss als Sehenswürdigkeit", "Braun"),
       ("auf einer Landstraße", "Gelb"), ("für eine Umleitung bei einer Baustelle", "Gelb mit schwarzer Schrift, mit der Aufschrift „Umleitung“")]


def wegweiser(R, lv):
    wo, a = R.choice(WEG)
    w = pick3(R, ["Blau", "Gelb", "Braun", "Grün", "Rot", "Gelb mit schwarzer Schrift, mit der Aufschrift „Umleitung“"], a)
    return item("Welche Farbe hat in Deutschland ein Wegweiser %s?" % wo, a, w,
                "Autobahn: blau. Bundes- und Landstraßen: gelb. Touristische Ziele: braun. Umleitungen: gelb mit der Aufschrift „Umleitung“.")


ORT = [("ortstafel", "Höchstens 50 km/h"), ("ortsende", "Höchstens 100 km/h"), ("zone-30", "Höchstens 30 km/h in der ganzen Zone"),
       ("verkehrsberuhigt", "Schrittgeschwindigkeit"), ("autobahn", "Keine allgemeine Höchstgeschwindigkeit, Richtgeschwindigkeit 130 km/h")]


def ort_speed(R, lv):
    k, a = R.choice(ORT)
    w = pick3(R, [x[1] for x in ORT] + ["Höchstens 70 km/h"], a)
    return item(S.one(k) + "Du fährst mit einem Pkw ohne Anhänger an diesem Zeichen vorbei. Welche Geschwindigkeit gilt danach, wenn kein anderes Zeichen etwas anderes anzeigt?",
                a, w, "Nach Zeichen %s „%s“ gilt: %s." % (S.SIGNS[k]["nr"], S.SIGNS[k]["name"], a))


# ================================================================ Ampeln, Polizei und Markierungen
MARK_QA = [
    ("Was bedeutet Gelb an der Ampel?", "Vor der Kreuzung auf das nächste Zeichen warten, wenn das gefahrlos möglich ist",
     ["Schnell noch über die Kreuzung fahren", "Gleich kommt Grün, langsam anfahren", "Nur Abbiegen ist erlaubt"],
     "Gelb ordnet an: Vor der Kreuzung auf das nächste Zeichen warten. Wer nicht mehr gefahrlos halten kann, darf weiterfahren."),
    ("Was bedeutet Rot und Gelb gleichzeitig?", "Gleich kommt Grün, aber du musst noch stehen bleiben", ["Du darfst sofort losfahren", "Die Ampel ist defekt", "Nur Rechtsabbiegen ist erlaubt"],
     "Rot und Gelb kündigt Grün an. Losfahren darfst du erst bei Grün."),
    ("Was gilt an einer Ampel mit Grünpfeil-Schild bei Rot?", "Nach dem Anhalten an der Haltlinie darfst du rechts abbiegen, wenn du niemanden behinderst",
     ["Du darfst ohne Anhalten rechts abbiegen", "Du darfst geradeaus fahren", "Du darfst nur Radfahrer vorbeilassen, dann fahren"],
     "Der Grünpfeil erlaubt das Rechtsabbiegen bei Rot nur nach dem Anhalten und ohne Behinderung von Fußgängern und anderem Verkehr."),
    ("Welche Rangfolge gilt?", "Polizeibeamte vor Ampeln, Ampeln vor Verkehrszeichen, Verkehrszeichen vor allgemeinen Regeln",
     ["Ampeln vor Polizeibeamten", "Verkehrszeichen vor Ampeln", "Rechts vor links vor allen Zeichen"],
     "Zeichen und Weisungen von Polizeibeamten gehen allen anderen Anordnungen vor, dann folgen Ampeln, dann Verkehrszeichen."),
    ("Ein Polizist hebt einen Arm senkrecht nach oben. Was bedeutet das?", "Vor der Kreuzung auf das nächste Zeichen warten",
     ["Alle dürfen fahren", "Nur Rechtsabbieger dürfen fahren", "Fahrzeuge müssen wenden"],
     "Ein hochgehobener Arm wirkt wie Gelb: Vor der Kreuzung warten; wer schon in der Kreuzung ist, räumt sie."),
    ("Ein Polizist steht mit seitlich ausgestreckten Armen quer zu deiner Fahrtrichtung, du siehst seine Brust. Was gilt?", "Halt, du musst warten",
     ["Freie Fahrt", "Nur Linksabbiegen ist erlaubt", "Du darfst mit Schrittgeschwindigkeit weiterfahren"],
     "Wer auf Brust oder Rücken des Beamten zufährt, muss halten. Freie Fahrt hat der Verkehr in Richtung der ausgestreckten Arme."),
    ("Darfst du eine durchgezogene Linie (Fahrstreifenbegrenzung) überfahren?", "Nein", ["Ja, zum Überholen", "Ja, wenn kein Gegenverkehr kommt", "Ja, nachts"],
     "Eine Fahrstreifenbegrenzung darf nicht überfahren werden, auch nicht teilweise."),
    ("Was bedeutet eine Sperrfläche (weiße schräge Streifen)?", "Sie darf nicht befahren werden", ["Sie ist ein Parkplatz", "Sie ist ein Radweg", "Sie darf zum Überholen benutzt werden"],
     "Sperrflächen (Zeichen 298) dürfen von Fahrzeugen nicht benutzt werden, auch nicht zum Halten."),
    ("Was zeigt eine Haltlinie an?", "Wo du an einer Ampel, einem Stoppschild oder einem Bahnübergang anhalten musst",
     ["Wo eine Parklücke beginnt", "Wo der Radweg endet", "Wo du überholen darfst"],
     "An der Haltlinie (Zeichen 294) hältst du, wenn ein Zeichen, eine Ampel oder ein Polizist das anordnet."),
    ("Was bedeutet eine Zickzacklinie am Fahrbahnrand (Grenzmarkierung)?", "Hier darfst du nicht halten oder parken", ["Hier beginnt eine Busspur", "Hier ist eine Fahrbahnverengung", "Hier ist das Überholen erlaubt"],
     "Die Grenzmarkierung (Zeichen 299) zeigt, wo ein Halt- oder Parkverbot verlängert oder verkürzt wird, etwa vor Einfahrten."),
    ("Was gilt bei gelben Markierungen in einer Baustelle?", "Sie gelten, und die weißen Markierungen gelten dort nicht", ["Die weißen gelten weiter vorrangig", "Beide sind nur Empfehlungen", "Gelbe gelten nur nachts"],
     "Gelbe Markierungen in Baustellen heben die weißen auf."),
    ("Was bedeutet gelbes Blinklicht an einer Ampel?", "Die Ampel ist außer Betrieb oder warnt; es gelten die Verkehrszeichen und Vorfahrtregeln",
     ["Du hast immer Vorfahrt", "Du musst immer anhalten", "Gleich kommt Rot"],
     "Gelbes Blinklicht warnt. Dann regeln die Schilder oder rechts vor links die Vorfahrt."),
]
MARK_TF = [
    "an der Ampel folgt auf Grün [Gelb|Rot|Rot und Gelb|Grünpfeil]",
    "an der Ampel folgt auf Rot [Rot und Gelb|Grün|Gelb|gelbes Blinklicht]",
    "beim Grünpfeil musst du vor dem Abbiegen [anhalten|hupen|blinken und durchfahren|Warnblinker einschalten]",
    "Weisungen von Polizeibeamten gehen [allen anderen Regeln|nur den Verkehrszeichen|nur rechts vor links|keinen anderen Regeln] vor",
    "eine Fahrstreifenbegrenzung ist eine [durchgezogene|unterbrochene|gelbe gepunktete|rote] Linie",
    "eine Leitlinie darfst du [überfahren, wenn es gefahrlos ist|niemals überfahren|nur nachts überfahren|nur mit Warnblinker überfahren]",
    "Sperrflächen dürfen [nicht befahren werden|befahren werden|zum Parken benutzt werden|nur von Pkw befahren werden]",
    "gelbe Markierungen in Baustellen haben Vorrang vor [weißen Markierungen|Polizeibeamten|Ampeln|Fußgängerüberwegen nie]",
    "der hochgehobene Arm eines Polizisten bedeutet dasselbe wie [Gelb|Grün|Rot und Gelb|gelbes Blinklicht]",
    "wer auf Brust oder Rücken eines Polizisten mit ausgestreckten Armen zufährt, muss [halten|weiterfahren|abbiegen|hupen]",
    "bei gelbem Blinklicht regeln [die Verkehrszeichen und Vorfahrtregeln|die Ampelfarben|nur Fußgänger|die Hupe] die Vorfahrt",
    "an der Haltlinie hältst du [vor der Linie|auf der Linie|hinter der Linie|irgendwo davor]",
    ("bei Gelb fährt weiter, wer nicht mehr gefahrlos anhalten kann", "bei Gelb muss man immer beschleunigen"),
    ("der Lichtpfeil (grüner Pfeil in der Ampel) gibt eine Richtung frei", "der Lichtpfeil gilt nur für Radfahrer"),
]

POLICE = [("hebt einen Arm senkrecht nach oben", "Vor der Kreuzung warten", "Der hochgehobene Arm wirkt wie Gelb: vor der Kreuzung warten."),
          ("hält beide Arme seitlich ausgestreckt; du fährst auf seine Brust zu", "Halt, warten", "Wer auf die Brust des Beamten zufährt, muss halten."),
          ("hält beide Arme seitlich ausgestreckt; du fährst auf seinen Rücken zu", "Halt, warten", "Wer auf den Rücken des Beamten zufährt, muss halten."),
          ("hält beide Arme seitlich ausgestreckt; du fährst parallel zu seinen Armen", "Fahren, wenn der Weg frei ist",
           "Der Verkehr in Richtung der ausgestreckten Arme hat freie Fahrt."),
          ("hält einen Arm seitlich ausgestreckt; du fährst auf seine Brust zu", "Halt, warten", "Auch bei einem ausgestreckten Arm muss halten, wer auf Brust oder Rücken zufährt.")]


def police(R, lv):
    pose, a, why = R.choice(POLICE)
    lamp = R.choice(["", " Die Ampel zeigt Grün.", " Die Ampel zeigt Rot.", " An deiner Straße steht ein Stoppschild.", " Du bist auf einer Vorfahrtstraße."])
    w = pick3(R, ["Vor der Kreuzung warten", "Halt, warten", "Fahren, wenn der Weg frei ist", "Nach der Ampel richten", "Nur rechts abbiegen"], a)
    return item("An der Kreuzung regelt ein Polizist den Verkehr. Er %s.%s Was gilt für dich?" % (pose, lamp), a, w,
                "Zeichen von Polizeibeamten gehen Ampeln und Verkehrszeichen vor. %s" % why)


def yellow_scene(R, lv):
    v = R.choice([30, 40, 50, 60])
    d = R.choice([5, 10, 15, 20, 30, 40, 50, 60])
    reac = v / 10 * 3
    brake = (v / 10) ** 2 / 2
    stop = reac + brake
    if abs(d - stop) < 4:
        return None
    can = d > stop
    a = "Anhalten, denn ich kann vor der Kreuzung gefahrlos halten" if can else "Weiterfahren, denn ich kann nicht mehr gefahrlos anhalten"
    w = ["Anhalten, denn ich kann vor der Kreuzung gefahrlos halten", "Weiterfahren, denn ich kann nicht mehr gefahrlos anhalten",
         "Stark beschleunigen, um noch bei Gelb durchzukommen", "Mitten auf der Kreuzung stehen bleiben"]
    w = [x for x in w if x != a]
    return item("Du fährst mit %d km/h. Die Ampel springt auf Gelb, als du noch %d Meter von der Haltlinie entfernt bist. "
                "Dein Anhalteweg bei einer Gefahrbremsung beträgt etwa %d Meter. Was tust du?" % (v, d, round(stop)), a, w,
                "Kannst du vor der Haltlinie gefahrlos anhalten, musst du bei Gelb warten. Ist der Anhalteweg (%d m) länger als die Strecke bis zur Linie (%d m), fährst du weiter."
                % (round(stop), d))


def green_arrow(R, lv):
    ped = R.random() < 0.4
    bike = not ped and R.random() < 0.4
    sign = R.random() < 0.8
    if not sign:
        a = "Bei Rot warten, bis die Ampel Grün zeigt"
    elif ped or bike:
        a = "Anhalten und warten, bis %s die Straße überquert %s" % ("die Fußgänger" if ped else "der Radfahrer", "haben" if ped else "hat")
    else:
        a = "An der Haltlinie anhalten und dann vorsichtig rechts abbiegen"
    w = pick3(R, ["Bei Rot warten, bis die Ampel Grün zeigt", "Anhalten und warten, bis die Fußgänger die Straße überquert haben",
                  "Anhalten und warten, bis der Radfahrer die Straße überquert hat",
                  "An der Haltlinie anhalten und dann vorsichtig rechts abbiegen", "Ohne Anhalten zügig rechts abbiegen"], a)
    return item((S.one("gruenpfeil", 110) if sign else "") + "Die Ampel zeigt Rot und du willst rechts abbiegen. %s %s Was tust du?" % (
        "Neben der Ampel ist dieses Grünpfeil-Schild." if sign else "Ein Grünpfeil-Schild gibt es nicht.",
        "Fußgänger überqueren gerade die Straße, in die du abbiegen willst." if ped else
        "Ein Radfahrer fährt auf dem Radweg über die Kreuzung." if bike else "Die Straße, in die du abbiegst, ist frei."), a, w,
        "Bei Rot darfst du nur mit dem Grünpfeil-Schild rechts abbiegen: zuerst anhalten, dann ohne Behinderung oder Gefährdung anderer abbiegen.")


VORNE = ["einem langsamen Traktor", "einem Lkw", "einem Radfahrer", "einem Mähdrescher", "einem Linienbus", "einem Wohnmobil", "einem Pferdefuhrwerk"]
ZIEL = [("überholen", "Überholen"), ("links in eine Grundstückseinfahrt abbiegen", "Linksabbiegen"), ("wenden", "Wenden")]


def lane(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    want, nm = R.choice(ZIEL)
    v = R.choice(VORNE)
    a = "Ja, wenn es gefahrlos möglich ist" if ok else "Nein, ich darf die Linie nicht überfahren"
    w = [x for x in ["Ja, wenn es gefahrlos möglich ist", "Nein, ich darf die Linie nicht überfahren",
                     "Ja, aber nur mit Warnblinklicht", "Ja, wenn ich vorher hupe"] if x != a]
    return item(S.centre_svg(k) + "Du fährst im blauen Auto hinter %s. In der Mitte der Fahrbahn ist %s. Du willst %s. Darfst du dafür über die Linie fahren?"
                % (v, S.CENTRE[k][0], want), a, w,
                "Eine unterbrochene Linie (Leitlinie) darfst du überfahren, wenn es gefahrlos ist. Eine durchgezogene Linie darfst du auch zum %s nicht überfahren; "
                "bei einer einseitigen Fahrstreifenbegrenzung gilt die Linie auf deiner Seite." % nm)


UNITS = [
    U("gefahrzeichen", 1, "Gefahrzeichen: Kurven, Kreuzungen, Bahnübergänge und Wildwechsel", "Gefahrzeichen",
      "Führerschein-Theorie Klasse B: Gefahrzeichen erkennen – Kurven, Kreuzungen, Glätte, Kinder, Wildwechsel, Baustellen und Bahnübergänge. 1000 Übungsfragen mit Lösungen.",
      "Dreiecke warnen: aufmerksam und langsamer", "Gefahrzeichen erkennen, wo sie stehen, was Zusatzzeichen sagen und wie du bei Baken, Glätte und Wildwechsel richtig reagierst.",
      "Gefahrzeichen (Anlage 1 der StVO), ihre Bedeutung und das richtige Verhalten",
      ["<b>Gefahrzeichen</b> sind Dreiecke mit roter Spitze nach oben. Sie verbieten nichts, aber sie verlangen <b>erhöhte Aufmerksamkeit</b>.",
       "Außerorts stehen sie meist <b>150 bis 250 Meter</b> vor der Gefahr, innerorts <b>kurz davor</b>. Ein Zusatzzeichen kann eine andere Entfernung angeben.",
       "Die <b>Baken</b> vor einem Bahnübergang stehen etwa <b>240, 160 und 80 Meter</b> davor (drei, zwei und ein Streifen)."],
      [("Du fährst 90 km/h an der dreistreifigen Bake vorbei. Wie viele Sekunden sind es noch bis zum Bahnübergang?",
        ["90 km/h ÷ 3,6 = 25 m/s", "240 m ÷ 25 m/s ≈ 10 s"], "Etwa 10 Sekunden")],
      ["Ein Gefahrzeichen nicht beachten, weil die Gefahr noch nicht zu sehen ist.", "Bei Wildwechsel stark ausweichen statt bremsen.",
       "Die Baken vor dem Bahnübergang als Parkhilfe verstehen."],
      [("Muss ich bei einem Gefahrzeichen anhalten?", "Nein. Gefahrzeichen verlangen erhöhte Aufmerksamkeit und, wenn nötig, eine angepasste Geschwindigkeit."),
       ("Was mache ich nach einem Wildunfall?", "Warnblinker an, Warnweste anziehen, Unfallstelle mit dem Warndreieck sichern, die Polizei rufen und das Tier nicht mitnehmen.")],
      dict(qa=GEF_QA, tf=GEF_TF, topic="Gefahrzeichen"),
      [(14, ctx(Q.meaning(GEFAHR), GEN)), (10, ctx(Q.action(GEFAHR), GEN)), (8, ctx(Q.name(GEFAHR), GEN)), (12, Q.pick(GEFAHR, ALL)), (8, Q.odd_kind(GEFAHR, ALL)),
       (6, Q.pair(GEFAHR)), (4, Q.number(GEFAHR)), (8, ctx(hazard, WX)), (12, ctx(gef_dist, GEN)), (10, ctx(bake, GEN))]),
    U("vorschriftzeichen", 2, "Vorschriftzeichen: Stopp, Vorfahrt gewähren, Verbote und Tempolimits", "Vorschriftzeichen",
      "Führerschein-Theorie Klasse B: Vorschriftzeichen – Stoppschild, Vorfahrt gewähren, Verbote, Gebote, Haltverbote, Tempolimits und Bußgelder. 1000 Übungsfragen mit Lösungen.",
      "Rot umrandet verbietet, blau gebietet", "Stopp und Vorfahrt gewähren, Haltverbote, Kreisverkehr, Tempolimits und was Geschwindigkeitsverstöße kosten.",
      "Vorschriftzeichen (Anlage 2 der StVO), Höchstgeschwindigkeiten und Bußgelder für Geschwindigkeitsverstöße",
      ["<b>Runde Zeichen mit rotem Rand</b> verbieten etwas, <b>blaue runde Zeichen</b> schreiben etwas vor.",
       "<b>Stopp</b> heißt immer anhalten. Bei <b>„Vorfahrt gewähren!“</b> hältst du nur, wenn es nötig ist.",
       "<b>Absolutes Haltverbot</b>: gar nicht halten. <b>Eingeschränktes Haltverbot</b>: bis zu drei Minuten halten, Ein- und Aussteigen und Laden sind erlaubt."],
      [("Du fährst innerorts 74 km/h, erlaubt sind 50 km/h (nach Toleranzabzug). Was droht?", ["74 − 50 = 24 km/h zu schnell", "Innerorts 21–25 km/h: 115 €, 1 Punkt"],
        "115 € und 1 Punkt")],
      ["Am Stoppschild nur langsam weiterrollen.", "Im absoluten Haltverbot kurz jemanden aussteigen lassen.", "Beim Einfahren in den Kreisverkehr links blinken."],
      [("Wie lange darf ich im eingeschränkten Haltverbot halten?", "Bis zu drei Minuten. Ein- und Aussteigen sowie Be- und Entladen dürfen auch länger dauern."),
       ("Wo endet ein Tempolimit?", "An einem Ende-Zeichen, am Zeichen „Ende sämtlicher Streckenverbote“ oder nach der Länge, die ein Zusatzzeichen angibt.")],
      dict(qa=VOR_QA, tf=VOR_TF, topic="Vorschriftzeichen"),
      [(12, ctx(Q.meaning(VORSCHRIFT), GEN)), (10, ctx(Q.action(VORSCHRIFT), GEN)), (6, Q.name(VORSCHRIFT)), (10, Q.pick(VORSCHRIFT, ALL)), (5, Q.odd_kind(VORSCHRIFT, ALL)),
       (5, Q.pair(VORSCHRIFT)), (4, Q.group_of(GEFAHR + VORSCHRIFT + RICHT)), (4, Q.shape), (24, ctx(speed_scene, GEN)), (12, ctx(halt_scene, GEN)), (6, ctx(roundabout, GEN))]),
    U("richtzeichen-und-zusatzzeichen", 3, "Richtzeichen und Zusatzzeichen: Vorfahrtstraße, Ortstafel, Autobahn", "Richtzeichen und Zusatzzeichen",
      "Führerschein-Theorie Klasse B: Richtzeichen und Zusatzzeichen – Vorfahrtstraße, Ortstafel, Autobahn, verkehrsberuhigter Bereich, Fußgängerüberweg und Wegweiser. 1000 Übungsfragen.",
      "Richtzeichen geben Vorrang und Hinweise", "Vorfahrtstraße, Ortstafel und 50 km/h, Autobahn und Kraftfahrstraße, verkehrsberuhigter Bereich, Zebrastreifen, Wegweiser und Zusatzzeichen.",
      "Richtzeichen (Anlage 3 der StVO), Wegweiser und Zusatzzeichen",
      ["<b>Gelbe Raute</b>: Vorfahrtstraße. Mit schwarzen Streifen: Ende der Vorfahrtstraße.",
       "Ab der <b>gelben Ortstafel</b> gilt höchstens 50 km/h, nach dem Ortsende außerorts höchstens 100 km/h.",
       "<b>Zusatzzeichen</b> gelten nur zusammen mit dem Zeichen darüber. Sie können Zeiten, Fahrzeuge oder Bedingungen wie „bei Nässe“ angeben."],
      [("Unter einem eingeschränkten Haltverbot steht „Mo–Fr 7–18 h“. Es ist Samstag, 10 Uhr. Darfst du parken?", ["Das Verbot gilt nur montags bis freitags"],
        "Ja, am Samstag gilt das Haltverbot nicht")],
      ["Erst ab den ersten Häusern 50 km/h fahren statt ab der Ortstafel.", "„Bei Nässe“ auch bei trockener Fahrbahn anwenden oder bei Nässe vergessen.",
       "Im verkehrsberuhigten Bereich schneller als Schrittgeschwindigkeit fahren."],
      [("Gilt die Richtgeschwindigkeit von 130 km/h als Höchstgeschwindigkeit?", "Nein. Sie ist eine Empfehlung. Wer schneller fährt, kann aber bei einem Unfall mithaften."),
       ("Wer darf auf die Autobahn?", "Kraftfahrzeuge, deren bauartbedingte Höchstgeschwindigkeit mehr als 60 km/h beträgt.")],
      dict(qa=RICHT_QA, tf=RICHT_TF, topic="Richtzeichen und Zusatzzeichen"),
      [(10, ctx(Q.meaning(RICHT), GEN)), (8, ctx(Q.action(RICHT), GEN)), (6, Q.name(RICHT)), (10, Q.pick(RICHT, ALL)), (5, Q.odd_kind(RICHT, ALL)), (5, Q.pair(RICHT)),
       (5, Q.shape), (24, ctx(zusatz, GEN)), (10, ctx(naesse, GEN)), (8, ctx(wegweiser, GEN)), (10, ctx(ort_speed, GEN))]),
    U("ampeln-polizei-und-markierungen", 4, "Ampeln, Grünpfeil, Polizeibeamte und Fahrbahnmarkierungen", "Ampeln und Markierungen",
      "Führerschein-Theorie Klasse B: Ampelphasen, Grünpfeil, Zeichen von Polizeibeamten, Haltlinie, Leitlinie, Fahrstreifenbegrenzung, Sperrfläche und Baustellenmarkierungen. 1000 Fragen.",
      "Grün, Gelb, Rot, Rot-Gelb, Grün", "Ampelphasen und Gelb, Grünpfeil, Polizeizeichen und Rangfolge, Linien, Sperrflächen und gelbe Baustellenmarkierungen.",
      "Lichtzeichen, Zeichen von Polizeibeamten, Fahrbahnmarkierungen und die Rangfolge der Regeln",
      ["Die Ampel schaltet <b>Grün – Gelb – Rot – Rot und Gelb – Grün</b>. Bei Gelb wartest du, wenn du gefahrlos halten kannst.",
       "<b>Rangfolge</b>: Polizeibeamte vor Ampeln, Ampeln vor Verkehrszeichen, Verkehrszeichen vor allgemeinen Regeln wie rechts vor links.",
       "<b>Durchgezogene Linie</b>: nicht überfahren. <b>Unterbrochene Linie</b>: überfahren, wenn es gefahrlos ist. <b>Gelbe Markierungen</b> in Baustellen gehen vor."],
      [("Die Ampel zeigt Grün, ein Polizist hebt den Arm senkrecht nach oben. Was gilt?", ["Polizeizeichen gehen der Ampel vor", "Der hochgehobene Arm wirkt wie Gelb"],
        "Vor der Kreuzung warten")],
      ["Beim Grünpfeil ohne Anhalten abbiegen.", "Bei Rot und Gelb schon losfahren.", "Bei Gelb beschleunigen, obwohl man gefahrlos halten könnte."],
      [("Darf ich bei Gelb noch fahren?", "Nur wenn du nicht mehr gefahrlos vor der Kreuzung anhalten kannst."),
       ("Was gilt, wenn Ampel und Polizist sich widersprechen?", "Die Zeichen des Polizeibeamten gehen der Ampel vor.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="Ampeln und Markierungen"),
      [(12, ctx(Q.lights, GEN)), (6, ctx(Q.sequence, GEN)), (22, ctx(lane, GEN)), (16, ctx(police, GEN)), (16, ctx(yellow_scene, GEN)), (14, ctx(green_arrow, GEN))]),
]
