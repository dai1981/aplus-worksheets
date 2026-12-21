# -*- coding: utf-8 -*-
"""Theorieprüfung Kategorie B (Schweiz), Teil 2: Vortritt, Geschwindigkeit und Anhalteweg, Überholen und Autobahn, Halten und Parkieren (drv.py ch verkehrsregeln)."""
import drv
from sci_common import item
from ch_drv_d1 import ctx, pick3, GEN, blue_zone


def U(*a, **k):
    return drv.U("ch", *a, **k)


def num(x):
    x = round(x, 1)
    return ("%d" % x) if x == int(x) else ("%.1f" % x)


def opts_m(R, a, cand, unit="Meter"):
    w = [c for c in dict.fromkeys(round(c, 1) for c in cand) if c > 0 and abs(c - a) > 0.4]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return "%s %s" % (num(a), unit), ["%s %s" % (num(c), unit) for c in w[:3]]


VEH = ["ein Personenwagen", "ein Lastwagen", "ein Motorrad", "ein Lieferwagen", "ein Taxi", "ein Wohnmobil", "ein Traktor"]


def cap(s):
    return s[:1].upper() + s[1:]


# ================================================================ Vortritt, Verzweigungen und Bahnübergänge
VT_QA = [
    ("Wer hat an einer Verzweigung ohne Signale und Markierungen Vortritt?", "Das Fahrzeug, das von rechts kommt", ["Das Fahrzeug, das von links kommt", "Das grössere Fahrzeug", "Wer schneller fährt"],
     "Ohne Signale und Markierungen gilt der Rechtsvortritt."),
    ("Wer hat Vortritt, wenn du aus einer Garagenausfahrt auf die Strasse fährst?", "Alle Fahrzeuge auf der Strasse", ["Du, wenn du von rechts kommst", "Wer zuerst blinkt", "Niemand, man fährt abwechselnd"],
     "Wer aus Fabrik-, Hof- oder Garageneinfahrten, aus Feldwegen, Parkplätzen oder über ein Trottoir auf die Strasse fährt, muss allen anderen den Vortritt lassen."),
    ("Was gilt für das Tram an Verzweigungen in der Regel?", "Es hat Vortritt, auch wenn es von links kommt", ["Es muss immer warten", "Es hat nur Vortritt, wenn es klingelt", "Es gilt der Rechtsvortritt wie für Autos"],
     "Schienenfahrzeuge haben in der Regel Vortritt, auch gegenüber Fahrzeugen von rechts. Nur Signale können etwas anderes anordnen."),
    ("Wer hat auf einer schmalen Bergstrasse beim Kreuzen Vortritt?", "Das bergwärts fahrende Fahrzeug", ["Das talwärts fahrende Fahrzeug", "Das kleinere Fahrzeug", "Wer zuerst hupt"],
     "Auf Bergstrassen hat das bergwärts fahrende Fahrzeug den Vortritt. Auf Bergpoststrassen haben die Postautos Vortritt."),
    ("Ein Fahrzeug mit Blaulicht und Wechselklanghorn nähert sich. Was tust du?", "Sofort die Fahrbahn freigeben, wenn nötig anhalten",
     ["Schneller fahren, um vorauszufahren", "Weiterfahren, weil du Vortritt hast", "Hupen, damit es überholt"],
     "Fahrzeugen mit Blaulicht und Wechselklanghorn musst du sofort die Fahrbahn freigeben, wenn nötig auch anhalten."),
    ("Ein Fussgänger wartet an einem Fussgängerstreifen ohne Lichtsignal und will erkennbar hinüber. Was tust du?", "Anhalten und ihn gehen lassen",
     ["Hupen und weiterfahren", "Nur anhalten, wenn er schon auf der Fahrbahn ist", "Schneller fahren, um vorher vorbei zu sein"],
     "Fussgänger, die auf dem Streifen sind oder davor warten und erkennbar überqueren wollen, haben Vortritt."),
    ("Ein blinder Mensch mit weissem Stock will die Strasse überqueren, auch ohne Fussgängerstreifen. Was gilt?", "Er hat immer Vortritt; du hältst an",
     ["Er muss warten, bis frei ist", "Du hast Vortritt, weil kein Streifen da ist", "Du hupst, damit er stehen bleibt"],
     "Blinde mit weissem Stock und Personen mit Blindenhund haben immer Vortritt."),
    ("Ein Linienbus will innerorts von einer gekennzeichneten Haltestelle wegfahren und blinkt. Was tust du?", "Langsamer fahren und ihm das Wegfahren ermöglichen",
     ["Schnell vorbeifahren", "Hupen, damit er wartet", "Links vorbei über die Sicherheitslinie fahren"],
     "Innerorts musst du Linienbussen das Wegfahren von gekennzeichneten Haltestellen ermöglichen, wenn nötig auch anhalten."),
    ("Wer hat Vortritt, wenn du links abbiegst und dir ein Velofahrer entgegenkommt?", "Der Velofahrer", ["Du", "Wer zuerst blinkt", "Wer zuerst in der Verzweigung ist"],
     "Wer links abbiegt, muss dem Gegenverkehr den Vortritt lassen, auch Velos und Motorrädern."),
    ("Was musst du beim Rechtsabbiegen besonders beachten?", "Velofahrer auf dem Radstreifen rechts neben dir haben Vortritt; Spiegel und Schulterblick",
     ["Nur den Gegenverkehr", "Nichts, beim Rechtsabbiegen hast du immer Vortritt", "Nur Fussgänger auf der Gegenseite"],
     "Wer rechts abbiegt, darf Velofahrer auf dem Radstreifen oder Radweg nicht behindern. Prüfe mit Spiegel und Schulterblick."),
]
VT_TF = [
    "ohne Signale und Markierungen gilt an Verzweigungen der [Rechtsvortritt|Linksvortritt|Vortritt der breiteren Strasse|Vortritt der Lastwagen]",
    "wer aus einer Garagenausfahrt auf die Strasse fährt, [hat keinen Vortritt|hat Vortritt von rechts|hat immer Vortritt|fährt abwechselnd]",
    "Schienenfahrzeuge haben in der Regel [Vortritt|keinen Vortritt|nur nachts Vortritt|nur Vortritt von rechts]",
    "auf Bergstrassen hat beim Kreuzen das [bergwärts|talwärts|kleinere|leichtere] fahrende Fahrzeug Vortritt",
    "wer links abbiegt, lässt dem [Gegenverkehr|nachfolgenden Verkehr|Verkehr von links|Verkehr hinter sich] den Vortritt",
    "Fahrzeugen mit Blaulicht und Wechselklanghorn musst du [sofort Platz machen|nur bei Rot Platz machen|nie Platz machen|erst nach einem Kilometer Platz machen]",
    "Blinde mit weissem Stock haben [immer Vortritt|nur am Fussgängerstreifen Vortritt|keinen Vortritt|nur nachts Vortritt]",
    "innerorts musst du Linienbussen das Wegfahren von der Haltestelle [ermöglichen|verwehren|nur nachts ermöglichen|mit Hupen erlauben]",
    "auf einen Bahnübergang fährst du nur, wenn du ihn [ohne anzuhalten überqueren kannst|zur Hälfte überqueren kannst|mit Warnblinker befährst|rückwärts befährst]",
    ("vor Fussgängerstreifen fährst du besonders vorsichtig und bist bremsbereit", "an Fussgängerstreifen haben Autos immer Vortritt"),
    ("beim Rechtsabbiegen haben Velofahrer auf dem Radstreifen rechts neben dir Vortritt", "beim Rechtsabbiegen musst du nicht auf Velos achten"),
]

DIRS = ["von rechts", "von links"]


