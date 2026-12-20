# -*- coding: utf-8 -*-
"""Führerschein-Theorie Klasse B, Teil 2: Vorfahrt, Geschwindigkeit und Anhalteweg, Überholen und Autobahn, Halten und Parken (drv.py de verkehrsregeln)."""
import drv
import de_drv_signs as S
from sci_common import item
from de_drv_d1 import ctx, pick3, GEN, TAGE


def U(*a, **k):
    return drv.U("de", *a, **k)


def num(x):
    """deutsche Zahl: 22,5 / 45"""
    x = round(x, 1)
    return ("%d" % x) if x == int(x) else ("%.1f" % x).replace(".", ",")


def opts_m(R, a, cand, unit="Meter"):
    w = [c for c in dict.fromkeys(round(c, 1) for c in cand) if c > 0 and abs(c - a) > 0.4]
    R.shuffle(w)
    if len(w) < 3:
        return None
    return "%s %s" % (num(a), unit), ["%s %s" % (num(c), unit) for c in w[:3]]


VEH = ["ein Pkw", "ein Lkw", "ein Motorrad", "ein Lieferwagen", "ein Linienbus", "ein Taxi", "ein Wohnmobil"]


# ================================================================ Vorfahrt, Kreuzungen und Bahnübergänge
VF_QA = [
    ("Wer hat an einer Kreuzung ohne Verkehrszeichen und ohne Ampel Vorfahrt?", "Wer von rechts kommt", ["Wer von links kommt", "Das größere Fahrzeug", "Wer zuerst hupt"],
     "Ohne Zeichen und Ampel gilt rechts vor links."),
    ("Du kommst aus einem Feldweg auf eine Straße. Wer hat Vorfahrt?", "Der Verkehr auf der Straße", ["Du, wenn du von rechts kommst", "Wer schneller ist", "Niemand"],
     "Fahrzeuge aus Feld- und Waldwegen haben keine Vorfahrt, auch wenn sie von rechts kommen."),
    ("Du fährst aus einer Grundstücksausfahrt auf die Straße. Was gilt?", "Du musst dich so verhalten, dass niemand gefährdet wird, und allen den Vorrang lassen",
     ["Du hast Vorfahrt, wenn du von rechts kommst", "Nur Fußgänger musst du durchlassen", "Du darfst zügig einfahren, wenn du blinkst"],
     "Beim Einfahren aus Grundstücken, über abgesenkte Bordsteine oder aus verkehrsberuhigten Bereichen musst du jede Gefährdung ausschließen (§ 10 StVO)."),
    ("Zwei Fahrzeuge kommen sich an einer Kreuzung entgegen und wollen beide links abbiegen. Wie biegen sie in der Regel ab?", "Voreinander (vor dem anderen Fahrzeug vorbei)",
     ["Hintereinander um den anderen herum", "Wer zuerst blinkt, darf zuerst", "Beide warten auf Grün"],
     "Einander entgegenkommende Linksabbieger biegen voreinander ab, wenn die Verkehrslage oder Markierungen nichts anderes verlangen."),
    ("Du willst links abbiegen. Ein Fahrzeug kommt dir entgegen und fährt geradeaus. Wer darf zuerst?", "Das entgegenkommende Fahrzeug", ["Du, weil du blinkst", "Wer von rechts kommt", "Das kleinere Fahrzeug"],
     "Linksabbieger müssen entgegenkommende Fahrzeuge durchfahren lassen."),
    ("Du biegst rechts ab. Ein Radfahrer fährt neben dir auf dem Radweg geradeaus. Was gilt?", "Der Radfahrer hat Vorrang, du musst ihn durchfahren lassen",
     ["Du hast Vorrang, weil du größer bist", "Der Radfahrer muss für dich bremsen", "Wer zuerst blinkt, darf zuerst"],
     "Wer abbiegt, muss Radfahrer auf Radwegen in gleicher Richtung durchfahren lassen. Besonders wichtig: Schulterblick."),
    ("Du biegst in eine Straße ab. Fußgänger überqueren diese Straße. Was tust du?", "Warten, bis sie die Straße überquert haben",
     ["Hupen und abbiegen", "Zwischen ihnen hindurchfahren", "Nur warten, wenn sie auf einem Zebrastreifen sind"],
     "Beim Abbiegen musst du auf Fußgänger besondere Rücksicht nehmen und sie, wenn nötig, über die Straße lassen."),
    ("Ein Einsatzfahrzeug kommt mit Blaulicht und Martinshorn. Was ist richtig?", "Sofort freie Bahn schaffen", ["Weiterfahren wie bisher", "Hinterherfahren, um schneller durchzukommen", "Mitten auf der Fahrbahn stehen bleiben"],
     "Blaues Blinklicht zusammen mit Einsatzhorn ordnet an: Alle anderen müssen sofort freie Bahn schaffen."),
    ("Du wartest vor einem Bahnübergang. Das rote Blinklicht leuchtet. Was gilt?", "Vor dem Andreaskreuz warten", ["Schnell über die Gleise fahren", "Langsam über die Gleise rollen", "Hupen und fahren"],
     "Rotes Blinklicht oder sich senkende Schranken: Schienenfahrzeuge haben Vorrang, du wartest vor dem Andreaskreuz."),
    ("Ab wo darfst du vor einem Bahnübergang andere Kraftfahrzeuge nicht mehr überholen?", "Ab dem Gefahrzeichen beziehungsweise der dreistreifigen Bake bis über den Bahnübergang",
     ["Erst ab dem Andreaskreuz", "Überholen ist dort immer erlaubt", "Nur auf den Gleisen selbst"],
     "Vor Bahnübergängen ist das Überholen von Kraftfahrzeugen ab den Zeichen 151 oder 156 bis einschließlich des Kreuzungsbereichs verboten."),
    ("Ein Bus steht mit Warnblinklicht an einer Haltestelle. Wie fährst du vorbei?", "Nur mit Schrittgeschwindigkeit und mit ausreichendem Abstand",
     ["Mit 30 km/h", "Mit unveränderter Geschwindigkeit", "Gar nicht, du musst immer warten"],
     "An einem haltenden Bus mit Warnblinklicht darfst du nur mit Schrittgeschwindigkeit vorbeifahren, das gilt auch für den Gegenverkehr."),
    ("Ein Linienbus nähert sich mit Warnblinklicht einer Haltestelle. Darfst du ihn überholen?", "Nein", ["Ja, mit 30 km/h", "Ja, wenn du hupst", "Ja, rechts"],
     "Busse, die sich mit Warnblinklicht einer Haltestelle nähern, dürfen nicht überholt werden."),
    ("Eine Straßenbahn hält an einer Haltestelle ohne Insel, Fahrgäste steigen aus. Was gilt?", "Rechts nur mit Schrittgeschwindigkeit vorbeifahren und Fahrgäste nicht gefährden, wenn nötig warten",
     ["Links überholen", "Mit unveränderter Geschwindigkeit vorbeifahren", "Hupen, damit die Fahrgäste stehen bleiben"],
     "An haltenden Straßenbahnen darfst du rechts nur mit Schrittgeschwindigkeit vorbeifahren; wenn nötig musst du warten."),
    ("Was bedeutet das Zusatzzeichen mit einer dicken abknickenden Linie unter dem Zeichen „Vorfahrtstraße“?", "Die Vorfahrtstraße knickt ab (abknickende Vorfahrt)",
     ["Die Straße endet", "Rechts abbiegen ist verboten", "Es folgt eine Baustelle"],
     "Die dicke Linie zeigt den Verlauf der Vorfahrtstraße. Wer ihr folgt, blinkt."),
]
VF_TF = [
    "ohne Verkehrszeichen und Ampel gilt [rechts vor links|links vor rechts|groß vor klein|schnell vor langsam]",
    "wer aus einem Feldweg kommt, hat [keine Vorfahrt|immer Vorfahrt|nur von rechts Vorfahrt|nur nachts Vorfahrt]",
    "Linksabbieger müssen den [Gegenverkehr|nachfolgenden Verkehr|parkenden Verkehr|Verkehr von links nie] durchfahren lassen",
    "entgegenkommende Linksabbieger biegen in der Regel [voreinander|hintereinander|nacheinander mit Hupen|gar nicht] ab",
    "beim Rechtsabbiegen haben Radfahrer auf dem Radweg in gleicher Richtung [Vorrang|keinen Vorrang|nur nachts Vorrang|nur bei Grün Vorrang]",
    "bei Blaulicht mit Martinshorn musst du [sofort freie Bahn schaffen|weiterfahren|stehen bleiben, wo du bist|hinterherfahren]",
    "am haltenden Bus mit Warnblinklicht fährst du mit [Schrittgeschwindigkeit|30 km/h|50 km/h|Tempo 20] vorbei",
    "auch der [Gegenverkehr|nachfolgende Lkw nie|Radfahrer nie|Fußgänger] muss am haltenden Bus mit Warnblinklicht Schrittgeschwindigkeit fahren",
    "am Bahnübergang haben [Schienenfahrzeuge|Pkw|Radfahrer|Fußgänger nie] Vorrang",
    "bei rotem Blinklicht am Bahnübergang wartest du [vor dem Andreaskreuz|auf den Gleisen|hinter den Schranken|nach dem Übergang]",
    "wer der abknickenden Vorfahrt folgt, muss [blinken|hupen|anhalten|wenden]",
    "Fahrzeuge aus einem verkehrsberuhigten Bereich müssen beim Einfahren [jede Gefährdung ausschließen|Vorfahrt haben|hupen|nicht blinken]",
    ("Fußgänger, die die Straße überqueren, in die du abbiegst, lässt du gehen", "beim Abbiegen haben Fußgänger keinen Vorrang"),
    ("an Straßenbahnhaltestellen ohne Insel musst du, wenn nötig, warten", "an haltenden Straßenbahnen darfst du immer zügig vorbeifahren"),
]

