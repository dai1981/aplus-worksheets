# -*- coding: utf-8 -*-
"""Führerschein-Theorie Klasse B (Österreich), Teil 1: Verkehrszeichen, Ampeln und Bodenmarkierungen (drv.py at verkehrszeichen)."""
import drv
import at_drv_signs as S
import at_drv_q as Q
from sci_common import item
from us_dmv import near

GEFAHR, VORSCHRIFT, VORRANG, HINWEIS = S.keys("gefahr"), S.keys("vorschrift"), S.keys("vorrang"), S.keys("hinweis")
ALL = list(S.SIGNS)
TAGE = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]


def U(*a, **k):
    return drv.U("at", *a, **k)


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


def cap(s):
    return s[:1].upper() + s[1:]


def eur(x):
    return ("{:,}".format(x)).replace(",", ".") + " Euro"


GEN = ["", "Du fährst mit einem Pkw.", "Du hast den Probeführerschein.", "Du fährst mit zwei Mitfahrern.", "Du fährst ein geliehenes Auto.",
       "Du übst mit deinem Fahrlehrer.", "Du übst mit deiner Fahrlehrerin.", "Du bist auf dem Weg zur Arbeit.", "Du machst eine L17-Ausbildungsfahrt."]
WX = ["", "Es ist Nacht.", "Es regnet.", "Es ist neblig.", "Es ist früh am Morgen.", "Die Sonne blendet."]

# ================================================================ Gefahrenzeichen
GEF_QA = [
    ("Welche Form haben Gefahrenzeichen in Österreich?", "Ein gleichseitiges Dreieck mit der Spitze nach oben und rotem Rand",
     ["Ein Kreis mit rotem Rand", "Ein blaues Rechteck", "Ein Achteck"], "Gefahrenzeichen sind Dreiecke mit der Spitze nach oben, weißem Grund und rotem Rand."),
    ("Wie weit vor der Gefahrenstelle steht ein Gefahrenzeichen auf Freilandstraßen in der Regel?", "150 bis 250 Meter",
     ["Bis 50 Meter", "Genau an der Gefahrenstelle", "Etwa einen Kilometer"], "Auf Freilandstraßen stehen Gefahrenzeichen 150 bis 250 Meter vor der Gefahrenstelle."),
    ("Wie weit vor der Gefahrenstelle steht ein Gefahrenzeichen im Ortsgebiet in der Regel?", "Etwa 50 Meter",
     ["150 bis 250 Meter", "500 Meter", "Genau an der Gefahrenstelle"], "Im Ortsgebiet stehen Gefahrenzeichen etwa 50 Meter vor der Gefahrenstelle."),
    ("Was zeigt eine Zusatztafel mit „300 m“ unter einem Gefahrenzeichen an?", "Die Entfernung bis zur Gefahrenstelle",
     ["Die Länge der Gefahrenstrecke", "Die Höchstgeschwindigkeit", "Den Abstand zum Vordermann"], "Eine Entfernungsangabe zeigt, wie weit die Gefahrenstelle noch entfernt ist."),
    ("Was zeigt eine Zusatztafel mit „auf 3 km“ unter einem Gefahrenzeichen an?", "Die Länge der Strecke, auf der die Gefahr besteht",
     ["Die Entfernung bis zur Gefahr", "Die nächste Ausfahrt", "Eine Umleitung"], "„Auf … km“ gibt die Länge der gefährlichen Strecke an."),
    ("Was verlangt ein Gefahrenzeichen grundsätzlich von dir?", "Erhöhte Aufmerksamkeit und, wenn nötig, eine angepasste Geschwindigkeit",
     ["Immer anhalten", "Immer hupen", "Den Fahrstreifen wechseln"], "Gefahrenzeichen kündigen eine Gefahr an; du passt dein Fahren an."),
    ("Wann ist mit Wildwechsel besonders zu rechnen?", "In der Morgen- und Abenddämmerung",
     ["Nur am Mittag", "Nur im Sommer", "Nur bei Sonnenschein"], "Wildtiere sind vor allem in der Dämmerung unterwegs."),
    ("Ein Reh steht plötzlich auf der Fahrbahn. Was tust du?", "Abblenden, bremsen und hupen; nicht riskant ausweichen",
     ["Mit Fernlicht weiterfahren", "Scharf nach links ausweichen", "Beschleunigen"], "Fernlicht blendet Wild. Gefährliche Ausweichmanöver sind oft schlimmer als ein Zusammenstoß."),
    ("Du hast ein Wildtier angefahren. Wen musst du verständigen?", "Die Polizei", ["Niemanden", "Nur die Versicherung", "Die Gemeinde am nächsten Tag"],
     "Ein Wildunfall muss der nächsten Polizeidienststelle gemeldet werden."),
    ("Was kann eine Fahrbahn bei Nässe besonders rutschig machen?", "Laub, Schmutz und Öl", ["Weiße Bodenmarkierungen allein", "Trockener Staub im Sommer", "Ein neuer Asphalt bei Hitze"],
     "Nasses Laub, Schmutz und Öl verringern die Haftung der Reifen."),
    ("Was bedeutet das Zeichen „Kreuzung“ ohne ein Vorrangzeichen?", "An der Kreuzung gilt die Rechtsregel",
     ["Du hast Vorrang", "Du musst immer anhalten", "Links hat Vorrang"], "Ohne Vorrangzeichen gilt an Kreuzungen die Rechtsregel."),
    ("Wie verhältst du dich vor dem Zeichen „Kinder“?", "Langsamer fahren und bremsbereit sein", ["Hupen und weiterfahren", "Beschleunigen", "Auf den Gehsteig ausweichen"],
     "Kinder können unerwartet auf die Fahrbahn laufen."),
    ("Was tust du beim Zeichen „Gefährliches Gefälle“?", "Vorher einen niedrigeren Gang wählen und die Motorbremse nutzen",
     ["Im Leerlauf rollen", "Dauernd stark bremsen", "Den höchsten Gang einlegen"], "Mit der Motorbremse schonst du die Bremsen bei langen Gefällen."),
    ("Was bedeutet ein Dreieck mit rotem Rand und einem Ausrufezeichen?", "Andere Gefahren", ["Ende aller Beschränkungen", "Vorrang geben", "Fahrverbot"],
     "Das Zeichen „Andere Gefahren“ warnt vor einer Gefahr ohne eigenes Zeichen."),
]
GEF_TF = [
    "Gefahrenzeichen sind [Dreiecke mit der Spitze nach oben|Kreise mit rotem Rand|blaue Rechtecke|Achtecke]",
    "auf Freilandstraßen stehen Gefahrenzeichen [150 bis 250 Meter|50 Meter|500 Meter|10 Meter] vor der Gefahrenstelle",
    "im Ortsgebiet stehen Gefahrenzeichen etwa [50 Meter|200 Meter|500 Meter|1 Kilometer] vor der Gefahrenstelle",
    "mit Wildwechsel ist besonders in der [Dämmerung|Mittagszeit|Mittagshitze|Hauptverkehrszeit] zu rechnen",
    "bei einem Tier auf der Fahrbahn [blendest du ab|schaltest du das Fernlicht ein|beschleunigst du|weichst du scharf aus]",
    "beim Zeichen „Kreuzung“ ohne Vorrangzeichen gilt die [Rechtsregel|Linksregel|Vorrangstraße|Ampelregel]",
    "vor einem gefährlichen Gefälle wählst du einen [niedrigeren|höheren|beliebigen|leeren] Gang",
    "einen Wildunfall meldest du der [Polizei|Gemeinde|Straßenmeisterei am nächsten Tag|Tierklinik]",
    ("eine Zusatztafel „auf 2 km“ gibt die Länge der Gefahrenstrecke an", "eine Zusatztafel „auf 2 km“ gibt die Entfernung bis zur Gefahrenstelle an"),
    ("Gefahrenzeichen verlangen keine bestimmte Geschwindigkeit, aber angepasstes Fahren", "bei jedem Gefahrenzeichen musst du anhalten"),
    ("vor einer Eisenbahnkreuzung ohne Schranken schaust du nach Zügen", "an einer Eisenbahnkreuzung ohne Schranken haben Autos Vorrang"),
]
HAZ = [("gefahr", "Eine Gefahr ohne eigenes Zeichen"), ("kinder", "Kinder an einer Schule"), ("wildwechsel", "Wildtiere auf der Fahrbahn"),
       ("schleudergefahr", "Eine rutschige Fahrbahn"), ("baustelle", "Arbeiten an der Straße"), ("radfahrer", "Kreuzende Radfahrer"),
       ("fahrbahnverengung", "Eine schmaler werdende Fahrbahn"), ("bahn-ohne", "Eine Eisenbahnkreuzung ohne Schranken"),
       ("gefaelle", "Ein starkes Gefälle"), ("ampel", "Eine Ampel"), ("fussgaengeruebergang", "Einen Schutzweg"), ("querrinne", "Eine Querrinne oder Aufwölbung")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "Wovor warnt dich dieses Zeichen?", a, w, "Das Zeichen „%s“: %s." % (S.SIGNS[k]["name"], cap(S.SIGNS[k]["meaning"])))