def crossing(R, lv):
    sign = R.choice(["keine Signale", "für dich das Signal „Kein Vortritt“", "für dich das Signal „Hauptstrasse“", "für dich ein Stop-Signal", "eine Tempo-30-Zone ohne weitere Signale"])
    other = R.choice(DIRS)
    v = R.choice(VEH)
    if sign in ("keine Signale", "eine Tempo-30-Zone ohne weitere Signale"):
        first = other == "von rechts"
    elif sign == "für dich das Signal „Hauptstrasse“":
        first = False
    else:
        first = True
    a = "%s fährt zuerst" % cap(v) if first else "Ich fahre zuerst"
    if not first and "Hauptstrasse" in sign:
        why = "Auf der Hauptstrasse hast du Vortritt."
    elif not first:
        why = "Rechtsvortritt: Das Fahrzeug von links muss dich durchlassen."
    elif sign.startswith("für dich"):
        why = "Mit „Kein Vortritt“ oder Stop musst du den Vortritt gewähren."
    else:
        why = "Rechtsvortritt: Das Fahrzeug von rechts darf zuerst."
    w = [x for x in ["%s fährt zuerst" % cap(v), "Ich fahre zuerst", "Wer zuerst blinkt, fährt zuerst", "Das grössere Fahrzeug fährt zuerst"] if x != a]
    return item("Du fährst geradeaus über eine Verzweigung. Dort gibt es %s. %s kommt %s und will ebenfalls geradeaus fahren. Wer darf zuerst?" % (sign, cap(v), other),
                a, w, why)


def turn_left(R, lv):
    v, plan = R.choice([("ein Personenwagen", "geradeaus"), ("ein Velofahrer", "geradeaus"), ("ein Lastwagen", "nach rechts abbiegen"), ("ein Motorrad", "geradeaus"),
                        ("ein Personenwagen", "ebenfalls nach links abbiegen"), ("ein Tram", "geradeaus"), ("ein E-Bike-Fahrer", "geradeaus")])
    if plan.startswith("ebenfalls"):
        a = "Wir biegen voreinander ab"
        why = "Entgegenkommende Linksabbieger biegen voreinander ab, wenn nichts anderes geregelt ist."
    else:
        a = "%s darf zuerst" % cap(v)
        why = "Wer links abbiegt, muss dem Gegenverkehr den Vortritt lassen."
    w = pick3(R, ["%s darf zuerst" % cap(v), "Ich darf zuerst", "Wir biegen voreinander ab", "Wer zuerst hupt, darf zuerst"], a)
    return item("Du willst an einer Verzweigung bei Grün links abbiegen. Dir kommt %s entgegen und will %s. Was gilt?" % (v, plan), a, w, why)


def enter(R, lv):
    src = R.choice(["aus einer Garageneinfahrt", "aus einem Feldweg", "von einem Parkplatz", "über ein Trottoir", "aus einem Hofareal", "aus einer Begegnungszone"])
    side = R.choice(["von links", "von rechts"])
    v = R.choice(VEH)
    a = "%s fährt zuerst" % cap(v)
    w = ["Ich fahre zuerst, weil ich von rechts komme", "Wer zuerst blinkt, fährt zuerst", "Wir fahren gleichzeitig"]
    return item("Du fährst %s auf die Strasse. Auf der Strasse kommt %s %s. Wer darf zuerst?" % (src, v, side), a, w,
                "Wer %s auf die Strasse fährt, hat keinen Vortritt, auch nicht gegenüber Fahrzeugen von links." % src)


def tram_bus(R, lv):
    k = R.randrange(4)
    if k == 0:
        ins = R.random() < 0.5
        a = "Vorsichtig rechts vorbeifahren und auf Fussgänger achten" if ins else "Hinter dem Tram anhalten und die Fahrgäste ein- und aussteigen lassen"
        w = pick3(R, ["Vorsichtig rechts vorbeifahren und auf Fussgänger achten", "Hinter dem Tram anhalten und die Fahrgäste ein- und aussteigen lassen",
                      "Links am Tram vorbeifahren", "Mit unveränderter Geschwindigkeit vorbeifahren"], a)
        return item("Ein Tram hält an einer Haltestelle %s. Fahrgäste steigen ein und aus. Wie verhältst du dich?" % ("mit Schutzinsel" if ins else "ohne Schutzinsel"),
                    a, w, "Ohne Schutzinsel betreten die Fahrgäste die Fahrbahn: Du hältst an und lässt sie ein- und aussteigen. Mit Insel fährst du vorsichtig vorbei.")
    if k == 1:
        a = "Rechts"
        w = ["Links", "Auf beiden Seiten gleich", "Gar nicht, nie"]
        return item("Auf welcher Seite überholst du ein fahrendes Tram in der Regel?", a, w,
                    "Trams werden rechts überholt. Links nur, wenn rechts nicht genug Platz ist, zum Beispiel in Einbahnstrassen.")
    if k == 2:
        side = R.choice(["von rechts", "von links"])
        a = "Das Tram fährt zuerst"
        w = ["Ich fahre zuerst", "Wer zuerst in der Verzweigung ist", "Wer zuerst blinkt"]
        return item("An einer Verzweigung ohne Signale kommt %s ein Tram. Du willst geradeaus fahren. Wer darf zuerst?" % side, a, w,
                    "Schienenfahrzeuge haben in der Regel Vortritt, auch wenn sie von links kommen.")
    a = "Das Tram vorbeifahren lassen"
    w = ["Vor dem Tram abbiegen", "Hupen und abbiegen", "Auf den Schienen stehen bleiben"]
    return item("Du willst links abbiegen. Neben dir fährt ein Tram in gleicher Richtung geradeaus. Was gilt?", a, w,
                "Wer links abbiegt, lässt Schienenfahrzeuge in gleicher Richtung vorbeifahren.")


def mountain(R, lv):
    me = R.choice(["bergwärts", "talwärts"])
    other = R.choice(["ein Personenwagen", "ein Lieferwagen", "ein Wohnmobil", "ein Postauto"])
    post = other == "ein Postauto" and R.random() < 0.7
    if post:
        a = "Das Postauto hat Vortritt, ich folge den Weisungen des Chauffeurs"
        why = "Auf Bergpoststrassen haben Postautos Vortritt, unabhängig von der Fahrtrichtung."
        q = "Du fährst %s auf einer Bergpoststrasse. Dir kommt ein Postauto entgegen, die Strasse ist zu schmal zum Kreuzen. Was gilt?" % me
    else:
        a = "Ich habe Vortritt" if me == "bergwärts" else "Das entgegenkommende Fahrzeug hat Vortritt"
        why = "Auf schmalen Bergstrassen hat das bergwärts fahrende Fahrzeug den Vortritt; das talwärts fahrende weicht aus oder fährt zurück."
        q = "Du fährst %s auf einer schmalen Bergstrasse. Dir kommt %s entgegen, die Strasse ist zu schmal zum Kreuzen. Was gilt?" % (me, other)
    w = pick3(R, ["Ich habe Vortritt", "Das entgegenkommende Fahrzeug hat Vortritt", "Das Postauto hat Vortritt, ich folge den Weisungen des Chauffeurs",
                  "Das kleinere Fahrzeug hat immer Vortritt", "Wer zuerst hupt, hat Vortritt"], a)
    return item(q, a, w, why)


def rail(R, lv):
    k = R.randrange(3)
    if k == 0:
        st = R.choice(["Das rote Blinklicht leuchtet", "Die Schranken senken sich", "Ein Zug ist zu hören", "Das Wechselblinklicht leuchtet rot",
                       "Die Halbschranken sind unten"])
        a = "Vor dem Andreaskreuz oder der Haltelinie warten"
        w = ["Zügig über die Gleise fahren", "Langsam über die Gleise rollen", "Auf den Gleisen anhalten und schauen"]
        return item("Du kommst an einen Bahnübergang. %s. Was tust du?" % st, a, w,
                    "Wer ein Haltgebot am Bahnübergang sieht, wartet. Schienenfahrzeuge haben immer Vortritt.")
    if k == 1:
        a = "Vor dem Bahnübergang warten, bis hinter den Gleisen Platz ist"
        w = ["Auf die Gleise fahren und dort warten", "Rückwärts auf die Gegenfahrbahn ausweichen", "Mit Warnblinker über die Gleise fahren und dahinter halten"]
        return item("Hinter dem Bahnübergang staut sich der Verkehr. Du stehst vor dem Andreaskreuz. Was tust du?", a, w,
                    "Fahre nur auf den Bahnübergang, wenn du ihn ohne Halten überqueren kannst.")
    a = "Sofort aussteigen, alle Insassen in Sicherheit bringen und den Notruf wählen"
    w = ["Im Auto sitzen bleiben und den Pannendienst rufen", "Hupen, damit der Zug bremst", "Das Fahrzeug abschliessen und Hilfe holen"]
    return item("Dein Auto bleibt auf einem Bahnübergang stehen. Was ist zuerst richtig?", a, w,
                "Menschen gehen vor: Sofort raus, weg von den Gleisen und den Notruf 112 oder 117 wählen, damit der Zugverkehr gestoppt werden kann.")


