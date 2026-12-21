# -*- coding: utf-8 -*-
"""Führerschein-Theorie Klasse B (Österreich), Teil 2: Vorrang, Geschwindigkeit und Abstand, Überholen und Autobahn, Halten und Parken (drv.py at verkehrsregeln)."""
import drv
import at_drv_signs as S
from sci_common import item
from at_drv_d1 import ctx, pick3, cap, GEN, WX


def U(*a, **k):
    return drv.U("at", *a, **k)


def num(x):
    x = round(x, 1)
    return ("%d" % x) if x == int(x) else ("%.1f" % x).replace(".", ",")


VEH = ["ein Pkw", "ein Lkw", "ein Motorrad", "ein Lieferwagen", "ein Taxi", "ein Wohnmobil", "ein Traktor", "ein Bus"]
DAT = {"ein Pkw": "dem Pkw", "ein Lkw": "dem Lkw", "ein Motorrad": "dem Motorrad", "ein Lieferwagen": "dem Lieferwagen", "ein Taxi": "dem Taxi",
       "ein Wohnmobil": "dem Wohnmobil", "ein Traktor": "dem Traktor", "ein Bus": "dem Bus", "ein Radfahrer": "dem Radfahrer"}

# ================================================================ Vorrang und Eisenbahnkreuzungen
VR_QA = [
    ("Wer hat an einer Kreuzung ohne Vorrangzeichen und ohne Ampel Vorrang?", "Das Fahrzeug, das von rechts kommt", ["Das Fahrzeug, das von links kommt", "Das größere Fahrzeug", "Wer zuerst da ist"],
     "Ohne Zeichen und Ampel gilt die Rechtsregel."),
    ("Du willst links abbiegen, ein Auto kommt dir entgegen und fährt geradeaus. Wer hat Vorrang?", "Das entgegenkommende Auto", ["Ich", "Wer zuerst blinkt", "Wer schneller ist"],
     "Linksabbieger müssen dem Gegenverkehr, der geradeaus fährt oder rechts abbiegt, Vorrang geben."),
    ("Du kommst aus einer Hausausfahrt auf die Straße. Wer hat Vorrang?", "Der Verkehr auf der Straße", ["Ich, wenn ich von rechts komme", "Wer zuerst da ist", "Fußgänger nie"],
     "Wer aus Grundstücken, Garagen, Parkplätzen, Tankstellen oder von Feldwegen kommt, hat keinen Vorrang."),
    ("Du kommst von einem Feldweg auf eine Straße. Von links kommt ein Auto. Was gilt?", "Ich muss dem Auto Vorrang geben", ["Ich habe Vorrang", "Rechtsregel", "Wer zuerst hupt"],
     "Fahrzeuge von Feldwegen sind gegenüber dem Verkehr auf der Straße immer wartepflichtig."),
    ("Was tust du, wenn sich ein Einsatzfahrzeug mit Blaulicht und Folgetonhorn nähert?", "Platz machen und, wenn nötig, anhalten", ["Weiterfahren wie bisher", "Beschleunigen", "Mitten auf der Fahrbahn anhalten"],
     "Einsatzfahrzeugen mit Blaulicht und Folgetonhorn musst du Platz machen."),
    ("Was gilt für Linienbusse, die im Ortsgebiet von einer Haltestelle abfahren wollen?", "Du musst ihnen das Abfahren ermöglichen, wenn sie blinken",
     ["Sie müssen immer warten", "Du darfst rasch vorbeifahren", "Nur Taxis müssen warten"], "Im Ortsgebiet musst du Linienbussen das Abfahren von gekennzeichneten Haltestellen ermöglichen."),
    ("Wer hat an einer Kreuzung mit einer Straßenbahn ohne Ampel und ohne Vorrangzeichen Vorrang?", "Die Straßenbahn, auch wenn sie von links kommt",
     ["Immer das Auto", "Wer von rechts kommt", "Wer schneller ist"], "Schienenfahrzeuge haben an solchen Kreuzungen auch von links Vorrang."),
    ("Was musst du an einem Schutzweg ohne Ampel tun, wenn ein Fußgänger erkennbar die Fahrbahn überqueren will?", "Anhalten und ihm das ungehinderte Überqueren ermöglichen",
     ["Hupen und weiterfahren", "Nur langsamer fahren", "Ihm zuwinken, schneller zu gehen"], "Fußgänger auf oder an Schutzwegen dürfen nicht gefährdet oder behindert werden."),
    ("Wann darfst du eine Eisenbahnkreuzung nicht überqueren?", "Wenn Rotlicht leuchtet oder sich die Schranken senken", ["Nur wenn ein Zug zu sehen ist", "Nur nachts", "Nie, wenn es regnet"],
     "Bei Rotlicht, sich senkenden oder geschlossenen Schranken musst du anhalten."),
    ("Wo hältst du vor einer Eisenbahnkreuzung, wenn ein Zug kommt?", "Vor der Haltelinie oder vor dem Andreaskreuz", ["Auf den Schienen", "Direkt hinter der Schranke", "Irgendwo neben der Straße"],
     "Du hältst vor der Haltelinie, dem Andreaskreuz oder der Schranke."),
    ("Was tust du, wenn dein Auto auf einer Eisenbahnkreuzung liegen bleibt?", "Alle sofort aussteigen lassen, den Gefahrenbereich verlassen und die Eisenbahn oder die Polizei warnen",
     ["Im Auto sitzen bleiben", "Erst den Motor mehrmals starten", "Die Warnblinkanlage einschalten und warten"], "Das Leben geht vor: raus aus dem Gefahrenbereich und warnen."),
    ("Was zeigt das Andreaskreuz an?", "Schienenfahrzeuge haben an der Eisenbahnkreuzung Vorrang", ["Du hast Vorrang vor dem Zug", "Parken erlaubt", "Ende einer Zone"],
     "Das Andreaskreuz steht unmittelbar vor der Eisenbahnkreuzung."),
    ("Was gilt meistens beim Einfahren in einen Kreisverkehr?", "Ein Zeichen „Vorrang geben“ steht; der Verkehr im Kreisverkehr hat Vorrang",
     ["Wer einfährt, hat immer Vorrang", "Es gilt Linksregel", "Man muss immer anhalten"], "Vor den meisten Kreisverkehren steht „Vorrang geben“."),
    ("Wie zeigst du das Verlassen eines Kreisverkehrs an?", "Rechts blinken", ["Links blinken", "Gar nicht", "Hupen"], "Vor dem Ausfahren blinkst du rechts."),
]
VR_TF = [
    "an Kreuzungen ohne Zeichen und Ampel hat das Fahrzeug von [rechts|links|vorne|hinten] Vorrang",
    "Linksabbieger geben dem [Gegenverkehr|Querverkehr von links|nachfolgenden Verkehr|Verkehr auf dem Gehsteig] Vorrang",
    "wer aus einer Hausausfahrt kommt, hat [keinen Vorrang|immer Vorrang|Vorrang von rechts|Vorrang nachts]",
    "Fahrzeuge von Feldwegen sind gegenüber dem Verkehr auf der Straße [wartepflichtig|vorrangberechtigt|gleichberechtigt|befreit]",
    "Einsatzfahrzeugen mit Blaulicht und Folgetonhorn musst du [Platz machen|folgen|ausweichen, nur wenn sie hupen|nichts]",
    "im Ortsgebiet musst du Linienbussen das [Abfahren von der Haltestelle|Überholen|Parken|Wenden] ermöglichen",
    "Straßenbahnen haben an Kreuzungen ohne Zeichen auch von [links|hinten|oben|der Seite] Vorrang",
    "bei Rotlicht an der Eisenbahnkreuzung musst du [anhalten|langsam weiterfahren|hupen|rasch hinüberfahren]",
    "beim Verlassen eines Kreisverkehrs blinkst du [rechts|links|gar nicht|beidseitig]",
    ("Fußgängern an einem Schutzweg ohne Ampel musst du das Überqueren ermöglichen", "an Schutzwegen haben Autos immer Vorrang vor Fußgängern"),
    ("bleibt dein Auto auf den Schienen liegen, verlässt du sofort den Gefahrenbereich", "bleibt dein Auto auf den Schienen liegen, wartest du im Auto auf Hilfe"),
]
DIRS = ["von rechts", "von links"]