def gef_dist(R, lv):
    k = R.choice(GEFAHR)
    wo = R.choice(["auf einer Freilandstraße", "im Ortsgebiet"])
    z = R.choice([None, 50, 100, 150, 200, 300, 400, 500, 600])
    if z:
        opts = ["Etwa %d Meter nach dem Zeichen" % x for x in (50, 100, 150, 200, 300, 400, 500, 600) if x != z]
        R.shuffle(opts)
        return item(S.one(k) + "Du fährst %s. Unter diesem Zeichen steht eine Zusatztafel „%d m“. Wo beginnt die Gefahrenstelle?" % (wo, z),
                    "Etwa %d Meter nach dem Zeichen" % z, opts[:3], "Die Zusatztafel gibt die Entfernung bis zur Gefahrenstelle an: etwa %d Meter." % z)
    a = "150 bis 250 Meter vor der Gefahrenstelle" if wo.startswith("auf") else "Etwa 50 Meter vor der Gefahrenstelle"
    w = ["Etwa 50 Meter vor der Gefahrenstelle", "150 bis 250 Meter vor der Gefahrenstelle", "Genau an der Gefahrenstelle", "Etwa einen Kilometer vor der Gefahrenstelle"]
    return item(S.one(k) + "Du fährst %s. Eine Zusatztafel gibt es nicht. Wo steht dieses Zeichen in der Regel?" % wo, a, [x for x in w if x != a],
                "Auf Freilandstraßen stehen Gefahrenzeichen 150 bis 250 Meter vor der Gefahrenstelle, im Ortsgebiet etwa 50 Meter davor.")


def reach(R, lv):
    v = R.choice([40, 50, 60, 70, 80, 90, 100])
    m = R.choice([100, 150, 180, 200, 250, 300, 400])
    s = round(m / (v / 3.6))
    if s < 3:
        return None
    a = "Etwa %d Sekunden" % s
    w = ["Etwa %d Sekunden" % x for x in sorted({max(1, s - 5), max(1, s - 3), s + 3, s + 6, s * 2}) if x != s]
    R.shuffle(w)
    return item("Du fährst mit %d km/h an einem Gefahrenzeichen mit der Zusatztafel „%d m“ vorbei. Wie viele Sekunden bleiben dir ungefähr bis zur Gefahrenstelle, "
                "wenn du nicht langsamer wirst?" % (v, m), a, w[:3],
                "%d km/h sind etwa %s Meter pro Sekunde (km/h geteilt durch 3,6). %d m ÷ %s m/s ≈ %d Sekunden."
                % (v, ("%.1f" % (v / 3.6)).replace(".", ","), m, ("%.1f" % (v / 3.6)).replace(".", ","), s))


WILD = [("Ein Reh steht im Scheinwerferlicht auf der Fahrbahn.", "Abblenden, bremsen und hupen"),
        ("Ein Wildschwein springt knapp vor dir auf die Straße, ein Ausweichen ist nicht mehr sicher.", "Kräftig bremsen und das Lenkrad gerade halten"),
        ("Du hast einen Hasen angefahren, er liegt auf der Fahrbahn.", "Unfallstelle absichern und die Polizei verständigen"),
        ("Ein Reh hat die Straße überquert.", "Langsam weiterfahren, weil oft weitere Tiere folgen")]


def wild(R, lv):
    s, a = R.choice(WILD)
    w = pick3(R, [x[1] for x in WILD] + ["Fernlicht einschalten und Gas geben", "Scharf auf die Gegenfahrbahn ausweichen", "Weiterfahren, ohne etwas zu tun"], a)
    return item(s + " Was ist richtig?", a, w, "Bei Wild: abblenden, bremsen, hupen; nicht riskant ausweichen. Nach einem Wildunfall Polizei verständigen. Oft folgen weitere Tiere.")


# ================================================================ Vorschriftszeichen und Geschwindigkeit
# Entzug der Lenkberechtigung bei Geschwindigkeitsüberschreitung (erstmals): mehr als (Ortsgebiet, außerhalb)
ENTZUG = [((40, 50), "Entzug des Führerscheins für 1 Monat und eine Geldstrafe von 300 bis 5.000 Euro"),
          ((60, 70), "Entzug des Führerscheins für mindestens 3 Monate und eine Geldstrafe von 500 bis 7.500 Euro"),
          ((80, 90), "Entzug des Führerscheins für mindestens 6 Monate, Nachschulung und eine Geldstrafe von 500 bis 7.500 Euro")]
NO_ENTZUG = "Eine Geldstrafe, aber beim ersten Mal kein Entzug des Führerscheins"


def folge(over, og):
    r = NO_ENTZUG
    for (a, b), txt in ENTZUG:
        if over > (a if og else b):
            r = txt
    return r