# ================================================================ Geschwindigkeit, Abstand und Anhalteweg
GS_QA = [
    ("Wie schnell darf ein Personenwagen innerorts höchstens fahren?", "50 km/h", ["30 km/h", "60 km/h", "40 km/h"], "Innerorts gilt die allgemeine Höchstgeschwindigkeit von 50 km/h."),
    ("Wie schnell darf ein Personenwagen ausserorts höchstens fahren?", "80 km/h", ["100 km/h", "90 km/h", "120 km/h"], "Ausserorts gilt 80 km/h, wenn kein Signal etwas anderes anzeigt."),
    ("Wie schnell darf ein Personenwagen auf der Autobahn höchstens fahren?", "120 km/h", ["130 km/h", "100 km/h", "Ohne Begrenzung"], "Auf Autobahnen gilt höchstens 120 km/h."),
    ("Wie berechnest du den Reaktionsweg in Metern als Faustregel?", "(Geschwindigkeit ÷ 10) × 3", ["(Geschwindigkeit ÷ 10) × (Geschwindigkeit ÷ 10)", "Geschwindigkeit ÷ 2", "Geschwindigkeit × 3"],
     "Reaktionsweg = (km/h ÷ 10) × 3. Bei 50 km/h sind das 15 Meter."),
    ("Wie berechnest du den normalen Bremsweg in Metern als Faustregel?", "(Geschwindigkeit ÷ 10) × (Geschwindigkeit ÷ 10)", ["(Geschwindigkeit ÷ 10) × 3", "Geschwindigkeit ÷ 2", "Geschwindigkeit × 10"],
     "Bremsweg = (km/h ÷ 10)². Bei einer Notbremsung halbierst du das Ergebnis."),
    ("Wie berechnest du den Anhalteweg?", "Reaktionsweg plus Bremsweg", ["Bremsweg minus Reaktionsweg", "Nur der Bremsweg", "Reaktionsweg mal Bremsweg"],
     "Der Anhalteweg ist der Weg vom Erkennen der Gefahr bis zum Stillstand: Reaktionsweg plus Bremsweg."),
    ("Wie verändert sich der Bremsweg, wenn du doppelt so schnell fährst?", "Er wird viermal so lang", ["Er wird doppelt so lang", "Er bleibt gleich", "Er wird dreimal so lang"],
     "Der Bremsweg wächst mit dem Quadrat der Geschwindigkeit: doppelte Geschwindigkeit, vierfacher Bremsweg."),
    ("Welchen Abstand empfiehlt die Zwei-Sekunden-Regel?", "So viel, wie du in zwei Sekunden fährst", ["Immer genau 20 Meter", "So viel, wie du in einer halben Sekunde fährst", "Eine Wagenlänge"],
     "Halte mindestens zwei Sekunden Abstand. Das entspricht etwa dem halben Tacho in Metern; bei Nässe oder Nebel mehr."),
    ("Was bedeutet „auf Sicht fahren“?", "Du musst innerhalb der Strecke anhalten können, die du überblicken kannst",
     ["Du fährst nur bei Tag", "Du fährst so schnell, wie das Signal erlaubt", "Du schaust nur auf das Fahrzeug vor dir"],
     "Du darfst nur so schnell fahren, dass du innerhalb der übersehbaren Strecke anhalten kannst."),
    ("Auf einer schmalen Strasse kann Gegenverkehr kommen. Wie musst du dann fahren?", "So, dass du innerhalb der halben Sichtweite anhalten kannst",
     ["So, dass du innerhalb der doppelten Sichtweite anhalten kannst", "Mit Fernlicht so schnell wie erlaubt", "In der Strassenmitte"],
     "Wo Gegenverkehr kommen kann und die Strasse schmal ist, musst du innerhalb der halben übersehbaren Strecke halten können."),
    ("Darfst du ohne triftigen Grund so langsam fahren, dass du den Verkehr behinderst?", "Nein", ["Ja, immer", "Ja, auf der Autobahn", "Ja, mit dem Führerausweis auf Probe"],
     "Ohne triftigen Grund darfst du nicht so langsam fahren, dass der Verkehrsfluss behindert wird."),
]
GS_TF = [
    "innerorts darf ein Personenwagen höchstens [50|60|70|30] km/h fahren",
    "ausserorts darf ein Personenwagen höchstens [80|100|90|120] km/h fahren",
    "auf Autostrassen gilt höchstens [100|80|120|90] km/h",
    "auf Autobahnen gilt höchstens [120|130|100|140] km/h",
    "der Reaktionsweg ist (Geschwindigkeit ÷ 10) mal [3|5|10|2]",
    "der normale Bremsweg ist (Geschwindigkeit ÷ 10) mal [(Geschwindigkeit ÷ 10)|3|2|10]",
    "bei einer Notbremsung ist der Bremsweg etwa [halb so lang|doppelt so lang|gleich lang|viermal so lang] wie der normale Bremsweg",
    "bei doppelter Geschwindigkeit wird der Bremsweg [viermal|doppelt|dreimal|achtmal] so lang",
    "die Zwei-Sekunden-Regel entspricht etwa dem [halben Tacho|Viertel-Tacho|ganzen Tacho|doppelten Tacho] in Metern",
    "der Anhalteweg ist Reaktionsweg [plus|minus|mal|geteilt durch] Bremsweg",
    "Müdigkeit und Alkohol verlängern vor allem den [Reaktionsweg|Bremsweg ohne Reaktion|Tankinhalt|Abstand] zum Vorausfahrenden",
    ("auf Sicht fahren heisst: innerhalb der übersehbaren Strecke anhalten können", "auf Sicht fahren heisst: so schnell fahren, wie das Signal erlaubt"),
    ("die Höchstgeschwindigkeit darf man nur bei guten Bedingungen ausnützen", "die Höchstgeschwindigkeit muss man immer erreichen"),
]

V = [30, 40, 50, 60, 70, 80, 90, 100, 110, 120]


def reac(v):
    return v / 10 * 3


def brk(v, gef=False):
    return (v / 10) ** 2 / (2 if gef else 1)


def calc(R, lv):
    v = R.choice(V if lv > 0.3 else V[:6])
    k = R.randrange(6)
    if k == 0:
        a = reac(v)
        r = opts_m(R, a, [brk(v), a * 2, a / 2, a + 6, a - 3, v / 2])
        if not r:
            return None
        return item("Wie lang ist der Reaktionsweg nach der Faustregel bei %d km/h?" % v, r[0], r[1], "Reaktionsweg = (%d ÷ 10) × 3 = %s m." % (v, num(a)))
    if k == 1:
        a = brk(v)
        r = opts_m(R, a, [reac(v), a / 2, a * 2, (v / 10) * 2, a + 10, v])
        if not r:
            return None
        return item("Wie lang ist der normale Bremsweg nach der Faustregel bei %d km/h?" % v, r[0], r[1], "Bremsweg = (%d ÷ 10) × (%d ÷ 10) = %s m." % (v, v, num(a)))
    if k == 2:
        a = brk(v, True)
        r = opts_m(R, a, [brk(v), reac(v), a * 2 + 5, a / 2, a + reac(v)])
        if not r:
            return None
        return item("Wie lang ist der Bremsweg bei einer Notbremsung nach der Faustregel bei %d km/h?" % v, r[0], r[1],
                    "Bremsweg bei Notbremsung = (%d ÷ 10)² ÷ 2 = %s m." % (v, num(a)))
    if k == 3:
        a = reac(v) + brk(v)
        r = opts_m(R, a, [brk(v), reac(v) + brk(v, True), reac(v) * 2, a + 15, a - 10])
        if not r:
            return None
        return item("Wie lang ist der Anhalteweg bei normaler Bremsung nach der Faustregel bei %d km/h?" % v, r[0], r[1],
                    "Reaktionsweg %s m + Bremsweg %s m = %s m." % (num(reac(v)), num(brk(v)), num(a)))
    if k == 4:
        a = reac(v) + brk(v, True)
        r = opts_m(R, a, [reac(v) + brk(v), brk(v, True), reac(v), a + 12, a - 8])
        if not r:
            return None
        return item("Wie lang ist der Anhalteweg bei einer Notbremsung nach der Faustregel bei %d km/h?" % v, r[0], r[1],
                    "Reaktionsweg %s m + Bremsweg %s m = %s m." % (num(reac(v)), num(brk(v, True)), num(a)))
    a = v / 3.6 * 2
    r = opts_m(R, a, [v, v / 4, a / 2, a + 15, reac(v)])
    if not r:
        return None
    return item("Du fährst mit %d km/h. Wie viele Meter Abstand sind das nach der Zwei-Sekunden-Regel ungefähr?" % v, r[0], r[1],
                "%d km/h ÷ 3.6 = %s m/s; × 2 Sekunden = %s m." % (v, num(v / 3.6), num(a)))