DIRS = ["von rechts", "von links", "von vorn (Gegenverkehr)"]


def crossing(R, lv):
    """Kreuzung ohne Zeichen oder mit Zeichen: wer darf zuerst?"""
    sign = R.choice(["keine Zeichen", "für dich „Vorfahrt gewähren!“", "für dich eine Vorfahrtstraße", "für dich ein Stoppschild", "eine Tempo-30-Zone ohne Zeichen"])
    other = R.choice(DIRS[:2])
    v = R.choice(VEH)
    if sign in ("keine Zeichen", "eine Tempo-30-Zone ohne Zeichen"):
        first = other == "von rechts"
    elif sign == "für dich eine Vorfahrtstraße":
        first = False
    else:
        first = True
    a = "%s fährt zuerst" % v.capitalize() if first else "Ich fahre zuerst"
    if not first and sign == "für dich eine Vorfahrtstraße":
        why = "Auf der Vorfahrtstraße hast du Vorfahrt."
    elif not first:
        why = "Rechts vor links: Das Fahrzeug von links muss dich durchlassen."
    elif sign.startswith("für dich"):
        why = "Mit „Vorfahrt gewähren!“ oder Stopp musst du warten."
    else:
        why = "Rechts vor links: Das Fahrzeug von rechts darf zuerst."
    w = [x for x in ["%s fährt zuerst" % v.capitalize(), "Ich fahre zuerst", "Wer zuerst blinkt, fährt zuerst", "Das größere Fahrzeug fährt zuerst"] if x != a]
    return item("Du fährst geradeaus über eine Kreuzung. Dort gibt es %s. %s kommt %s und will ebenfalls geradeaus fahren. Wer darf zuerst?" % (sign, v.capitalize(), other),
                a, w, why)


def turn_left(R, lv):
    who = R.choice([("ein Pkw", "geradeaus"), ("ein Radfahrer", "geradeaus"), ("ein Lkw", "nach rechts abbiegen"), ("ein Motorrad", "geradeaus"),
                    ("ein Pkw", "ebenfalls nach links abbiegen"), ("eine Straßenbahn", "geradeaus")])
    v, plan = who
    if plan.startswith("ebenfalls"):
        a = "Wir biegen voreinander ab"
        why = "Entgegenkommende Linksabbieger biegen voreinander ab, wenn nichts anderes geregelt ist."
    else:
        a = "%s darf zuerst" % v.capitalize()
        why = "Wer links abbiegt, muss entgegenkommende Fahrzeuge durchfahren lassen."
    w = pick3(R, ["%s darf zuerst" % v.capitalize(), "Ich darf zuerst", "Wir biegen voreinander ab", "Wer zuerst hupt, darf zuerst"], a)
    return item("Du willst an einer Kreuzung mit grüner Ampel links abbiegen. Dir kommt %s entgegen, %s will %s. Was gilt?"
                % (v, "sie" if v.startswith("eine ") else "er" if v.startswith("ein ") else "es", plan), a, w, why)


def enter(R, lv):
    src = R.choice(["aus einer Grundstücksausfahrt", "aus einem Feldweg", "aus einem verkehrsberuhigten Bereich", "über einen abgesenkten Bordstein", "aus einem Parkplatz"])
    side = R.choice(["von links", "von rechts"])
    v = R.choice(VEH)
    a = "%s fährt zuerst" % v.capitalize()
    w = ["Ich fahre zuerst, weil ich von rechts komme", "Wer zuerst blinkt, fährt zuerst", "Wir fahren gleichzeitig"]
    return item("Du fährst %s auf die Straße. Auf der Straße kommt %s %s. Wer darf zuerst?" % (src, v, side), a, w,
                "Wer %s auf die Straße einfährt, muss jede Gefährdung anderer ausschließen und hat keine Vorfahrt, auch nicht von rechts." % src)


def tram_bus(R, lv):
    k = R.randrange(4)
    if k == 0:
        dirn = R.choice(["in deiner Fahrtrichtung", "auf der Gegenfahrbahn"])
        a = "Nur mit Schrittgeschwindigkeit vorbeifahren"
        w = ["Mit höchstens 30 km/h vorbeifahren", "Mit unveränderter Geschwindigkeit vorbeifahren", "Hupen und zügig vorbeifahren"]
        return item("Ein Linienbus hält %s an einer Haltestelle und hat das Warnblinklicht eingeschaltet. Wie fährst du vorbei?" % dirn, a, w,
                    "An haltenden Bussen mit Warnblinklicht fährt man nur mit Schrittgeschwindigkeit vorbei, auch im Gegenverkehr.")
    if k == 1:
        a = "Nein, ich bleibe dahinter"
        w = ["Ja, wenn ich zügig überhole", "Ja, rechts", "Ja, wenn ich hupe"]
        return item("Ein Schulbus fährt mit Warnblinklicht auf eine Haltestelle zu. Darfst du ihn überholen?", a, w,
                    "Busse, die sich mit eingeschaltetem Warnblinklicht einer Haltestelle nähern, dürfen nicht überholt werden.")
    if k == 2:
        ins = R.random() < 0.5
        a = "Rechts mit mäßiger Geschwindigkeit vorbeifahren" if ins else "Rechts nur mit Schrittgeschwindigkeit vorbeifahren, wenn nötig warten"
        w = pick3(R, ["Rechts mit mäßiger Geschwindigkeit vorbeifahren", "Rechts nur mit Schrittgeschwindigkeit vorbeifahren, wenn nötig warten",
                      "Links an der Straßenbahn vorbeifahren", "Mit unveränderter Geschwindigkeit vorbeifahren"], a)
        return item("Eine Straßenbahn hält an einer Haltestelle %s. Fahrgäste steigen ein und aus. Wie verhältst du dich?" % ("mit Haltestelleninsel" if ins else "ohne Haltestelleninsel"),
                    a, w, "Ohne Insel betreten Fahrgäste die Fahrbahn: nur Schrittgeschwindigkeit, wenn nötig warten. Mit Insel genügt mäßige Geschwindigkeit, aber Vorsicht.")
    a = "Die Straßenbahn vorbeifahren lassen"
    w = ["Vor der Straßenbahn abbiegen", "Hupen und abbiegen", "Auf den Gleisen stehen bleiben"]
    return item("Du willst links abbiegen. Neben dir fährt eine Straßenbahn in gleicher Richtung geradeaus. Was gilt?", a, w,
                "Linksabbieger müssen Schienenfahrzeuge in gleicher Richtung vorbeifahren lassen.")


def rail(R, lv):
    k = R.randrange(4)
    if k == 0:
        st = R.choice(["Das rote Blinklicht leuchtet", "Die Schranken senken sich", "Ein Bahnbediensteter winkt mit einer roten Fahne", "Ein Zug ist zu hören",
                       "Das gelbe Licht leuchtet, danach kommt Rot"])
        a = "Vor dem Andreaskreuz warten"
        w = ["Zügig über die Gleise fahren", "Langsam über die Gleise rollen", "Auf den Gleisen anhalten und schauen"]
        return item("Du kommst an einen Bahnübergang. %s. Was tust du?" % st, a, w,
                    "Wer ein Haltgebot am Bahnübergang sieht, wartet vor dem Andreaskreuz. Schienenfahrzeuge haben immer Vorrang.")
    if k == 1:
        inner = R.random() < 0.5
        d = 5 if inner else 50
        a = "Bis zu %d Meter" % d
        w = ["Bis zu %d Meter" % x for x in (5, 10, 15, 20, 30, 50, 100) if x != d]
        R.shuffle(w)
        return item("Du willst %s in der Nähe eines Andreaskreuzes parken. Wie weit vor und hinter dem Andreaskreuz ist das Parken verboten?" % ("innerorts" if inner else "außerorts"),
                    a, w[:3], "Vor und hinter Andreaskreuzen ist das Parken innerorts bis zu je 5 Meter, außerorts bis zu je 50 Meter verboten.")
    if k == 2:
        a = "Vor dem Bahnübergang warten, bis hinter den Gleisen Platz ist"
        w = ["Auf die Gleise fahren und dort warten", "Rückwärts auf die Gegenfahrbahn ausweichen", "Mit Warnblinker über die Gleise fahren und dahinter halten"]
        return item("Hinter dem Bahnübergang staut sich der Verkehr. Du stehst vor dem Andreaskreuz. Was tust du?", a, w,
                    "Fahre nur auf den Bahnübergang, wenn du ihn ohne Halten überqueren kannst.")
    a = "Sofort aussteigen, alle Insassen in Sicherheit bringen und den Notruf wählen"
    w = ["Im Auto sitzen bleiben und den Pannendienst rufen", "Hupen, damit der Zug bremst", "Das Fahrzeug abschließen und Hilfe holen"]
    return item("Dein Auto bleibt auf einem Bahnübergang liegen. Was ist zuerst richtig?", a, w,
                "Menschen gehen vor: Sofort raus, weg von den Gleisen und den Notruf 112 wählen, damit der Zugverkehr gestoppt werden kann.")