def crossing(R, lv):
    o = R.choice(VEH + ["ein Radfahrer"])
    d = R.choice(DIRS)
    you = R.choice(["geradeaus fahren", "rechts abbiegen", "links abbiegen"])
    a = "Ich muss %s Vorrang geben" % DAT[o] if d == "von rechts" else "Ich habe Vorrang"
    w = pick3(R, ["Ich muss %s Vorrang geben" % DAT[o], "Ich habe Vorrang", "Wer zuerst blinkt, fährt zuerst", "Das größere Fahrzeug fährt zuerst", "Wir beide warten"], a)
    return item("An einer Kreuzung gibt es weder Ampel noch Vorrangzeichen. Du willst %s. %s kommt %s. Was gilt?" % (you, cap(o), d), a, w,
                "Es gilt die Rechtsregel: Wer von rechts kommt, hat Vorrang. %s kommt %s." % (cap(o), d))


def turn_left(R, lv):
    o = R.choice(VEH + ["ein Radfahrer"])
    what = R.choice(["fährt geradeaus", "biegt rechts ab", "biegt links ab"])
    if what == "biegt links ab":
        a = "Wir dürfen beide abbiegen und fahren voreinander vorbei"
    else:
        a = "Ich muss %s Vorrang geben" % DAT[o]
    w = pick3(R, ["Ich muss %s Vorrang geben" % DAT[o], "Ich habe Vorrang", "Wir dürfen beide abbiegen und fahren voreinander vorbei", "Wer zuerst blinkt, fährt zuerst"], a)
    return item("Du willst an einer Kreuzung links abbiegen. %s kommt dir entgegen und %s. Was gilt?" % (cap(o), what), a, w,
                "Linksabbieger geben dem Gegenverkehr Vorrang, der geradeaus fährt oder rechts abbiegt. Biegen beide links ab, fahren sie voreinander vorbei.")


EXITS = ["aus einer Garagenausfahrt", "von einem Feldweg", "von einem Supermarktparkplatz", "aus einer Tankstelle", "aus einem Hof", "von einem Forstweg"]


def from_property(R, lv):
    e = R.choice(EXITS)
    o = R.choice(VEH + ["ein Radfahrer"])
    d = R.choice(DIRS + ["von vorne"])
    a = "Ich muss %s Vorrang geben" % DAT[o]
    w = pick3(R, [a, "Ich habe Vorrang, weil %s %s kommt" % (o, d), "Wer zuerst da ist, fährt zuerst", "Ich darf fahren, wenn ich hupe"], a)
    return item("Du fährst %s auf die Straße. %s kommt %s. Was gilt?" % (e, cap(o), d), a, w,
                "Wer %s kommt, hat gegenüber dem Verkehr auf der Straße keinen Vorrang, auch nicht gegenüber Fahrzeugen von links." % e)


RAIL = [("Die Schranken beginnen sich zu senken.", "Anhalten"), ("Das rote Licht blinkt, aber kein Zug ist zu sehen.", "Anhalten"),
        ("Die Schranken sind offen, kein Licht leuchtet, die Sicht ist frei.", "Vorsichtig überqueren"),
        ("Ein Zug ist vorbeigefahren, die Schranken bleiben geschlossen.", "Warten, bis die Schranken ganz offen sind"),
        ("Hinter der Eisenbahnkreuzung staut sich der Verkehr.", "Vor der Eisenbahnkreuzung warten, bis hinter ihr genug Platz ist"),
        ("An einer Eisenbahnkreuzung ohne Schranken und ohne Licht hörst du einen Zug pfeifen.", "Anhalten und den Zug vorbeifahren lassen")]


def rail(R, lv):
    s, a = R.choice(RAIL)
    w = pick3(R, [x[1] for x in RAIL] + ["Rasch hinüberfahren, bevor der Zug kommt", "Zwischen den Schranken durchfahren"], a)
    return item(s + " Was tust du?", a, w, "An Eisenbahnkreuzungen haben Züge immer Vorrang. Bei Rotlicht oder Schranken anhalten; nie auf den Schienen stehen bleiben.")


TRAM = [("Eine Straßenbahn kommt von links, es gibt weder Ampel noch Vorrangzeichen.", "Die Straßenbahn fahren lassen"),
        ("Ein Linienbus blinkt im Ortsgebiet an einer Haltestelle links, um abzufahren.", "Dem Bus das Abfahren ermöglichen"),
        ("Ein Rettungsauto mit Blaulicht und Folgetonhorn kommt von hinten.", "Platz machen und, wenn nötig, anhalten"),
        ("Ein Feuerwehrauto mit Blaulicht und Folgetonhorn kommt dir an einer Kreuzung bei deinem Grün entgegen.", "Anhalten und das Feuerwehrauto fahren lassen"),
        ("Eine Straßenbahn hält in der Fahrbahnmitte, Fahrgäste steigen aus.", "Anhalten und die Fahrgäste nicht gefährden")]


def special(R, lv):
    s, a = R.choice(TRAM)
    w = pick3(R, [x[1] for x in TRAM] + ["Mit normaler Geschwindigkeit weiterfahren", "Hupen, damit die anderen warten"], a)
    return item(s + " Was ist richtig?", a, w, "Schienenfahrzeuge, Einsatzfahrzeuge und abfahrende Linienbusse im Ortsgebiet verlangen besondere Rücksicht.")


# ================================================================ Geschwindigkeit, Abstand und Anhalteweg
GS_QA = [
    ("Wie berechnest du den Reaktionsweg (Faustformel)?", "Geschwindigkeit in km/h ÷ 10 × 3", ["(km/h ÷ 10)²", "km/h × 3", "km/h ÷ 3"], "Reaktionsweg in Metern: km/h ÷ 10 × 3."),
    ("Wie berechnest du den Bremsweg bei einer normalen Bremsung (Faustformel)?", "(Geschwindigkeit ÷ 10)²", ["Geschwindigkeit ÷ 10 × 3", "Geschwindigkeit × 2", "Geschwindigkeit ÷ 2"],
     "Bremsweg in Metern: (km/h ÷ 10) mal (km/h ÷ 10)."),
    ("Wie berechnest du den Bremsweg bei einer Gefahrenbremsung (Faustformel)?", "(Geschwindigkeit ÷ 10)² ÷ 2", ["(Geschwindigkeit ÷ 10)² × 2", "Geschwindigkeit ÷ 10 × 3", "Geschwindigkeit ÷ 2"],
     "Bei einer Gefahrenbremsung ist der Bremsweg etwa halb so lang."),
    ("Was ist der Anhalteweg?", "Reaktionsweg plus Bremsweg", ["Nur der Bremsweg", "Nur der Reaktionsweg", "Bremsweg minus Reaktionsweg"], "Anhalteweg = Reaktionsweg + Bremsweg."),
    ("Wie verändert sich der Bremsweg, wenn du doppelt so schnell fährst?", "Er wird etwa viermal so lang", ["Er wird doppelt so lang", "Er bleibt gleich", "Er wird dreimal so lang"],
     "Der Bremsweg wächst mit dem Quadrat der Geschwindigkeit."),
    ("Welchen Abstand empfiehlt man zum vorausfahrenden Fahrzeug?", "Mindestens zwei Sekunden", ["Eine halbe Sekunde", "Eine Wagenlänge", "Zehn Meter bei jeder Geschwindigkeit"],
     "Mit der Zwei-Sekunden-Regel hältst du genug Abstand, um rechtzeitig zu reagieren."),
    ("Wie schnell darfst du mit montierten Schneeketten höchstens fahren?", "50 km/h", ["30 km/h", "80 km/h", "100 km/h"], "Mit Schneeketten gilt höchstens 50 km/h."),
    ("Was bedeutet „Fahren auf Sicht“?", "Du musst innerhalb der Strecke anhalten können, die du überblickst", ["Du fährst immer 50 km/h", "Du schaust nur auf den Tacho", "Du fährst mit Fernlicht"],
     "Deine Geschwindigkeit muss so sein, dass du vor einem Hindernis im Sichtbereich anhalten kannst."),
    ("Was gilt, wenn auf einer Überkopfanzeige der Autobahn wegen des Immissionsschutzgesetzes Luft (IG-L) 100 km/h angezeigt wird?", "Du darfst höchstens 100 km/h fahren",
     ["Es ist nur eine Empfehlung", "Es gilt nur für Lkw", "Du darfst 130 km/h fahren"], "Angezeigte IG-L-Limits sind verbindlich."),
    ("Was verlängert den Reaktionsweg?", "Müdigkeit, Alkohol und Ablenkung", ["Gute Bremsen", "Trockene Fahrbahn", "Winterreifen"], "Wer müde, abgelenkt oder alkoholisiert ist, reagiert später."),
    ("Was verlängert den Bremsweg?", "Nasse, verschneite oder vereiste Fahrbahn und abgefahrene Reifen", ["Eine trockene Fahrbahn", "Neue Reifen", "Bergauffahren"],
     "Schlechte Haftung zwischen Reifen und Fahrbahn verlängert den Bremsweg."),
    ("Was gilt, wenn du ein langsames Fahrzeug siehst, das du bei deiner Geschwindigkeit nicht mehr rechtzeitig erkennen könntest?", "Geschwindigkeit an Sicht, Fahrbahn und Verkehr anpassen",
     ["Die erlaubte Höchstgeschwindigkeit fahren", "Mit Fernlicht blinken", "Hupen"], "Du darfst nur so schnell fahren, wie es die Verhältnisse erlauben."),
]
GS_TF = [
    "der Reaktionsweg ist etwa km/h ÷ 10 mal [3|2|10|1]",
    "der Bremsweg bei einer normalen Bremsung ist etwa (km/h ÷ 10) [zum Quadrat|mal 3|mal 2|halbiert]",
    "bei einer Gefahrenbremsung ist der Bremsweg etwa [halb so lang|doppelt so lang|gleich lang|viermal so lang]",
    "bei doppelter Geschwindigkeit wird der Bremsweg etwa [viermal|zweimal|dreimal|achtmal] so lang",
    "der Anhalteweg ist Reaktionsweg [plus|minus|mal|geteilt durch] Bremsweg",
    "mit Schneeketten darfst du höchstens [50|30|70|100] km/h fahren",
    "zum Vorderfahrzeug hältst du mindestens [zwei Sekunden|eine halbe Sekunde|zehn Sekunden|eine Wagenlänge] Abstand",
    ("auch unter der Höchstgeschwindigkeit musst du so fahren, dass du im Sichtbereich anhalten kannst", "solange du unter der Höchstgeschwindigkeit bleibst, ist jede Geschwindigkeit angepasst"),
    ("Müdigkeit verlängert den Reaktionsweg", "Müdigkeit hat keinen Einfluss auf den Reaktionsweg"),
    ("auf nasser Fahrbahn wird der Bremsweg länger", "auf nasser Fahrbahn ist der Bremsweg kürzer"),
]
V = [30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130]