def compare(R, lv):
    v1 = R.choice([30, 40])
    f = R.choice([2, 3])
    v2 = v1 * f
    if R.random() < 0.5:
        a = "%d-mal so lang" % (f * f)
        w = ["%d-mal so lang" % x for x in (2, 3, 4, 6, 8, 9, 12) if x != f * f]
        R.shuffle(w)
        return item("Du fährst statt %d km/h jetzt %d km/h. Wie verändert sich dein Bremsweg?" % (v1, v2), a, w[:3],
                    "Der Bremsweg wächst mit dem Quadrat der Geschwindigkeit: %d-fache Geschwindigkeit, %d-facher Bremsweg (%s m statt %s m)."
                    % (f, f * f, num(brk(v2)), num(brk(v1))))
    a = "%d-mal so lang" % f
    w = ["%d-mal so lang" % x for x in (2, 3, 4, 6, 9) if x != f]
    R.shuffle(w)
    return item("Du fährst statt %d km/h jetzt %d km/h. Wie verändert sich dein Reaktionsweg?" % (v1, v2), a, w[:3],
                "Der Reaktionsweg wächst im gleichen Verhältnis wie die Geschwindigkeit: %s m statt %s m." % (num(reac(v2)), num(reac(v1))))


def mps(R, lv):
    v = R.choice([36, 54, 72, 90, 108, 120])
    a = v / 3.6
    t = R.choice([1, 2, 3])
    if R.random() < 0.5:
        r = opts_m(R, a, [v / 3, v / 10, a * 2, a + 5, v / 2], "Meter pro Sekunde")
        if not r:
            return None
        return item("Wie viele Meter legst du bei %d km/h in einer Sekunde zurück?" % v, r[0], r[1], "km/h ÷ 3.6 = m/s: %d ÷ 3.6 = %s m/s." % (v, num(a)))
    d = a * t
    r = opts_m(R, d, [d / 2, d * 2, v / 10 * 3, d + 10, a])
    if not r:
        return None
    return item("Du fährst %d km/h und schaust %d Sekunde%s auf dein Handy. Wie weit fährst du in dieser Zeit „blind“?" % (v, t, "n" if t > 1 else ""), r[0], r[1],
                "%d ÷ 3.6 = %s m/s; × %d s = %s m." % (v, num(a), t, num(d)))


SPEED_SIT = [("innerorts ohne weitere Signale", "50 km/h"), ("ausserorts auf einer Hauptstrasse ohne Signale", "80 km/h"),
             ("auf einer Autostrasse ohne Signale", "100 km/h"), ("auf der Autobahn ohne Signale", "120 km/h"),
             ("in einer Tempo-30-Zone", "30 km/h"), ("in einer Begegnungszone", "20 km/h")]


def speed_sit(R, lv):
    sit, a = R.choice(SPEED_SIT)
    w = pick3(R, [x[1] for x in SPEED_SIT] + ["60 km/h", "130 km/h"], a)
    return item("Welche Höchstgeschwindigkeit gilt für einen Personenwagen %s?" % sit, a, w, "%s gilt: %s." % (cap(sit), a))


def gap(R, lv):
    v = R.choice([60, 70, 80, 90, 100, 110, 120])
    s = R.choice([0.5, 0.8, 1, 1.2, 1.5, 2, 2.5, 3])
    ok = s >= 2
    a = "Ja, das sind mindestens zwei Sekunden" if ok else "Nein, mindestens zwei Sekunden sind nötig"
    w = pick3(R, ["Ja, das sind mindestens zwei Sekunden", "Nein, mindestens zwei Sekunden sind nötig", "Ja, auf der Autobahn reicht eine halbe Sekunde",
                  "Nein, nötig sind immer fünf Sekunden"], a)
    return item("Du fährst mit %d km/h hinter einem Lastwagen. Du zählst: Zwischen ihm und dir vergehen %s Sekunden bis zum gleichen Pfosten. Ist dein Abstand ausreichend?"
                % (v, num(s)), a, w, "Halte mindestens zwei Sekunden Abstand, bei Nässe, Nebel oder Glätte mehr. Bei %d km/h sind zwei Sekunden etwa %d Meter." % (v, round(v / 1.8)))