# ================================================================ Geschwindigkeit, Abstand und Anhalteweg
GS_QA = [
    ("Wie schnell darf ein Pkw innerhalb geschlossener Ortschaften höchstens fahren?", "50 km/h", ["30 km/h", "60 km/h", "70 km/h"], "Innerorts gilt für alle Kraftfahrzeuge höchstens 50 km/h."),
    ("Wie schnell darf ein Pkw außerorts auf einer Landstraße höchstens fahren?", "100 km/h", ["80 km/h", "120 km/h", "130 km/h"], "Außerorts gilt für Pkw höchstens 100 km/h, wenn kein Zeichen etwas anderes anzeigt."),
    ("Wie schnell darf ein Pkw mit Anhänger außerorts höchstens fahren?", "80 km/h", ["60 km/h", "100 km/h", "70 km/h"], "Pkw mit Anhänger dürfen außerorts und auf Autobahnen höchstens 80 km/h fahren (mit Tempo-100-Zulassung bis 100 km/h)."),
    ("Wie schnell darfst du fahren, wenn die Sicht durch Nebel unter 50 Meter beträgt?", "Höchstens 50 km/h", ["Höchstens 80 km/h", "Höchstens 30 km/h", "So schnell wie erlaubt"],
     "Bei Sichtweite unter 50 Meter durch Nebel, Schneefall oder Regen darfst du nicht schneller als 50 km/h fahren."),
    ("Wie schnell darfst du mit Schneeketten höchstens fahren?", "50 km/h", ["30 km/h", "70 km/h", "80 km/h"], "Mit Schneeketten gilt höchstens 50 km/h."),
    ("Wie berechnest du den Reaktionsweg in Metern als Faustformel?", "(Geschwindigkeit ÷ 10) × 3", ["(Geschwindigkeit ÷ 10) × (Geschwindigkeit ÷ 10)", "Geschwindigkeit ÷ 2", "Geschwindigkeit × 3"],
     "Reaktionsweg = (km/h ÷ 10) × 3. Bei 50 km/h sind das 15 Meter."),
    ("Wie berechnest du den normalen Bremsweg in Metern als Faustformel?", "(Geschwindigkeit ÷ 10) × (Geschwindigkeit ÷ 10)", ["(Geschwindigkeit ÷ 10) × 3", "Geschwindigkeit ÷ 2", "Geschwindigkeit × 10"],
     "Bremsweg = (km/h ÷ 10)². Bei einer Gefahrbremsung halbierst du das Ergebnis."),
    ("Wie berechnest du den Anhalteweg?", "Reaktionsweg plus Bremsweg", ["Bremsweg minus Reaktionsweg", "Nur der Bremsweg", "Reaktionsweg mal Bremsweg"],
     "Der Anhalteweg ist der Weg vom Erkennen der Gefahr bis zum Stillstand: Reaktionsweg plus Bremsweg."),
    ("Wie verändert sich der Bremsweg, wenn du doppelt so schnell fährst?", "Er wird viermal so lang", ["Er wird doppelt so lang", "Er bleibt gleich", "Er wird dreimal so lang"],
     "Der Bremsweg wächst mit dem Quadrat der Geschwindigkeit: doppelte Geschwindigkeit, vierfacher Bremsweg."),
    ("Welche Faustregel gilt außerorts für den Abstand zum Vorausfahrenden?", "Halber Tacho in Metern", ["Ganzer Tacho in Metern", "Ein Viertel Tacho in Metern", "Immer 10 Meter"],
     "Halber Tacho: Bei 100 km/h sind mindestens 50 Meter Abstand nötig. Gut ist auch die Zwei-Sekunden-Regel."),
    ("Was bedeutet „auf Sicht fahren“?", "Du musst innerhalb der Strecke anhalten können, die du überblicken kannst",
     ["Du fährst nur bei Tag", "Du fährst so schnell, wie das Schild erlaubt", "Du schaust nur auf das Fahrzeug vor dir"],
     "Du darfst nur so schnell fahren, dass du innerhalb der übersehbaren Strecke anhalten kannst."),
    ("Auf einer schmalen Straße kann Gegenverkehr kommen. Wie musst du dann fahren?", "So, dass du innerhalb der halben Sichtweite anhalten kannst",
     ["So, dass du innerhalb der doppelten Sichtweite anhalten kannst", "Mit Fernlicht so schnell wie erlaubt", "In der Straßenmitte"],
     "Wo Gegenverkehr gefährdet werden kann, musst du innerhalb der halben übersehbaren Strecke halten können."),
    ("Darfst du ohne triftigen Grund so langsam fahren, dass du den Verkehr behinderst?", "Nein", ["Ja, immer", "Ja, auf der Autobahn", "Ja, wenn du in der Probezeit bist"],
     "Ohne triftigen Grund darfst du nicht so langsam fahren, dass der Verkehrsfluss behindert wird."),
]
GS_TF = [
    "innerorts darf ein Pkw höchstens [50|60|70|30] km/h fahren",
    "außerorts darf ein Pkw ohne Anhänger höchstens [100|80|120|130] km/h fahren",
    "ein Pkw mit Anhänger darf außerorts in der Regel höchstens [80|100|60|120] km/h fahren",
    "bei Sichtweite unter 50 Meter darfst du höchstens [50|30|70|80] km/h fahren",
    "mit Schneeketten darfst du höchstens [50|30|70|80] km/h fahren",
    "der Reaktionsweg ist (Geschwindigkeit ÷ 10) mal [3|5|10|2]",
    "der normale Bremsweg ist (Geschwindigkeit ÷ 10) mal [(Geschwindigkeit ÷ 10)|3|2|10]",
    "bei einer Gefahrbremsung ist der Bremsweg etwa [halb so lang|doppelt so lang|gleich lang|viermal so lang] wie der normale Bremsweg",
    "bei doppelter Geschwindigkeit wird der Bremsweg [viermal|doppelt|dreimal|achtmal] so lang",
    "außerorts sollte der Abstand mindestens [halber Tacho|ein Viertel Tacho|ganzer Tacho|zehn Meter] in Metern betragen",
    "der Anhalteweg ist Reaktionsweg [plus|minus|mal|geteilt durch] Bremsweg",
    "Müdigkeit und Alkohol verlängern vor allem den [Reaktionsweg|Bremsweg ohne Reaktion|Tankinhalt|Abstand] zum Vorausfahrenden",
    ("auf Sicht fahren heißt: innerhalb der übersehbaren Strecke anhalten können", "auf Sicht fahren heißt: so schnell fahren, wie das Schild erlaubt"),
    ("die Höchstgeschwindigkeit darf man nur bei guten Bedingungen ausnutzen", "die Höchstgeschwindigkeit muss man immer erreichen"),
]

V = [30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160]


def reac(v):
    return v / 10 * 3


def brk(v, gef=False):
    return (v / 10) ** 2 / (2 if gef else 1)


def calc(R, lv):
    v = R.choice(V if lv > 0.3 else V[:8])
    k = R.randrange(6)
    if k == 0:
        a = reac(v)
        r = opts_m(R, a, [brk(v), a * 2, a / 2, a + 6, a - 3, v / 2])
        if not r:
            return None
        return item("Wie lang ist der Reaktionsweg nach der Faustformel bei %d km/h?" % v, r[0], r[1],
                    "Reaktionsweg = (%d ÷ 10) × 3 = %s m." % (v, num(a)))
    if k == 1:
        a = brk(v)
        r = opts_m(R, a, [reac(v), a / 2, a * 2, (v / 10) * 2, a + 10, v])
        if not r:
            return None
        return item("Wie lang ist der normale Bremsweg nach der Faustformel bei %d km/h?" % v, r[0], r[1],
                    "Bremsweg = (%d ÷ 10) × (%d ÷ 10) = %s m." % (v, v, num(a)))
    if k == 2:
        a = brk(v, True)
        r = opts_m(R, a, [brk(v), reac(v), a * 2 + 5, a / 2, a + reac(v)])
        if not r:
            return None
        return item("Wie lang ist der Bremsweg bei einer Gefahrbremsung nach der Faustformel bei %d km/h?" % v, r[0], r[1],
                    "Bremsweg bei Gefahrbremsung = (%d ÷ 10)² ÷ 2 = %s m." % (v, num(a)))
    if k == 3:
        a = reac(v) + brk(v)
        r = opts_m(R, a, [brk(v), reac(v) + brk(v, True), reac(v) * 2, a + 15, a - 10])
        if not r:
            return None
        return item("Wie lang ist der Anhalteweg bei normaler Bremsung nach der Faustformel bei %d km/h?" % v, r[0], r[1],
                    "Reaktionsweg %s m + Bremsweg %s m = %s m." % (num(reac(v)), num(brk(v)), num(a)))
    if k == 4:
        a = reac(v) + brk(v, True)
        r = opts_m(R, a, [reac(v) + brk(v), brk(v, True), reac(v), a + 12, a - 8])
        if not r:
            return None
        return item("Wie lang ist der Anhalteweg bei einer Gefahrbremsung nach der Faustformel bei %d km/h?" % v, r[0], r[1],
                    "Reaktionsweg %s m + Bremsweg %s m = %s m." % (num(reac(v)), num(brk(v, True)), num(a)))
    a = v / 2
    r = opts_m(R, a, [v, v / 4, v / 3, a + 10, reac(v)])
    if not r:
        return None
    return item("Du fährst außerorts mit %d km/h. Wie groß sollte der Abstand zum Vorausfahrenden nach der Faustregel „halber Tacho“ mindestens sein?" % v, r[0], r[1],
                "Halber Tacho: %d ÷ 2 = %s Meter." % (v, num(a)))