VOR_QA = [
    ("Welche Höchstgeschwindigkeit gilt im Ortsgebiet, wenn kein Zeichen etwas anderes anzeigt?", "50 km/h", ["30 km/h", "60 km/h", "70 km/h"],
     "Im Ortsgebiet gilt allgemein 50 km/h."),
    ("Welche Höchstgeschwindigkeit gilt auf Freilandstraßen für Pkw, wenn kein Zeichen etwas anderes anzeigt?", "100 km/h", ["80 km/h", "90 km/h", "130 km/h"],
     "Auf Freilandstraßen gilt für Pkw allgemein 100 km/h."),
    ("Welche Höchstgeschwindigkeit gilt auf Autobahnen für Pkw, wenn nichts anderes angezeigt ist?", "130 km/h", ["100 km/h", "120 km/h", "Keine"],
     "Auf österreichischen Autobahnen gilt allgemein 130 km/h."),
    ("Was bedeutet ein rundes Zeichen mit rotem Rand und der Zahl 70?", "Du darfst höchstens 70 km/h fahren", ["Du musst mindestens 70 km/h fahren", "Empfohlen sind 70 km/h", "70 m Abstand halten"],
     "Das ist eine Geschwindigkeitsbeschränkung auf 70 km/h."),
    ("Was bedeutet „Halten und Parken verboten“?", "Du darfst weder halten noch parken", ["Nur das Parken ist verboten", "Halten ist bis 10 Minuten erlaubt", "Nur Lkw dürfen nicht halten"],
     "Bei „Halten und Parken verboten“ ist jedes freiwillige Anhalten untersagt."),
    ("Was ist im Sinne der StVO „Halten“?", "Ein Anhalten bis zu 10 Minuten oder für die Dauer einer Ladetätigkeit", ["Jeder Stillstand über eine Stunde", "Nur das Anhalten an einer Ampel", "Das Abstellen über Nacht"],
     "Halten ist ein nicht durch die Verkehrslage erzwungenes Anhalten bis 10 Minuten oder für eine Ladetätigkeit."),
    ("Was ist im Sinne der StVO „Parken“?", "Das Stehenlassen eines Fahrzeugs für mehr als 10 Minuten", ["Jedes Anhalten an einer Kreuzung", "Das Anhalten im Stau", "Ein Halt von zwei Minuten"],
     "Parken ist das Stehenlassen für länger als 10 Minuten (ohne Ladetätigkeit)."),
    ("Was bedeutet das Zeichen „Überholen verboten“?", "Du darfst mehrspurige Kraftfahrzeuge nicht links überholen", ["Du darfst gar nicht überholen, auch keine Radfahrer", "Du darfst nur Lkw überholen", "Du musst rechts fahren"],
     "Das Überholverbot gilt für das Überholen mehrspuriger Kraftfahrzeuge; einspurige Fahrzeuge darfst du überholen, wenn es sicher ist."),
    ("Wie lange gilt eine Geschwindigkeitsbeschränkung ohne Zusatztafel?", "Bis zu einem Zeichen, das sie aufhebt oder ändert",
     ["Nur 100 Meter", "Bis zur nächsten Kreuzung immer", "Einen Kilometer"], "Beschränkungen gelten bis zum Ende-Zeichen oder einem neuen Zeichen."),
    ("Was bedeutet das Zeichen „Zonenbeschränkung 30“?", "In der ganzen Zone darfst du höchstens 30 km/h fahren", ["Nur an der nächsten Kreuzung 30 km/h", "Empfohlen sind 30 km/h", "Parken höchstens 30 Minuten"],
     "Die Zonenbeschränkung gilt im ganzen Gebiet bis zum Ende-Zeichen."),
    ("Was bedeutet ein blaues rundes Zeichen mit einem Pfeil nach rechts?", "Du musst nach rechts fahren", ["Rechts abbiegen ist verboten", "Empfohlene Richtung", "Umleitung nach links"],
     "Blaue runde Zeichen schreiben etwas vor, hier die Fahrtrichtung."),
    ("Was bedeutet „Fahrverbot in beiden Richtungen“?", "Fahrzeuge aller Art dürfen nicht fahren; Fahrräder darf man schieben",
     ["Nur Lkw dürfen nicht fahren", "Nur Einbahnstraße", "Parken verboten"], "Das Zeichen ist ein weißer Kreis mit rotem Rand."),
    ("Wie viel Geldstrafe droht, wenn du erstmals im Ortsgebiet mehr als 40 km/h zu schnell fährst?", "300 bis 5.000 Euro, dazu 1 Monat Führerscheinentzug",
     ["Nur ein Organmandat ohne Entzug", "50 Euro", "Eine Verwarnung"], "Mehr als 40 km/h im Ortsgebiet: 300 bis 5.000 Euro und 1 Monat Entzug."),
    ("Was droht seit März 2024 bei extremen Geschwindigkeitsüberschreitungen (mehr als 60 km/h im Ortsgebiet)?", "Eine vorläufige Beschlagnahme des Fahrzeugs",
     ["Nur eine Verwarnung", "Ein Organmandat von 30 Euro", "Nichts zusätzlich"], "Bei mehr als 60 km/h im Ortsgebiet oder 70 km/h außerhalb kann das Fahrzeug vorläufig beschlagnahmt werden."),
]
VOR_TF = [
    "im Ortsgebiet gilt allgemein [50|30|60|70] km/h",
    "auf Freilandstraßen gilt für Pkw allgemein [100|80|90|130] km/h",
    "auf Autobahnen gilt für Pkw allgemein [130|100|120|150] km/h",
    "Halten ist ein Anhalten bis zu [10 Minuten|30 Minuten|einer Stunde|3 Minuten]",
    "Parken ist das Stehenlassen eines Fahrzeugs für mehr als [10 Minuten|eine Stunde|zwei Minuten|einen Tag]",
    "Vorschriftszeichen mit [rotem Rand|grünem Rand|gelbem Grund|braunem Grund] verbieten oder beschränken etwas",
    "das Überholverbot gilt für mehrspurige [Kraftfahrzeuge|Fahrräder|Fußgänger|Mopeds]",
    "wer erstmals im Ortsgebiet mehr als [40|20|10|25] km/h zu schnell fährt, verliert den Führerschein für einen Monat",
    "wer erstmals im Ortsgebiet mehr als [60|40|30|50] km/h zu schnell fährt, verliert den Führerschein für mindestens drei Monate",
    ("eine Geschwindigkeitsbeschränkung gilt bis zu einem Zeichen, das sie aufhebt", "eine Geschwindigkeitsbeschränkung gilt immer nur 100 Meter"),
    ("blaue runde Zeichen schreiben etwas vor", "blaue runde Zeichen sind nur Empfehlungen"),
    ("eine Zonenbeschränkung gilt im ganzen Gebiet bis zum Ende-Zeichen", "eine Zonenbeschränkung gilt nur bis zur nächsten Kreuzung"),
]


def speed_scene(R, lv):
    wo = R.choice(["im Ortsgebiet", "auf einer Freilandstraße", "auf der Autobahn"])
    og = wo == "im Ortsgebiet"
    lim = {"im Ortsgebiet": R.choice([30, 50, 50]), "auf einer Freilandstraße": R.choice([70, 80, 100, 100]), "auf der Autobahn": R.choice([100, 130, 130])}[wo]
    over = R.choice([6, 9, 12, 17, 22, 28, 35, 38, 42, 45, 48, 53, 57, 62, 66, 72, 75, 84, 93])
    v = lim + over
    k = R.randrange(3)
    if k == 0:
        a = "%d km/h zu schnell" % over
        w = ["%d km/h zu schnell" % x for x in sorted({max(1, over - 3), over + 3, over + 7, max(1, over - 6), over + 10}) if x != over]
        R.shuffle(w)
        return item("Du fährst %s mit %d km/h, erlaubt sind %d km/h. Die Messtoleranz ist schon abgezogen. Um wie viel bist du zu schnell?" % (wo, v, lim), a, w[:3],
                    "%d − %d = %d km/h." % (v, lim, over))
    if k == 1:
        a = folge(over, og)
        w = [x for x in [NO_ENTZUG] + [t for _, t in ENTZUG] if x != a]
        R.shuffle(w)
        return item("Du fährst zum ersten Mal %s %d km/h zu schnell (nach Abzug der Messtoleranz). Was droht dir?" % (wo, over), a, w[:3],
                    "Entzug beim ersten Mal: mehr als 40 km/h im Ortsgebiet oder 50 km/h außerhalb 1 Monat; mehr als 60/70 km/h mindestens 3 Monate; "
                    "mehr als 80/90 km/h mindestens 6 Monate. Bei %d km/h %s: %s." % (over, wo, a[:1].lower() + a[1:]))
    if lim not in (30, 50, 70, 100):
        return None
    a = "%d km/h zu schnell" % over
    w = ["%d km/h zu schnell" % x for x in sorted({max(1, over - 4), over + 4, over + 8, over + 12}) if x != over]
    R.shuffle(w)
    return item(S.one("tempo-%d" % lim) + "Du fährst mit %d km/h an diesem Zeichen vorbei. Um wie viel bist du zu schnell?" % v, a, w[:3],
                "%d − %d = %d km/h." % (v, lim, over))