def calc(R, lv):
    v = R.choice(V)
    k = R.randrange(5)
    r, b = v / 10 * 3, (v / 10) ** 2
    if k == 0:
        a, what, ex = r, "den Reaktionsweg", "%d ÷ 10 × 3 = %s m" % (v, num(r))
    elif k == 1:
        a, what, ex = b, "den Bremsweg bei normaler Bremsung", "(%d ÷ 10)² = %s m" % (v, num(b))
    elif k == 2:
        a, what, ex = b / 2, "den Bremsweg bei einer Gefahrenbremsung", "(%d ÷ 10)² ÷ 2 = %s m" % (v, num(b / 2))
    elif k == 3:
        a, what, ex = r + b, "den Anhalteweg bei normaler Bremsung", "%s m + %s m = %s m" % (num(r), num(b), num(r + b))
    else:
        a, what, ex = r + b / 2, "den Anhalteweg bei einer Gefahrenbremsung", "%s m + %s m = %s m" % (num(r), num(b / 2), num(r + b / 2))
    cand = {r, b, b / 2, r + b, r + b / 2, b * 2, r * 2, a + 10, max(1, a - 10)} - {a}
    w = sorted(cand, key=lambda x: abs(x - a))[:3]
    R.shuffle(w)
    return item("Du fährst %d km/h. Wie groß ist nach der Faustformel %s?" % (v, what), "%s m" % num(a), ["%s m" % num(x) for x in w], ex + ".")


def compare(R, lv):
    v1 = R.choice([30, 40, 50, 60])
    f = R.choice([2, 3])
    v2 = v1 * f
    if v2 > 130:
        return None
    a = "Etwa %d-mal so lang" % (f * f)
    w = ["Etwa %d-mal so lang" % x for x in (f, f + 1, f * f + 2, 2 * f * f) if x != f * f][:3]
    return item("Statt %d km/h fährst du %d km/h. Wie verändert sich der Bremsweg?" % (v1, v2), a, w,
                "Der Bremsweg wächst mit dem Quadrat: %d-fache Geschwindigkeit ergibt den %d-fachen Bremsweg." % (f, f * f))


def mps(R, lv):
    v = R.choice([36, 54, 72, 90, 108, 126])
    s = R.choice([1, 2, 3])
    m = v / 3.6 * s
    a = "%s m" % num(m)
    w = list(dict.fromkeys("%s m" % num(x) for x in (v / 3.6, m * 2, m / 2, m + 10, m + 5) if abs(x - m) > 0.1))[:3]
    return item("Du fährst %d km/h. Wie viele Meter legst du in %d Sekunde%s zurück?" % (v, s, "" if s == 1 else "n"), a, w,
                "%d km/h ÷ 3,6 = %s m pro Sekunde; mal %d = %s m." % (v, num(v / 3.6), s, num(m)))


def gap(R, lv):
    v = R.choice([50, 70, 80, 100, 130])
    a = "%s m" % num(v / 3.6 * 2)
    w = list(dict.fromkeys("%s m" % num(x) for x in (v / 3.6, v / 2, v / 3.6 * 3, v, v / 3.6 * 2 + 10) if abs(x - v / 3.6 * 2) > 0.5))[:3]
    return item("Du fährst %d km/h und hältst zwei Sekunden Abstand. Wie viele Meter sind das ungefähr?" % v, a, w,
                "%d km/h ≈ %s m/s; zwei Sekunden ≈ %s m." % (v, num(v / 3.6), num(v / 3.6 * 2)))


SIT = [("im Ortsgebiet ohne Zeichen", "50 km/h"), ("auf einer Freilandstraße ohne Zeichen", "100 km/h"), ("auf der Autobahn ohne Zeichen", "130 km/h"),
       ("mit Schneeketten", "50 km/h"), ("in einer Begegnungszone ohne Zusatztafel", "20 km/h"), ("auf der Autobahn bei einer angezeigten IG-L-Beschränkung", "100 km/h")]


def speed_sit(R, lv):
    s, a = R.choice(SIT)
    w = pick3(R, [x[1] for x in SIT] + ["80 km/h", "60 km/h", "120 km/h"], a)
    return item("Welche Höchstgeschwindigkeit gilt für dich mit dem Pkw %s?" % s, a, w, "%s gilt höchstens %s." % (cap(s), a))



CTXW = GEN + [x for x in WX if x]


def hindernis(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80, 90, 100])
    d = R.choice([10, 15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 90, 100])
    r, b = v / 10 * 3, (v / 10) ** 2 / 2
    tot = r + b
    ok = tot <= d
    a = "Ja, ich komme vor dem Hindernis zum Stehen" if ok else "Nein, der Anhalteweg ist länger als die Entfernung"
    w = [x for x in ["Ja, ich komme vor dem Hindernis zum Stehen", "Nein, der Anhalteweg ist länger als die Entfernung",
                     "Ja, weil der Bremsweg allein zählt", "Das hängt nur von den Bremsen ab"] if x != a]
    return item("Du fährst %d km/h. %d m vor dir liegt plötzlich ein Hindernis. Reicht der Anhalteweg mit Gefahrenbremsung nach der Faustformel?" % (v, d), a, w,
                "Reaktionsweg %s m + Bremsweg %s m = %s m; das Hindernis ist %d m entfernt." % (num(r), num(b), num(tot), d))