def compare(R, lv):
    v1 = R.choice([30, 40, 50, 60])
    f = R.choice([2, 3])
    v2 = v1 * f
    k = R.randrange(2)
    if k == 0:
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
    v = R.choice([36, 54, 72, 90, 108, 126, 144, 180])
    a = v / 3.6
    t = R.choice([1, 2, 3])
    k = R.randrange(2)
    if k == 0:
        r = opts_m(R, a, [v / 3, v / 10, a * 2, a + 5, v / 2], "Meter pro Sekunde")
        if not r:
            return None
        return item("Wie viele Meter legst du bei %d km/h in einer Sekunde zurück?" % v, r[0], r[1],
                    "km/h ÷ 3,6 = m/s: %d ÷ 3,6 = %s m/s." % (v, num(a)))
    d = a * t
    r = opts_m(R, d, [d / 2, d * 2, v / 10 * 3, d + 10, a])
    if not r:
        return None
    return item("Du fährst %d km/h und schaust %d Sekunde%s auf dein Handy. Wie weit fährst du in dieser Zeit „blind“?" % (v, t, "n" if t > 1 else ""), r[0], r[1],
                "%d ÷ 3,6 = %s m/s; × %d s = %s m." % (v, num(a), t, num(d)))


SPEED_SIT = [("innerorts ohne weitere Zeichen", "50 km/h"), ("außerorts auf einer Landstraße mit einem Pkw", "100 km/h"),
             ("außerorts mit einem Pkw und Wohnwagen ohne Tempo-100-Zulassung", "80 km/h"), ("bei Nebel mit Sichtweite 40 Meter", "50 km/h"),
             ("mit Schneeketten auf der Landstraße", "50 km/h"), ("in einem verkehrsberuhigten Bereich", "Schrittgeschwindigkeit"),
             ("in einer Tempo-30-Zone", "30 km/h"), ("auf der Autobahn mit einem Pkw ohne Anhänger und ohne Zeichen", "Keine Höchstgeschwindigkeit, Richtgeschwindigkeit 130 km/h")]


def speed_sit(R, lv):
    sit, a = R.choice(SPEED_SIT)
    w = pick3(R, [x[1] for x in SPEED_SIT] + ["70 km/h", "120 km/h"], a)
    return item("Welche Höchstgeschwindigkeit gilt %s?" % sit, a, w, "%s gilt: %s." % (sit[:1].upper() + sit[1:], a))


def gap(R, lv):
    v = R.choice([60, 70, 80, 90, 100, 110, 120, 130])
    d = R.choice([10, 15, 20, 25, 30, 35, 40, 45, 50, 60, 70])
    need = v / 2
    ok = d >= need
    a = "Ja, er ist mindestens halber Tacho" if ok else "Nein, er ist kleiner als halber Tacho (%s m)" % num(need)
    w = pick3(R, ["Ja, er ist mindestens halber Tacho", "Nein, er ist kleiner als halber Tacho (%s m)" % num(need),
                  "Ja, auf der Autobahn reichen immer 10 Meter", "Nein, nötig ist immer der ganze Tacho (%d m)" % v], a)
    return item("Du fährst außerorts mit %d km/h, %d Meter hinter einem Lkw. Ist dein Abstand nach der Faustregel ausreichend?" % (v, d), a, w,
                "Halber Tacho: %d ÷ 2 = %s Meter Mindestabstand. Dein Abstand: %d Meter." % (v, num(need), d))


# ================================================================ Überholen, Fahrstreifen und Autobahn
UB_QA = [
    ("Auf welcher Seite wird in der Regel überholt?", "Links", ["Rechts", "Auf beiden Seiten gleich", "Auf der Seite mit mehr Platz"], "Grundsätzlich wird links überholt."),
    ("Wann darfst du rechts überholen?", "Wenn das Fahrzeug vor dir links abbiegen will und sich eingeordnet hat", ["Immer, wenn rechts frei ist", "Wenn du in Eile bist", "Auf der Autobahn bei freier Fahrbahn"],
     "Rechts überholen ist erlaubt, wenn der Vorausfahrende links abbiegen will und sich eingeordnet hat, sowie bei Schienenfahrzeugen."),
    ("Welchen Seitenabstand musst du innerorts beim Überholen von Radfahrern mindestens einhalten?", "1,5 Meter", ["1 Meter", "2 Meter", "50 Zentimeter"],
     "Beim Überholen von Radfahrern, Fußgängern und E-Scootern gilt innerorts mindestens 1,5 Meter, außerorts mindestens 2 Meter."),
    ("Welchen Seitenabstand musst du außerorts beim Überholen von Radfahrern mindestens einhalten?", "2 Meter", ["1,5 Meter", "1 Meter", "3 Meter"],
     "Außerorts sind beim Überholen von Radfahrern, Fußgängern und E-Scootern mindestens 2 Meter Seitenabstand vorgeschrieben."),
    ("Wann ist Überholen verboten?", "Bei unklarer Verkehrslage", ["Bei gerader Strecke und guter Sicht", "Wenn du schneller bist", "Auf Leitlinien"],
     "Bei unklarer Verkehrslage, bei Gegenverkehr, der behindert werden könnte, und wo Zeichen es verbieten, darfst du nicht überholen."),
    ("Was darf der Überholte während des Überholvorgangs nicht tun?", "Seine Geschwindigkeit erhöhen", ["Rechts bleiben", "Gleichmäßig weiterfahren", "Den Abstand halten"],
     "Wer überholt wird, darf seine Geschwindigkeit nicht erhöhen."),
    ("Was ist das Reißverschlussverfahren?", "Unmittelbar vor der Engstelle fahren die Fahrzeuge abwechselnd in den freien Fahrstreifen ein",
     ["Man wechselt schon einen Kilometer vorher den Fahrstreifen", "Der linke Fahrstreifen hat immer Vorrang", "Lkw fahren immer zuerst"],
     "Endet ein Fahrstreifen, fädeln sich die Fahrzeuge unmittelbar vor der Engstelle abwechselnd ein."),
    ("Wann musst du auf einer Autobahn eine Rettungsgasse bilden?", "Sobald der Verkehr mit Schrittgeschwindigkeit fährt oder stockt",
     ["Erst wenn ein Einsatzfahrzeug zu hören ist", "Nur bei mehr als drei Fahrstreifen", "Erst wenn die Polizei es anordnet"],
     "Die Rettungsgasse ist schon bei Schrittgeschwindigkeit oder Stillstand zu bilden, nicht erst, wenn Blaulicht kommt."),
    ("Wo wird die Rettungsgasse auf einer dreistreifigen Autobahn gebildet?", "Zwischen dem linken und dem mittleren Fahrstreifen",
     ["Zwischen dem mittleren und dem rechten Fahrstreifen", "Auf dem Seitenstreifen", "Rechts neben dem rechten Fahrstreifen"],
     "Wer ganz links fährt, weicht nach links aus, alle anderen nach rechts."),
    ("Wer hat beim Auffahren auf die Autobahn Vorrang?", "Der Verkehr auf der durchgehenden Fahrbahn", ["Wer auffährt", "Wer von rechts kommt", "Der schnellere Verkehr auf dem Beschleunigungsstreifen"],
     "Auf der Autobahn hat der Verkehr auf der durchgehenden Fahrbahn Vorfahrt. Nutze den Beschleunigungsstreifen zum Anpassen der Geschwindigkeit."),
    ("Du hast auf der Autobahn deine Ausfahrt verpasst. Was tust du?", "Bis zur nächsten Ausfahrt weiterfahren", ["Auf dem Seitenstreifen zurücksetzen", "Auf dem Standstreifen wenden", "Anhalten und warten"],
     "Wenden und Rückwärtsfahren sind auf Autobahnen verboten."),
    ("Darfst du auf dem Seitenstreifen der Autobahn halten, um zu telefonieren?", "Nein, Halten ist dort nur im Notfall erlaubt", ["Ja, mit Warnblinklicht", "Ja, bis drei Minuten", "Ja, nachts"],
     "Auf Autobahnen ist Halten verboten, auch auf dem Seitenstreifen, außer bei einer Panne oder in einem Notfall."),
    ("Was gilt auf Fahrbahnen mit mehreren Fahrstreifen außerorts?", "Rechtsfahrgebot: so weit rechts fahren, wie es möglich ist",
     ["Man darf beliebig auf jedem Fahrstreifen bleiben", "Der linke Fahrstreifen ist für Pkw reserviert", "Der mittlere Fahrstreifen ist immer der richtige"],
     "Außerorts gilt das Rechtsfahrgebot. Links fährt nur, wer überholt."),
]
UB_TF = [
    "grundsätzlich wird [links|rechts|beliebig|in der Mitte] überholt",
    "beim Überholen von Radfahrern innerorts gilt mindestens [1,5|1|2|0,5] Meter Seitenabstand",
    "beim Überholen von Radfahrern außerorts gilt mindestens [2|1,5|1|3] Meter Seitenabstand",
    "wer überholt wird, darf seine Geschwindigkeit [nicht erhöhen|erhöhen|beliebig ändern|verdoppeln]",
    "beim Reißverschlussverfahren wechselt man [unmittelbar vor der Engstelle|einen Kilometer vorher|nach der Engstelle|gar nicht] den Fahrstreifen",
    "die Rettungsgasse bildest du schon bei [Schrittgeschwindigkeit oder Stillstand|Blaulicht in Sichtweite|Anordnung der Polizei|freier Fahrt]",
    "wer auf dem linken Fahrstreifen fährt, weicht bei der Rettungsgasse nach [links|rechts|vorn|hinten] aus",
    "auf Autobahnen sind Wenden und [Rückwärtsfahren|Überholen|Blinken|Bremsen] verboten",
    "beim Auffahren auf die Autobahn hat [der Verkehr auf der Autobahn|der Auffahrende|wer schneller ist|wer zuerst blinkt] Vorfahrt",
    "auf der Autobahn ist Halten [nur im Notfall erlaubt|bis drei Minuten erlaubt|auf dem Seitenstreifen immer erlaubt|mit Warnblinker erlaubt]",
    "vor Fußgängerüberwegen ist das Überholen von Kraftfahrzeugen [verboten|erlaubt|nur rechts erlaubt|nur nachts erlaubt]",
    "außerorts gilt bei mehreren Fahrstreifen das [Rechtsfahrgebot|Linksfahrgebot|Mittelfahrgebot|freie Fahrstreifenwahl für alle]",
    ("rechts überholen darfst du, wenn der Vorausfahrende links abbiegen will und sich eingeordnet hat", "rechts überholen ist immer erlaubt, wenn rechts frei ist"),
    ("innerorts dürfen Pkw auf mehrstreifigen Fahrbahnen den Fahrstreifen frei wählen", "innerorts ist auf mehrstreifigen Fahrbahnen nur der linke Fahrstreifen erlaubt"),
]