# ================================================================ Überholen, Einspuren und Autobahn
UB_QA = [
    ("Auf welcher Seite wird in der Regel überholt?", "Links", ["Rechts", "Auf der Seite mit mehr Platz", "Auf dem Pannenstreifen"], "Überholt wird links. Rechts überholen ist verboten."),
    ("Darfst du auf der Autobahn rechts überholen, indem du ausschwenkst und wieder einbiegst?", "Nein, das ist verboten", ["Ja, wenn links jemand langsam fährt", "Ja, nachts", "Ja, mit Blinker"],
     "Rechtsüberholen durch Ausschwenken und Wiedereinbiegen ist auf Autobahnen verboten und wird streng bestraft."),
    ("Darfst du auf der Autobahn in einer Kolonne rechts an langsameren Fahrzeugen vorbeifahren?", "Ja, wenn du auf deinem Fahrstreifen bleibst",
     ["Nein, nie", "Nur auf dem Pannenstreifen", "Nur mit Hupen"],
     "In Kolonnen darfst du rechts an Fahrzeugen auf dem linken Fahrstreifen vorbeifahren, ohne den Fahrstreifen zu wechseln."),
    ("Wann bildest du auf der Autobahn eine Rettungsgasse?", "Schon wenn der Verkehr stockt, nicht erst beim Martinshorn",
     ["Erst wenn das Blaulicht zu sehen ist", "Nur wenn die Polizei es anordnet", "Gar nicht, dafür gibt es den Pannenstreifen"],
     "Bei stockendem Verkehr auf Autobahnen und Autostrassen musst du eine Rettungsgasse bilden, sobald die Fahrzeuge nur noch langsam fahren oder stehen."),
    ("Wo verläuft die Rettungsgasse bei zwei Fahrstreifen?", "Zwischen dem linken und dem rechten Fahrstreifen", ["Auf dem Pannenstreifen", "Ganz links", "Ganz rechts neben der Leitplanke"],
     "Wer links fährt, weicht nach links aus, wer rechts fährt, nach rechts."),
    ("Wie fädelst du ein, wenn ein Fahrstreifen endet?", "Abwechselnd nach dem Reissverschlussprinzip kurz vor der Verengung",
     ["Möglichst früh wechseln und den anderen Streifen sperren", "Auf dem Pannenstreifen vorbeifahren", "Anhalten und warten, bis der andere Streifen leer ist"],
     "Beim Reissverschluss nutzen beide Fahrstreifen den Platz bis zur Verengung; dort wird abwechselnd eingefädelt."),
    ("Wer darf auf Autobahnen fahren?", "Motorfahrzeuge, die mindestens 80 km/h fahren können und dürfen", ["Alle Fahrzeuge", "Auch Velos auf dem Pannenstreifen", "Nur Personenwagen"],
     "Autobahnen sind Motorfahrzeugen vorbehalten, die mindestens 80 km/h erreichen können und dürfen."),
    ("Wofür ist der Pannenstreifen der Autobahn da?", "Für Pannen und Notfälle", ["Zum Überholen bei Stau", "Zum Telefonieren", "Zum Fahren mit Anhänger"],
     "Den Pannenstreifen darfst du nur bei einer Panne oder in einem Notfall benutzen, ausser Signale geben ihn frei."),
    ("Darfst du auf der Autobahn wenden oder rückwärts fahren?", "Nein", ["Ja, bei verpasster Ausfahrt", "Ja, auf dem Pannenstreifen", "Ja, nachts"],
     "Wenden und Rückwärtsfahren sind auf Autobahnen verboten. Hast du die Ausfahrt verpasst, fährst du zur nächsten."),
    ("Wie viel seitlichen Abstand hältst du beim Überholen eines Velofahrers ausserorts?", "Genug, empfohlen sind etwa 1.5 Meter", ["30 Zentimeter genügen", "Kein Abstand, wenn du langsam fährst", "Genau 50 Zentimeter"],
     "Velofahrer können wegen Wind oder Schlaglöchern ausweichen. Halte genug Abstand, ausserorts empfohlen etwa 1.5 Meter."),
]
UB_TF = [
    "überholt wird in der Regel [links|rechts|auf dem Pannenstreifen|auf beiden Seiten]",
    "Rechtsüberholen durch Ausschwenken und Wiedereinbiegen ist auf der Autobahn [verboten|erlaubt|nachts erlaubt|mit Blinker erlaubt]",
    "in Kolonnen darfst du auf der Autobahn rechts vorbeifahren, wenn du [auf deinem Fahrstreifen bleibst|den Fahrstreifen wechselst|den Pannenstreifen benützt|hupst]",
    "die Rettungsgasse bildest du schon bei [stockendem Verkehr|freier Fahrt|Sonnenschein|offenem Pannenstreifen nie]",
    "beim Reissverschluss fädelst du [kurz vor der Verengung abwechselnd|einen Kilometer vorher|gar nicht|über den Pannenstreifen] ein",
    "auf die Autobahn dürfen nur Motorfahrzeuge, die mindestens [80|60|100|50] km/h fahren können",
    "den Pannenstreifen benützt du nur bei [einer Panne oder einem Notfall|Stau|Müdigkeit|Telefonaten]",
    "auf der Autobahn sind Wenden und Rückwärtsfahren [verboten|erlaubt|bei Stau erlaubt|nachts erlaubt]",
    "vor einer Kuppe ohne Sicht ist Überholen [verboten|erlaubt|mit Hupen erlaubt|nur Lastwagen erlaubt]",
    ("wer überholt wird, darf nicht beschleunigen", "wer überholt wird, soll beschleunigen"),
    ("beim Überholen eines Velos hältst du genug seitlichen Abstand", "beim Überholen eines Velos genügen 30 Zentimeter"),
]

LANE_NAMES = {2: ["linken", "rechten"], 3: ["linken", "mittleren", "rechten"], 4: ["ganz linken", "zweiten von links", "dritten von links", "ganz rechten"]}


def gasse(R, lv):
    n = R.choice([2, 2, 3, 3, 4])
    i = R.randrange(n)
    road = "Autobahn" if n >= 3 or R.random() < 0.7 else "Autostrasse"
    a = "Nach links ausweichen" if i == 0 else "Nach rechts ausweichen"
    w = pick3(R, ["Nach links ausweichen", "Nach rechts ausweichen", "In der Mitte stehen bleiben", "Auf den Pannenstreifen fahren und dort aussteigen",
                  "Erst ausweichen, wenn Blaulicht zu sehen ist"], a)
    return item("Auf einer %s mit %d Fahrstreifen in deiner Richtung stockt der Verkehr. Du bist auf dem %s Fahrstreifen. Wie bildest du die Rettungsgasse?"
                % (road, n, LANE_NAMES[n][i]), a, w,
                "Die Rettungsgasse liegt zwischen dem ganz linken und dem Fahrstreifen daneben: Wer ganz links fährt, weicht nach links aus, alle anderen nach rechts.")


RIGHT = [("Das Fahrzeug vor dir hat links geblinkt und sich zum Linksabbiegen eingespurt.", True,
          "An Fahrzeugen, die sich zum Linksabbiegen eingespurt haben, darfst du rechts vorbeifahren."),
         ("Vor dir fährt ein Tram in der Strassenmitte.", True, "Trams werden rechts überholt."),
         ("Auf der Autobahn fährt links eine Kolonne langsam; du bleibst auf dem rechten Fahrstreifen und fährst etwas schneller.", True,
          "In Kolonnen darfst du rechts vorbeifahren, solange du auf deinem Fahrstreifen bleibst."),
         ("Auf der Autobahn fährt links ein Personenwagen mit 100 km/h; du willst rechts ausschwenken, vorbeifahren und wieder vor ihm einbiegen.", False,
          "Rechtsüberholen durch Ausschwenken und Wiedereinbiegen ist verboten."),
         ("Auf der Autobahn staut sich der Verkehr; du willst auf dem Pannenstreifen vorbeifahren.", False, "Der Pannenstreifen ist nicht zum Vorbeifahren da."),
         ("Auf der Hauptstrasse fährt ein Auto sehr weit links, rechts ist Platz.", False, "Rechts überholen ist verboten; nur in den genannten Ausnahmen darfst du rechts vorbeifahren.")]


def right_over(R, lv):
    sit, ok, why = R.choice(RIGHT)
    a = "Ja, hier ist es erlaubt" if ok else "Nein, hier ist es verboten"
    w = ["Nein, hier ist es verboten", "Ja, hier ist es erlaubt", "Ja, wenn ich hupe", "Nur mit Warnblinklicht"]
    return item("%s Darfst du rechts vorbeifahren?" % sit, a, [x for x in w if x != a], why)


AUTO = [("Du hast die Ausfahrt verpasst.", "Bis zur nächsten Ausfahrt weiterfahren"),
        ("Du fährst auf dem Einfahrtsstreifen.", "Geschwindigkeit anpassen und eine Lücke nützen, dem Verkehr auf der Autobahn den Vortritt lassen"),
        ("Du willst kurz telefonieren.", "Bis zum nächsten Rastplatz weiterfahren"),
        ("Der Verkehr vor dir kommt plötzlich zum Stehen.", "Warnblinklicht einschalten, um nachfolgenden Verkehr zu warnen"),
        ("Dein Auto hat eine Panne.", "Auf den Pannenstreifen fahren, Warnblinker einschalten und die Insassen hinter die Leitplanke bringen"),
        ("Am Radio wird ein Geisterfahrer gemeldet.", "Rechts fahren, nicht überholen und Abstand halten")]


def autobahn(R, lv):
    sit, a = R.choice(AUTO)
    w = pick3(R, [x[1] for x in AUTO] + ["Auf dem Pannenstreifen wenden", "Rückwärts zur Ausfahrt fahren"], a)
    return item("Du fährst auf der Autobahn. %s Was ist richtig?" % sit, a, w, "Richtig: %s." % a)


NO_OV = [("vor einer Kuppe, hinter der du die Strasse nicht sehen kannst", False, "Ohne ausreichende Sicht ist Überholen verboten."),
         ("auf einer langen geraden Strecke mit guter Sicht, ohne Gegenverkehr, mit Leitlinie in der Mitte", True, "Mit freier Sicht, ohne Gegenverkehr und an einer Leitlinie ist Überholen erlaubt."),
         ("kurz vor einem Fussgängerstreifen ohne Mittelinsel", False, "Unmittelbar vor Fussgängerstreifen ohne Schutzinsel ist Überholen verboten."),
         ("kurz vor einem Bahnübergang ohne Schranken", False, "Vor Bahnübergängen ohne Schranken ist Überholen verboten."),
         ("während dich selbst gerade jemand überholt", False, "Wer überholt wird, darf nicht zum Überholen ausschwenken."),
         ("an einer Stelle mit dem Signal „Überholen verboten“", False, "Das Signal verbietet das Überholen von Motorwagen."),
         ("in einer unübersichtlichen Kurve", False, "Ohne ausreichende Sicht ist Überholen verboten."),
         ("an einer Sicherheitslinie", False, "Eine Sicherheitslinie darfst du nicht überfahren."),
         ("auf der Autobahn auf dem linken Fahrstreifen bei freier Sicht", True, "Auf der Autobahn wird links überholt, wenn es sicher möglich ist.")]