def reaktion(R, lv):
    v = R.choice([36, 50, 54, 72, 80, 90, 100, 108])
    t = R.choice([1, 1.5, 2, 3])
    why = {1: "Du bist ausgeruht", 1.5: "Du bist etwas abgelenkt", 2: "Du bist müde", 3: "Du schaust kurz auf das Handy"}[t]
    m = v / 3.6 * t
    a = "Etwa %s m" % num(round(m))
    w = list(dict.fromkeys("Etwa %s m" % num(round(x)) for x in (v / 3.6, m * 2, m / 2, v / 10 * 3, m + 15) if abs(round(x) - round(m)) > 1))[:3]
    if len(w) < 3:
        return None
    return item("%s und reagierst erst nach %s Sekunden. Du fährst %d km/h. Wie weit fährst du ungebremst?" % (why, num(t), v), a, w,
                "%d km/h ≈ %s m/s; mal %s s ≈ %s m." % (v, num(v / 3.6), num(t), num(round(m))))


def abstand_s(R, lv):
    v = R.choice([36, 54, 72, 90, 108, 126])
    d = R.choice([10, 15, 20, 30, 40, 50, 60, 70])
    s = d / (v / 3.6)
    ok = s >= 2
    a = "%s Sekunden – %s" % (num(s), "genug" if ok else "zu wenig")
    w = list(dict.fromkeys("%s Sekunden – %s" % (num(x), "genug" if x >= 2 else "zu wenig") for x in (s * 2, s / 2, s + 1, max(0.3, s - 1), s * 3) if abs(x - s) > 0.05))
    w = [x for x in w if x != a][:3]
    return item("Du fährst %d km/h, das Auto vor dir ist %d m entfernt. Wie viele Sekunden Abstand sind das, und reicht das nach der Zwei-Sekunden-Regel?" % (v, d), a, w,
                "%d km/h ≈ %s m/s. %d m ÷ %s m/s ≈ %s s." % (v, num(v / 3.6), d, num(v / 3.6), num(s)))


# ================================================================ Überholen, Fahrstreifen und Autobahn
UB_QA = [
    ("Auf welcher Seite überholst du grundsätzlich?", "Links", ["Rechts", "Auf beiden Seiten gleich", "Auf dem Pannenstreifen"], "Überholt wird grundsätzlich links."),
    ("Wann darfst du ein Fahrzeug rechts überholen?", "Wenn es sich zum Linksabbiegen eingeordnet hat", ["Immer auf der Autobahn", "Wenn es zu langsam fährt", "Nie"],
     "Ein Fahrzeug, das links eingeordnet abbiegen will, darfst du rechts überholen; ebenso Straßenbahnen."),
    ("Wie viel Seitenabstand musst du beim Überholen von Radfahrern im Ortsgebiet mindestens halten?", "1,5 Meter", ["0,5 Meter", "1 Meter", "3 Meter"],
     "Im Ortsgebiet mindestens 1,5 m, außerhalb mindestens 2 m."),
    ("Wie viel Seitenabstand musst du beim Überholen von Radfahrern außerhalb des Ortsgebiets mindestens halten?", "2 Meter", ["1 Meter", "1,5 Meter", "50 Zentimeter"],
     "Außerhalb des Ortsgebiets mindestens 2 m Seitenabstand."),
    ("Wann musst du auf der Autobahn eine Rettungsgasse bilden?", "Sobald der Verkehr stockt oder sich staut, auch ohne Einsatzfahrzeug", ["Erst wenn das Folgetonhorn zu hören ist", "Nur auf Anordnung der Polizei", "Nie"],
     "Die Rettungsgasse bildest du schon bei stockendem Verkehr."),
    ("Wie bildest du die Rettungsgasse auf einer dreispurigen Autobahn, wenn du ganz links fährst?", "Nach links ausweichen", ["Nach rechts ausweichen", "In der Mitte bleiben", "Auf den Pannenstreifen fahren"],
     "Der linke Fahrstreifen weicht nach links aus, alle anderen nach rechts."),
    ("Was ist das Reißverschlusssystem?", "Bei einem endenden Fahrstreifen wechselt man erst kurz vor der Verengung und abwechselnd", ["Man wechselt sofort beim ersten Hinweis", "Der durchgehende Fahrstreifen hat immer Vorrang, niemand lässt einfädeln", "Nur Lkw dürfen einfädeln"],
     "Abwechselnd, kurz vor der Verengung: so fließt der Verkehr am besten."),
    ("Was ist auf Autobahnen verboten?", "Wenden und Rückwärtsfahren", ["Überholen", "Rechts fahren", "Den Tempomat benutzen"], "Auf Autobahnen sind Wenden und Rückwärtsfahren verboten."),
    ("Wann darfst du den Pannenstreifen befahren?", "Bei einer Panne oder wenn es durch Zeichen erlaubt ist", ["Wenn ich es eilig habe", "Zum Überholen", "Im Stau immer"],
     "Der Pannenstreifen ist für Notfälle da."),
    ("Was tust du, wenn im Radio vor einem Geisterfahrer auf deiner Strecke gewarnt wird?", "Rechts fahren, nicht überholen und die Geschwindigkeit verringern",
     ["Auf den linken Fahrstreifen wechseln", "Auf dem Pannenstreifen wenden", "Lichthupe geben und schneller fahren"], "So bleibst du möglichst weit weg vom Geisterfahrer."),
    ("Wann ist Überholen verboten?", "Wenn du die Strecke nicht überblicken kannst, etwa vor Kuppen und unübersichtlichen Kurven", ["Bei Tageslicht", "Auf geraden Straßen", "Wenn der Gegenverkehr weit weg ist"],
     "Ohne ausreichende Sicht darfst du nicht überholen."),
    ("Was gilt für das Rechtsfahrgebot?", "Du fährst so weit rechts, wie es zumutbar und ohne Gefährdung möglich ist", ["Du fährst immer in der Mitte", "Auf der Autobahn links bleiben", "Nur Lkw fahren rechts"],
     "In Österreich fährst du grundsätzlich rechts."),
]
UB_TF = [
    "überholt wird grundsätzlich [links|rechts|auf dem Pannenstreifen|auf beiden Seiten]",
    "Radfahrer überholst du im Ortsgebiet mit mindestens [1,5 m|0,5 m|1 m|3 m] Seitenabstand",
    "Radfahrer überholst du außerhalb des Ortsgebiets mit mindestens [2 m|1 m|1,5 m|0,5 m] Seitenabstand",
    "bei der Rettungsgasse weicht der linke Fahrstreifen nach [links|rechts|vorne|gar nicht] aus",
    "die Rettungsgasse bildest du schon bei [stockendem Verkehr|freier Fahrt|Nacht|Regen]",
    "beim Reißverschlusssystem wechselst du [kurz vor der Verengung|beim ersten Hinweisschild|gar nicht|nach der Verengung]",
    "auf Autobahnen sind Wenden und [Rückwärtsfahren|Überholen|Rechtsfahren|Blinken] verboten",
    "bei einer Geisterfahrer-Warnung fährst du [rechts|links|auf dem Pannenstreifen|in der Mitte]",
    ("ein links eingeordnetes Fahrzeug darfst du rechts überholen", "auf der Autobahn darfst du immer rechts überholen"),
    ("vor einer Kuppe ohne Sicht darfst du nicht überholen", "vor einer Kuppe darfst du überholen, wenn du schnell bist"),
]
LANE_NAMES = {2: ["linken", "rechten"], 3: ["linken", "mittleren", "rechten"], 4: ["ganz linken", "zweiten von links", "dritten von links", "ganz rechten"]}


def gasse(R, lv):
    n = R.choice([2, 3, 4])
    i = R.randrange(n)
    a = "Nach links" if i == 0 else "Nach rechts"
    w = pick3(R, ["Nach links", "Nach rechts", "Auf den Pannenstreifen", "In der Mitte bleiben", "Anhalten und aussteigen"], a)
    return item("Du fährst auf einer Autobahn mit %d Fahrstreifen in deiner Richtung auf dem %s Fahrstreifen. Der Verkehr stockt. Wohin fährst du für die Rettungsgasse?"
                % (n, LANE_NAMES[n][i]), a, w, "Der Verkehr auf dem ganz linken Fahrstreifen weicht nach links aus, alle anderen nach rechts.")