LANE_NAMES = {2: ["linken", "rechten"], 3: ["linken", "mittleren", "rechten"], 4: ["ganz linken", "zweiten von links", "dritten von links", "ganz rechten"]}


def gasse(R, lv):
    n = R.choice([2, 3, 3, 4])
    i = R.randrange(n)
    road = "Autobahn" if n >= 3 or R.random() < 0.6 else "Bundesstraße außerorts mit zwei Fahrstreifen je Richtung"
    a = "Nach links ausweichen" if i == 0 else "Nach rechts ausweichen"
    w = pick3(R, ["Nach links ausweichen", "Nach rechts ausweichen", "In der Mitte stehen bleiben", "Auf den Seitenstreifen fahren und dort parken",
                  "Erst ausweichen, wenn Blaulicht zu sehen ist"], a)
    return item("Auf einer %s mit %d Fahrstreifen in deiner Richtung staut sich der Verkehr. Du stehst auf dem %s Fahrstreifen. Wie bildest du die Rettungsgasse?"
                % (road, n, LANE_NAMES[n][i]), a, w,
                "Die Rettungsgasse liegt zwischen dem linken und dem Fahrstreifen daneben: Wer ganz links fährt, weicht nach links aus, alle anderen nach rechts.")


def overtake(R, lv):
    who = R.choice([("einen Radfahrer", True), ("einen Fußgänger am Fahrbahnrand", True), ("einen E-Scooter-Fahrer", True), ("ein Pferdefuhrwerk", False),
                    ("einen Traktor", False), ("eine Gruppe Radfahrer", True)])
    inner = R.random() < 0.5
    d = R.choice([0.5, 1, 1.2, 1.5, 1.8, 2, 2.5])
    v, rule = who
    if not rule:
        a = "Ein ausreichender Seitenabstand, ohne feste Meterzahl"
        w = ["Immer genau 50 Zentimeter", "Mindestens 3 Meter", "Kein Abstand, wenn ich langsam fahre"]
        return item("Du überholst %s %s. Welcher Seitenabstand ist vorgeschrieben?" % ("innerorts" if inner else "außerorts", v),
                    a, w, "Für das Überholen von Radfahrern, Fußgängern und E-Scootern gelten feste Mindestabstände (1,5 m innerorts, 2 m außerorts). Sonst ist ein ausreichender Abstand nötig.")
    need = 1.5 if inner else 2
    ok = d >= need
    a = "Ja, das reicht" if ok else "Nein, ich brauche mindestens %s Meter" % num(need)
    w = pick3(R, ["Ja, das reicht", "Nein, ich brauche mindestens %s Meter" % num(need), "Nein, ich brauche mindestens %s Meter" % num(3.5 - need),
                  "Ja, wenn ich vorher hupe"], a)
    return item("Du überholst %s %s mit %s m Seitenabstand. Ist das genug?" % ("innerorts" if inner else "außerorts", v, num(d)), a, w,
                "Beim Überholen von Radfahrern, Fußgängern und E-Scootern gilt innerorts mindestens 1,5 m und außerorts mindestens 2 m Seitenabstand.")


RIGHT = [("Das Fahrzeug vor dir hat links geblinkt und sich zum Linksabbiegen eingeordnet.", True),
         ("Vor dir fährt eine Straßenbahn in der Fahrbahnmitte.", True),
         ("Du fährst innerorts auf einer Straße mit zwei markierten Fahrstreifen in deiner Richtung.", True),
         ("Auf der Autobahn fährt links eine lange Kolonne langsam, rechts ist frei; du fährst nur wenig schneller als die Kolonne.", True),
         ("Auf der freien Autobahn fährt links ein Pkw mit 120 km/h, rechts ist frei.", False),
         ("Auf der Landstraße fährt ein Pkw sehr weit links, rechts ist Platz.", False),
         ("Ein Lkw fährt auf der Autobahn links, um einen anderen Lkw zu überholen; du willst auf dem Seitenstreifen vorbei.", False)]


def right_over(R, lv):
    sit, ok = R.choice(RIGHT)
    a = "Ja, hier ist es erlaubt" if ok else "Nein, hier ist es verboten"
    w = ["Nein, hier ist es verboten", "Ja, hier ist es erlaubt", "Ja, wenn ich hupe", "Nur mit Warnblinklicht"]
    return item("%s Darfst du rechts vorbeifahren?" % sit, a, [x for x in w if x != a],
                "Rechts überholen ist nur in Ausnahmen erlaubt: bei eingeordneten Linksabbiegern, bei Schienenfahrzeugen, innerorts bei freier Fahrstreifenwahl "
                "und bei langsam fahrenden Fahrzeugschlangen links (mit nur geringfügig höherer Geschwindigkeit). Der Seitenstreifen ist nie zum Überholen da.")


AUTO = [("Du hast die Ausfahrt verpasst.", "Bis zur nächsten Ausfahrt weiterfahren"),
        ("Du fährst auf dem Beschleunigungsstreifen.", "Geschwindigkeit anpassen und eine Lücke nutzen, dem Verkehr auf der Autobahn Vorrang lassen"),
        ("Du willst kurz telefonieren.", "Bis zum nächsten Parkplatz oder einer Raststätte weiterfahren"),
        ("Der Verkehr vor dir kommt plötzlich zum Stehen.", "Warnblinklicht einschalten, um nachfolgenden Verkehr zu warnen"),
        ("Dein Auto hat eine Panne.", "Möglichst auf den Seitenstreifen fahren, Warnblinker an, Warnweste an und hinter die Schutzplanke gehen"),
        ("Ein Falschfahrer wird im Radio gemeldet.", "Ganz rechts fahren, nicht überholen und Abstand halten")]


def autobahn(R, lv):
    sit, a = R.choice(AUTO)
    w = pick3(R, [x[1] for x in AUTO] + ["Auf dem Seitenstreifen wenden", "Rückwärts zur Ausfahrt fahren"], a)
    return item("Du fährst auf der Autobahn. %s Was ist richtig?" % sit, a, w, "Richtig: %s." % a)