GENERAL = [("im Ortsgebiet ohne weitere Zeichen", "50 km/h"), ("auf einer Freilandstraße ohne weitere Zeichen", "100 km/h"),
           ("auf der Autobahn ohne weitere Zeichen", "130 km/h"), ("in einer Wohnstraße", "Schrittgeschwindigkeit"),
           ("in einer Begegnungszone ohne andere Angabe", "20 km/h"), ("in einer Zone mit der Zonenbeschränkung 30", "30 km/h")]


def general(R, lv):
    s, a = R.choice(GENERAL)
    w = pick3(R, [x[1] for x in GENERAL] + ["80 km/h", "60 km/h"], a)
    return item("Welche Höchstgeschwindigkeit gilt für einen Pkw %s?" % s, a, w,
                "Ortsgebiet 50 km/h, Freiland 100 km/h, Autobahn 130 km/h, Wohnstraße Schritttempo, Begegnungszone 20 km/h (oder 30 km/h, wenn angezeigt).")


HALT = [("halten-parken-verboten", "Halten und Parken verboten"), ("parken-verboten", "Parken verboten")]
WANT = [("jemanden aussteigen lassen", "aus"), ("eine Kiste in ein Geschäft tragen (Ladetätigkeit, 5 Minuten)", "laden"), ("eine Stunde parken", 60),
        ("20 Minuten in einem Café sitzen", 20), ("kurz eine Person einsteigen lassen", "aus"), ("über Nacht parken", 600)]


def halt_scene(R, lv):
    k, nm = R.choice(HALT)
    want, t = R.choice(WANT)
    ok = k == "parken-verboten" and t in ("aus", "laden")
    a = "Ja" if ok else "Nein"
    w = [x for x in ["Ja", "Nein", "Ja, mit eingeschalteter Warnblinkanlage", "Ja, wenn ich im Auto sitzen bleibe"] if x != a]
    return item(S.one(k) + "Du willst hier %s. Darfst du hier anhalten?" % want, a, w[:3],
                "„%s“: %s. Ein Halt bis 10 Minuten oder zum Ein- und Aussteigen ist beim Parkverbot erlaubt; beim Halte- und Parkverbot nicht." % (nm, cap(S.SIGNS[k]["meaning"])))


ZEIT = [("Mo–Fr 8–18 h", (0, 4), (8, 18)), ("Mo–Sa 7–19 h", (0, 5), (7, 19)), ("werktags 9–17 h", (0, 5), (9, 17)), ("Mo–Fr 6–10 h", (0, 4), (6, 10))]


def zusatz(R, lv):
    txt, (d0, d1), (h0, h1) = R.choice(ZEIT)
    d = R.randrange(7)
    h = R.choice([6, 7, 8, 10, 12, 15, 17, 18, 19, 20, 21, 22])
    m = R.choice([0, 15, 30, 45])
    on = d0 <= d <= d1 and h0 <= h + m / 60.0 < h1
    a = "Nein, das Verbot gilt gerade" if on else "Ja, das Verbot gilt zu dieser Zeit nicht"
    w = ["Nein, das Verbot gilt gerade", "Ja, das Verbot gilt zu dieser Zeit nicht", "Ja, aber nur mit Parkschein", "Nein, dort gilt rund um die Uhr ein Verbot"]
    w = [x for x in w if x != a]
    return item(S.one("parken-verboten") + "Unter diesem Zeichen steht „%s“. Es ist %s, %d.%02d Uhr. Darfst du hier eine Stunde parken?" % (txt, TAGE[d], h, m), a, w,
                "Die Zusatztafel „%s“ beschränkt das Verbot auf diese Zeiten. %s, %d.%02d Uhr liegt %s." % (txt, TAGE[d], h, m,
                                                                                                         "innerhalb dieser Zeiten" if on else "außerhalb dieser Zeiten"))


# ================================================================ Vorrang- und Hinweiszeichen
HIN_QA = [
    ("Was bedeutet das Zeichen „Vorrangstraße“ (gelbes Quadrat auf der Spitze)?", "Du hast an den folgenden Kreuzungen Vorrang",
     ["Du musst Vorrang geben", "Es gilt die Rechtsregel", "Parken erlaubt"], "Auf einer Vorrangstraße hast du Vorrang gegenüber dem Querverkehr."),
    ("Was musst du beim Zeichen „Halt“ immer tun?", "Anhalten, auch wenn kein Fahrzeug kommt", ["Nur langsamer fahren", "Nur bei Gegenverkehr anhalten", "Hupen"],
     "Beim Zeichen „Halt“ musst du immer anhalten und dann Vorrang geben."),
    ("Was bedeutet ein Dreieck mit der Spitze nach unten und rotem Rand?", "Vorrang geben", ["Gefahrenstelle", "Halteverbot", "Vorrangstraße"],
     "Das Zeichen „Vorrang geben“ verlangt, den Querverkehr fahren zu lassen."),
    ("Wo musst du beim Zeichen „Halt“ anhalten, wenn es keine Haltelinie gibt?", "Dort, wo du die Querstraße gut überblicken kannst",
     ["50 Meter vor der Kreuzung", "Mitten auf der Kreuzung", "Gar nicht"], "Ohne Haltelinie hältst du an der Stelle, von der aus du den Querverkehr überblicken kannst."),
    ("Was gilt in einer Wohnstraße für Fahrzeuge?", "Nur Zu- und Abfahren und höchstens Schrittgeschwindigkeit",
     ["Durchfahren mit 30 km/h", "Parken überall erlaubt", "Fußgänger müssen auf dem Gehsteig bleiben"], "In der Wohnstraße ist Durchfahren verboten; erlaubt ist das Zu- und Abfahren im Schritttempo."),
    ("Dürfen Kinder in einer Wohnstraße auf der Fahrbahn spielen?", "Ja, Fußgänger und spielende Kinder dürfen die Fahrbahn benützen",
     ["Nein, nie", "Nur am Wochenende", "Nur mit Erwachsenen"], "In der Wohnstraße dürfen Fußgänger die Fahrbahn benützen und darauf spielen; sie dürfen den Verkehr aber nicht mutwillig behindern."),
    ("Welche Geschwindigkeit gilt in einer Begegnungszone, wenn nichts anderes angezeigt ist?", "Höchstens 20 km/h", ["Höchstens 30 km/h", "Schritttempo", "Höchstens 50 km/h"],
     "In Begegnungszonen gilt 20 km/h; eine Zusatztafel kann 30 km/h erlauben."),
    ("Was zeigt das Zeichen „Kennzeichnung eines Schutzweges“ an?", "Hier ist ein Schutzweg für Fußgänger", ["Hier ist ein Radweg", "Hier beginnt eine Fußgängerzone", "Hier ist eine Haltestelle"],
     "Das blaue Zeichen mit dem Fußgänger kennzeichnet einen Schutzweg."),
    ("Was brauchst du, um auf Autobahnen und Schnellstraßen in Österreich fahren zu dürfen?", "Eine gültige Vignette (Klebe- oder digitale Vignette)",
     ["Nichts", "Eine Umweltplakette", "Einen Sondermautschein für jede Strecke"], "Autobahnen und Schnellstraßen sind vignettenpflichtig; für manche Strecken gibt es zusätzlich Sondermaut."),
    ("Welche Fahrzeuge dürfen Autobahnen benützen?", "Kraftfahrzeuge, die mehr als 60 km/h fahren können und dürfen", ["Alle Fahrzeuge", "Auch Fahrräder", "Mopeds bis 45 km/h"],
     "Auf Autobahnen dürfen nur Kraftfahrzeuge mit einer Bauartgeschwindigkeit von mehr als 60 km/h fahren."),
    ("Was bedeutet das Zeichen „Sackgasse“?", "Die Straße hat keine Durchfahrt für Fahrzeuge", ["Einbahnstraße", "Parkplatz", "Umleitung"],
     "Eine Sackgasse endet ohne Durchfahrt."),
    ("Was zeigt das Zeichen „Kurzparkzone“ an?", "Du darfst in der Zone nur begrenzte Zeit parken, oft mit Parkschein",
     ["Parken ist dort ganz verboten", "Parken ist unbegrenzt gratis", "Nur Taxis dürfen halten"], "In der Kurzparkzone ist die Parkdauer beschränkt; oft ist sie gebührenpflichtig."),
    ("Was bedeutet „Ende der Vorrangstraße“?", "Die Vorrangstraße endet; danach gilt oft wieder die Rechtsregel",
     ["Du musst sofort anhalten", "Ab hier hast du immer Vorrang", "Ende der Autobahn"], "Nach dem Ende der Vorrangstraße gelten neue Vorrangregeln, oft die Rechtsregel."),
]
HIN_TF = [
    "beim Zeichen „Halt“ musst du [immer|nur bei Querverkehr|nur nachts|nie] anhalten",
    "das Zeichen „Vorrang geben“ ist ein [Dreieck mit der Spitze nach unten|Achteck|Kreis|gelbes Quadrat]",
    "das Zeichen „Vorrangstraße“ ist ein [gelbes Quadrat auf der Spitze|rotes Achteck|blauer Kreis|weißes Dreieck]",
    "in einer Begegnungszone gilt ohne andere Angabe höchstens [20|30|50|10] km/h",
    "in einer Wohnstraße fährst du höchstens [Schrittgeschwindigkeit|30 km/h|50 km/h|20 km/h]",
    "Autobahnen dürfen nur Kraftfahrzeuge benützen, die mehr als [60|30|45|80] km/h fahren können",
    "auf Autobahnen und Schnellstraßen brauchst du eine [Vignette|Umweltplakette|Parkkarte|Sondergenehmigung]",
    "in einer Kurzparkzone ist die [Parkdauer|Durchfahrt|Geschwindigkeit nach oben|Fahrtrichtung] beschränkt",
    ("in einer Wohnstraße ist das Durchfahren verboten", "eine Wohnstraße darf man jederzeit durchfahren"),
    ("nach dem Ende einer Vorrangstraße gilt oft wieder die Rechtsregel", "nach dem Ende einer Vorrangstraße hast du immer Vorrang"),
]
WHO = [("Du fährst auf einer Vorrangstraße und kommst an eine Kreuzung. Von rechts kommt ein Auto mit dem Zeichen „Vorrang geben“.", "Ich habe Vorrang"),
       ("Vor dir steht das Zeichen „Halt“. Von links kommt ein Radfahrer auf der Querstraße.", "Ich halte an und lasse den Radfahrer fahren"),
       ("Vor dir steht das Zeichen „Vorrang geben“. Auf der Querstraße ist niemand zu sehen.", "Ich darf ohne Anhalten weiterfahren"),
       ("Vor dir steht das Zeichen „Halt“. Auf der Querstraße ist niemand zu sehen.", "Ich halte trotzdem an und fahre dann weiter"),
       ("An einer Kreuzung ohne Vorrangzeichen kommt von rechts ein Auto.", "Das Auto von rechts hat Vorrang"),
       ("Du fährst in einer Wohnstraße, Kinder spielen auf der Fahrbahn.", "Schrittgeschwindigkeit fahren und die Kinder nicht gefährden")]