RIGHT = [("Das Fahrzeug vor dir hat links geblinkt und sich zum Linksabbiegen eingeordnet.", True),
         ("Vor dir fährt eine Straßenbahn.", True),
         ("Auf der Autobahn fährt links ein langsames Auto, rechts ist frei.", False),
         ("Ein Lkw fährt auf der Freilandstraße langsam vor dir, rechts ist ein breiter Rand.", False),
         ("Auf der Autobahn stockt der Verkehr auf allen Fahrstreifen und der rechte Fahrstreifen kommt etwas schneller voran.", True)]


def right_over(R, lv):
    s, ok = R.choice(RIGHT)
    a = "Ja" if ok else "Nein"
    w = [x for x in ["Ja", "Nein", "Ja, wenn ich hupe", "Nur nachts"] if x != a]
    return item(s + " Darfst du rechts vorbeifahren?", a, w,
                "Rechts überholen darfst du links eingeordnete Fahrzeuge und Straßenbahnen. Bei stockendem Kolonnenverkehr darfst du rechts schneller vorankommen. "
                "Sonst wird links überholt.")


def ov_calc(R, lv):
    v1 = R.choice([50, 60, 70, 80])
    dv = R.choice([10, 15, 20, 30])
    L = R.choice([40, 50, 60, 70])
    t = L / (dv / 3.6)
    v2 = v1 + dv
    d = t * v2 / 3.6
    a = "Etwa %d m" % round(d)
    w = list(dict.fromkeys("Etwa %d m" % round(x) for x in (L, d / 2, d * 1.5, d + 100) if abs(round(x) - round(d)) > 5))[:3]
    return item("Du überholst mit %d km/h einen Lkw, der %d km/h fährt. Du musst %d m mehr zurücklegen als er. Wie lang ist ungefähr deine Überholstrecke?"
                % (v2, v1, L), a, w,
                "Geschwindigkeitsunterschied %d km/h ≈ %s m/s. Zeit: %d ÷ %s ≈ %s s. Strecke: %s s × %s m/s ≈ %d m."
                % (dv, num(dv / 3.6), L, num(dv / 3.6), num(t), num(t), num(v2 / 3.6), round(d)))


def radabstand(R, lv):
    wo = R.choice(["im Ortsgebiet", "auf einer Freilandstraße"])
    need = 1.5 if wo == "im Ortsgebiet" else 2.0
    road = R.choice([5.5, 6.0, 6.5, 7.0])
    rad = R.choice([0.8, 1.0])
    car = 1.8
    left = road / 2
    pos = rad + need + car
    ok = pos <= road
    a = "Nur wenn ich dafür über die Fahrbahnmitte fahren kann und kein Gegenverkehr kommt" if pos > left else "Ja, mit mindestens %s m Abstand" % num(need)
    w = pick3(R, ["Nur wenn ich dafür über die Fahrbahnmitte fahren kann und kein Gegenverkehr kommt", "Ja, mit mindestens %s m Abstand" % num(need),
                  "Ja, mit 50 cm Abstand reicht es", "Ja, wenn ich vorher hupe"], a)
    if not ok and pos > left:
        pass
    return item("Du fährst %s auf einer %s m breiten Straße hinter einem Radfahrer, der %s m vom Rand fährt. Dein Auto ist 1,8 m breit. Darfst du ihn auf deiner Fahrbahnhälfte überholen?"
                % (wo, num(road), num(rad)), a, w,
                "%s brauchst du mindestens %s m Seitenabstand: %s + %s + 1,8 = %s m. Deine Fahrbahnhälfte ist %s m breit."
                % (cap(wo), num(need), num(rad), num(need), num(pos), num(left)))


NO_OV = [("vor einer Kuppe, hinter der du die Straße nicht siehst", False), ("in einer unübersichtlichen Kurve", False),
         ("auf einer geraden Freilandstraße mit Leitlinie und freier Sicht", True), ("dort, wo eine Sperrlinie die Fahrstreifen trennt", False),
         ("unmittelbar vor einer Eisenbahnkreuzung ohne Schranken", False), ("einen Radfahrer auf gerader Straße mit 2 m Abstand und freier Gegenfahrbahn", True),
         ("bei Gegenverkehr, der dir schon nahe ist", False), ("einen Traktor auf gerader Straße mit Leitlinie und weiter Sicht", True)]


def no_over(R, lv):
    s, ok = R.choice(NO_OV)
    a = "Ja, wenn ich niemanden gefährde" if ok else "Nein"
    w = [x for x in ["Ja, wenn ich niemanden gefährde", "Nein", "Ja, wenn ich hupe", "Nur mit Lichthupe"] if x != a]
    return item("Darfst du %s überholen?" % s, a, w,
                "Überholen ist nur erlaubt, wenn die Sicht reicht, niemand gefährdet wird und keine Sperrlinie oder Eisenbahnkreuzung es verbietet.")



AUTO = [("Du hast die Ausfahrt verpasst.", "Bis zur nächsten Ausfahrt weiterfahren"),
        ("Dein Auto hat eine Panne auf der Autobahn.", "Auf den Pannenstreifen fahren, Warnweste anziehen und das Pannendreieck aufstellen"),
        ("Du wirst auf der Autobahn sehr müde.", "Beim nächsten Parkplatz oder Rastplatz eine Pause machen"),
        ("Vor dir bildet sich auf der Autobahn ein Stau.", "Warnblinkanlage einschalten, bremsen und eine Rettungsgasse bilden"),
        ("Du willst auf die Autobahn auffahren.", "Auf dem Beschleunigungsstreifen beschleunigen und dann einordnen"),
        ("Du willst die Autobahn verlassen.", "Rechtzeitig auf den rechten Fahrstreifen und erst auf dem Verzögerungsstreifen bremsen"),
        ("Ein Abschleppseil soll dein Auto auf der Autobahn ziehen.", "Nur bis zur nächsten Ausfahrt abschleppen lassen"),
        ("Im Radio wird vor einem Geisterfahrer auf deiner Strecke gewarnt.", "Rechts fahren, nicht überholen und langsamer werden")]


def autobahn(R, lv):
    s, a = R.choice(AUTO)
    w = pick3(R, [x[1] for x in AUTO] + ["Auf dem Pannenstreifen wenden", "Rückwärts zur Ausfahrt fahren"], a)
    return item(s + " Was ist richtig?", a, w, "Auf Autobahnen sind Wenden und Rückwärtsfahren verboten; Pannenstreifen nur in Notfällen. %s." % a)


AB_VEH = [("ein Pkw", True), ("ein Moped mit 45 km/h Bauartgeschwindigkeit", False), ("ein Traktor mit 40 km/h", False), ("ein Motorrad mit 125 cm³", True),
          ("ein Fahrrad", False), ("ein Lkw mit Vignette bzw. GO-Box", True), ("ein Mopedauto", False), ("ein Wohnmobil", True)]


def ab_veh(R, lv):
    v, ok = R.choice(AB_VEH)
    a = "Ja" if ok else "Nein"
    w = [x for x in ["Ja", "Nein", "Nur auf dem Pannenstreifen", "Nur nachts"] if x != a]
    return item("Darf %s auf der Autobahn fahren?" % v, a, w, "Autobahnen dürfen nur Kraftfahrzeuge mit einer Bauartgeschwindigkeit von mehr als 60 km/h benützen.")


ORD = ["in den Spiegel schauen", "blinken", "über die Schulter schauen", "den Fahrstreifen wechseln"]


def wechsel(R, lv):
    i = R.randrange(3)
    a = cap(ORD[i + 1])
    w = [cap(x) for x in ORD if x != ORD[i + 1]][:3]
    return item("Du willst den Fahrstreifen wechseln. Was kommt direkt nach „%s“?" % ORD[i], a, w,
                "Die richtige Reihenfolge: in den Spiegel schauen, blinken, Schulterblick, dann wechseln.")