NO_OV = [("vor einer Kuppe, hinter der du die Straße nicht sehen kannst", False, "Bei unklarer Verkehrslage und ohne ausreichende Sicht ist Überholen verboten."),
         ("auf einer langen geraden Strecke mit guter Sicht und ohne Gegenverkehr, Leitlinie in der Mitte", True, "Mit freier Sicht, ohne Gegenverkehr und an einer Leitlinie ist Überholen erlaubt."),
         ("kurz vor einem Fußgängerüberweg", False, "Vor Fußgängerüberwegen dürfen Kraftfahrzeuge nicht überholt werden."),
         ("zwischen der dreistreifigen Bake und dem Bahnübergang", False, "Ab den Baken bis über den Bahnübergang dürfen Kraftfahrzeuge nicht überholt werden."),
         ("während dich selbst gerade jemand überholt", False, "Wer überholt wird, darf nicht zum Überholen ausscheren."),
         ("an einer Stelle mit Zeichen 276", False, "Zeichen 276 verbietet das Überholen von mehrspurigen Kraftfahrzeugen."),
         ("in einer unübersichtlichen Kurve", False, "Bei unklarer Verkehrslage ist Überholen verboten."),
         ("wenn das Fahrzeug vor dir selbst gerade links blinkt, um zu überholen", False, "Wer überholen will, darf das nicht, wenn der Vorausfahrende selbst überholt oder links abbiegen will (dann rechts vorbei)."),
         ("auf der Autobahn auf dem linken Fahrstreifen bei freier Sicht", True, "Auf der Autobahn wird links überholt, wenn es gefahrlos möglich ist.")]


def no_over(R, lv):
    sit, ok, why = R.choice(NO_OV)
    v = R.choice(["einem langsamen Lkw", "einem Traktor", "einem Wohnmobil", "einem Kleintransporter", "einem Pkw mit Anhänger"])
    a = "Ja, wenn es gefahrlos möglich ist" if ok else "Nein, hier ist Überholen verboten"
    w = [x for x in ["Ja, wenn es gefahrlos möglich ist", "Nein, hier ist Überholen verboten", "Ja, wenn ich vorher hupe", "Ja, mit Warnblinklicht"] if x != a]
    return item("Du fährst hinter %s und willst überholen, und zwar %s. Darfst du das?" % (v, sit), a, w, why)


def ov_calc(R, lv):
    v1 = R.choice([60, 70, 80])
    dv = R.choice([20, 30, 40])
    v2 = v1 + dv
    L = R.choice([12, 15, 18])
    rel = 20 + L + 20 + 4
    t = rel / (dv / 3.6)
    d = round(t) * v2 / 3.6
    k = R.random() < 0.5
    if k:
        a = "Etwa %d Sekunden" % round(t)
        w = ["Etwa %d Sekunden" % x for x in sorted({max(1, round(t / 2)), round(t * 2), round(t) + 4, max(1, round(t) - 3)}) if x != round(t)]
        R.shuffle(w)
        return item("Du überholst einen %d m langen Lkw, der %d km/h fährt. Du fährst %d km/h. Mit Sicherheitsabständen und deinem Auto musst du relativ zum Lkw etwa %d m gutmachen. "
                    "Wie lange dauert das Überholen ungefähr?" % (L, v1, v2, rel), a, w[:3],
                    "Differenz %d km/h = %s m/s. %d m ÷ %s m/s ≈ %d Sekunden." % (dv, num(dv / 3.6), rel, num(dv / 3.6), round(t)))
    a = "Etwa %d Meter" % (round(d / 10) * 10)
    cands = {round(d / 20) * 10, round(d * 2 / 10) * 10, rel, round(d / 10) * 10 + 150}
    w = ["Etwa %d Meter" % x for x in sorted(cands) if x != round(d / 10) * 10]
    R.shuffle(w)
    return item("Du überholst mit %d km/h einen Lkw, der %d km/h fährt. Das Überholen dauert etwa %d Sekunden. Welche Strecke legst du dabei ungefähr zurück?"
                % (v2, v1, round(t)), a, w[:3],
                "%d km/h = %s m/s; × %d s ≈ %d m. So viel freie Strecke brauchst du, plus den Weg des Gegenverkehrs." % (v2, num(v2 / 3.6), round(t), round(d / 10) * 10))


ZIP = [("Der rechte Fahrstreifen endet in 800 m, du fährst rechts.", "Bis kurz vor die Engstelle weiterfahren und dort abwechselnd einfädeln"),
       ("Der linke Fahrstreifen endet direkt vor dir an der Baustelle.", "Unmittelbar vor der Engstelle im Wechsel in den freien Fahrstreifen einfädeln"),
       ("Du fährst auf dem durchgehenden Fahrstreifen, neben dir endet ein Fahrstreifen.", "Einem Fahrzeug aus dem endenden Fahrstreifen das Einfädeln ermöglichen"),
       ("Vor einer Baustelle stauen sich die Autos auf dem durchgehenden Fahrstreifen, der endende ist frei.", "Den endenden Fahrstreifen bis zur Engstelle nutzen und dort einfädeln")]


def zipper(R, lv):
    sit, a = R.choice(ZIP)
    w = pick3(R, [x[1] for x in ZIP] + ["Schon 1 km vorher wechseln und den anderen Fahrstreifen blockieren", "Auf dem Seitenstreifen an der Engstelle vorbeifahren"], a)
    return item("%s Wie verhältst du dich richtig?" % sit, a, w,
                "Reißverschlussverfahren: Beide Fahrstreifen werden bis zur Engstelle genutzt, dort fädeln die Fahrzeuge abwechselnd ein.")


# ================================================================ Halten und Parken
HP_QA = [
    ("Ab wann parkst du?", "Wenn du dein Fahrzeug verlässt oder länger als drei Minuten hältst", ["Erst ab zehn Minuten", "Sobald du den Motor ausschaltest", "Nur wenn du das Auto abschließt"],
     "Wer sein Fahrzeug verlässt oder länger als drei Minuten hält, der parkt."),
    ("Wie weit vor und hinter einer Kreuzung oder Einmündung ist das Parken verboten?", "Bis zu je 5 Meter von den Schnittpunkten der Fahrbahnkanten",
     ["Bis zu je 2 Meter", "Bis zu je 15 Meter", "Bis zu je 50 Meter"],
     "Vor und hinter Kreuzungen und Einmündungen ist das Parken bis zu je 5 Meter verboten; mit baulichem Radweg rechts vor der Kreuzung bis zu 8 Meter."),
    ("Wie weit vor und hinter einem Haltestellenschild (Bus) ist das Parken verboten?", "Bis zu je 15 Meter", ["Bis zu je 5 Meter", "Bis zu je 10 Meter", "Bis zu je 30 Meter"],
     "An Haltestellen (Zeichen 224) ist das Parken bis zu je 15 Meter vor und hinter dem Schild verboten."),
    ("Wo ist das Halten verboten?", "Auf Fußgängerüberwegen und bis zu 5 Meter davor", ["Auf jedem Parkplatz", "Vor jedem Haus", "Auf allen Gehwegen mit Zeichen 315"],
     "Auf Fußgängerüberwegen und bis zu 5 Meter davor darfst du nicht halten."),
    ("Wo ist das Halten verboten?", "Auf Bahnübergängen", ["Vor Bäckereien", "Neben Grünflächen", "Auf markierten Parkflächen"],
     "Auf Bahnübergängen, an engen und unübersichtlichen Stellen, im Bereich scharfer Kurven und in Feuerwehrzufahrten ist das Halten verboten."),
    ("Wie stellst du die Parkscheibe ein, wenn du um 10.10 Uhr ankommst?", "Auf 10.30 Uhr", ["Auf 10.00 Uhr", "Auf 10.10 Uhr", "Auf 11.00 Uhr"],
     "Die Parkscheibe wird auf den Strich der halben Stunde eingestellt, die auf die Ankunft folgt."),
    ("Darfst du in zweiter Reihe parken?", "Nein", ["Ja, mit Warnblinklicht", "Ja, bis 15 Minuten", "Ja, wenn du im Auto bleibst"],
     "Parken in zweiter Reihe ist verboten. Halten in zweiter Reihe ist nur zum Ein- und Aussteigen oder Be- und Entladen erlaubt, wenn die Verkehrslage es zulässt."),
    ("Wie öffnest du als Fahrer die Tür, um Radfahrer zu sehen?", "Mit der rechten Hand (holländischer Griff), dabei schaust du nach hinten",
     ["Mit der linken Hand und schnell", "Erst öffnen, dann schauen", "Mit dem Fuß"],
     "Beim holländischen Griff drehst du dich automatisch zur Seite und siehst nachfolgende Radfahrer."),
    ("Wo darfst du auf dem Gehweg parken?", "Nur wo es ein Zeichen oder eine Markierung erlaubt", ["Überall, wenn genug Platz für Fußgänger bleibt", "Nachts überall", "Wenn du nur kurz weg bist"],
     "Parken auf Gehwegen ist nur erlaubt, wenn es durch Zeichen 315 oder eine Markierung angeordnet ist."),
    ("Auf welcher Seite darfst du in einer Einbahnstraße parken?", "Rechts und links", ["Nur rechts", "Nur links", "Gar nicht"],
     "In Einbahnstraßen darfst du rechts und links halten und parken."),
    ("Wo darfst du vor einer Grundstücksausfahrt parken?", "Gar nicht", ["Bis zu einer Stunde", "Wenn du die Telefonnummer hinterlegst", "Nachts"],
     "Vor Grundstücksein- und -ausfahrten ist das Parken verboten, auf schmalen Fahrbahnen auch ihnen gegenüber."),
]
HP_TF = [
    "wer länger als [drei|zehn|fünf|zwanzig] Minuten hält, der parkt",
    "vor und hinter Kreuzungen ist das Parken bis zu je [5|2|15|50] Meter verboten",
    "an Bushaltestellen ist das Parken bis zu je [15|5|30|50] Meter vor und hinter dem Schild verboten",
    "auf Fußgängerüberwegen und bis zu [5|15|1|50] Meter davor ist das Halten verboten",
    "die Parkscheibe stellst du auf die [nächste halbe Stunde nach der Ankunft|genaue Ankunftszeit|volle Stunde davor|Abfahrtszeit]",
    "Parken in zweiter Reihe ist [verboten|bis 15 Minuten erlaubt|mit Warnblinker erlaubt|nachts erlaubt]",
    "beim holländischen Griff öffnest du die Fahrertür mit der [rechten|linken|nassen|kalten] Hand",
    "in Einbahnstraßen darfst du [rechts und links|nur rechts|nur links|gar nicht] parken",
    "auf Bahnübergängen ist das Halten [verboten|bis drei Minuten erlaubt|nachts erlaubt|mit Warnblinker erlaubt]",
    "vor Grundstücksausfahrten ist das Parken [verboten|erlaubt|bis 15 Minuten erlaubt|nur nachts erlaubt]",
    "auf Gehwegen darfst du nur parken, wenn [ein Zeichen oder eine Markierung es erlaubt|genug Platz ist|du in der Nähe bleibst|es dunkel ist]",
    "bis zu 10 Meter vor einer Ampel darfst du nicht halten, wenn du sie dadurch [verdeckst|beleuchtest|schneller machst|ausschaltest]",
    ("halten in zweiter Reihe ist zum Ein- und Aussteigen erlaubt, wenn die Verkehrslage es zulässt", "halten in zweiter Reihe ist immer und überall erlaubt"),
    ("in Feuerwehrzufahrten ist das Halten verboten", "in Feuerwehrzufahrten darfst du bis zu drei Minuten halten"),
]