def who_first(R, lv):
    s, a = R.choice(WHO)
    w = pick3(R, [x[1] for x in WHO] + ["Ich hupe, damit die anderen warten", "Ich fahre zügig, um niemanden aufzuhalten"], a)
    return item(s + " Was ist richtig?", a, w, "Halt: immer anhalten. Vorrang geben: anhalten nur, wenn nötig. Vorrangstraße: du hast Vorrang. Ohne Zeichen: Rechtsregel.")


def hm(t):
    return "%d.%02d Uhr" % (t // 60, t % 60)


def kurzpark(R, lv):
    arr = R.choice(range(8 * 60 + 3, 17 * 60, 7))
    dur = R.choice([30, 60, 90, 120, 180])
    end = arr + dur
    a = hm(end)
    w = [hm(x) for x in dict.fromkeys([end - 30, end + 30, arr + dur // 2, end + 60]) if x != end][:3]
    return item("Du parkst in einer Kurzparkzone um %s und löst einen Parkschein für %d Minuten. Bis wann darfst du parken?" % (hm(arr), dur), a, w,
                "%s plus %d Minuten ergibt %s." % (hm(arr), dur, a))


# ================================================================ Ampeln, Polizei und Bodenmarkierungen
MARK_QA = [
    ("Was bedeutet grünes Blinklicht an einer Ampel?", "Das Grünlicht endet gleich; danach kommt Gelb",
     ["Du hast jetzt Vorrang vor allen", "Die Ampel ist ausgeschaltet", "Du musst sofort anhalten"], "Grün blinkt viermal und kündigt so das Ende der Grünphase an."),
    ("Wie oft blinkt das grüne Licht, bevor es auf Gelb wechselt?", "Viermal", ["Einmal", "Zweimal", "Zehnmal"], "Das grüne Blinklicht leuchtet viermal auf."),
    ("Was bedeutet gelbes Blinklicht an einer Ampel?", "Besondere Vorsicht; es gelten die Vorrangzeichen oder die Rechtsregel",
     ["Du hast immer Vorrang", "Halt", "Gleich wird es grün"], "Bei gelbem Blinklicht gelten die Verkehrszeichen und sonst die allgemeinen Vorrangregeln."),
    ("Darfst du in Österreich bei Rot rechts abbiegen, wenn kein grüner Pfeil leuchtet?", "Nein", ["Ja, nach kurzem Anhalten", "Ja, immer", "Nur nachts"],
     "Ein Rechtsabbiegen bei Rot ist nur erlaubt, wenn ein grüner Pfeil diese Richtung freigibt."),
    ("Was gilt, wenn ein Polizist andere Zeichen gibt als die Ampel?", "Die Zeichen des Polizisten gehen vor", ["Die Ampel geht vor", "Die Verkehrszeichen gehen vor", "Du darfst wählen"],
     "Armzeichen der Polizei gehen Ampeln, Verkehrszeichen und den Vorrangregeln vor."),
    ("Was bedeutet ein senkrecht hochgehobener Arm eines Polizisten?", "Halt für die Fahrzeuge, die sich nähern", ["Freie Fahrt", "Langsamer fahren", "Rechts abbiegen"],
     "Der senkrecht gehobene Arm bedeutet „Halt“, wie Gelb an der Ampel."),
    ("Was bedeutet eine durchgezogene weiße Linie in der Fahrbahnmitte?", "Eine Sperrlinie, die du nicht überfahren darfst",
     ["Eine Leitlinie zum Überholen", "Eine Parkfläche", "Ein Radweg"], "Eine Sperrlinie darf nicht überfahren werden."),
    ("Was bedeutet eine gelbe Zickzacklinie am Fahrbahnrand?", "Hier ist Halten und Parken verboten", ["Hier ist Parken erlaubt", "Hier beginnt ein Radweg", "Ein Schutzweg folgt"],
     "Eine gelbe Zickzacklinie zeigt ein Halte- und Parkverbot an."),
    ("Was zeigen blaue Linien auf Parkflächen meist an?", "Eine Kurzparkzone", ["Einen Behindertenparkplatz", "Ein Halteverbot", "Einen Taxistand"],
     "Blaue Bodenmarkierungen kennzeichnen meist Kurzparkzonen."),
    ("Was gilt, wenn bei einer Baustelle gelbe Bodenmarkierungen angebracht sind?", "Die gelben Markierungen gehen den weißen vor",
     ["Die weißen gelten weiter", "Du darfst wählen", "Keine Markierung gilt"], "Vorübergehende gelbe Markierungen gehen den weißen vor."),
    ("Was bedeuten „Haifischzähne“ (weiße Dreiecke quer über den Fahrstreifen)?", "Vorrang geben", ["Halt", "Parkplatz", "Schutzweg"],
     "Die Haifischzähne sind die Bodenmarkierung für „Vorrang geben“."),
    ("Was bedeutet eine Sperrfläche (schräge weiße Streifen)?", "Diese Fläche darfst du nicht befahren", ["Parken ist erlaubt", "Hier ist ein Schutzweg", "Busspur"],
     "Sperrflächen dürfen nicht befahren werden."),
]
MARK_TF = [
    "grünes Licht blinkt vor dem Wechsel auf Gelb [viermal|einmal|zweimal|zehnmal]",
    "auf das grüne Blinklicht folgt [Gelb|Rot|wieder Grün|gelbes Blinklicht]",
    "bei gelbem Blinklicht gelten die [Vorrangzeichen oder die Rechtsregel|Zeichen der Ampel|Regeln für Rot|Regeln für Grün]",
    "Armzeichen der Polizei gehen der Ampel [vor|nach|gleich|nie vor]",
    "eine durchgezogene Linie in der Mitte ist eine [Sperrlinie|Leitlinie|Haltelinie|Randlinie]",
    "eine unterbrochene Linie in der Mitte ist eine [Leitlinie|Sperrlinie|Haltelinie|Sperrfläche]",
    "eine gelbe Zickzacklinie zeigt ein [Halte- und Parkverbot|Parkplatz|Radweg|Busspur]",
    "bei Baustellen gehen [gelbe|weiße|blaue|rote] Bodenmarkierungen vor",
    "Haifischzähne bedeuten [Vorrang geben|Halt|Schutzweg|Parkverbot]",
    ("ohne grünen Pfeil darfst du bei Rot nicht rechts abbiegen", "bei Rot darfst du nach kurzem Anhalten immer rechts abbiegen"),
    ("eine Sperrfläche darfst du nicht befahren", "eine Sperrfläche darfst du zum Parken benützen"),
]
POL = [("Der Polizist hebt einen Arm senkrecht nach oben.", "Anhalten, außer du kannst nicht mehr sicher anhalten"),
       ("Der Polizist steht mit seitlich ausgestreckten Armen, du kommst von vorne auf seine Brust zu.", "Anhalten"),
       ("Der Polizist steht mit seitlich ausgestreckten Armen, du kommst von der Seite seines ausgestreckten Armes.", "Weiterfahren, wenn der Weg frei ist"),
       ("Die Ampel zeigt Grün, aber der Polizist hebt den Arm senkrecht nach oben.", "Anhalten, weil die Zeichen der Polizei vorgehen"),
       ("Die Ampel zeigt Rot, der Polizist winkt dich weiter.", "Weiterfahren, weil die Zeichen der Polizei vorgehen")]


def police(R, lv):
    s, a = R.choice(POL)
    w = pick3(R, [x[1] for x in POL] + ["Hupen und warten", "Die Warnblinkanlage einschalten"], a)
    return item(s + " Was tust du?", a, w, "Armzeichen der Polizei gehen allen anderen Zeichen vor. Hochgehobener Arm: Halt. Seitlich ausgestreckte Arme: "
                "Halt für Verkehr von vorne und hinten, frei für Verkehr in Richtung der Arme.")


AMP = [("Die Ampel zeigt Gelb. Du bist 5 Meter vor der Haltelinie und fährst 50 km/h.", "Weiterfahren und die Kreuzung zügig räumen, weil sicheres Anhalten nicht mehr möglich ist"),
       ("Die Ampel zeigt Gelb. Du bist noch 60 Meter vor der Haltelinie.", "Vor der Haltelinie anhalten"),
       ("Grün beginnt zu blinken. Du bist noch weit vor der Kreuzung.", "Mit dem baldigen Gelb rechnen und bremsbereit sein"),
       ("Die Ampel blinkt gelb. An deiner Straße steht „Vorrang geben“.", "Dem Querverkehr Vorrang geben"),
       ("Die Ampel ist ganz ausgefallen. Es gibt keine Vorrangzeichen.", "Die Rechtsregel beachten"),
       ("Die Ampel zeigt Rot, daneben leuchtet ein grüner Pfeil nach rechts.", "In Pfeilrichtung abbiegen und auf Fußgänger achten")]


def ampel(R, lv):
    s, a = R.choice(AMP)
    w = pick3(R, [x[1] for x in AMP] + ["Beschleunigen, um noch durchzukommen", "Sofort mitten auf der Kreuzung anhalten"], a)
    return item(s + " Was ist richtig?", a, w, "Grün blinkt viermal, dann folgt Gelb und Rot. Bei Gelb hältst du an, wenn es sicher möglich ist. Ohne funktionierende Ampel gelten Zeichen und Rechtsregel.")


MARKS = [("eine gelbe Zickzacklinie", "Halten und Parken verboten"), ("blaue Linien um die Parkplätze", "Kurzparkzone"),
         ("weiße Haifischzähne quer über den Fahrstreifen", "Vorrang geben"), ("schräge weiße Streifen in einer umrandeten Fläche", "Sperrfläche, nicht befahren"),
         ("eine breite weiße Linie quer vor der Ampel", "Haltelinie"), ("gelbe Linien an einer Baustelle", "Vorübergehende Markierung, sie geht den weißen vor")]


def mark(R, lv):
    s, a = R.choice(MARKS)
    w = pick3(R, [x[1] for x in MARKS], a)
    return item("Auf der Fahrbahn siehst du %s. Was bedeutet das?" % s, a, w, "%s: %s." % (cap(s), a))



def gelb_calc(R, lv):
    v = R.choice([30, 40, 50, 60, 70])
    d = R.choice([6, 8, 10, 12, 15, 18, 20, 25, 30, 35, 40, 45, 50, 60])
    reac = 3 * v / 10
    brems = (v / 10) ** 2 / 2
    tot = reac + brems
    ok = tot <= d
    a = "Anhalten, weil der Anhalteweg reicht" if ok else "Weiterfahren und die Kreuzung zügig räumen, weil der Anhalteweg nicht reicht"
    w = [x for x in ["Anhalten, weil der Anhalteweg reicht", "Weiterfahren und die Kreuzung zügig räumen, weil der Anhalteweg nicht reicht",
                     "Beschleunigen, damit ich bei Rot schon drüben bin", "Mitten auf der Kreuzung stehen bleiben"] if x != a]
    f = lambda x: ("%.1f" % x).replace(".", ",").replace(",0", "")
    return item("Die Ampel springt auf Gelb. Du fährst %d km/h und bist noch %d Meter vor der Haltelinie. Dein Anhalteweg mit Gefahrenbremsung ist "
                "etwa Reaktionsweg (km/h ÷ 10 × 3) plus Bremsweg ((km/h ÷ 10)² ÷ 2). Was tust du?" % (v, d), a, w,
                "Reaktionsweg %s m + Bremsweg %s m = %s m. %s" % (f(reac), f(brems), f(tot), "Das sind höchstens %d m, du kannst sicher anhalten." % d if ok
                                                                 else "Das ist mehr als %d m, du kannst nicht mehr sicher anhalten." % d))


LANES = [("links", "geradeaus", "rechts"), ("links", "geradeaus und rechts"), ("links und geradeaus", "rechts"), ("links", "geradeaus", "geradeaus und rechts"),
         ("links", "links und geradeaus", "rechts")]
LNAME = {2: ["linken", "rechten"], 3: ["linken", "mittleren", "rechten"]}


def pfeile(R, lv):
    ls = R.choice(LANES)
    want = R.choice(["links", "geradeaus", "rechts"])
    ok = [i for i, x in enumerate(ls) if want in x]
    names = LNAME[len(ls)]
    desc = ", ".join("auf dem %s Fahrstreifen „%s“" % (names[i], x) for i, x in enumerate(ls))
    if len(ok) == 1:
        a = "Den %s Fahrstreifen" % names[ok[0]]
    else:
        a = "Den %s oder den %s Fahrstreifen" % (names[ok[0]], names[ok[1]])
    w = ["Den %s Fahrstreifen" % n for n in names] + ["Jeden Fahrstreifen, wenn ich blinke", "Den %s oder den %s Fahrstreifen" % (names[0], names[-1])]
    w = pick3(R, [x for x in w if x != a], a)
    if not w:
        return None
    return item("Vor einer Kreuzung sind Richtungspfeile am Boden: %s. Du willst %s fahren. Welchen Fahrstreifen benützt du?" % (desc, want), a, w,
                "Richtungspfeile schreiben vor, in welche Richtung du von diesem Fahrstreifen aus fahren darfst. Für „%s“: %s." % (want, a[:1].lower() + a[1:]))


POS = [("auf seine Brust zu", True), ("auf seinen Rücken zu", True), ("von der Seite seines ausgestreckten linken Armes", False),
       ("von der Seite seines ausgestreckten rechten Armes", False)]


def police2(R, lv):
    p, stop = R.choice(POS)
    amp = R.choice(["Grün", "Rot", "Gelb", "gelbes Blinklicht", "keine Ampel"])
    a = "Anhalten" if stop else "Weiterfahren, wenn der Weg frei ist"
    w = pick3(R, ["Anhalten", "Weiterfahren, wenn der Weg frei ist", "Nach der Ampel richten", "Nur rechts abbiegen dürfen", "Hupen und warten"], a)
    return item("Ein Polizist steht auf der Kreuzung und hält beide Arme seitlich ausgestreckt. Die Ampel zeigt %s. Du kommst %s. Was tust du?" % (amp, p), a, w,
                "Armzeichen gehen der Ampel vor. Bei seitlich ausgestreckten Armen gilt Halt für den Verkehr, der auf Brust oder Rücken zukommt; "
                "Verkehr in Richtung der Arme darf fahren.")


YOURS = [("halt", "Halt"), ("vorrang-geben", "Vorrang geben"), ("vorrangstrasse", "Vorrangstraße"), (None, "kein Vorrangzeichen")]


def ampel_aus(R, lv):
    k, nm = R.choice(YOURS)
    st = R.choice(["blinkt gelb", "ist ausgefallen und dunkel"])
    frm = R.choice(["von rechts", "von links"])
    other = R.choice(["ein Auto", "ein Lieferwagen", "ein Motorrad", "ein Radfahrer", "ein Bus"])
    if k in ("halt", "vorrang-geben"):
        a = "Ich muss %s Vorrang geben" % ("dem Radfahrer" if other == "ein Radfahrer" else "dem Fahrzeug")
    elif k == "vorrangstrasse":
        a = "Ich habe Vorrang"
    else:
        a = "Ich muss %s Vorrang geben" % ("dem Radfahrer" if other == "ein Radfahrer" else "dem Fahrzeug") if frm == "von rechts" else "Ich habe Vorrang"
    w = pick3(R, ["Ich habe Vorrang", "Ich muss %s Vorrang geben" % ("dem Radfahrer" if other == "ein Radfahrer" else "dem Fahrzeug"),
                  "Wer zuerst hupt, fährt zuerst", "Beide müssen warten, bis die Ampel wieder geht", "Wer schneller ist, fährt zuerst"], a)
    fig = S.one(k) if k else ""
    return item(fig + "Die Ampel %s. An deiner Straße steht %s. %s kommt %s auf der Querstraße. Was gilt?"
                % (st, "dieses Zeichen" if k else "kein Vorrangzeichen", cap(other), frm), a, w,
                "Ist die Ampel aus oder blinkt gelb, gelten die Vorrangzeichen; ohne Zeichen gilt die Rechtsregel. %s." % (
                    "Hier steht „%s“" % nm if k else "Hier gilt die Rechtsregel"))

GEN_P = GEN + ["Du hast es eilig."]

UNITS = [
    U("gefahrenzeichen", 1, "Gefahrenzeichen: Formen, Bedeutung und richtiges Verhalten", "Gefahrenzeichen",
      "Führerschein-Theorie Klasse B Österreich: Gefahrenzeichen, Abstände 50 m und 150 bis 250 m, Zusatztafeln, Wildwechsel und Wildunfall, Kreuzung mit Rechtsregel. 1000 Übungsfragen.",
      "Dreieck mit rotem Rand: Achtung, Gefahr", "Gefahrenzeichen erkennen, Abstand zur Gefahrenstelle, Zusatztafeln, Wild und richtiges Verhalten vor Gefahren.",
      "Gefahrenzeichen nach § 50 StVO",
      ["Gefahrenzeichen sind <b>Dreiecke mit rotem Rand</b>. Sie verlangen Aufmerksamkeit und angepasste Geschwindigkeit, kein Anhalten.",
       "Sie stehen auf Freilandstraßen <b>150 bis 250 m</b>, im Ortsgebiet etwa <b>50 m</b> vor der Gefahrenstelle. Eine Zusatztafel kann die Entfernung oder die Länge angeben.",
       "Bei Wild: <b>abblenden, bremsen, hupen</b>. Einen Wildunfall meldest du der Polizei."],
      [("Du fährst 90 km/h an einem Gefahrenzeichen mit „250 m“ vorbei. Wie viele Sekunden bis zur Gefahrenstelle?", ["90 km/h ≈ 25 m/s", "250 ÷ 25 = 10"], "Etwa 10 Sekunden")],
      ["Bei jedem Gefahrenzeichen voll bremsen.", "Wild mit Fernlicht anleuchten.", "„Auf 2 km“ mit „in 2 km“ verwechseln."],
      [("Muss ich bei einem Gefahrenzeichen anhalten?", "Nein. Gefahrenzeichen verlangen erhöhte Aufmerksamkeit und, wenn nötig, eine angepasste Geschwindigkeit."),
       ("Was mache ich nach einem Wildunfall?", "Unfallstelle absichern, das Tier nicht anfassen und die Polizei verständigen.")],
      dict(qa=GEF_QA, tf=GEF_TF, topic="Gefahrenzeichen"),
      [(14, ctx(Q.meaning(GEFAHR), GEN)), (10, ctx(Q.action(GEFAHR), GEN)), (8, ctx(Q.name(GEFAHR), GEN)), (12, Q.pick(GEFAHR, ALL)), (8, Q.odd_kind(GEFAHR, ALL)),
       (6, Q.pair(GEFAHR)), (10, ctx(hazard, WX)), (12, ctx(gef_dist, GEN)), (10, reach), (8, ctx(wild, WX)), (4, Q.shape)]),
    U("vorschriftszeichen-und-geschwindigkeit", 2, "Vorschriftszeichen, Höchstgeschwindigkeiten und Strafen", "Vorschriftszeichen und Tempo",
      "Führerschein-Theorie Klasse B Österreich: Verbote und Gebote, 50/100/130 km/h, Halten und Parken, Zusatztafeln, Entzug bei Überschreitungen über 40/50 km/h. 1000 Übungsfragen.",
      "50 – 100 – 130 km/h", "Vorschriftszeichen erkennen, allgemeine Tempolimits, Halten bis 10 Minuten, Zusatztafeln und Führerscheinentzug bei Raserei.",
      "Vorschriftszeichen nach § 52 StVO und Höchstgeschwindigkeiten nach § 20 StVO",
      ["<b>Rote Kreise</b> verbieten oder beschränken, <b>blaue Kreise</b> schreiben etwas vor.",
       "Allgemein gilt im <b>Ortsgebiet 50 km/h</b>, auf <b>Freilandstraßen 100 km/h</b> und auf <b>Autobahnen 130 km/h</b>.",
       "<b>Halten</b> ist ein Anhalten bis 10 Minuten oder für eine Ladetätigkeit; alles darüber ist <b>Parken</b>."],
      [("Du fährst im Ortsgebiet 95 km/h statt 50 km/h (Toleranz schon abgezogen). Was droht beim ersten Mal?", ["95 − 50 = 45 km/h zu schnell", "Mehr als 40 km/h im Ortsgebiet: 1 Monat Entzug"],
        "1 Monat Entzug und 300 bis 5.000 Euro")],
      ["Glauben, auf Freilandstraßen gelte 80 km/h.", "Beim Parkverbot 20 Minuten „kurz halten“.", "Eine Geschwindigkeitsbeschränkung nach der Kreuzung für beendet halten."],
      [("Was ist der Unterschied zwischen Halten und Parken?", "Halten ist ein Anhalten bis 10 Minuten oder für eine Ladetätigkeit. Parken ist das Stehenlassen darüber hinaus."),
       ("Ab wann ist der Führerschein weg?", "Beim ersten Mal ab mehr als 40 km/h zu schnell im Ortsgebiet oder mehr als 50 km/h außerhalb: 1 Monat. Höhere Überschreitungen führen zu längeren Entzügen.")],
      dict(qa=VOR_QA, tf=VOR_TF, topic="Vorschriftszeichen und Geschwindigkeiten"),
      [(12, ctx(Q.meaning(VORSCHRIFT), GEN)), (10, ctx(Q.action(VORSCHRIFT), GEN)), (6, Q.name(VORSCHRIFT)), (10, Q.pick(VORSCHRIFT, ALL)), (6, Q.odd_kind(VORSCHRIFT, ALL)),
       (24, ctx(speed_scene, GEN_P)), (10, ctx(general, GEN)), (12, ctx(halt_scene, GEN)), (12, zusatz)]),
    U("vorrang-und-hinweiszeichen", 3, "Vorrangzeichen, Hinweiszeichen, Wohnstraße und Kurzparkzone", "Vorrang- und Hinweiszeichen",
      "Führerschein-Theorie Klasse B Österreich: Halt, Vorrang geben, Vorrangstraße, Autobahn und Vignette, Wohnstraße, Begegnungszone, Schutzweg, Kurzparkzone. 1000 Übungsfragen.",
      "Halt heißt immer anhalten", "Vorrangzeichen, Autobahn und Vignette, Wohnstraße im Schritttempo, Begegnungszone 20 km/h, Schutzweg und Kurzparkzone.",
      "Vorrangzeichen nach § 52 lit. c StVO und Hinweiszeichen nach § 53 StVO",
      ["Bei <b>„Halt“</b> hältst du immer an, bei <b>„Vorrang geben“</b> nur, wenn es nötig ist. Auf der <b>Vorrangstraße</b> hast du Vorrang.",
       "<b>Wohnstraße</b>: nur zu- und abfahren, Schritttempo. <b>Begegnungszone</b>: höchstens 20 km/h.",
       "Auf <b>Autobahnen und Schnellstraßen</b> brauchst du eine <b>Vignette</b>."],
      [("Du parkst um 9.10 Uhr in einer Kurzparkzone mit einem Parkschein für 90 Minuten. Bis wann?", ["9.10 Uhr + 90 Minuten", "= 10.40 Uhr"], "10.40 Uhr")],
      ["Beim Zeichen „Halt“ nur langsam rollen.", "Durch eine Wohnstraße abkürzen.", "Ohne Vignette auf die Schnellstraße fahren."],
      [("Gilt in der Begegnungszone immer 20 km/h?", "Ja, wenn keine Zusatztafel 30 km/h erlaubt."),
       ("Brauche ich die Vignette auch auf Schnellstraßen?", "Ja. Autobahnen und Schnellstraßen sind vignettenpflichtig.")],
      dict(qa=HIN_QA, tf=HIN_TF, topic="Vorrang- und Hinweiszeichen"),
      [(10, ctx(Q.meaning(VORRANG + HINWEIS), GEN)), (8, ctx(Q.action(VORRANG + HINWEIS), GEN)), (6, Q.name(VORRANG + HINWEIS)), (8, Q.pick(VORRANG + HINWEIS, ALL)),
       (5, Q.odd_kind(VORRANG + HINWEIS, ALL)), (5, Q.pair(VORRANG + HINWEIS)), (6, Q.group_of(ALL)), (14, ctx(who_first, GEN)), (7, kurzpark), (5, Q.shape)]),
    U("ampeln-polizei-und-bodenmarkierungen", 4, "Ampeln, Armzeichen der Polizei und Bodenmarkierungen", "Ampeln und Bodenmarkierungen",
      "Führerschein-Theorie Klasse B Österreich: Ampelphasen mit grünem Blinklicht, Gelb, gelbes Blinklicht, Armzeichen der Polizei, Sperrlinie, Leitlinie, Zickzacklinie, Haifischzähne. 1000 Fragen.",
      "Grün blinkt viermal, dann Gelb", "Ampelphasen, grüner Pfeil, gelbes Blinklicht, Armzeichen der Polizei, Sperr- und Leitlinien, Zickzacklinie und gelbe Markierungen.",
      "Armzeichen (§ 37 StVO), Lichtzeichen (§ 38 StVO) und Bodenmarkierungen (§ 55 StVO)",
      ["Die Ampel zeigt <b>Grün, grünes Blinklicht (viermal), Gelb, Rot</b>. Bei Gelb hältst du an, wenn es sicher möglich ist.",
       "<b>Armzeichen der Polizei</b> gehen Ampeln und Zeichen vor. Gelbes Blinklicht: Vorrangzeichen oder Rechtsregel beachten.",
       "Eine <b>Sperrlinie</b> darfst du nicht überfahren; gelbe Baustellenmarkierungen gehen den weißen vor."],
      [("Die Ampel zeigt Grün, ein Polizist hebt den Arm senkrecht nach oben. Was gilt?", ["Armzeichen gehen der Ampel vor", "Hochgehobener Arm bedeutet Halt"], "Anhalten")],
      ["Bei Rot ohne grünen Pfeil rechts abbiegen.", "Bei grünem Blinklicht beschleunigen.", "Über eine Sperrlinie überholen."],
      [("Darf ich bei Gelb noch fahren?", "Nur wenn du nicht mehr sicher vor der Haltelinie anhalten kannst."),
       ("Was gilt bei ausgefallener Ampel?", "Dann gelten die Vorrangzeichen und, wo keine sind, die Rechtsregel.")],
      dict(qa=MARK_QA, tf=MARK_TF, topic="Ampeln und Bodenmarkierungen"),
      [(12, ctx(Q.lights, GEN)), (6, ctx(Q.sequence, GEN)), (16, ctx(Q.centre, GEN)), (10, ctx(police, GEN)), (12, ctx(ampel, GEN)), (8, ctx(mark, GEN)), (16, gelb_calc), (14, pfeile), (14, ctx(police2, WX)), (22, ctx(ampel_aus, WX))]),
]