ZIP = [("Der rechte Fahrstreifen endet in 800 m, du fährst rechts.", "Bis kurz vor die Verengung weiterfahren und dort abwechselnd einfädeln"),
       ("Der linke Fahrstreifen endet in 500 m, du fährst links.", "Bis kurz vor die Verengung weiterfahren und dort abwechselnd einfädeln"),
       ("Du fährst auf dem durchgehenden Fahrstreifen, rechts endet ein Fahrstreifen.", "Einem Fahrzeug vom endenden Fahrstreifen das Einordnen ermöglichen"),
       ("Kurz vor der Verengung will sich ein Auto vor dir einordnen, vor dir hat sich schon eines eingeordnet.", "Abwechselnd: diesmal nicht, sondern das nächste Fahrzeug einordnen lassen")]


def zipper(R, lv):
    s, a = R.choice(ZIP)
    w = pick3(R, [x[1] for x in ZIP] + ["Sofort beim ersten Hinweis wechseln", "Niemanden einordnen lassen", "Auf dem Pannenstreifen vorbeifahren"], a)
    return item(s + " Was ist richtig?", a, w, "Beim Reißverschlusssystem wechselt man erst kurz vor der Verengung und abwechselnd.")



RADF = ["einen Radfahrer", "eine Radfahrerin", "ein Kind auf dem Fahrrad", "eine Gruppe von Radfahrern hintereinander", "einen Rennradfahrer"]


def radabst2(R, lv):
    wo = R.choice(["im Ortsgebiet", "auf einer Freilandstraße"])
    need = 1.5 if wo == "im Ortsgebiet" else 2.0
    d = R.choice([0.5, 0.8, 1.0, 1.2, 1.5, 1.8, 2.0, 2.5])
    who = R.choice(RADF)
    v = R.choice([50, 60, 80, 100]) if wo != "im Ortsgebiet" else R.choice([40, 50])
    ok = d >= need
    a = "Ja, der Abstand reicht" if ok else "Nein, ich brauche mindestens %s m" % num(need)
    w = [x for x in ["Ja, der Abstand reicht", "Nein, ich brauche mindestens %s m" % num(need), "Ja, wenn ich vorher hupe", "Nein, Radfahrer darf man nie überholen"] if x != a]
    return item("Du fährst %s mit %d km/h und willst %s mit %s m Seitenabstand überholen. Ist das erlaubt?" % (wo, v, who, num(d)), a, w,
                "Beim Überholen von Radfahrern gilt mindestens 1,5 m Seitenabstand im Ortsgebiet und 2 m außerhalb (bei höchstens 30 km/h darf er kleiner sein).")


OV_SIGN = [("ein Lkw", False), ("ein Traktor", False), ("ein Pkw", False), ("ein Bus", False), ("ein Motorrad", True), ("ein Radfahrer", True),
           ("ein Moped", True), ("ein Pkw mit Anhänger", False), ("ein Lieferwagen", False), ("eine Radfahrerin", True)]


def ov_sign(R, lv):
    v, ok = R.choice(OV_SIGN)
    a = "Ja, wenn es sonst sicher und erlaubt ist" if ok else "Nein"
    w = [x for x in ["Ja, wenn es sonst sicher und erlaubt ist", "Nein", "Ja, aber nur rechts", "Nur mit Lichthupe"] if x != a]
    return item(S.one("ueberholverbot") + "Hier gilt dieses Zeichen. Vor dir fährt langsam %s. Darfst du überholen?" % v, a, w,
                "Das Zeichen „Überholen verboten“ verbietet das Überholen mehrspuriger Kraftfahrzeuge. Einspurige Fahrzeuge wie Motorräder, Mopeds oder Fahrräder "
                "darfst du überholen, wenn genug Platz und Sicht ist.")


# ================================================================ Halten, Parken und Wenden
HP_QA = [
    ("Wie weit vor einem Schutzweg ohne Ampel ist Halten und Parken verboten?", "5 Meter", ["1 Meter", "10 Meter", "20 Meter"],
     "Auf und 5 m vor Schutzwegen (ohne Ampel) ist Halten und Parken verboten."),
    ("Wie weit vom nächsten Schnittpunkt der Fahrbahnränder an einer Kreuzung ist Halten und Parken verboten?", "Weniger als 5 Meter", ["Weniger als 1 Meter", "Weniger als 20 Meter", "Weniger als 50 Meter"],
     "Im Bereich von weniger als 5 m vom Schnittpunkt der Fahrbahnränder darfst du weder halten noch parken."),
    ("Wo darfst du nicht halten?", "Auf Schutzwegen, Eisenbahnkreuzungen und in Kurven ohne Sicht", ["Auf einem Parkplatz", "Am rechten Fahrbahnrand einer breiten Straße", "In einer Parkbucht"],
     "Halten ist dort verboten, wo es den Verkehr gefährdet."),
    ("Wo ist das Parken verboten?", "Vor Haus- und Grundstückseinfahrten", ["Auf gekennzeichneten Parkplätzen", "In einer Parkbucht", "Am rechten Rand einer Seitenstraße"],
     "Vor Ein- und Ausfahrten darfst du nicht parken."),
    ("Wer darf auf einem Behindertenparkplatz parken?", "Wer einen Ausweis nach § 29b StVO hat", ["Jeder für kurze Zeit", "Wer nur kurz einkauft", "Ältere Menschen ohne Ausweis"],
     "Nur mit Ausweis nach § 29b StVO."),
    ("Wofür ist eine Ladezone gedacht?", "Zum Halten für Ladetätigkeiten", ["Zum Parken über Nacht", "Für Taxis allein", "Zum Wenden"],
     "In der Ladezone darfst du nur zum Be- und Entladen halten."),
    ("Auf welcher Seite der Fahrbahn parkst du auf einer Straße mit Gegenverkehr?", "Am rechten Fahrbahnrand", ["Am linken Rand", "In der Mitte", "Auf beiden Seiten nach Belieben"],
     "Bei Gegenverkehr hältst und parkst du am rechten Rand; in Einbahnstraßen auf beiden Seiten."),
    ("Darfst du auf dem Gehsteig parken?", "Nein, außer es ist durch Zeichen oder Markierungen erlaubt", ["Ja, immer", "Ja, mit zwei Rädern", "Ja, nachts"],
     "Gehsteige sind für Fußgänger; Parken nur, wo es ausdrücklich erlaubt ist."),
    ("Was ist beim Aussteigen auf der Fahrbahnseite wichtig?", "Vor dem Öffnen der Tür nach hinten schauen, besonders auf Radfahrer", ["Die Tür schnell aufreißen", "Nur nach vorne schauen", "Hupen"],
     "Niemand darf durch das Öffnen der Tür gefährdet werden."),
    ("Was tust du, bevor du dein Auto verlässt und es abstellst?", "Motor abstellen, Handbremse anziehen und das Auto gegen Wegrollen sichern", ["Motor laufen lassen", "Fenster offen lassen", "Nur das Licht ausschalten"],
     "Ein abgestelltes Auto muss gegen Wegrollen und unbefugte Benützung gesichert sein."),
    ("Wo ist Wenden verboten?", "Auf Autobahnen und wo es durch Zeichen verboten ist", ["Auf jeder Straße mit zwei Fahrstreifen", "In Wohngebieten", "Nur nachts"],
     "Auf Autobahnen und Schnellstraßen ist Wenden verboten."),
    ("Wie lange darfst du in einer Kurzparkzone parken?", "So lange, wie die Zeichen erlauben (die Höchstparkdauer)", ["Unbegrenzt", "Immer genau 15 Minuten", "Bis zum nächsten Tag"],
     "Die Höchstparkdauer der Kurzparkzone ist angezeigt."),
]
HP_TF = [
    "vor Schutzwegen ohne Ampel ist Halten und Parken [5 m|1 m|20 m|50 m] davor verboten",
    "an Kreuzungen ist Halten und Parken im Bereich von weniger als [5 m|1 m|15 m|30 m] vom Schnittpunkt der Fahrbahnränder verboten",
    "Parken ist das Stehenlassen eines Fahrzeugs für mehr als [10 Minuten|30 Minuten|eine Stunde|zwei Minuten]",
    "auf einem Behindertenparkplatz parkst du nur mit einem Ausweis nach [§ 29b StVO|dem Kraftfahrgesetz|dem Meldezettel|dem Reisepass]",
    "bei Gegenverkehr parkst du am [rechten|linken|beliebigen|mittleren] Fahrbahnrand",
    "auf Autobahnen ist Wenden [verboten|erlaubt|nachts erlaubt|im Stau erlaubt]",
    ("in einer Ladezone darfst du nur zum Be- und Entladen halten", "in einer Ladezone darfst du jederzeit parken"),
    ("vor dem Öffnen der Tür schaust du nach hinten auf Radfahrer", "beim Aussteigen musst du nicht auf den Verkehr achten"),
    ("auf Gehsteigen ist Parken nur erlaubt, wo es ausdrücklich gestattet ist", "auf Gehsteigen darfst du immer parken"),
]
SPOTS = [("direkt vor einer Hauseinfahrt", False), ("auf einem Schutzweg", False), ("3 Meter vor einem Schutzweg ohne Ampel", False), ("auf einer Eisenbahnkreuzung", False),
         ("2 Meter vom Schnittpunkt der Fahrbahnränder an einer Kreuzung", False), ("in einer gekennzeichneten Parkbucht", True), ("am rechten Rand einer breiten Seitenstraße", True),
         ("auf dem Gehsteig ohne Zeichen", False), ("auf einem Behindertenparkplatz ohne Ausweis", False), ("10 Meter nach einer Kreuzung am rechten Rand", True),
         ("in einer Ladezone über Nacht", False), ("auf einem Parkplatz in einer Kurzparkzone mit gültigem Parkschein", True)]