def parkscheibe(R, lv):
    h = R.choice([7, 8, 9, 10, 11, 13, 14, 15, 16, 17])
    m = R.choice([0, 5, 12, 20, 29, 31, 40, 47, 55])
    if m in (0,):
        m = 1
    if m <= 30:
        ah, am = h, 30
    else:
        ah, am = h + 1, 0
    k = R.random() < 0.5
    if k:
        a = "Auf %d.%02d Uhr" % (ah, am)
        cand = ["Auf %d.%02d Uhr" % (h, m), "Auf %d.00 Uhr" % h, "Auf %d.%02d Uhr" % (ah + (1 if am == 30 else 0), 0 if am == 30 else 30),
                "Auf %d.%02d Uhr" % (h + 1, m)]
        w = pick3(R, cand, a)
        return item("Du kommst um %d.%02d Uhr auf einem Parkplatz mit Parkscheibenpflicht an. Wie stellst du die Parkscheibe ein?" % (h, m), a, w,
                    "Die Parkscheibe wird auf den Strich der halben Stunde gestellt, die auf deine Ankunft folgt: %d.%02d Uhr." % (ah, am))
    dur = R.choice([1, 2, 3])
    eh, em = ah + dur, am
    a = "Bis %d.%02d Uhr" % (eh, em)
    cand = ["Bis %d.%02d Uhr" % (h + dur, m), "Bis %d.%02d Uhr" % (eh - 1, em), "Bis %d.%02d Uhr" % (eh + 1, em), "Bis %d.%02d Uhr" % (h + dur, 0)]
    w = pick3(R, cand, a)
    return item("Du kommst um %d.%02d Uhr an. Das Zusatzzeichen erlaubt Parken mit Parkscheibe für %d Stunde%s. Bis wann darfst du parken?" % (h, m, dur, "n" if dur > 1 else ""), a, w,
                "Parkscheibe auf %d.%02d Uhr stellen (nächste halbe Stunde nach %d.%02d Uhr), dazu %d Stunde%s: bis %d.%02d Uhr." % (ah, am, h, m, dur, "n" if dur > 1 else "", eh, em))


SPOTS = [("4 Meter vor einer Einmündung", False, "Vor und hinter Kreuzungen und Einmündungen ist das Parken bis zu je 5 Meter verboten."),
         ("6 Meter vor einer Einmündung ohne Radweg", True, "Ab 5 Meter Abstand zur Einmündung ist Parken erlaubt, wenn nichts anderes es verbietet."),
         ("12 Meter vor einem Bushaltestellenschild", False, "An Haltestellen ist das Parken bis zu je 15 Meter vor und hinter dem Schild verboten."),
         ("20 Meter hinter einem Bushaltestellenschild", True, "Ab 15 Meter Abstand zur Haltestelle ist Parken erlaubt, wenn nichts anderes es verbietet."),
         ("direkt vor einer Garageneinfahrt", False, "Vor Grundstücksein- und -ausfahrten ist das Parken verboten."),
         ("auf einem Gehweg ohne Zeichen", False, "Auf Gehwegen darfst du nur parken, wenn es ein Zeichen oder eine Markierung erlaubt."),
         ("in einer Einbahnstraße am linken Fahrbahnrand", True, "In Einbahnstraßen darf links und rechts geparkt werden."),
         ("über einem Schachtdeckel auf dem Seitenstreifen, wo Parken erlaubt ist", False, "Über Schachtdeckeln und anderen Verschlüssen ist das Parken auf einem Seitenstreifen verboten, wenn das Parken auf dem Gehweg erlaubt ist."),
         ("vor einer Bordsteinabsenkung", False, "Vor Bordsteinabsenkungen ist das Parken verboten."),
         ("auf einem markierten Parkplatz", True, "Auf markierten Parkflächen ist Parken erlaubt, wenn keine Zeit- oder Gebührenregel entgegensteht."),
         ("in einer Feuerwehrzufahrt", False, "In Feuerwehrzufahrten ist schon das Halten verboten."),
         ("in zweiter Reihe vor einem Geschäft", False, "Parken in zweiter Reihe ist verboten.")]


def park_where(R, lv):
    sp, ok, why = R.choice(SPOTS)
    dur = R.choice(["eine Stunde", "zwei Stunden", "über Nacht", "eine halbe Stunde"])
    a = "Ja" if ok else "Nein"
    w = ["Nein" if ok else "Ja", "Nur mit Warnblinklicht", "Nur mit eingeschaltetem Standlicht"]
    return item("Du willst %s %s parken. Ist das erlaubt?" % (dur, sp), a, w, why)


STOPS = [("auf einem Fußgängerüberweg", False), ("3 Meter vor einem Fußgängerüberweg", False), ("auf einem Bahnübergang", False),
         ("in einer scharfen Kurve", False), ("in einer Feuerwehrzufahrt", False), ("auf dem Seitenstreifen der Autobahn", False),
         ("am Fahrbahnrand in einer ruhigen Wohnstraße ohne Zeichen", True), ("auf einem Einfädelungsstreifen", False),
         ("an einer übersichtlichen Stelle einer breiten Straße ohne Zeichen", True)]


def stop_where(R, lv):
    sp, ok = R.choice(STOPS)
    why = R.choice(["um jemanden aussteigen zu lassen", "um eine Minute auf einen Freund zu warten", "um einen Brief einzuwerfen"])
    a = "Ja" if ok else "Nein"
    w = ["Nein" if ok else "Ja", "Nur mit Warnblinklicht", "Nur, wenn ich im Auto sitzen bleibe"]
    return item("Darfst du kurz %s halten, %s?" % (sp, why), a, w,
                "Halten ist verboten auf und bis 5 m vor Fußgängerüberwegen, auf Bahnübergängen, an engen oder unübersichtlichen Stellen, in scharfen Kurven, in Feuerwehrzufahrten, "
                "auf Ein- und Ausfädelungsstreifen und auf der Autobahn. Sonst ist kurzes Halten erlaubt, wenn kein Zeichen es verbietet.")