def no_over(R, lv):
    sit, ok, why = R.choice(NO_OV)
    v = R.choice(["einem langsamen Lastwagen", "einem Traktor", "einem Wohnmobil", "einem Lieferwagen", "einem Personenwagen mit Wohnwagen"])
    a = "Ja, wenn es sicher möglich ist" if ok else "Nein, hier ist Überholen verboten"
    w = [x for x in ["Ja, wenn es sicher möglich ist", "Nein, hier ist Überholen verboten", "Ja, wenn ich vorher hupe", "Ja, mit Warnblinklicht"] if x != a]
    return item("Du fährst hinter %s und willst überholen, und zwar %s. Darfst du das?" % (v, sit), a, w, why)


def ov_calc(R, lv):
    v1 = R.choice([50, 60, 70])
    dv = R.choice([10, 15, 20])
    v2 = v1 + dv
    L = R.choice([12, 15, 18])
    rel = 20 + L + 20 + 4
    t = rel / (dv / 3.6)
    d = round(t) * v2 / 3.6
    if R.random() < 0.5:
        a = "Etwa %d Sekunden" % round(t)
        w = ["Etwa %d Sekunden" % x for x in sorted({max(1, round(t / 2)), round(t * 2), round(t) + 4, max(1, round(t) - 3)}) if x != round(t)]
        R.shuffle(w)
        return item("Du überholst ausserorts einen %d m langen Lastwagen, der %d km/h fährt. Du fährst %d km/h. Mit Sicherheitsabständen und deinem Auto musst du "
                    "relativ zum Lastwagen etwa %d m gutmachen. Wie lange dauert das Überholen ungefähr?" % (L, v1, v2, rel), a, w[:3],
                    "Differenz %d km/h = %s m/s. %d m ÷ %s m/s ≈ %d Sekunden." % (dv, num(dv / 3.6), rel, num(dv / 3.6), round(t)))
    a = "Etwa %d Meter" % (round(d / 10) * 10)
    cands = {round(d / 20) * 10, round(d * 2 / 10) * 10, rel, round(d / 10) * 10 + 150}
    w = ["Etwa %d Meter" % x for x in sorted(cands) if x != round(d / 10) * 10]
    R.shuffle(w)
    return item("Du überholst ausserorts mit %d km/h einen Lastwagen, der %d km/h fährt. Das Überholen dauert etwa %d Sekunden. Welche Strecke legst du dabei ungefähr zurück?"
                % (v2, v1, round(t)), a, w[:3],
                "%d km/h = %s m/s; × %d s ≈ %d m. So viel freie Strecke brauchst du, plus den Weg des Gegenverkehrs. Die Höchstgeschwindigkeit gilt auch beim Überholen."
                % (v2, num(v2 / 3.6), round(t), round(d / 10) * 10))


ZIP = [("Der rechte Fahrstreifen endet in 800 m, du fährst rechts.", "Bis kurz vor die Verengung weiterfahren und dort abwechselnd einfädeln"),
       ("Der linke Fahrstreifen endet direkt vor dir an der Baustelle.", "Unmittelbar vor der Verengung abwechselnd in den freien Fahrstreifen einfädeln"),
       ("Du fährst auf dem durchgehenden Fahrstreifen, neben dir endet ein Fahrstreifen.", "Einem Fahrzeug aus dem endenden Fahrstreifen das Einfädeln ermöglichen"),
       ("Vor einer Baustelle stauen sich die Autos auf dem durchgehenden Fahrstreifen, der endende ist frei.", "Den endenden Fahrstreifen bis zur Verengung nützen und dort einfädeln")]


def zipper(R, lv):
    sit, a = R.choice(ZIP)
    w = pick3(R, [x[1] for x in ZIP] + ["Schon 1 km vorher wechseln und den anderen Fahrstreifen blockieren", "Auf dem Pannenstreifen an der Verengung vorbeifahren"], a)
    return item("%s Wie verhältst du dich richtig?" % sit, a, w,
                "Reissverschlussprinzip: Beide Fahrstreifen werden bis zur Verengung genutzt, dort fädeln die Fahrzeuge abwechselnd ein.")


# ================================================================ Halten, Parkieren und Wenden
HP_QA = [
    ("Was ist der Unterschied zwischen Halten und Parkieren?", "Halten ist kurz, zum Beispiel zum Ein- und Aussteigen; wer länger bleibt oder das Fahrzeug verlässt, parkiert",
     ["Es gibt keinen Unterschied", "Halten ist nur nachts erlaubt", "Parkieren ist nur mit laufendem Motor erlaubt"],
     "Halten ist ein freiwilliger, kurzer Halt zum Ein- und Aussteigen oder Güterumschlag. Längeres Abstellen ist Parkieren."),
    ("Wo ist das Halten verboten?", "Auf Fussgängerstreifen und, ohne Markierung, weniger als 5 Meter davor", ["Auf jedem Parkfeld", "Vor jedem Haus", "Auf breiten Strassen ohne Signale"],
     "Auf Fussgängerstreifen und, wo keine Markierung anderes zeigt, weniger als 5 Meter davor darfst du nicht halten."),
    ("Wo ist das Halten verboten?", "Auf Bahnübergängen", ["Vor Bäckereien", "Neben Grünflächen", "Auf markierten Parkfeldern"],
     "Auf Bahnübergängen, in unübersichtlichen Kurven, auf Kuppen und an engen Stellen ist das Halten verboten."),
    ("Darfst du auf dem Trottoir parkieren?", "Nur wo es durch Signale oder Markierungen erlaubt ist", ["Überall, wenn genug Platz bleibt", "Nachts überall", "Wenn du nur kurz weg bist"],
     "Parkieren auf dem Trottoir ist nur erlaubt, wo Signale oder Markierungen es ausdrücklich gestatten."),
    ("Wie stellst du die Parkscheibe in der blauen Zone ein, wenn du um 10.10 Uhr ankommst?", "Auf 10.30 Uhr", ["Auf 10.00 Uhr", "Auf 10.10 Uhr", "Auf 11.00 Uhr"],
     "Die Parkscheibe wird auf den nächsten Strich nach der Ankunft gestellt."),
    ("Darfst du vor einer Garageneinfahrt parkieren?", "Nein", ["Ja, bis eine Stunde", "Ja, wenn du die Telefonnummer hinterlegst", "Ja, nachts"],
     "Vor Garagen- und Hofeinfahrten darfst du nicht parkieren."),
    ("Wie öffnest du als Fahrer die Tür, um Velofahrer zu sehen?", "Mit der rechten Hand, dabei schaust du nach hinten",
     ["Mit der linken Hand und schnell", "Erst öffnen, dann schauen", "Mit dem Fuss"],
     "Wer die Tür mit der rechten Hand öffnet, dreht sich automatisch und sieht nachfolgende Velofahrer."),
    ("Was tust du beim Parkieren an einem starken Gefälle?", "Handbremse anziehen, einen Gang einlegen und die Räder zum Trottoir einschlagen",
     ["Nur den Motor abstellen", "Den Leerlauf einlegen", "Die Räder zur Strassenmitte einschlagen"],
     "Am Gefälle sicherst du das Fahrzeug doppelt: Handbremse und Gang, dazu die Räder zum Randstein einschlagen."),
    ("Darfst du den Motor im Stand unnötig laufen lassen?", "Nein, das ist verboten", ["Ja, zum Aufwärmen", "Ja, im Winter immer", "Ja, bis 15 Minuten"],
     "Unnötiges Laufenlassen des Motors im Stand ist verboten. Bei Wartezeiten, zum Beispiel an Bahnschranken, stellst du ihn ab."),
    ("Wo darfst du nicht wenden?", "Auf der Autobahn und wo du den Verkehr gefährdest oder behinderst", ["Auf breiten Strassen ohne Verkehr", "In Sackgassen", "Auf Parkplätzen"],
     "Wenden ist auf Autobahnen verboten und überall dort, wo andere gefährdet oder behindert werden."),
]
HP_TF = [
    "auf Fussgängerstreifen und, ohne Markierung, weniger als [5|15|1|50] Meter davor ist das Halten verboten",
    "die Parkscheibe stellst du auf den [nächsten Strich nach der Ankunft|genauen Ankunftszeitpunkt|vollen Stundenstrich davor|Zeitpunkt der Abfahrt]",
    "in der blauen Zone darfst du werktags tagsüber [eine Stunde|zwei Stunden|drei Stunden|zwanzig Minuten] parkieren",
    "auf Bahnübergängen ist das Halten [verboten|bis drei Minuten erlaubt|nachts erlaubt|mit Warnblinker erlaubt]",
    "vor Garageneinfahrten ist das Parkieren [verboten|erlaubt|bis 15 Minuten erlaubt|nur nachts erlaubt]",
    "auf dem Trottoir darfst du nur parkieren, wenn [Signale oder Markierungen es erlauben|genug Platz ist|du in der Nähe bleibst|es dunkel ist]",
    "die Fahrertür öffnest du am besten mit der [rechten|linken|nassen|kalten] Hand",
    "unnötiges Laufenlassen des Motors im Stand ist [verboten|erlaubt|nur im Winter erlaubt|bis zehn Minuten erlaubt]",
    "eine gelbe Zickzacklinie bedeutet [Halteverbot|Parkieren erlaubt|Fussgängerstreifen|blaue Zone]",
    ("am Gefälle sicherst du das Fahrzeug mit Handbremse und eingelegtem Gang", "am Gefälle genügt es, den Leerlauf einzulegen"),
    ("auf der Autobahn ist Wenden verboten", "auf der Autobahn darfst du auf dem Pannenstreifen wenden"),
]