def park_where(R, lv):
    s, ok = R.choice(SPOTS)
    a = "Ja" if ok else "Nein"
    w = [x for x in ["Ja", "Nein", "Ja, mit Warnblinkanlage", "Ja, wenn ich im Auto bleibe"] if x != a]
    return item("Darfst du dein Auto %s eine Stunde lang parken?" % s, a, w,
                "Parkverbote: vor Ein- und Ausfahrten, auf und 5 m vor Schutzwegen, auf Eisenbahnkreuzungen, unter 5 m vom Schnittpunkt der Fahrbahnränder, auf Gehsteigen ohne Erlaubnis.")


def park_dur(R, lv):
    t = R.choice([2, 5, 8, 9, 10, 11, 12, 15, 20, 40])
    load = R.random() < 0.3
    is_p = t > 10 and not load
    a = "Parken" if is_p else "Halten"
    w = [x for x in ["Halten", "Parken", "Weder Halten noch Parken", "Abstellen über Nacht"] if x != a]
    return item("Du bleibst %d Minuten mit deinem Auto stehen%s. Ist das Halten oder Parken?" % (t, ", um Waren einzuladen" if load else ""), a, w,
                "Halten: bis 10 Minuten oder für die Dauer einer Ladetätigkeit. Parken: Stehenlassen für länger als 10 Minuten.")


def dist5(R, lv):
    d = R.choice([1, 2, 3, 4, 4.5, 5, 6, 7, 8, 10])
    wo = R.choice([("vor einem Schutzweg ohne Ampel", 5), ("vom Schnittpunkt der Fahrbahnränder an einer Kreuzung", 5)])
    ok = d >= wo[1]
    a = "Ja" if ok else "Nein, das ist zu nahe"
    w = [x for x in ["Ja", "Nein, das ist zu nahe", "Nur zum Aussteigen länger als 10 Minuten", "Nur mit Parkschein"] if x != a]
    return item("Du willst dein Auto %s m %s abstellen. Darfst du dort halten?" % (num(d), wo[0]), a, w,
                "Weniger als 5 m %s ist Halten und Parken verboten. %s m sind %s." % (wo[0], num(d), "genug" if ok else "zu wenig"))