UNITS = [
    U("vorfahrt-kreuzungen-und-bahnuebergaenge", 1, "Vorfahrt: rechts vor links, Abbiegen, Straßenbahn und Bahnübergang", "Vorfahrt und Bahnübergänge",
      "Führerschein-Theorie Klasse B: Vorfahrt – rechts vor links, Linksabbiegen, Radfahrer beim Rechtsabbiegen, Einfahren, Bus, Straßenbahn und Bahnübergang. 1000 Übungsfragen.",
      "Ohne Zeichen gilt rechts vor links", "Rechts vor links, Abbiegen mit Gegenverkehr und Radfahrern, Einfahren aus Grundstücken, Bus mit Warnblinker, Straßenbahn und Bahnübergang.",
      "Vorfahrt und Vorrang an Kreuzungen, beim Abbiegen, an Haltestellen und an Bahnübergängen",
      ["Ohne Zeichen und Ampel gilt <b>rechts vor links</b>. Wer aus Grundstücken, Feldwegen oder verkehrsberuhigten Bereichen kommt, hat <b>keine</b> Vorfahrt.",
       "<b>Linksabbieger</b> lassen den Gegenverkehr durch; entgegenkommende Linksabbieger biegen <b>voreinander</b> ab.",
       "Beim <b>Rechtsabbiegen</b> haben Radfahrer in gleicher Richtung Vorrang: Spiegel und <b>Schulterblick</b>."],
      [("Kreuzung ohne Zeichen: Ein Pkw kommt von rechts, ein Lkw von links. Du kommst von unten. Wer fährt zuerst?",
        ["Für dich kommt der Pkw von rechts: Er darf vor dir", "Für den Lkw kommst du von rechts: Du darfst vor ihm"], "Erst der Pkw, dann du, dann der Lkw")],
      ["Aus einem Feldweg kommend auf „rechts vor links“ bestehen.", "Beim Rechtsabbiegen den Schulterblick nach Radfahrern vergessen.",
       "Am haltenden Bus mit Warnblinker zu schnell vorbeifahren."],
      [("Habe ich aus einer Garagenausfahrt Vorfahrt, wenn ich von rechts komme?", "Nein. Beim Einfahren aus Grundstücken musst du allen den Vorrang lassen."),
       ("Gilt die Schrittgeschwindigkeit am Bus auch im Gegenverkehr?", "Ja, wenn der Bus an der Haltestelle steht und das Warnblinklicht eingeschaltet hat.")],
      dict(qa=VF_QA, tf=VF_TF, topic="die Vorfahrt"),
      [(22, ctx(crossing, GEN)), (16, ctx(turn_left, GEN)), (12, ctx(enter, GEN)), (14, ctx(tram_bus, GEN)), (12, ctx(rail, GEN))]),
    U("geschwindigkeit-abstand-und-anhalteweg", 2, "Geschwindigkeit, Abstand und Anhalteweg berechnen", "Geschwindigkeit und Anhalteweg",
      "Führerschein-Theorie Klasse B: Höchstgeschwindigkeiten, Reaktionsweg, Bremsweg und Anhalteweg mit Faustformeln, halber Tacho und Fahren auf Sicht. 1000 Übungsfragen.",
      "Anhalteweg = Reaktionsweg + Bremsweg", "Faustformeln für Reaktionsweg, Bremsweg und Gefahrbremsung, km/h in m/s, Abstand halber Tacho und Höchstgeschwindigkeiten.",
      "Höchstgeschwindigkeiten, Abstand und Anhalteweg",
      ["<b>Reaktionsweg</b> = (km/h ÷ 10) × 3. <b>Bremsweg</b> = (km/h ÷ 10)². Bei einer <b>Gefahrbremsung</b> halbierst du den Bremsweg.",
       "<b>Anhalteweg</b> = Reaktionsweg + Bremsweg. Doppelte Geschwindigkeit heißt <b>vierfacher</b> Bremsweg.",
       "Abstand außerorts: mindestens <b>halber Tacho</b> in Metern. Innerorts höchstens 50 km/h, außerorts für Pkw 100 km/h."],
      [("Wie lang ist der Anhalteweg bei 80 km/h (normale Bremsung)?", ["Reaktionsweg: 8 × 3 = 24 m", "Bremsweg: 8 × 8 = 64 m", "24 + 64 = 88 m"], "88 Meter")],
      ["Beim Bremsweg mit 3 statt mit (km/h ÷ 10) multiplizieren.", "Glauben, doppelte Geschwindigkeit bedeute doppelten Bremsweg.", "Den Reaktionsweg beim Anhalteweg vergessen."],
      [("Warum halbiert man den Bremsweg bei einer Gefahrbremsung?", "Weil man voll bremst. Die Faustformel geht beim normalen Bremsweg von mäßigem Bremsen aus."),
       ("Gilt auf der Autobahn ein Tempolimit?", "Nur wo Zeichen es anordnen. Sonst gilt die Richtgeschwindigkeit von 130 km/h.")],
      dict(qa=GS_QA, tf=GS_TF, topic="Geschwindigkeit und Anhalteweg"),
      [(34, ctx(calc, GEN)), (10, ctx(compare, GEN)), (10, ctx(mps, GEN)), (10, ctx(speed_sit, GEN)), (12, ctx(gap, GEN))]),
    U("ueberholen-fahrstreifen-und-autobahn", 3, "Überholen, Rettungsgasse, Reißverschluss und Autobahn", "Überholen und Autobahn",
      "Führerschein-Theorie Klasse B: Überholen, Seitenabstand zu Radfahrern, rechts überholen, Reißverschlussverfahren, Rettungsgasse und Verhalten auf der Autobahn. 1000 Übungsfragen.",
      "Links überholen, 1,5 m und 2 m Abstand", "Wann Überholen erlaubt ist, Seitenabstand zu Radfahrern, Rettungsgasse und Reißverschluss, Auffahren, Panne und Ausfahrt verpasst.",
      "Überholen, Fahrstreifenbenutzung, Rettungsgasse und Autobahnregeln",
      ["Überholt wird <b>links</b>. Rechts nur bei eingeordneten Linksabbiegern, Schienenfahrzeugen und innerorts bei freier Fahrstreifenwahl.",
       "Seitenabstand zu Radfahrern, Fußgängern und E-Scootern: <b>1,5 m innerorts</b>, <b>2 m außerorts</b>.",
       "<b>Rettungsgasse</b> schon bei Schrittgeschwindigkeit: ganz links nach links, alle anderen nach rechts."],
      [("Vier Fahrstreifen, du stehst auf dem zweiten von links. Wohin weichst du aus?", ["Nur der ganz linke Fahrstreifen weicht nach links aus"], "Nach rechts")],
      ["Radfahrer mit zu wenig Seitenabstand überholen.", "Beim Reißverschluss viel zu früh den Fahrstreifen wechseln.", "Erst beim Martinshorn eine Rettungsgasse bilden."],
      [("Darf ich auf der Autobahn rechts überholen?", "Grundsätzlich nicht. Fährt links eine Fahrzeugschlange langsam oder steht, darfst du rechts mit nur geringfügig höherer Geschwindigkeit vorbeifahren."),
       ("Wann bilde ich die Rettungsgasse?", "Sobald der Verkehr auf Autobahnen oder mehrstreifigen Straßen außerorts nur noch mit Schrittgeschwindigkeit fährt oder steht.")],
      dict(qa=UB_QA, tf=UB_TF, topic="das Überholen und die Autobahn"),
      [(18, ctx(gasse, GEN)), (16, ctx(overtake, GEN)), (14, ctx(right_over, GEN)), (14, ctx(autobahn, GEN)), (16, ctx(no_over, GEN)),
       (12, ctx(ov_calc, GEN)), (8, ctx(zipper, GEN))]),
    U("halten-und-parken", 4, "Halten und Parken: Abstände, Parkscheibe und Verbote", "Halten und Parken",
      "Führerschein-Theorie Klasse B: Halten und Parken – Abstände zu Kreuzungen, Haltestellen und Fußgängerüberwegen, Parkscheibe, zweite Reihe und holländischer Griff. 1000 Fragen.",
      "Über drei Minuten oder Auto verlassen: Parken", "Wo Halten und Parken verboten ist, die Abstände 5, 10 und 15 Meter, die Parkscheibe und sicheres Aussteigen.",
      "Halten und Parken (§ 12 StVO), Parkscheibe und sicheres Ein- und Aussteigen",
      ["<b>Parken</b> heißt: Fahrzeug verlassen oder länger als <b>drei Minuten</b> halten.",
       "<b>Kein Parken</b> bis 5 m vor und hinter Kreuzungen, bis 15 m vor und hinter Bushaltestellen, vor Ausfahrten. <b>Kein Halten</b> auf und 5 m vor Fußgängerüberwegen.",
       "Die <b>Parkscheibe</b> stellst du auf die nächste halbe Stunde nach deiner Ankunft."],
      [("Ankunft 14.35 Uhr, Parkscheibe 2 Stunden. Bis wann darfst du parken?", ["Parkscheibe auf 15.00 Uhr stellen", "15.00 + 2 Stunden"], "Bis 17.00 Uhr")],
      ["Die Parkscheibe auf die genaue Ankunftszeit stellen.", "Kurz in der Feuerwehrzufahrt halten.", "Die Fahrertür öffnen, ohne nach Radfahrern zu schauen."],
      [("Ist Halten in zweiter Reihe erlaubt?", "Nur zum Ein- und Aussteigen oder Be- und Entladen, wenn es die Verkehrslage zulässt. Parken ist dort verboten."),
       ("Wie weit muss ich von einer Kreuzung entfernt parken?", "Mindestens 5 Meter von den Schnittpunkten der Fahrbahnkanten; mit baulichem Radweg rechts vor der Kreuzung 8 Meter.")],
      dict(qa=HP_QA, tf=HP_TF, topic="das Halten und Parken"),
      [(26, ctx(parkscheibe, GEN)), (18, ctx(park_where, GEN)), (14, ctx(stop_where, GEN))]),
]