SPOTS = [("direkt vor einer Garageneinfahrt", False, "Vor Garagen- und Hofeinfahrten ist das Parkieren verboten."),
         ("auf einem Trottoir ohne Signal oder Markierung", False, "Auf dem Trottoir darfst du nur parkieren, wo Signale oder Markierungen es erlauben."),
         ("in einem weiss markierten Parkfeld ohne weitere Angaben", True, "In weiss markierten Feldern ist Parkieren erlaubt; beachte Parkuhren und Zusatztafeln."),
         ("in einem blau markierten Feld mit richtig eingestellter Parkscheibe", True, "In der blauen Zone darfst du mit Parkscheibe parkieren."),
         ("in einem gelben Feld mit der Aufschrift „Taxi“", False, "Gelb markierte Felder sind für die angegebenen Berechtigten reserviert."),
         ("an einer gelben unterbrochenen Linie am Fahrbahnrand", False, "Eine gelbe unterbrochene Linie bedeutet Parkverbot."),
         ("an einer gelben Zickzacklinie", False, "Bei einer gelben Zickzacklinie ist das Halten verboten."),
         ("auf dem Pannenstreifen der Autobahn", False, "Auf der Autobahn ist Halten und Parkieren ausser bei Pannen verboten."),
         ("an einer Strasse ohne Markierungen und Signale, wo genug Platz bleibt", True, "Wo nichts verbietet und der Verkehr nicht behindert wird, darfst du parkieren.")]


def park_where(R, lv):
    sp, ok, why = R.choice(SPOTS)
    dur = R.choice(["eine Stunde", "zwei Stunden", "über Nacht", "eine halbe Stunde"])
    if "blau" in sp and dur in ("zwei Stunden", "über Nacht"):
        return None
    a = "Ja" if ok else "Nein"
    w = ["Nein" if ok else "Ja", "Nur mit Warnblinklicht", "Nur mit eingeschaltetem Parklicht"]
    return item("Du willst %s %s parkieren. Ist das erlaubt?" % (dur, sp), a, w, why)


STOPS = [("auf einem Fussgängerstreifen", False), ("3 Meter vor einem Fussgängerstreifen ohne Markierung", False), ("auf einem Bahnübergang", False),
         ("in einer unübersichtlichen Kurve", False), ("auf einer Kuppe", False), ("auf dem Pannenstreifen der Autobahn ohne Panne", False),
         ("am Fahrbahnrand einer ruhigen Quartierstrasse ohne Signale", True), ("an einer gelben Zickzacklinie", False),
         ("an einer gelben unterbrochenen Linie am Fahrbahnrand", True), ("an einer gelben durchgezogenen Linie am Fahrbahnrand", False),
         ("bei einem Signal „Parkieren verboten“", True), ("bei einem Signal „Halten verboten“", False)]


def stop_where(R, lv):
    sp, ok = R.choice(STOPS)
    why = R.choice(["um jemanden aussteigen zu lassen", "um ein Kind einsteigen zu lassen", "um eine schwere Tasche auszuladen"])
    a = "Ja" if ok else "Nein"
    w = ["Nein" if ok else "Ja", "Nur mit Warnblinklicht", "Nur, wenn ich im Auto sitzen bleibe"]
    return item("Darfst du kurz %s halten, %s?" % (sp, why), a, w,
                "Halten ist verboten auf und, ohne Markierung, weniger als 5 m vor Fussgängerstreifen, auf Bahnübergängen, in unübersichtlichen Kurven, auf Kuppen, "
                "an gelben Zickzacklinien und durchgezogenen gelben Randlinien, bei „Halten verboten“ und auf der Autobahn. Bei „Parkieren verboten“ und gelber unterbrochener "
                "Linie ist kurzes Halten zum Ein- und Aussteigen erlaubt.")