def kp_max(R, lv):
    mx = R.choice([90, 120, 180])
    end_h = R.choice([18, 19, 20, 22])
    arr = R.choice(range(9 * 60 + 5, (end_h - 1) * 60, 13))
    lim = min(arr + mx, end_h * 60)
    a = "Bis %d.%02d Uhr" % (lim // 60, lim % 60)
    w = list(dict.fromkeys("Bis %d.%02d Uhr" % (x // 60, x % 60) for x in (arr + mx, arr + mx // 2, arr + mx + 30, end_h * 60 + 60, lim - 30) if x != lim))[:3]
    txt = "die Höchstparkdauer ist %d Minuten" % mx
    return item("Du parkst werktags um %d.%02d Uhr in einer Kurzparkzone (Mo–Fr 9–%d Uhr, %s). Bis wann darfst du dort stehen, ohne gegen die Kurzparkzone zu verstoßen?"
                % (arr // 60, arr % 60, end_h, txt), a, w,
                "Die Höchstparkdauer gilt nur während der Zeiten der Kurzparkzone. Ankunft plus %d Minuten, höchstens aber bis zum Ende der Zone um %d Uhr: %s." % (mx, end_h, a[4:]))


BERG = [("bergab am Gehsteig", "Die Vorderräder zum Gehsteig einschlagen, Handbremse anziehen und den Rückwärtsgang einlegen"),
        ("bergauf am Gehsteig", "Die Vorderräder zur Fahrbahnmitte einschlagen, Handbremse anziehen und den ersten Gang einlegen"),
        ("auf ebener Straße", "Handbremse anziehen und einen Gang einlegen oder bei Automatik P wählen")]


def berg(R, lv):
    s, a = R.choice(BERG)
    w = pick3(R, [x[1] for x in BERG] + ["Nur das Licht ausschalten", "Im Leerlauf stehen lassen"], a)
    return item("Du stellst dein Auto %s ab. Wie sicherst du es gegen Wegrollen?" % s, a, w,
                "Ein abgestelltes Fahrzeug musst du gegen Wegrollen sichern. Am Hang hilft das Einschlagen der Räder zum Gehsteig zusätzlich.")


WEND = [("auf der Autobahn", False), ("auf einer breiten Gemeindestraße mit guter Sicht und ohne Verbot", True), ("auf einem Schutzweg", False),
        ("in einer unübersichtlichen Kurve", False), ("auf einer Eisenbahnkreuzung", False), ("in einer Hofeinfahrt rückwärts, ohne andere zu gefährden", True),
        ("dort, wo ein Zeichen das Umkehren verbietet", False), ("auf einer Schnellstraße", False)]


def wenden(R, lv):
    s, ok = R.choice(WEND)
    a = "Ja, wenn ich niemanden gefährde oder behindere" if ok else "Nein"
    w = [x for x in ["Ja, wenn ich niemanden gefährde oder behindere", "Nein", "Ja, mit Warnblinkanlage", "Nur nachts"] if x != a]
    return item("Darfst du %s wenden?" % s, a, w, "Wenden ist verboten auf Autobahnen und Schnellstraßen, auf Schutzwegen und Eisenbahnkreuzungen, an unübersichtlichen Stellen und wo ein Zeichen es verbietet.")


UNITS = [
    U("vorrang-kreuzungen-und-eisenbahnkreuzungen", 1, "Vorrang an Kreuzungen, Schutzwegen und Eisenbahnkreuzungen", "Vorrang und Eisenbahnkreuzungen",
      "Führerschein-Theorie Klasse B Österreich: Rechtsregel, Linksabbiegen, Ausfahrten und Feldwege, Straßenbahn, Einsatzfahrzeuge, Linienbus, Schutzweg und Eisenbahnkreuzung. 1000 Übungsfragen.",
      "Ohne Zeichen: Rechtsregel", "Rechtsregel, Linksabbieger, Grundstücksausfahrten, Schienenfahrzeuge, Einsatzfahrzeuge, Linienbusse, Schutzwege und Eisenbahnkreuzungen.",
      "Vorrang (§ 19 StVO), Fußgänger (§ 9 StVO) und Eisenbahnkreuzungen",
      ["Ohne Ampel und Vorrangzeichen gilt die <b>Rechtsregel</b>. Linksabbieger geben dem Gegenverkehr Vorrang.",
       "Wer aus <b>Grundstücken, Garagen, Parkplätzen oder Feldwegen</b> kommt, hat keinen Vorrang. <b>Straßenbahnen</b> haben auch von links Vorrang.",
       "An <b>Schutzwegen</b> ermöglichst du Fußgängern das Überqueren. An <b>Eisenbahnkreuzungen</b> haben Züge immer Vorrang."],
      [("Du kommst von einem Feldweg, von links kommt ein Traktor auf der Straße. Wer fährt zuerst?", ["Feldwege sind wartepflichtig", "Die Rechtsregel gilt hier nicht"], "Der Traktor")],
      ["Beim Linksabbiegen den Gegenverkehr übersehen.", "Aus der Tankstelle ausfahren und auf die Rechtsregel pochen.", "Bei blinkendem Rotlicht über die Schienen fahren."],
      [("Hat ein Fahrzeug aus einer Ausfahrt Vorrang, wenn es von rechts kommt?", "Nein. Wer aus Grundstücken, Garagen oder Parkplätzen kommt, ist immer wartepflichtig."),
       ("Hat die Straßenbahn auch von links Vorrang?", "Ja, an Kreuzungen ohne Ampel und ohne Vorrangzeichen.")],
      dict(qa=VR_QA, tf=VR_TF, topic="den Vorrang"),
      [(20, ctx(crossing, WX)), (16, ctx(turn_left, WX)), (14, ctx(from_property, WX)), (12, ctx(rail, GEN)), (12, ctx(special, GEN))]),
    U("geschwindigkeit-abstand-und-anhalteweg", 2, "Geschwindigkeit, Abstand, Reaktionsweg, Bremsweg und Anhalteweg", "Geschwindigkeit und Anhalteweg",
      "Führerschein-Theorie Klasse B Österreich: Faustformeln für Reaktionsweg, Bremsweg und Anhalteweg, Zwei-Sekunden-Abstand, Fahren auf Sicht, Schneeketten 50 km/h, IG-L. 1000 Übungsfragen.",
      "Anhalteweg = Reaktionsweg + Bremsweg", "Faustformeln rechnen, Bremsweg bei doppelter Geschwindigkeit, Meter pro Sekunde, Zwei-Sekunden-Abstand und angepasste Geschwindigkeit.",
      "Fahrgeschwindigkeit (§ 20 StVO) und Sicherheitsabstand (§ 18 StVO)",
      ["Reaktionsweg: <b>km/h ÷ 10 × 3</b>. Bremsweg: <b>(km/h ÷ 10)²</b>, bei einer Gefahrenbremsung die Hälfte.",
       "Doppelte Geschwindigkeit bedeutet <b>vierfachen Bremsweg</b>. Halte mindestens <b>zwei Sekunden</b> Abstand.",
       "Du fährst <b>auf Sicht</b>: Du musst im überblickbaren Bereich anhalten können."],
      [("Anhalteweg bei 80 km/h mit normaler Bremsung?", ["Reaktionsweg 8 × 3 = 24 m", "Bremsweg 8 × 8 = 64 m"], "88 m")],
      ["Den Bremsweg bei doppelter Geschwindigkeit nur verdoppeln.", "Zu dicht auffahren.", "Bei Nebel mit der erlaubten Höchstgeschwindigkeit fahren."],
      [("Ist die Faustformel genau?", "Nein. Sie gibt eine Größenordnung; auf nasser oder glatter Fahrbahn wird der Bremsweg viel länger."),
       ("Wie viel Abstand muss ich halten?", "So viel, dass du auch bei plötzlichem Bremsen des Vorderfahrzeugs anhalten kannst; als Faustregel mindestens zwei Sekunden.")],
      dict(qa=GS_QA, tf=GS_TF, topic="den Anhalteweg und den Abstand"),
      [(22, ctx(calc, CTXW)), (8, compare), (10, ctx(mps, GEN)), (10, ctx(gap, GEN)), (8, ctx(speed_sit, GEN)), (18, ctx(hindernis, WX)), (14, reaktion), (14, abstand_s)]),
    U("ueberholen-fahrstreifen-und-autobahn", 3, "Überholen, Fahrstreifen, Rettungsgasse und Autobahn", "Überholen und Autobahn",
      "Führerschein-Theorie Klasse B Österreich: links überholen, rechts vorbei, 1,5 und 2 m Abstand zu Radfahrern, Rettungsgasse, Reißverschluss, Autobahnregeln, Geisterfahrer. 1000 Übungsfragen.",
      "Rettungsgasse: links nach links, sonst rechts", "Überholverbote, rechts vorbeifahren, Abstand zu Radfahrern, Rettungsgasse, Reißverschlusssystem, Pannenstreifen und Geisterfahrer.",
      "Überholen (§§ 15–17 StVO), Rettungsgasse (§ 46 StVO) und Autobahnen",
      ["Überholt wird <b>links</b>. Rechts vorbei darfst du an links eingeordneten Fahrzeugen und Straßenbahnen.",
       "Radfahrer überholst du mit mindestens <b>1,5 m</b> im Ortsgebiet und <b>2 m</b> außerhalb.",
       "<b>Rettungsgasse</b>: ganz links fährt nach links, alle anderen nach rechts, schon bei stockendem Verkehr."],
      [("Rettungsgasse auf vier Fahrstreifen: Du fährst auf dem zweiten von links. Wohin?", ["Nur der ganz linke Fahrstreifen weicht nach links", "Alle anderen nach rechts"], "Nach rechts")],
      ["Mit der Rettungsgasse warten, bis das Folgetonhorn zu hören ist.", "Radfahrer knapp überholen.", "Beim ersten Hinweis auf eine Verengung einfädeln."],
      [("Muss ich die Rettungsgasse auch ohne Einsatzfahrzeug bilden?", "Ja, sobald der Verkehr stockt."),
       ("Darf ich auf der Autobahn rechts überholen?", "Nein. Bei stockendem Kolonnenverkehr darfst du rechts aber schneller vorankommen als links.")],
      dict(qa=UB_QA, tf=UB_TF, topic="das Überholen und die Autobahn"),
      [(14, ctx(gasse, WX)), (12, ctx(right_over, GEN)), (10, ov_calc), (10, radabstand), (16, ctx(radabst2, WX)), (14, ctx(ov_sign, GEN)), (14, ctx(no_over, CTXW)), (14, ctx(autobahn, GEN)), (8, ab_veh), (8, ctx(wechsel, GEN)), (10, ctx(zipper, WX))]),
    U("halten-parken-und-wenden", 4, "Halten, Parken, Ladezone, Kurzparkzone und Wenden", "Halten und Parken",
      "Führerschein-Theorie Klasse B Österreich: Halten bis 10 Minuten, Parken, 5 m vor Schutzweg und Kreuzung, Einfahrten, Gehsteig, Behindertenparkplatz, Ladezone, Wenden. 1000 Übungsfragen.",
      "Halten: bis 10 Minuten", "Unterschied Halten und Parken, Abstände zu Schutzweg und Kreuzung, Parkverbote, Ladezone, Kurzparkzone, Aussteigen und Wenden.",
      "Halten und Parken (§§ 22–24 StVO) und Wenden (§ 14 StVO)",
      ["<b>Halten</b>: bis 10 Minuten oder für eine Ladetätigkeit. <b>Parken</b>: länger.",
       "Kein Halten und Parken auf und <b>5 m vor Schutzwegen</b> ohne Ampel und unter <b>5 m</b> vom Schnittpunkt der Fahrbahnränder an Kreuzungen.",
       "Nicht parken vor Ein- und Ausfahrten, auf Gehsteigen ohne Erlaubnis und auf Behindertenparkplätzen ohne Ausweis."],
      [("Du stehst 12 Minuten vor einem Geschäft, ohne zu laden. Halten oder Parken?", ["Mehr als 10 Minuten", "Keine Ladetätigkeit"], "Parken")],
      ["Für 20 Minuten im Parkverbot „kurz halten“.", "Knapp vor dem Schutzweg stehen bleiben.", "Die Tür öffnen, ohne nach Radfahrern zu schauen."],
      [("Darf ich in zweiter Reihe parken?", "Nein. Parken ist nur am Fahrbahnrand erlaubt."),
       ("Muss ich in der Kurzparkzone immer zahlen?", "Nicht immer, aber die Höchstparkdauer gilt immer. Ob ein Parkschein nötig ist, zeigen Zusatztafeln und die Gemeinde.")],
      dict(qa=HP_QA, tf=HP_TF, topic="das Halten und Parken"),
      [(22, ctx(park_where, CTXW)), (14, ctx(park_dur, GEN)), (16, ctx(dist5, GEN)), (16, kp_max), (10, ctx(berg, GEN)), (14, ctx(wenden, CTXW))]),
]