UNITS = [
    U("vortritt-verzweigungen-und-bahnuebergaenge", 1, "Vortritt: Rechtsvortritt, Tram, Bergstrassen und Bahnübergänge", "Vortritt und Bahnübergänge",
      "Theorieprüfung Kategorie B (Schweiz): Vortritt – Rechtsvortritt, Linksabbiegen, Velos beim Rechtsabbiegen, Einfahren aus Garagen, Tram, Postauto, Bergstrassen und Bahnübergänge. 1000 Übungsfragen.",
      "Ohne Signale gilt der Rechtsvortritt", "Rechtsvortritt, Abbiegen, Einfahren aus Garagen und Feldwegen, Tram und Bus, Bergstrassen, Blaulicht und Bahnübergänge.",
      "Vortrittsregeln an Verzweigungen, beim Abbiegen, gegenüber Schienenfahrzeugen, auf Bergstrassen und an Bahnübergängen",
      ["Ohne Signale und Markierungen gilt der <b>Rechtsvortritt</b>. Wer aus Garagen, Feldwegen, Parkplätzen oder über ein Trottoir kommt, hat <b>keinen</b> Vortritt.",
       "<b>Linksabbieger</b> lassen den Gegenverkehr durch. <b>Trams</b> haben in der Regel Vortritt und werden rechts überholt.",
       "Auf schmalen <b>Bergstrassen</b> hat das bergwärts fahrende Fahrzeug Vortritt, auf Bergpoststrassen das <b>Postauto</b>."],
      [("Verzweigung ohne Signale: Ein Personenwagen kommt von rechts, ein Lastwagen von links. Wer fährt zuerst?",
        ["Für dich kommt der Personenwagen von rechts: Er darf vor dir", "Für den Lastwagen kommst du von rechts: Du darfst vor ihm"], "Erst der Personenwagen, dann du, dann der Lastwagen")],
      ["Aus einer Garagenausfahrt kommend auf den Rechtsvortritt bestehen.", "Beim Rechtsabbiegen den Schulterblick nach Velofahrern vergessen.",
       "An einem Tram ohne Schutzinsel weiterfahren, während Fahrgäste aussteigen."],
      [("Hat das Tram auch Vortritt, wenn es von links kommt?", "In der Regel ja. Schienenfahrzeuge haben Vortritt, solange Signale nichts anderes anordnen."),
       ("Wer weicht auf einer schmalen Bergstrasse aus?", "Das talwärts fahrende Fahrzeug. Das bergwärts fahrende hat Vortritt, auf Bergpoststrassen das Postauto.")],
      dict(qa=VT_QA, tf=VT_TF, topic="den Vortritt"),
      [(22, ctx(crossing, GEN)), (14, ctx(turn_left, GEN)), (12, ctx(enter, GEN)), (14, ctx(tram_bus, GEN)), (12, ctx(mountain, GEN)), (10, ctx(rail, GEN))]),
    U("geschwindigkeit-abstand-und-anhalteweg", 2, "Geschwindigkeit, Abstand und Anhalteweg berechnen", "Geschwindigkeit und Anhalteweg",
      "Theorieprüfung Kategorie B (Schweiz): Höchstgeschwindigkeiten 50, 80, 100, 120 km/h, Reaktionsweg, Bremsweg und Anhalteweg mit Faustregeln, Zwei-Sekunden-Regel. 1000 Übungsfragen.",
      "Anhalteweg = Reaktionsweg + Bremsweg", "Faustregeln für Reaktionsweg, Bremsweg und Notbremsung, km/h in m/s, Zwei-Sekunden-Abstand und die allgemeinen Höchstgeschwindigkeiten.",
      "Allgemeine Höchstgeschwindigkeiten, Abstand und Anhalteweg",
      ["<b>Reaktionsweg</b> = (km/h ÷ 10) × 3. <b>Bremsweg</b> = (km/h ÷ 10)². Bei einer <b>Notbremsung</b> halbierst du den Bremsweg.",
       "<b>Anhalteweg</b> = Reaktionsweg + Bremsweg. Doppelte Geschwindigkeit heisst <b>vierfacher</b> Bremsweg.",
       "Abstand: mindestens <b>zwei Sekunden</b>. Allgemeine Höchstgeschwindigkeiten: 50 innerorts, 80 ausserorts, 100 Autostrasse, 120 Autobahn."],
      [("Wie lang ist der Anhalteweg bei 80 km/h (normale Bremsung)?", ["Reaktionsweg: 8 × 3 = 24 m", "Bremsweg: 8 × 8 = 64 m", "24 + 64 = 88 m"], "88 Meter")],
      ["Beim Bremsweg mit 3 statt mit (km/h ÷ 10) multiplizieren.", "Glauben, doppelte Geschwindigkeit bedeute doppelten Bremsweg.", "Den Reaktionsweg beim Anhalteweg vergessen."],
      [("Warum halbiert man den Bremsweg bei einer Notbremsung?", "Weil man voll bremst. Die Faustregel für den normalen Bremsweg geht von mässigem Bremsen aus."),
       ("Wie messe ich zwei Sekunden Abstand?", "Wenn das Fahrzeug vor dir an einem Pfosten vorbeifährt, zählst du „einundzwanzig, zweiundzwanzig“. Erst danach solltest du den Pfosten erreichen.")],
      dict(qa=GS_QA, tf=GS_TF, topic="die Geschwindigkeit und den Anhalteweg"),
      [(34, ctx(calc, GEN)), (10, ctx(compare, GEN)), (10, ctx(mps, GEN)), (10, ctx(speed_sit, GEN)), (12, ctx(gap, GEN))]),
    U("ueberholen-einspuren-und-autobahn", 3, "Überholen, Rettungsgasse, Reissverschluss und Autobahn", "Überholen und Autobahn",
      "Theorieprüfung Kategorie B (Schweiz): Überholen, Rechtsvorbeifahren in Kolonnen, Rechtsüberholverbot, Rettungsgasse, Reissverschluss, Pannenstreifen und Verhalten auf der Autobahn. 1000 Fragen.",
      "Links überholen, rechts nur vorbeifahren", "Wann Überholen erlaubt ist, Rechtsvorbeifahren in Kolonnen, Rettungsgasse und Reissverschluss, Einfahren, Panne und verpasste Ausfahrt.",
      "Überholen, Benützung der Fahrstreifen, Rettungsgasse und Regeln für Autobahnen",
      ["Überholt wird <b>links</b>. Rechts vorbeifahren darfst du an eingespurten Linksabbiegern, an Trams und in <b>Kolonnen</b> auf der Autobahn, ohne den Fahrstreifen zu wechseln.",
       "<b>Rechtsüberholen</b> durch Ausschwenken und Wiedereinbiegen ist verboten.",
       "<b>Rettungsgasse</b> schon bei stockendem Verkehr: ganz links nach links, alle anderen nach rechts. Bei Verengungen gilt das <b>Reissverschlussprinzip</b>."],
      [("Drei Fahrstreifen, du bist auf dem mittleren. Wohin weichst du aus?", ["Nur der ganz linke Fahrstreifen weicht nach links aus"], "Nach rechts")],
      ["Auf der Autobahn rechts ausschwenken und vor dem anderen wieder einbiegen.", "Beim Reissverschluss viel zu früh den Fahrstreifen wechseln.",
       "Erst beim Wechselklanghorn eine Rettungsgasse bilden."],
      [("Was ist der Unterschied zwischen Rechtsüberholen und Rechtsvorbeifahren?", "Beim Rechtsvorbeifahren bleibst du in einer Kolonne auf deinem Fahrstreifen. Beim Rechtsüberholen schwenkst du aus und biegst vor dem anderen wieder ein – das ist verboten."),
       ("Wann bilde ich die Rettungsgasse?", "Sobald der Verkehr auf Autobahnen oder Autostrassen stockt, nicht erst, wenn ein Einsatzfahrzeug zu hören ist.")],
      dict(qa=UB_QA, tf=UB_TF, topic="das Überholen und die Autobahn"),
      [(18, ctx(gasse, GEN)), (16, ctx(right_over, GEN)), (14, ctx(autobahn, GEN)), (16, ctx(no_over, GEN)), (12, ctx(ov_calc, GEN)), (10, ctx(zipper, GEN))]),
    U("halten-parkieren-und-wenden", 4, "Halten, Parkieren und Wenden: Verbote, blaue Zone und Parkscheibe", "Halten und Parkieren",
      "Theorieprüfung Kategorie B (Schweiz): Halten und Parkieren – Fussgängerstreifen, Bahnübergang, Trottoir, gelbe Markierungen, blaue Zone und Parkscheibe, Parkieren am Gefälle, Wenden. 1000 Fragen.",
      "Halten ist kurz, Parkieren ist länger", "Wo Halten und Parkieren verboten ist, gelbe Linien, blaue Zone und Parkscheibe, Sichern am Gefälle, Türe öffnen und Wenden.",
      "Halten, Parkieren und Wenden nach der Verkehrsregelnverordnung, blaue Zone und Parkscheibe",
      ["<b>Halten</b> ist kurz, zum Ein- und Aussteigen oder Güterumschlag. Wer länger bleibt oder weggeht, <b>parkiert</b>.",
       "<b>Kein Halten</b> auf Fussgängerstreifen und, ohne Markierung, weniger als 5 m davor, auf Bahnübergängen, in unübersichtlichen Kurven und an gelben Zickzacklinien.",
       "Die <b>Parkscheibe</b> stellst du auf den nächsten Strich nach deiner Ankunft."],
      [("Ankunft in der blauen Zone um 14.35 Uhr. Bis wann darfst du parkieren?", ["Parkscheibe auf 15.00 Uhr stellen", "15.00 Uhr + 1 Stunde"], "Bis 16.00 Uhr")],
      ["Die Parkscheibe auf die genaue Ankunftszeit stellen.", "Bei „Halten verboten“ kurz jemanden aussteigen lassen.", "Die Fahrertür öffnen, ohne nach Velofahrern zu schauen."],
      [("Darf ich auf dem Trottoir parkieren?", "Nur wo Signale oder Markierungen es ausdrücklich erlauben."),
       ("Was bedeuten gelbe Linien am Fahrbahnrand?", "Eine durchgezogene gelbe Linie bedeutet Halteverbot, eine unterbrochene gelbe Linie Parkverbot.")],
      dict(qa=HP_QA, tf=HP_TF, topic="das Halten und Parkieren"),
      [(24, blue_zone), (18, ctx(park_where, GEN)), (16, ctx(stop_where, GEN))]),
]
