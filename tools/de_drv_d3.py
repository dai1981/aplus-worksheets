# -*- coding: utf-8 -*-
"""Führerschein-Theorie Klasse B, Teil 3: Führerschein und Probezeit, Alkohol und Ablenkung, Sicherheit und schwächere Verkehrsteilnehmer,
Licht, Wetter, Technik und Unfall (drv.py de sicheres-fahren)."""
import drv
from sci_common import item
from de_drv_d1 import ctx, pick3, TAGE
from de_drv_d2 import num


def U(*a, **k):
    return drv.U("de", *a, **k)


GEN3 = ["", "Du fährst mit einem Pkw.", "Du fährst mit zwei Mitfahrern.", "Du fährst ein geliehenes Auto.", "Du bist auf dem Weg zur Arbeit.",
        "Du fährst zu Freunden.", "Du holst jemanden vom Bahnhof ab."]
GENL = ["", "Du hast den Führerschein Klasse B.", "Du fährst seit einigen Jahren Auto.", "Du willst bald die Prüfung machen.", "Du lernst gerade für die Theorieprüfung."]


# ================================================================ Führerschein, Probezeit und Punkte
FS_QA = [
    ("Wie lange dauert die Probezeit für Fahranfänger?", "Zwei Jahre", ["Ein Jahr", "Drei Jahre", "Sechs Monate"], "Die Probezeit beginnt mit der ersten Fahrerlaubnis und dauert zwei Jahre."),
    ("Auf wie viele Jahre verlängert sich die Probezeit nach einem Aufbauseminar?", "Auf vier Jahre", ["Auf drei Jahre", "Auf fünf Jahre", "Sie verlängert sich nicht"],
     "Wird in der Probezeit ein Aufbauseminar angeordnet, verlängert sich die Probezeit um zwei auf insgesamt vier Jahre."),
    ("Was folgt in der Probezeit auf einen schwerwiegenden Verstoß (A-Verstoß)?", "Ein Aufbauseminar und die Verlängerung der Probezeit",
     ["Nur ein Bußgeld", "Sofort der Entzug der Fahrerlaubnis", "Eine neue Fahrschulausbildung"],
     "Ein A-Verstoß oder zwei B-Verstöße führen zum Aufbauseminar und zur Verlängerung der Probezeit auf vier Jahre."),
    ("Wie viele weniger schwerwiegende Verstöße (B-Verstöße) führen in der Probezeit zum Aufbauseminar?", "Zwei", ["Einer", "Drei", "Fünf"],
     "Ein A-Verstoß oder zwei B-Verstöße führen zur ersten Maßnahme: dem Aufbauseminar."),
    ("Ab wie vielen Punkten in Flensburg wird die Fahrerlaubnis entzogen?", "Ab 8 Punkten", ["Ab 6 Punkten", "Ab 10 Punkten", "Ab 18 Punkten"],
     "Im Fahreignungsbewertungssystem gilt: 8 Punkte oder mehr – die Fahrerlaubnis wird entzogen."),
    ("Was passiert bei 4 bis 5 Punkten?", "Du wirst ermahnt", ["Die Fahrerlaubnis wird entzogen", "Du wirst verwarnt und musst zur MPU", "Nichts, die Punkte werden nur gespeichert"],
     "1–3 Punkte: Vormerkung. 4–5 Punkte: Ermahnung. 6–7 Punkte: Verwarnung. Ab 8 Punkten: Entzug."),
    ("Wie viele Punkte gibt es für eine Ordnungswidrigkeit ohne Fahrverbot, zum Beispiel das Handy am Steuer?", "1 Punkt", ["2 Punkte", "3 Punkte", "Keinen Punkt"],
     "Verkehrsgefährdende Ordnungswidrigkeiten ohne Fahrverbot kosten 1 Punkt, besonders schwere mit Fahrverbot 2 Punkte, Straftaten mit Entzug 3 Punkte."),
    ("Wie alt muss die Begleitperson beim begleiteten Fahren ab 17 mindestens sein?", "30 Jahre", ["18 Jahre", "21 Jahre", "25 Jahre"],
     "Begleitpersonen müssen mindestens 30 Jahre alt sein, seit mindestens 5 Jahren den Führerschein Klasse B haben und höchstens 1 Punkt in Flensburg haben."),
    ("Wie schwer darf ein Fahrzeug höchstens sein, das du mit Klasse B fahren darfst?", "3500 kg zulässige Gesamtmasse", ["2800 kg", "4250 kg", "7500 kg"],
     "Klasse B gilt für Kraftfahrzeuge bis 3500 kg zulässige Gesamtmasse und bis zu acht Sitzplätzen außer dem Fahrersitz."),
    ("Wie schwer darf ein Anhänger bei Klasse B immer sein, ohne dass du die Gesamtmasse prüfen musst?", "Bis 750 kg zulässige Gesamtmasse", ["Bis 500 kg", "Bis 1000 kg", "Bis 3500 kg"],
     "Anhänger bis 750 kg sind mit Klasse B immer erlaubt. Schwerere Anhänger nur, wenn der Zug zusammen höchstens 3500 kg hat (mit B96 bis 4250 kg)."),
    ("Wie viele Fehlerpunkte darfst du in der Theorieprüfung Klasse B höchstens haben?", "10 Fehlerpunkte", ["5 Fehlerpunkte", "15 Fehlerpunkte", "20 Fehlerpunkte"],
     "Du bestehst mit höchstens 10 Fehlerpunkten. Zwei falsche Fragen mit je 5 Punkten bedeuten aber schon „nicht bestanden“."),
    ("Wie lange ist der Kartenführerschein gültig?", "15 Jahre, dann muss er umgetauscht werden", ["Lebenslang", "5 Jahre", "10 Jahre"],
     "Seit 2013 ausgestellte Kartenführerscheine sind 15 Jahre gültig. Die Fahrerlaubnis bleibt, nur das Dokument wird erneuert."),
    ("Was ist das freiwillige Fahreignungsseminar?", "Ein Seminar, mit dem man bei 1 bis 5 Punkten einen Punkt abbauen kann",
     ["Die Pflicht bei 8 Punkten", "Die Theorieprüfung", "Eine Fahrstunde auf der Autobahn"],
     "Bei 1 bis 5 Punkten kann man freiwillig am Fahreignungsseminar teilnehmen und so einmal in fünf Jahren einen Punkt abbauen."),
]
FS_TF = [
    "die Probezeit dauert in der Regel [zwei|ein|drei|fünf] Jahre",
    "nach einem Aufbauseminar verlängert sich die Probezeit auf [vier|drei|fünf|sechs] Jahre",
    "ein A-Verstoß oder [zwei|drei|vier|fünf] B-Verstöße führen zum Aufbauseminar",
    "bei [8|6|10|12] Punkten wird die Fahrerlaubnis entzogen",
    "bei 4 bis 5 Punkten wirst du [ermahnt|verwarnt|entzogen|nicht informiert]",
    "bei 6 bis 7 Punkten wirst du [verwarnt|ermahnt|befördert|nicht informiert]",
    "Begleitpersonen beim begleiteten Fahren ab 17 müssen mindestens [30|18|21|25] Jahre alt sein",
    "Begleitpersonen dürfen höchstens [1|2|3|5] Punkt im Fahreignungsregister haben",
    "mit Klasse B darfst du Fahrzeuge bis [3500|2800|4250|7500] kg zulässige Gesamtmasse fahren",
    "Anhänger bis [750|500|1000|1500] kg zulässige Gesamtmasse sind mit Klasse B immer erlaubt",
    "mit der Schlüsselzahl B96 darf der Zug bis [4250|3500|5000|7500] kg wiegen",
    "in der Theorieprüfung Klasse B sind höchstens [10|5|15|20] Fehlerpunkte erlaubt",
    "Kartenführerscheine sind [15|5|10|30] Jahre gültig",
    "für eine Straftat mit Entzug der Fahrerlaubnis gibt es [3|1|2|5] Punkte",
    ("in der Probezeit gilt ein absolutes Alkoholverbot am Steuer", "in der Probezeit sind 0,5 Promille am Steuer erlaubt"),
]

VERST = [("21 km/h zu schnell innerorts", "A"), ("eine rote Ampel überfahren", "A"), ("mit 0,2 Promille gefahren", "A"),
         ("beim Fahren das Handy in der Hand benutzt", "A"), ("die Vorfahrt missachtet", "A"), ("auf der Autobahn bei 100 km/h nur 20 Meter Abstand gehalten", "A"),
         ("mit abgefahrenen Reifen gefahren", "B"), ("die Hauptuntersuchung um mehrere Monate überzogen", "B"), ("mit defekter Beleuchtung gefahren", "B"),
         ("das Kennzeichen war nicht lesbar", "B")]


def probezeit(R, lv):
    k = R.randrange(3)
    if k == 0:
        v, t = R.choice(VERST)
        a = "Ein schwerwiegender Verstoß (A-Verstoß)" if t == "A" else "Ein weniger schwerwiegender Verstoß (B-Verstoß)"
        w = pick3(R, ["Ein schwerwiegender Verstoß (A-Verstoß)", "Ein weniger schwerwiegender Verstoß (B-Verstoß)", "Gar kein Verstoß",
                      "Eine Straftat mit sofortigem Entzug"], a)
        return item("Du bist in der Probezeit und hast %s. Wie wird das in der Probezeit eingestuft?" % v, a, w,
                    "A-Verstöße sind schwerwiegend, etwa Geschwindigkeitsüberschreitung ab 21 km/h, Rotlicht, Alkohol, Handy oder Vorfahrt. "
                    "B-Verstöße betreffen eher den Zustand des Fahrzeugs oder Papiere.")
    if k == 1:
        nA, nB = R.choice([(1, 0), (0, 1), (0, 2), (1, 1), (2, 0), (0, 3), (0, 4), (3, 0), (1, 2), (2, 1)])
        lvl = nA + nB // 2
        stages = ["Noch keine Maßnahme", "Aufbauseminar und Verlängerung der Probezeit auf vier Jahre",
                  "Schriftliche Verwarnung und Empfehlung einer verkehrspsychologischen Beratung", "Entzug der Fahrerlaubnis"]
        a = stages[min(lvl, 3)]
        w = [x for x in stages if x != a]
        return item("In deiner Probezeit wurden %d A-Verstoß%s und %d B-Verstoß%s rechtskräftig festgestellt. Was ist die Folge in der Probezeit?"
                    % (nA, "" if nA == 1 else "e", nB, "" if nB == 1 else "e"), a, w,
                    "Ein A-Verstoß oder zwei B-Verstöße zählen jeweils als eine Stufe: 1. Aufbauseminar, 2. Verwarnung, 3. Entzug. Hier: Stufe %d." % min(lvl, 3))
    age = R.choice([24, 28, 30, 35, 45, 62])
    yrs = R.choice([2, 4, 5, 8, 20])
    pts = R.choice([0, 0, 1, 2, 3])
    OPT = ["Ja, die Begleitperson erfüllt alle Bedingungen", "Nein, die Begleitperson ist zu jung (mindestens 30 Jahre)",
           "Nein, die Begleitperson hat die Klasse B zu kurz (mindestens 5 Jahre)", "Nein, die Begleitperson hat zu viele Punkte (höchstens 1)",
           "Nein, nur Eltern dürfen begleiten"]
    a = OPT[1] if age < 30 else OPT[2] if yrs < 5 else OPT[3] if pts > 1 else OPT[0]
    w = pick3(R, OPT, a)
    return item("Du fährst begleitet ab 17. Deine Begleitperson ist %d Jahre alt, hat die Klasse B seit %d Jahren und %d Punkt%s in Flensburg. Darf sie dich begleiten?"
                % (age, yrs, pts, "" if pts == 1 else "e"), a, w,
                "Begleitpersonen müssen mindestens 30 Jahre alt sein, seit mindestens 5 Jahren die Klasse B haben und höchstens 1 Punkt haben.")


def punkte(R, lv):
    k = R.randrange(3)
    if k == 0:
        p = R.randint(1, 9)
        st = ["Vormerkung", "Ermahnung", "Verwarnung", "Entzug der Fahrerlaubnis"]
        a = st[0] if p <= 3 else st[1] if p <= 5 else st[2] if p <= 7 else st[3]
        return item("Jemand hat %d Punkt%s im Fahreignungsregister. Welche Maßnahme gilt?" % (p, "" if p == 1 else "e"), a, [x for x in st if x != a],
                    "1–3 Punkte: Vormerkung. 4–5: Ermahnung. 6–7: Verwarnung. Ab 8: Entzug der Fahrerlaubnis.")
    if k == 1:
        p = R.choice([1, 2, 3])
        y = {1: "2,5 Jahre", 2: "5 Jahre", 3: "10 Jahre"}[p]
        a = "Nach %s" % y
        w = ["Nach %s" % x for x in ("1 Jahr", "2,5 Jahre", "5 Jahre", "10 Jahre", "20 Jahre") if x != y]
        R.shuffle(w)
        what = {1: "einer Ordnungswidrigkeit mit 1 Punkt", 2: "einer Ordnungswidrigkeit mit 2 Punkten oder einer Straftat ohne Entzug",
                3: "einer Straftat mit Entzug der Fahrerlaubnis (3 Punkte)"}[p]
        return item("Wann werden Punkte nach %s in der Regel getilgt?" % what, a, w[:3],
                    "Tilgungsfristen: 1 Punkt 2,5 Jahre, 2 Punkte 5 Jahre, 3 Punkte 10 Jahre (jeweils ab Rechtskraft).")
    car = R.choice([1400, 1600, 1800, 2000, 2300, 2600, 2900])
    tr = R.choice([500, 750, 900, 1200, 1500, 1800])
    total = car + tr
    if tr <= 750:
        a, why = "Ja, mit Klasse B", "Anhänger bis 750 kg sind mit Klasse B immer erlaubt."
    elif total <= 3500:
        a, why = "Ja, mit Klasse B", "Der Zug wiegt zusammen %d kg, also höchstens 3500 kg." % total
    elif total <= 4250:
        a, why = "Nur mit der Schlüsselzahl B96", "Zusammen %d kg: mehr als 3500 kg, aber höchstens 4250 kg." % total
    else:
        a, why = "Nur mit der Klasse BE", "Zusammen %d kg: mehr als 4250 kg." % total
    w = [x for x in ["Ja, mit Klasse B", "Nur mit der Schlüsselzahl B96", "Nur mit der Klasse BE", "Nur mit der Klasse C1"] if x != a]
    return item("Dein Pkw hat eine zulässige Gesamtmasse von %d kg, der Anhänger %d kg. Darfst du den Zug mit dem Führerschein Klasse B fahren?" % (car, tr), a, w,
                why + " Für Anhänger über 750 kg gilt: Zug bis 3500 kg mit B, bis 4250 kg mit B96, darüber BE.")


def theorie(R, lv):
    pts = sorted(R.choice([[5], [5, 5], [3, 4], [2, 3, 4], [4, 4, 2], [5, 3, 2], [5, 2, 2], [2, 2, 2, 2], [3, 3, 3, 2], [4, 5], [2, 3], [5, 4, 2]]))
    tot = sum(pts)
    passed = tot <= 10 and pts.count(5) < 2
    a = "Bestanden" if passed else "Nicht bestanden"
    why = ("Höchstens 10 Fehlerpunkte, aber nicht zwei Fragen mit je 5 Punkten." if passed else
           "Zwei Fragen mit je 5 Punkten führen immer zu „nicht bestanden“." if pts.count(5) >= 2 else "Mehr als 10 Fehlerpunkte führen zu „nicht bestanden“.")
    w = ["Nicht bestanden" if passed else "Bestanden", "Bestanden, aber mit Nachprüfung", "Das entscheidet der Prüfer frei"]
    return item("In der Theorieprüfung Klasse B hast du Fragen mit diesen Fehlerpunkten falsch beantwortet: %s (zusammen %d). Ist die Prüfung bestanden?"
                % (", ".join(str(x) for x in pts), tot), a, w, why)


OFF = [("Handy am Steuer in der Hand benutzt", 1), ("Rotlichtverstoß, die Ampel war weniger als 1 Sekunde rot", 1),
       ("Rotlichtverstoß, die Ampel war schon länger als 1 Sekunde rot", 2), ("erste Fahrt mit 0,6 Promille", 2),
       ("innerorts 33 km/h zu schnell", 2), ("innerorts 23 km/h zu schnell", 1), ("außerorts 18 km/h zu schnell", 0),
       ("auf der Autobahn bei 100 km/h nur 20 m Abstand", 1), ("Vorfahrt nicht beachtet", 1), ("Straftat mit Entzug der Fahrerlaubnis", 3)]


def punkte_sum(R, lv):
    xs = R.sample(OFF, R.choice([2, 3]))
    tot = sum(x[1] for x in xs)
    st = "Vormerkung" if 1 <= tot <= 3 else "Ermahnung" if tot <= 5 else "Verwarnung" if tot <= 7 else "Entzug der Fahrerlaubnis" if tot >= 8 else "Keine Punkte"
    a = "%d Punkt%s: %s" % (tot, "" if tot == 1 else "e", st)
    cand = []
    for t in sorted({max(0, tot - 1), tot + 1, tot + 2, max(0, tot - 2), tot}):
        for s2 in ("Vormerkung", "Ermahnung", "Verwarnung", "Entzug der Fahrerlaubnis"):
            cand.append("%d Punkt%s: %s" % (t, "" if t == 1 else "e", s2))
    w = pick3(R, cand, a)
    return item("Ein Fahrer ohne Voreintragungen bekommt Punkte für diese Verstöße: %s. Wie viele Punkte hat er dann und welche Maßnahme gilt?" % "; ".join(x[0] for x in xs), a, w,
                " ".join("%s: %d Punkt%s." % (x[0][:1].upper() + x[0][1:], x[1], "" if x[1] == 1 else "e") for x in xs)
                + " Zusammen %d. Stufen: 1–3 Vormerkung, 4–5 Ermahnung, 6–7 Verwarnung, ab 8 Entzug." % tot)


# ================================================================ Alkohol, Drogen und Ablenkung
AL_QA = [
    ("Welche Promillegrenze gilt für Fahrer nach der Probezeit und ab 21 Jahren?", "0,5 Promille", ["0,0 Promille", "0,8 Promille", "1,1 Promille"],
     "Ab 0,5 Promille ist das Fahren eine Ordnungswidrigkeit: 500 €, 2 Punkte und 1 Monat Fahrverbot beim ersten Mal."),
    ("Welche Promillegrenze gilt in der Probezeit und für Fahrer unter 21 Jahren?", "0,0 Promille", ["0,3 Promille", "0,5 Promille", "0,8 Promille"],
     "Für Fahranfänger in der Probezeit und alle unter 21 gilt ein absolutes Alkoholverbot."),
    ("Ab wie viel Promille gilt man als absolut fahruntüchtig?", "Ab 1,1 Promille", ["Ab 0,5 Promille", "Ab 0,8 Promille", "Ab 1,6 Promille"],
     "Ab 1,1 Promille ist das Fahren immer eine Straftat, auch ohne Fahrfehler."),
    ("Ab wie viel Promille kann das Fahren schon eine Straftat sein?", "Ab 0,3 Promille, wenn Ausfallerscheinungen oder ein Unfall dazukommen",
     ["Erst ab 1,1 Promille", "Erst ab 2,0 Promille", "Nie, nur eine Ordnungswidrigkeit"],
     "Schon ab 0,3 Promille macht man sich strafbar, wenn man fahrunsicher fährt oder einen Unfall verursacht."),
    ("Ab wie viel Promille wird in der Regel eine MPU (Medizinisch-Psychologische Untersuchung) angeordnet?", "Ab 1,6 Promille", ["Ab 0,5 Promille", "Ab 1,1 Promille", "Ab 3,0 Promille"],
     "Wer mit 1,6 Promille oder mehr fährt, muss vor der Neuerteilung meist eine MPU bestehen."),
    ("Wie schnell baut der Körper Alkohol ungefähr ab?", "Etwa 0,1 Promille pro Stunde", ["Etwa 0,5 Promille pro Stunde", "Etwa 1 Promille pro Stunde", "Durch Kaffee sofort"],
     "Der Abbau ist langsam: etwa 0,1 bis 0,15 Promille pro Stunde. Kaffee, Duschen oder Bewegung beschleunigen ihn nicht."),
    ("Welcher THC-Grenzwert gilt für Cannabis am Steuer für erfahrene Fahrer ab 21?", "3,5 ng THC pro Milliliter Blutserum", ["0,5 ng", "10 ng", "Es gibt keinen Grenzwert"],
     "Seit 2024 gilt ein Grenzwert von 3,5 ng/ml. Für Fahranfänger in der Probezeit und unter 21 gilt ein absolutes Cannabisverbot."),
    ("Was kostet die Benutzung des Handys in der Hand beim Fahren ohne Gefährdung?", "100 € und 1 Punkt", ["55 € und kein Punkt", "250 € und 2 Punkte", "500 € und 1 Monat Fahrverbot"],
     "Handy am Steuer: 100 € und 1 Punkt, mit Gefährdung 150 €, 2 Punkte und 1 Monat Fahrverbot."),
    ("Wann solltest du auf langen Fahrten eine Pause machen?", "Spätestens alle zwei Stunden", ["Erst nach sechs Stunden", "Nur, wenn du einschläfst", "Nie, Pausen verlängern die Fahrt"],
     "Müdigkeit kommt schleichend. Spätestens alle zwei Stunden eine Pause von etwa 15 Minuten hilft."),
    ("Was hilft wirklich gegen Müdigkeit am Steuer?", "Eine Pause mit kurzem Schlaf", ["Laute Musik", "Das Fenster öffnen", "Schneller fahren"],
     "Musik und frische Luft helfen nur kurz. Gegen Müdigkeit hilft nur eine Pause, am besten mit einem kurzen Schlaf."),
    ("Was solltest du bei Medikamenten mit dem Hinweis „kann die Verkehrstüchtigkeit beeinträchtigen“ tun?", "Den Beipackzettel lesen und ärztlichen Rat einholen, bevor du fährst",
     ["Nur halb so viel nehmen", "Mit Kaffee kombinieren", "Einfach normal fahren"],
     "Manche Medikamente verlängern die Reaktionszeit. Wer fährt, muss sicher sein, dass er fahrtüchtig ist."),
]
AL_TF = [
    "für Fahrer ab 21 nach der Probezeit gilt eine Grenze von [0,5|0,8|0,3|1,1] Promille",
    "in der Probezeit gilt eine Grenze von [0,0|0,3|0,5|0,8] Promille",
    "ab [1,1|0,5|0,8|2,0] Promille ist man absolut fahruntüchtig",
    "ab [1,6|1,1|0,8|3,0] Promille wird in der Regel eine MPU angeordnet",
    "der Körper baut etwa [0,1|0,5|1,0|2,0] Promille pro Stunde ab",
    "der THC-Grenzwert für erfahrene Fahrer ab 21 liegt bei [3,5|0,5|10|35] ng/ml",
    "Handy am Steuer kostet ohne Gefährdung [100|55|250|500] Euro",
    "auf langen Fahrten solltest du spätestens alle [zwei|sechs|vier|acht] Stunden eine Pause machen",
    "schon ab [0,3|0,8|1,1|1,6] Promille ist Fahren mit Ausfallerscheinungen eine Straftat",
    "Alkohol verlängert vor allem die [Reaktionszeit|Lebensdauer der Reifen|Bremsscheiben|Tankfüllung]",
    "Kaffee [beschleunigt den Alkoholabbau nicht|halbiert den Promillewert|macht sofort nüchtern|baut Alkohol doppelt so schnell ab]",
    "Radarwarner im Auto zu benutzen ist [verboten|erlaubt|nur nachts erlaubt|in der Probezeit erlaubt]",
    ("Alkohol führt oft zu Selbstüberschätzung und Tunnelblick", "Alkohol verbessert das Reaktionsvermögen"),
    ("für Fahranfänger und unter 21 gilt auch für Cannabis ein absolutes Verbot", "für Fahranfänger gilt bei Cannabis der Grenzwert 10 ng/ml"),
]

DRINKS = [("ein Glas Bier (0,3 l, 5 %)", 300, 5), ("eine Flasche Bier (0,5 l, 5 %)", 500, 5), ("ein Glas Wein (0,2 l, 12 %)", 200, 12),
          ("ein Glas Sekt (0,1 l, 11 %)", 100, 11), ("ein Schnaps (2 cl, 40 %)", 20, 40), ("ein Radler (0,5 l, 2,5 %)", 500, 2.5)]


def gram(ml, vol):
    return ml * vol / 100 * 0.8


def widmark(R, lv):
    k = R.randrange(3)
    if k == 0:
        d, ml, vol = R.choice(DRINKS)
        g = gram(ml, vol)
        a = "Etwa %s g Alkohol" % num(g)
        w = ["Etwa %s g Alkohol" % num(x) for x in sorted({round(g * 2, 1), round(g / 2, 1), round(ml * vol / 100, 1), round(g + 8, 1)}) if abs(x - g) > 0.4]
        R.shuffle(w)
        return item("Wie viel reiner Alkohol steckt ungefähr in %s? (Faustformel: Milliliter × Volumenprozent ÷ 100 × 0,8)" % d, a, w[:3],
                    "%d ml × %s %% ÷ 100 × 0,8 = %s g Alkohol." % (ml, num(vol), num(g)))
    if k == 1:
        d, ml, vol = R.choice(DRINKS[:4])
        n = R.choice([2, 3, 4])
        kg = R.choice([55, 60, 70, 80, 90])
        sex, r = R.choice([("ein Mann", 0.7), ("eine Frau", 0.6)])
        g = gram(ml, vol) * n
        p = g / (kg * r)
        a = "Etwa %s Promille" % num(round(p, 1))
        cand = {round(p * 2, 1), round(p / 2, 1), round(p + 0.4, 1), round(max(0.1, p - 0.3), 1), round(g / kg, 1)}
        w = ["Etwa %s Promille" % num(x) for x in sorted(cand) if abs(x - round(p, 1)) > 0.05 and x > 0]
        R.shuffle(w)
        if len(w) < 3:
            return None
        return item("%s mit %d kg trinkt %d × %s, insgesamt %s g Alkohol. Wie hoch ist der Blutalkohol nach der Widmark-Faustformel höchstens "
                    "(Gramm ÷ (Körpergewicht × %s))?" % (sex.capitalize(), kg, n, d, num(g), num(r)), a, w[:3],
                    "%s g ÷ (%d × %s) ≈ %s Promille. Das ist nur eine Schätzung; wer fährt, trinkt am besten gar nicht." % (num(g), kg, num(r), num(round(p, 1))))
    p = R.choice([0.4, 0.5, 0.6, 0.8, 1.0, 1.2])
    h = round(p / 0.1)
    a = "Etwa %d Stunden" % h
    w = ["Etwa %d Stunden" % x for x in sorted({max(1, h // 2), h * 2, 1, h + 3}) if x != h]
    R.shuffle(w)
    return item("Jemand hat um Mitternacht %s Promille. Wie lange dauert es ungefähr, bis der Alkohol abgebaut ist, wenn der Körper etwa 0,1 Promille pro Stunde abbaut?"
                % num(p), a, w[:3], "%s Promille ÷ 0,1 pro Stunde = etwa %d Stunden. Kaffee oder Schlaf beschleunigen den Abbau nicht." % (num(p), h))


def promille(R, lv):
    p = R.choice([0.0, 0.2, 0.3, 0.4, 0.5, 0.6, 0.9, 1.2, 1.7])
    who = R.choice([("in der Probezeit", True), ("20 Jahre alt und seit drei Jahren Fahrer", True), ("35 Jahre alt und fährst seit zehn Jahren", False),
                    ("26 Jahre alt, die Probezeit ist vorbei", False)])
    nov = who[1]
    if p == 0:
        a = "Nichts, mit 0,0 Promille darfst du fahren"
    elif p >= 1.1:
        a = "Eine Straftat: absolute Fahruntüchtigkeit"
    elif nov:
        a = "Ein Verstoß gegen das Alkoholverbot für Fahranfänger und junge Fahrer"
    elif p >= 0.5:
        a = "Eine Ordnungswidrigkeit nach der 0,5-Promille-Grenze"
    else:
        a = "Nichts, solange keine Ausfallerscheinungen vorliegen"
    w = pick3(R, ["Nichts, mit 0,0 Promille darfst du fahren", "Eine Straftat: absolute Fahruntüchtigkeit",
                  "Ein Verstoß gegen das Alkoholverbot für Fahranfänger und junge Fahrer", "Eine Ordnungswidrigkeit nach der 0,5-Promille-Grenze",
                  "Nichts, solange keine Ausfallerscheinungen vorliegen"], a)
    return item("Du bist %s und wirst mit %s Promille am Steuer kontrolliert, ohne Fahrfehler. Was liegt vor?" % (who[0], num(p)), a, w,
                "0,0 Promille für Fahranfänger und unter 21. Sonst 0,5 Promille als Grenze für die Ordnungswidrigkeit; ab 0,3 Promille mit Ausfallerscheinungen und ab 1,1 Promille immer Straftat.")


DIST = [("das Handy in der Hand hältst und eine Nachricht liest", "Verboten"), ("über die Freisprecheinrichtung telefonierst, ohne das Handy in die Hand zu nehmen", "Erlaubt"),
        ("an einer roten Ampel mit laufendem Motor das Handy in die Hand nimmst", "Verboten"),
        ("bei ausgeschaltetem Motor am Straßenrand parkst und telefonierst", "Erlaubt"),
        ("das fest eingebaute Navi per Sprachbefehl bedienst", "Erlaubt"), ("während der Fahrt eine lange Adresse ins Navi tippst", "Verboten"),
        ("ein Tablet in der Hand hältst, um ein Video zu schauen", "Verboten"), ("eine Radarwarner-App eingeschaltet hast", "Verboten")]


REPEAT = [("das erste Mal", 500, 1), ("das zweite Mal", 1000, 3), ("das dritte Mal", 1500, 3)]


def wiederholung(R, lv):
    k = R.randrange(2)
    what = R.choice(["mit 0,7 Promille erwischt", "mit 0,5 Promille erwischt", "mit 3,9 ng/ml THC im Blut erwischt", "mit 0,8 Promille erwischt"])
    n, eur, mon = R.choice(REPEAT)
    if k == 0:
        a = "%d €" % eur
        w = ["%d €" % x for x in (250, 500, 750, 1000, 1500, 3000) if x != eur]
        R.shuffle(w)
        return item("Ein Fahrer ab 21 nach der Probezeit wird %s %s, ohne Ausfallerscheinungen. Welches Bußgeld sieht der Bußgeldkatalog vor?" % (n, what), a, w[:3],
                    "0,5-Promille-Grenze und THC-Grenzwert: 500 € beim ersten, 1000 € beim zweiten, 1500 € beim dritten Mal, dazu 2 Punkte.")
    a = "%d Monat%s" % (mon, "" if mon == 1 else "e")
    w = ["%d Monat%s" % (x, "" if x == 1 else "e") for x in (1, 2, 3, 6) if x != mon]
    return item("Ein Fahrer ab 21 nach der Probezeit wird %s %s, ohne Ausfallerscheinungen. Wie lange ist das Fahrverbot?" % (n, what), a, w,
                "Beim ersten Mal 1 Monat Fahrverbot, beim zweiten und dritten Mal 3 Monate.")


PHONE = [("ohne Gefährdung", "100 € und 1 Punkt"), ("mit Gefährdung anderer", "150 €, 2 Punkte und 1 Monat Fahrverbot"),
         ("mit Sachbeschädigung", "200 €, 2 Punkte und 1 Monat Fahrverbot")]


def handy_fine(R, lv):
    k, a = R.choice(PHONE)
    w = pick3(R, [x[1] for x in PHONE] + ["55 € und kein Punkt", "500 € und 2 Punkte"], a)
    return item("Ein Autofahrer hält beim Fahren das Handy in der Hand und tippt eine Nachricht, %s. Was sieht der Bußgeldkatalog vor?" % k, a, w,
                "Handy am Steuer: 100 € und 1 Punkt; mit Gefährdung 150 €, 2 Punkte und 1 Monat Fahrverbot; mit Sachbeschädigung 200 €, 2 Punkte und 1 Monat Fahrverbot.")


def pause(R, lv):
    km = R.choice([300, 400, 500, 600, 700, 800, 900])
    hours = km // 100
    p = (hours - 1) // 2
    a = "Mindestens %d Pause%s" % (p, "" if p == 1 else "n")
    w = ["Mindestens %d Pause%s" % (x, "" if x == 1 else "n") for x in sorted({0, p + 1, p + 2, max(0, p - 1), 5}) if x != p]
    R.shuffle(w)
    return item("Du fährst %d km auf der Autobahn und brauchst etwa %d Stunden. Du willst spätestens alle zwei Stunden eine Pause machen. Wie viele Pausen sind das mindestens?"
                % (km, hours), a, w[:3], "Bei %d Stunden Fahrt und einer Pause nach jeweils zwei Stunden sind es %d Pause%s." % (hours, p, "" if p == 1 else "n"))


def handy(R, lv):
    sit, a = R.choice(DIST)
    w = [x for x in ["Verboten", "Erlaubt", "Erlaubt, wenn du langsam fährst", "Erlaubt, wenn niemand vor dir fährt"] if x != a]
    return item("Ist es erlaubt, wenn du am Steuer %s?" % sit, a, w,
                "Elektronische Geräte darfst du beim Fahren nur ohne sie in die Hand zu nehmen benutzen (Sprachsteuerung, kurzer Blick). "
                "Auch an der roten Ampel mit laufendem Motor gilt das Verbot. Radarwarner sind verboten.")


# ================================================================ Sicherheit, Kinder und schwächere Verkehrsteilnehmer
SI_QA = [
    ("Bis zu welchem Alter oder welcher Größe brauchen Kinder im Auto einen Kindersitz?", "Bis 12 Jahre, wenn sie kleiner als 150 cm sind", ["Bis 6 Jahre", "Bis 10 Jahre, unabhängig von der Größe", "Bis 14 Jahre oder 160 cm"],
     "Kinder unter 12 Jahren, die kleiner als 150 cm sind, müssen in einem geeigneten Kindersitz gesichert werden."),
    ("Wann darf ein rückwärtsgerichteter Kindersitz auf dem Beifahrersitz benutzt werden?", "Nur wenn der Beifahrer-Airbag abgeschaltet ist",
     ["Immer", "Nur nachts", "Nur auf kurzen Strecken"],
     "Ein auslösender Airbag kann das Kind schwer verletzen. Deshalb muss er dann deaktiviert sein."),
    ("Wer ist verantwortlich, dass Kinder im Auto richtig gesichert sind?", "Der Fahrer", ["Nur die Eltern", "Das Kind selbst", "Der Hersteller des Kindersitzes"],
     "Der Fahrer muss dafür sorgen, dass mitfahrende Kinder richtig gesichert sind."),
    ("Wie stellst du die Kopfstütze richtig ein?", "Die Oberkante auf Höhe des Scheitels, möglichst nah am Kopf", ["Auf Höhe des Nackens", "Ganz unten", "So weit weg vom Kopf wie möglich"],
     "Die Kopfstütze schützt bei einem Auffahrunfall nur, wenn sie hoch genug und nah am Kopf ist."),
    ("Wie musst du dich gegenüber Kindern, älteren Menschen und hilfsbedürftigen Personen verhalten?", "So, dass ihre Gefährdung ausgeschlossen ist, besonders durch langsames Fahren und Bremsbereitschaft",
     ["Durch Hupen auf dich aufmerksam machen", "Mit unveränderter Geschwindigkeit vorbeifahren", "Ihnen nur auf Zebrastreifen Vorrang geben"],
     "Bei Kindern, Hilfsbedürftigen und älteren Menschen musst du dich so verhalten, dass eine Gefährdung ausgeschlossen ist."),
    ("Ein Fußgänger trägt eine gelbe Armbinde mit drei schwarzen Punkten. Was bedeutet das?", "Der Fußgänger ist blind oder sehbehindert", ["Er ist Schülerlotse", "Er ist Polizist", "Er ist Bauarbeiter"],
     "Die gelbe Armbinde mit drei schwarzen Punkten oder ein weißer Langstock zeigen, dass ein Mensch blind oder sehbehindert ist."),
    ("Bis zu welchem Alter müssen Kinder mit dem Fahrrad den Gehweg benutzen?", "Bis zum vollendeten 8. Lebensjahr", ["Bis 6 Jahre", "Bis 10 Jahre", "Bis 12 Jahre"],
     "Kinder bis 8 Jahre müssen, Kinder bis 10 Jahre dürfen mit dem Rad auf dem Gehweg fahren. Eine Aufsichtsperson ab 16 darf mit ihnen auf dem Gehweg fahren."),
    ("Dürfen Radfahrer nebeneinander fahren?", "Ja, wenn der Verkehr dadurch nicht behindert wird", ["Nein, nie", "Nur Kinder", "Nur nachts"],
     "Radfahrer dürfen nebeneinander fahren, wenn sie andere nicht behindern."),
    ("Was gilt in einer Fahrradstraße für Autos?", "Autos dürfen nur fahren, wenn ein Zusatzzeichen es erlaubt, und höchstens 30 km/h",
     ["Autos haben dort Vorrang", "Autos dürfen dort parken, aber nicht fahren", "Es gelten keine Besonderheiten"],
     "In Fahrradstraßen sind Autos nur mit Zusatzzeichen erlaubt; dann gilt höchstens 30 km/h und Radfahrer dürfen nebeneinander fahren."),
    ("Ein Ball rollt auf die Fahrbahn. Was musst du erwarten?", "Dass ein Kind hinterherläuft", ["Dass der Ball von allein stoppt", "Nichts, Bälle sind ungefährlich", "Dass jemand hupt"],
     "Kinder achten beim Spielen nicht auf den Verkehr. Bremsbereitschaft ist nötig."),
    ("Wer muss im Auto einen Sicherheitsgurt tragen?", "Alle Insassen auf allen Plätzen mit Gurt", ["Nur der Fahrer", "Nur Fahrer und Beifahrer", "Nur auf der Autobahn alle"],
     "Die Gurtpflicht gilt für alle Insassen auf Sitzen mit Gurt, auch hinten und auf kurzen Strecken."),
]
SI_TF = [
    "Kinder unter 12 Jahren und kleiner als [150|120|135|160] cm brauchen einen Kindersitz",
    "einen rückwärtsgerichteten Kindersitz auf dem Beifahrersitz nutzt du nur, wenn der Airbag [abgeschaltet|eingeschaltet|neu|groß] ist",
    "für die richtige Sicherung mitfahrender Kinder ist [der Fahrer|das Kind|der Beifahrer|die Werkstatt] verantwortlich",
    "die Oberkante der Kopfstütze sollte auf Höhe des [Scheitels|Nackens|Kinns|Schulterblatts] sein",
    "eine gelbe Armbinde mit [drei|zwei|vier|fünf] schwarzen Punkten trägt ein blinder Mensch",
    "Kinder bis [8|6|10|12] Jahre müssen mit dem Fahrrad den Gehweg benutzen",
    "Kinder bis [10|8|12|14] Jahre dürfen mit dem Fahrrad den Gehweg benutzen",
    "in Fahrradstraßen dürfen Autos mit Zusatzzeichen höchstens [30|50|20|10] km/h fahren",
    "die Gurtpflicht gilt für [alle Insassen|nur den Fahrer|nur vorn|nur auf der Autobahn]",
    "bei Kindern am Fahrbahnrand fährst du [langsamer und bremsbereit|schneller vorbei|mit Fernlicht|mit Hupen]",
    "rollt ein Ball auf die Straße, rechnest du mit [einem Kind, das hinterherläuft|einem Tier|einem Polizisten|nichts]",
    "Radfahrer dürfen nebeneinander fahren, wenn sie [niemanden behindern|in Eile sind|keine Klingel haben|zu zweit sind]",
    ("Ladung muss so gesichert sein, dass sie auch bei einer Vollbremsung nicht verrutscht", "Ladung muss nur bei Autobahnfahrten gesichert werden"),
    ("auch auf kurzen Strecken muss man sich anschnallen", "auf kurzen Strecken innerorts gibt es keine Gurtpflicht"),
]

KIDS = [(2, 85), (4, 105), (6, 118), (8, 128), (9, 136), (10, 142), (11, 149), (11, 152), (12, 151), (7, 151), (13, 148)]


BASE = {3: 96, 4: 104, 5: 111, 6: 117, 7: 124, 8: 130, 9: 135, 10: 141, 11: 147, 12: 152, 13: 157}


def kindersitz(R, lv):
    age = R.choice(list(BASE))
    cm = BASE[age] + R.randint(-7, 7)
    need = age < 12 and cm < 150
    a = "Ja, ein passender Kindersitz ist Pflicht" if need else "Nein, der normale Gurt reicht"
    w = [x for x in ["Ja, ein passender Kindersitz ist Pflicht", "Nein, der normale Gurt reicht", "Nur auf der Autobahn", "Nur, wenn das Kind vorn sitzt"] if x != a]
    return item("Ein Kind ist %d Jahre alt und %d cm groß. Braucht es im Auto einen Kindersitz?" % (age, cm), a, w,
                "Kindersitz ist Pflicht für Kinder unter 12 Jahren, die kleiner als 150 cm sind. Ist eine der beiden Grenzen erreicht, reicht der normale Gurt.")


def radkind(R, lv):
    age = R.choice([5, 6, 7, 8, 9, 10, 11])
    if R.random() < 0.35:
        ad = R.choice([13, 14, 15, 16, 17, 19, 25, 38, 44, 67, 72])
        rel = R.choice(["Bruder", "Schwester"] if ad < 21 else ["Vater", "Mutter", "Nachbarin", "Onkel"] if ad < 60 else ["Großvater", "Nachbarin"])
        ok = age < 8 and ad >= 16
        if age >= 8:
            a = "Diese Regel gilt nur für Kinder unter 8 Jahren"
        else:
            a = "Ja, als Aufsichtsperson ab 16 Jahren" if ok else "Nein, die Aufsichtsperson muss mindestens 16 Jahre alt sein"
        w = pick3(R, ["Ja, als Aufsichtsperson ab 16 Jahren", "Nein, die Aufsichtsperson muss mindestens 16 Jahre alt sein",
                      "Diese Regel gilt nur für Kinder unter 8 Jahren", "Nein, Erwachsene dürfen nie auf dem Gehweg fahren"], a)
        return item("Ein %d-jähriges Kind fährt mit dem Rad auf dem Gehweg. Sein %d-jähriger%s %s begleitet es mit dem Rad. Darf die Begleitperson ebenfalls auf dem Gehweg fahren?"
                    % (age, ad, "" if rel not in ("Schwester", "Mutter", "Nachbarin") else "", rel) if rel not in ("Schwester", "Mutter", "Nachbarin") else
                    "Ein %d-jähriges Kind fährt mit dem Rad auf dem Gehweg. Seine %d-jährige %s begleitet es mit dem Rad. Darf die Begleitperson ebenfalls auf dem Gehweg fahren?"
                    % (age, ad, rel), a, w,
                    "Kinder bis 8 Jahre müssen auf dem Gehweg fahren. Eine Aufsichtsperson ab 16 Jahren darf sie dort mit dem Rad begleiten.")
    if age < 8:
        a = "Es muss auf dem Gehweg fahren"
    elif age < 10:
        a = "Es darf auf dem Gehweg oder auf der Fahrbahn bzw. dem Radweg fahren"
    else:
        a = "Es muss auf dem Radweg oder der Fahrbahn fahren, nicht auf dem Gehweg"
    w = [x for x in ["Es muss auf dem Gehweg fahren", "Es darf auf dem Gehweg oder auf der Fahrbahn bzw. dem Radweg fahren",
                     "Es muss auf dem Radweg oder der Fahrbahn fahren, nicht auf dem Gehweg", "Es darf nur in Begleitung auf der Fahrbahn fahren"] if x != a]
    return item("Ein Kind ist %d Jahre alt und fährt Fahrrad. Wo fährt es, wenn kein eigener Radweg vorgeschrieben ist?" % age, a, w,
                "Bis 8 Jahre müssen Kinder den Gehweg benutzen, bis 10 Jahre dürfen sie es. Danach fahren sie auf dem Radweg oder der Fahrbahn.")


WEAK = [("Am Fahrbahnrand steht ein Kind und schaut auf sein Handy.", "Langsamer fahren und bremsbereit sein"),
        ("Ein älterer Mann mit Gehstock überquert langsam die Fahrbahn.", "Anhalten und ihn in Ruhe gehen lassen"),
        ("Ein Fußgänger mit weißem Langstock steht am Bordstein.", "Langsam fahren, wenn nötig anhalten, und nicht hupen"),
        ("Vor dir rollt ein Ball auf die Straße.", "Sofort bremsbereit sein, weil ein Kind hinterherlaufen kann"),
        ("Ein Schulbus hält mit Warnblinklicht an der Haltestelle.", "Nur mit Schrittgeschwindigkeit vorbeifahren"),
        ("Ein Radfahrer fährt vor dir und schaut über die linke Schulter.", "Damit rechnen, dass er nach links ausschert, und Abstand halten"),
        ("Eine Gruppe Kinder steht an einem Zebrastreifen.", "Anhalten und die Kinder über die Straße lassen")]


def weak(R, lv):
    sit, a = R.choice(WEAK)
    w = pick3(R, [x[1] for x in WEAK] + ["Hupen, damit sie stehen bleiben", "Mit gleicher Geschwindigkeit weiterfahren"], a)
    return item("%s Wie verhältst du dich?" % sit, a, w, "Richtig: %s. Gegenüber Kindern, älteren und hilfsbedürftigen Menschen musst du eine Gefährdung ausschließen." % a)


SEATS = [("auf dem Beifahrersitz in einer rückwärtsgerichteten Babyschale, der Airbag ist eingeschaltet", False,
          "Rückwärtsgerichtete Kindersitze vorn nur mit abgeschaltetem Beifahrer-Airbag."),
         ("auf dem Beifahrersitz in einer rückwärtsgerichteten Babyschale, der Airbag ist abgeschaltet", True, "Mit abgeschaltetem Airbag ist das erlaubt."),
         ("auf der Rückbank im passenden Kindersitz, angeschnallt", True, "Das ist richtig gesichert."),
         ("auf der Rückbank nur mit dem Erwachsenengurt, das Kind ist 7 Jahre alt und 125 cm groß", False, "Unter 12 Jahren und unter 150 cm braucht es einen Kindersitz."),
         ("auf dem Schoß eines Erwachsenen auf der Rückbank", False, "Kinder müssen in einem eigenen, geeigneten Kindersitz gesichert sein."),
         ("auf der Rückbank auf einer Sitzerhöhung mit Gurt, 9 Jahre alt und 135 cm groß", True, "Eine zugelassene Sitzerhöhung ist ein Kindersitz für größere Kinder.")]


def fahrradstrasse(R, lv):
    frei = R.random() < 0.6
    v = R.choice([20, 25, 30, 35, 40])
    k = R.randrange(2)
    if k == 0:
        if not frei:
            a = "Nein, ohne Zusatzzeichen dürfen Autos hier nicht fahren"
        elif v <= 30:
            a = "Ja, das ist erlaubt"
        else:
            a = "Nein, höchstens 30 km/h sind erlaubt"
        w = pick3(R, ["Nein, ohne Zusatzzeichen dürfen Autos hier nicht fahren", "Ja, das ist erlaubt", "Nein, höchstens 30 km/h sind erlaubt",
                      "Ja, wenn du zügig fährst"], a)
        return item("Du fährst mit dem Auto in eine Fahrradstraße %s. Du willst dort %d km/h fahren. Ist das erlaubt?"
                    % ("mit dem Zusatzzeichen „Kraftfahrzeuge frei“" if frei else "ohne Zusatzzeichen", v), a, w,
                    "In Fahrradstraßen dürfen Autos nur fahren, wenn ein Zusatzzeichen es erlaubt, und dann höchstens 30 km/h. Radfahrer haben Vorrang und dürfen nebeneinander fahren.")
    a = "Hinter den Radfahrern bleiben, bis ein Überholen mit genügend Abstand möglich ist"
    w = ["Hupen, damit die Radfahrer hintereinander fahren", "Dicht auffahren und drängeln", "Auf dem Gehweg überholen"]
    return item("In einer Fahrradstraße mit „Kraftfahrzeuge frei“ fahren vor dir zwei Radfahrer nebeneinander mit %d km/h. Was tust du?" % R.choice([12, 15, 18, 20]), a, w,
                "In Fahrradstraßen dürfen Radfahrer nebeneinander fahren. Autos müssen sich anpassen und dürfen nur mit ausreichendem Abstand überholen.")


def seat(R, lv):
    sit, ok, why = R.choice(SEATS)
    a = "Ja, so ist es erlaubt" if ok else "Nein, so ist es nicht erlaubt"
    w = [x for x in ["Ja, so ist es erlaubt", "Nein, so ist es nicht erlaubt", "Ja, aber nur innerorts", "Ja, wenn du langsam fährst"] if x != a]
    return item("Ein Kind fährt %s. Ist das erlaubt?" % sit, a, w, why)


def ladung(R, lv):
    over = R.choice([0.5, 0.8, 1.2, 1.4, 1.6, 2.0, 2.5, 3.2])
    km = R.choice([20, 60, 90, 150])
    k = R.randrange(2)
    if k == 0:
        lim = 3 if km <= 100 else 1.5
        ok = over <= lim
        a = "Ja" if ok else "Nein, so weit darf die Ladung nicht hinausragen"
        w = [x for x in ["Ja", "Nein, so weit darf die Ladung nicht hinausragen", "Nur mit Warnblinklicht", "Nur nachts"] if x != a]
        return item("Deine Ladung ragt %s m nach hinten über das Fahrzeug hinaus. Die Fahrt ist %d km lang. Ist das erlaubt?" % (num(over), km), a, w,
                    "Nach hinten darf Ladung bis 1,5 m hinausragen, bei Fahrten bis 100 km bis 3 m.")
    need = over > 1
    a = "Ja, mit einer hellroten Fahne oder einem Schild (mindestens 30 × 30 cm)" if need else "Nein, unter 1 m Überstand ist keine Kennzeichnung nötig"
    w = [x for x in ["Ja, mit einer hellroten Fahne oder einem Schild (mindestens 30 × 30 cm)", "Nein, unter 1 m Überstand ist keine Kennzeichnung nötig",
                     "Ja, mit einer grünen Fahne", "Ja, mit eingeschaltetem Warnblinklicht"] if x != a]
    return item("Deine Ladung ragt %s m über die Rückstrahler nach hinten hinaus. Musst du sie kennzeichnen?" % num(over), a, w,
                "Ragt Ladung mehr als 1 m über die Rückstrahler nach hinten hinaus, muss sie gekennzeichnet werden, etwa mit einer hellroten Fahne von mindestens 30 × 30 cm.")


BELT = [("Dein erwachsener Beifahrer ist nicht angeschnallt.", "Der Beifahrer selbst"), ("Ein 6-jähriges Kind auf der Rückbank ist nicht gesichert.", "Du als Fahrer"),
        ("Ein 30-jähriger Mitfahrer auf der Rückbank ist nicht angeschnallt.", "Der Mitfahrer selbst"),
        ("Ein 10-jähriges Kind (138 cm) sitzt ohne Kindersitz nur mit Gurt.", "Du als Fahrer")]


def belt(R, lv):
    sit, a = R.choice(BELT)
    w = pick3(R, ["Der Beifahrer selbst", "Du als Fahrer", "Der Mitfahrer selbst", "Der Halter des Autos", "Niemand"], a)
    return item("Du fährst und wirst kontrolliert. %s Wer muss das Verwarnungsgeld zahlen?" % sit, a, w,
                "Erwachsene Mitfahrer sind für ihren Gurt selbst verantwortlich. Für die Sicherung von Kindern ist der Fahrer verantwortlich.")


# ================================================================ Licht, Wetter, Technik und Unfall
LW_QA = [
    ("Wann darfst du die Nebelschlussleuchte einschalten?", "Nur wenn die Sicht durch Nebel unter 50 Meter beträgt", ["Bei jedem Regen", "Nachts immer", "Wenn hinter dir jemand dicht auffährt"],
     "Die Nebelschlussleuchte blendet stark. Sie ist nur bei Sichtweite unter 50 Meter durch Nebel erlaubt; dann gilt höchstens 50 km/h."),
    ("Wie tief muss das Reifenprofil mindestens sein?", "1,6 mm", ["1 mm", "3 mm", "4 mm"],
     "Gesetzlich sind 1,6 mm vorgeschrieben. Empfohlen werden mindestens 3 mm für Sommerreifen und 4 mm für Winterreifen."),
    ("Wann brauchst du Winterreifen?", "Bei Glatteis, Schneeglätte, Schneematsch, Eis- oder Reifglätte", ["Von Oktober bis Ostern, egal bei welchem Wetter", "Nur auf der Autobahn", "Nur in den Alpen"],
     "In Deutschland gilt eine situative Winterreifenpflicht: Bei winterlichen Straßenverhältnissen müssen Reifen mit Alpine-Symbol montiert sein."),
    ("Welches Symbol müssen Winterreifen haben?", "Das Alpine-Symbol (Berg mit Schneeflocke)", ["Nur M+S", "Ein grünes Blatt", "Ein rotes Dreieck"],
     "Seit Oktober 2024 gelten nur noch Reifen mit Alpine-Symbol als Winterreifen."),
    ("Was tust du bei Aquaplaning?", "Auskuppeln, nicht bremsen und das Lenkrad gerade halten", ["Kräftig bremsen", "Stark lenken", "Gas geben"],
     "Beim Aufschwimmen verlieren die Reifen den Kontakt zur Straße. Bremsen oder Lenken kann zum Schleudern führen."),
    ("Wie weit stellst du das Warndreieck auf einer Landstraße außerorts ungefähr auf?", "Etwa 100 Meter hinter dem Fahrzeug", ["Etwa 10 Meter", "Etwa 50 Meter", "Etwa 500 Meter"],
     "Faustregel: innerorts etwa 50 m, außerorts etwa 100 m, auf der Autobahn etwa 200 m hinter dem Fahrzeug."),
    ("Was machst du bei einer Panne auf der Autobahn zuerst?", "Warnblinklicht einschalten, Warnweste anziehen und dich hinter die Schutzplanke bringen",
     ["Im Auto sitzen bleiben und warten", "Das Warndreieck vor das Auto stellen", "Auf der Fahrbahn den Schaden ansehen"],
     "Erst selbst in Sicherheit, dann Warndreieck aufstellen und den Pannendienst oder die Polizei rufen."),
    ("Welche Nummer wählst du für Rettungsdienst und Feuerwehr?", "112", ["110", "115", "116 117"], "112 ist der Notruf für Rettungsdienst und Feuerwehr, 110 für die Polizei."),
    ("Was tust du mit einer bewusstlosen Person, die normal atmet?", "In die stabile Seitenlage bringen und den Notruf wählen", ["Herzdruckmassage beginnen", "Hinsetzen lassen", "Wasser zu trinken geben"],
     "Bewusstlos mit normaler Atmung: stabile Seitenlage, Notruf, Atmung weiter kontrollieren."),
    ("Wie oft drückst du bei der Herzdruckmassage pro Minute?", "100- bis 120-mal", ["30- bis 40-mal", "60-mal", "200-mal"],
     "Drücke 100- bis 120-mal pro Minute, etwa 5 bis 6 cm tief, im Wechsel 30 Drücke und 2 Beatmungen."),
    ("Was ist strafbar nach einem Unfall mit Sachschaden?", "Sich vom Unfallort zu entfernen, ohne die Feststellungen zu ermöglichen",
     ["Die Fahrzeuge an den Rand zu fahren", "Fotos zu machen", "Die Polizei zu rufen"],
     "Unerlaubtes Entfernen vom Unfallort ist eine Straftat. Du musst warten oder die Polizei bzw. den Geschädigten informieren."),
    ("Wie oft muss ein Pkw zur Hauptuntersuchung?", "Alle zwei Jahre, ein Neuwagen erstmals nach drei Jahren", ["Jedes Jahr", "Alle fünf Jahre", "Nur nach Unfällen"],
     "Pkw müssen alle 24 Monate zur Hauptuntersuchung, neue Pkw erstmals nach 36 Monaten."),
    ("Wie fährst du besonders umweltschonend?", "Früh hochschalten und vorausschauend fahren", ["Im niedrigen Gang hochtourig fahren", "Den Motor im Stand warmlaufen lassen", "Häufig stark bremsen"],
     "Niedrige Drehzahlen, gleichmäßiges Fahren, der richtige Reifendruck und kein Warmlaufen im Stand sparen Kraftstoff."),
    ("Wann musst du abblenden?", "Bei Gegenverkehr und wenn du dicht hinter einem anderen Fahrzeug fährst", ["Nur in Ortschaften", "Nie, Fernlicht ist immer erlaubt", "Nur bei Regen"],
     "Fernlicht blendet andere. Abblenden bei Gegenverkehr, beim Hinterherfahren und wenn es die Sicherheit verlangt."),
]
LW_TF = [
    "die Nebelschlussleuchte darfst du nur bei Sichtweite unter [50|100|150|200] Meter einschalten",
    "die gesetzliche Mindestprofiltiefe beträgt [1,6|1|3|4] mm",
    "Winterreifen müssen das [Alpine-Symbol|grüne Blatt|rote Dreieck|M+S-Zeichen allein] tragen",
    "bei Aquaplaning sollst du [auskuppeln und nicht bremsen|kräftig bremsen|stark lenken|Gas geben]",
    "auf der Landstraße stellst du das Warndreieck etwa [100|10|30|500] Meter hinter dem Fahrzeug auf",
    "auf der Autobahn stellst du das Warndreieck etwa [200|50|30|1000] Meter hinter dem Fahrzeug auf",
    "innerorts stellst du das Warndreieck etwa [50|5|200|500] Meter hinter dem Fahrzeug auf",
    "den Rettungsdienst erreichst du unter [112|110|115|19222] ",
    "die Polizei erreichst du unter [110|112|115|116] ",
    "eine bewusstlose Person mit normaler Atmung bringst du in die [stabile Seitenlage|Sitzposition|Bauchlage ohne Kontrolle|Rückenlage mit erhobenen Beinen]",
    "bei der Herzdruckmassage drückst du [100- bis 120-mal|30-mal|60-mal|200-mal] pro Minute",
    "ein Pkw muss alle [zwei|ein|drei|fünf] Jahre zur Hauptuntersuchung",
    "im Pkw ist mindestens [eine Warnweste|ein Feuerlöscher|ein Ersatzkanister|eine Schneeschaufel] vorgeschrieben",
    ("Fernlicht musst du bei Gegenverkehr abblenden", "Fernlicht darfst du bei Gegenverkehr anlassen, wenn die Straße breit ist"),
    ("Motor im Stand warmlaufen lassen ist verboten und schadet der Umwelt", "Motor im Stand warmlaufen lassen schont den Motor und ist vorgeschrieben"),
]


def dreieck(R, lv):
    wo, d = R.choice([("innerorts", 50), ("auf einer Landstraße außerorts", 100), ("auf der Autobahn", 200)])
    extra = R.choice(["", " Hinter dir ist eine Kurve.", " Es ist dunkel.", " Es regnet stark."])
    a = "Etwa %d Meter" % d
    w = ["Etwa %d Meter" % x for x in (10, 25, 50, 100, 200, 400) if x != d]
    R.shuffle(w)
    return item("Dein Auto ist %s liegen geblieben.%s Wie weit hinter dem Fahrzeug stellst du das Warndreieck in der Regel auf?" % (wo, extra), a, w[:3],
                "Faustregel: innerorts etwa 50 m, außerorts etwa 100 m, Autobahn etwa 200 m. Vor einer Kurve oder Kuppe stellst du es so auf, dass es früh zu sehen ist.")


def reifen(R, lv):
    k = R.randrange(2)
    if k == 0:
        mm = R.choice([1.0, 1.2, 1.5, 1.6, 2.0, 2.5, 3.0, 4.0, 6.0])
        ok = mm >= 1.6
        a = "Ja, gesetzlich ist das genug" if ok else "Nein, unter 1,6 mm ist verboten"
        w = [x for x in ["Ja, gesetzlich ist das genug", "Nein, unter 1,6 mm ist verboten", "Nein, vorgeschrieben sind 4 mm", "Ja, Profil ist nicht vorgeschrieben"] if x != a]
        return item("Deine Reifen haben noch %s mm Profil. Darfst du damit fahren?" % num(mm), a, w,
                    "Mindestprofiltiefe: 1,6 mm. Empfohlen sind mehr (Sommer 3 mm, Winter 4 mm), weil der Bremsweg bei Nässe stark wächst.")
    st = R.choice([("Es herrscht Glatteis.", True), ("Auf der Fahrbahn liegt Schneematsch.", True), ("Die Fahrbahn ist trocken, es hat 2 °C im Januar.", False),
                   ("Es herrscht Reifglätte.", True), ("Es regnet bei 6 °C im November.", False), ("Auf der Fahrbahn liegt festgefahrener Schnee.", True)])
    tyre = R.choice(["Sommerreifen", "Reifen nur mit M+S-Zeichen", "Ganzjahresreifen mit Alpine-Symbol", "Winterreifen mit Alpine-Symbol"])
    allowed = (not st[1]) or ("Alpine" in tyre)
    a = "Ja" if allowed else "Nein"
    w = ["Nein" if allowed else "Ja", "Nur bis 50 km/h", "Nur innerorts"]
    return item("%s Du hast %s montiert. Darfst du so fahren?" % (st[0], tyre),
                a, w, "Bei winterlichen Verhältnissen (Glatteis, Schneeglätte, Schneematsch, Eis- oder Reifglätte) sind Reifen mit Alpine-Symbol Pflicht. Sonst ist das Fahren ohne sie erlaubt.")


def licht(R, lv):
    sit = R.choice([("Nebel, Sichtweite 40 Meter", "Abblendlicht, Nebelscheinwerfer und Nebelschlussleuchte, höchstens 50 km/h"),
                    ("Nebel, Sichtweite 120 Meter", "Abblendlicht und, wenn vorhanden, Nebelscheinwerfer, aber keine Nebelschlussleuchte"),
                    ("Dämmerung auf der Landstraße", "Abblendlicht"),
                    ("Nacht auf einer leeren Landstraße ohne Gegenverkehr", "Fernlicht, aber bei Gegenverkehr rechtzeitig abblenden"),
                    ("Fahrt durch einen Tunnel am Tag", "Abblendlicht"),
                    ("Starker Regen am Tag, schlechte Sicht", "Abblendlicht")])
    s, a = sit
    w = pick3(R, ["Abblendlicht, Nebelscheinwerfer und Nebelschlussleuchte, höchstens 50 km/h",
                  "Abblendlicht und, wenn vorhanden, Nebelscheinwerfer, aber keine Nebelschlussleuchte", "Abblendlicht",
                  "Fernlicht, aber bei Gegenverkehr rechtzeitig abblenden", "Nur das Tagfahrlicht", "Nur das Standlicht"], a)
    return item("Welche Beleuchtung ist richtig? Situation: %s." % s, a, w,
                "Abblendlicht bei Dämmerung, Dunkelheit, in Tunneln und wenn die Sicht es verlangt. Nebelschlussleuchte nur unter 50 m Sicht durch Nebel. Tagfahrlicht reicht dann nicht.")


def verbrauch(R, lv):
    km = R.choice([150, 200, 250, 320, 400, 450, 600])
    l100 = R.choice([4.5, 5, 5.5, 6, 6.5, 7, 8])
    price = R.choice([1.7, 1.8, 1.9])
    lit = km * l100 / 100
    if R.random() < 0.5:
        a = "%s Liter" % num(lit)
        w = ["%s Liter" % num(x) for x in sorted({round(lit * 2, 1), round(lit / 2, 1), round(km / l100, 1), round(lit + 5, 1)}) if abs(x - lit) > 0.4]
        R.shuffle(w)
        return item("Dein Auto verbraucht %s Liter auf 100 km. Wie viel Kraftstoff brauchst du für %d km?" % (num(l100), km), a, w[:3],
                    "%d km ÷ 100 × %s l = %s l." % (km, num(l100), num(lit)))
    cost = lit * price
    a = "Etwa %d €" % round(cost)
    w = ["Etwa %d €" % x for x in sorted({round(cost * 2), round(cost / 2), round(lit), round(cost + 15)}) if x != round(cost)]
    R.shuffle(w)
    return item("Dein Auto verbraucht %s Liter auf 100 km, der Liter kostet %s €. Was kosten %d km ungefähr?" % (num(l100), ("%.2f" % price).replace(".", ","), km), a, w[:3],
                "%s l × %s € ≈ %d €." % (num(lit), ("%.2f" % price).replace(".", ","), round(cost)))


ACC = [("Bei einem Unfall ist jemand verletzt.", "Unfallstelle absichern, Erste Hilfe leisten und den Notruf 112 wählen"),
       ("Du hast beim Ausparken ein leeres Auto leicht beschädigt.", "Angemessen warten oder die Polizei informieren, damit der Halter festgestellt werden kann"),
       ("Nach einem leichten Blechschaden ohne Verletzte blockieren die Autos die Fahrbahn.", "Die Unfallstelle sichern, Fotos machen und die Fahrzeuge zügig an den Rand fahren"),
       ("Ein Motorradfahrer liegt bewusstlos auf der Straße und atmet nicht normal.", "Den Helm abnehmen, Notruf wählen und mit der Herzdruckmassage beginnen"),
       ("Du kommst an eine Unfallstelle, Hilfe ist schon da und die Stelle ist gesichert.", "Langsam vorbeifahren, nicht gaffen und nicht filmen"),
       ("Ein verletzter Mensch ist bei Bewusstsein und blutet am Arm.", "Die Blutung mit einem Druckverband stillen und den Notruf wählen")]


def unfall(R, lv):
    sit, a = R.choice(ACC)
    w = pick3(R, [x[1] for x in ACC] + ["Sofort weiterfahren", "Den Verletzten ohne Not bewegen und ins Auto setzen"], a)
    return item("%s Was ist richtig?" % sit, a, w, "Richtig: %s." % a)


UNITS = [
    U("fuehrerschein-probezeit-und-punkte", 1, "Führerschein Klasse B, Probezeit, Punkte und begleitetes Fahren", "Führerschein, Probezeit und Punkte",
      "Führerschein-Theorie Klasse B: Probezeit, A- und B-Verstöße, Punkte in Flensburg, Klasse B und Anhänger, begleitetes Fahren ab 17 und die Theorieprüfung. 1000 Übungsfragen.",
      "Probezeit 2 Jahre, ab 8 Punkten Entzug", "Probezeit und Aufbauseminar, Punkte und Maßnahmen, Tilgung, Anhänger mit B und B96, BF17 und die Fehlerpunkte der Theorieprüfung.",
      "Fahrerlaubnis Klasse B, Probezeit, Fahreignungsbewertungssystem und begleitetes Fahren",
      ["Die <b>Probezeit</b> dauert zwei Jahre. Ein A-Verstoß oder zwei B-Verstöße: <b>Aufbauseminar</b> und vier Jahre Probezeit.",
       "<b>Punkte</b>: 1–3 Vormerkung, 4–5 Ermahnung, 6–7 Verwarnung, <b>ab 8 Entzug</b>.",
       "<b>Klasse B</b>: bis 3500 kg; Anhänger bis 750 kg immer, schwerer nur bis 3500 kg Zuggewicht (B96: 4250 kg)."],
      [("Pkw 1900 kg und Anhänger 1400 kg. Reicht Klasse B?", ["Anhänger über 750 kg: Gesamtmasse prüfen", "1900 + 1400 = 3300 kg ≤ 3500 kg"], "Ja")],
      ["Glauben, die Probezeit ende nach einem Jahr.", "Bei Anhängern nur auf das Anhängergewicht schauen.", "Mit 5 Fehlerpunkten bei zwei Fragen noch bestanden zu haben glauben."],
      [("Was ist ein A-Verstoß?", "Ein schwerwiegender Verstoß, etwa 21 km/h zu schnell, Rotlicht, Alkohol in der Probezeit, Handy am Steuer oder Vorfahrt missachtet."),
       ("Kann ich Punkte abbauen?", "Bei 1 bis 5 Punkten mit dem freiwilligen Fahreignungsseminar einmal in fünf Jahren um einen Punkt. Sonst werden Punkte nach Fristen getilgt.")],
      dict(qa=FS_QA, tf=FS_TF, topic="Führerschein, Probezeit und Punkte"),
      [(22, ctx(probezeit, GENL)), (22, ctx(punkte, GENL)), (10, ctx(theorie, GENL)), (14, ctx(punkte_sum, GENL))]),
    U("alkohol-drogen-und-ablenkung", 2, "Alkohol, Cannabis, Müdigkeit und Handy am Steuer", "Alkohol und Ablenkung",
      "Führerschein-Theorie Klasse B: Promillegrenzen, 0,0 in der Probezeit, Blutalkohol schätzen, Abbau, Cannabis-Grenzwert, Müdigkeit und Handyverbot. 1000 Übungsfragen.",
      "0,0 Promille in der Probezeit und unter 21", "Promillegrenzen 0,0, 0,3, 0,5, 1,1 und 1,6, Alkohol schätzen und abbauen, THC-Grenzwert, Müdigkeit und Handy am Steuer.",
      "Alkohol, Drogen, Medikamente, Müdigkeit und Ablenkung durch elektronische Geräte",
      ["Fahranfänger und alle unter 21: <b>0,0 Promille</b>. Sonst ist ab <b>0,5 Promille</b> das Fahren verboten.",
       "Ab <b>0,3 Promille</b> mit Ausfallerscheinungen und ab <b>1,1 Promille</b> immer: <b>Straftat</b>. Abbau: nur etwa <b>0,1 Promille pro Stunde</b>.",
       "<b>Handy</b> nur ohne es in die Hand zu nehmen; auch an der roten Ampel mit laufendem Motor gilt das Verbot."],
      [("Eine Flasche Bier (0,5 l, 5 %): Wie viel Gramm Alkohol?", ["500 ml × 5 ÷ 100 = 25 ml Alkohol", "25 ml × 0,8 g/ml = 20 g"], "Etwa 20 g")],
      ["Glauben, Kaffee mache schneller nüchtern.", "Am Morgen nach einer Feier ohne Restalkohol zu rechnen.", "An der roten Ampel das Handy in die Hand nehmen."],
      [("Wie viel darf ich trinken, wenn ich noch fahren will?", "Am besten nichts. In der Probezeit und unter 21 gilt ohnehin 0,0 Promille."),
       ("Darf ich das Navi bedienen?", "Nur per Sprachsteuerung oder mit einem kurzen Blick. Längere Eingaben nur im Stand mit ausgeschaltetem Motor.")],
      dict(qa=AL_QA, tf=AL_TF, topic="Alkohol und Ablenkung"),
      [(22, ctx(widmark, GEN3)), (22, ctx(promille, GEN3)), (14, ctx(handy, GEN3)), (10, ctx(wiederholung, GEN3)), (6, ctx(handy_fine, GEN3)), (6, ctx(pause, GEN3))]),
    U("sicherheit-kinder-und-radfahrer", 3, "Sicherheit im Auto, Kinder, ältere Menschen und Radfahrer", "Sicherheit, Kinder und Radfahrer",
      "Führerschein-Theorie Klasse B: Gurt und Kindersitz, Kopfstütze, Kinder, ältere und blinde Menschen, Radfahrer, Fahrradstraße und Ladung. 1000 Übungsfragen mit Lösungen.",
      "Unter 12 und unter 150 cm: Kindersitz", "Gurtpflicht und Kindersitz, Airbag, Kopfstütze, Rücksicht auf Kinder, Ältere und Blinde, Kinder auf dem Fahrrad und Fahrradstraßen.",
      "Sicherheit im Fahrzeug und Verhalten gegenüber Kindern, älteren und hilfsbedürftigen Menschen und Radfahrern",
      ["<b>Kindersitz</b> für Kinder unter 12 Jahren und kleiner als 150 cm. Rückwärtsgerichtet vorn nur mit <b>abgeschaltetem Airbag</b>.",
       "Gegenüber <b>Kindern, Älteren und Hilfsbedürftigen</b> musst du jede Gefährdung ausschließen: langsamer, bremsbereit.",
       "Kinder bis <b>8</b> Jahre fahren mit dem Rad auf dem Gehweg, bis <b>10</b> dürfen sie es."],
      [("Ein Kind ist 11 Jahre alt und 152 cm groß. Kindersitz nötig?", ["Pflicht gilt nur, wenn beide Bedingungen zutreffen", "152 cm ist nicht kleiner als 150 cm"], "Nein")],
      ["Den rückwärtsgerichteten Kindersitz vorn bei eingeschaltetem Airbag nutzen.", "Blinde Menschen durch Hupen warnen.", "Kinder am Straßenrand mit unveränderter Geschwindigkeit passieren."],
      [("Muss ich mich auf der Rückbank anschnallen?", "Ja. Die Gurtpflicht gilt für alle Insassen auf allen Sitzen mit Gurt."),
       ("Darf ein 9-jähriges Kind auf der Fahrbahn Rad fahren?", "Ja. Kinder bis 10 dürfen den Gehweg benutzen, müssen es aber ab 8 nicht mehr.")],
      dict(qa=SI_QA, tf=SI_TF, topic="Sicherheit, Kinder und Radfahrer"),
      [(20, ctx(kindersitz, GEN3)), (16, ctx(radkind, GEN3)), (18, ctx(weak, GEN3)), (14, ctx(seat, GEN3)), (16, ctx(ladung, GEN3)), (10, ctx(belt, GEN3)), (14, ctx(fahrradstrasse, GEN3))]),
    U("licht-wetter-technik-und-unfall", 4, "Licht, Wetter, Reifen, Panne, Erste Hilfe und Unfall", "Licht, Wetter, Technik und Unfall",
      "Führerschein-Theorie Klasse B: Licht und Nebel, Winterreifen, Profiltiefe, Aquaplaning, Warndreieck, Panne, Erste Hilfe, Verhalten nach Unfällen und sparsames Fahren. 1000 Fragen.",
      "Sichern, helfen, Notruf 112", "Abblendlicht und Nebelschlussleuchte, Winterreifen und 1,6 mm, Warndreieck 50, 100 und 200 m, Erste Hilfe, Unfallflucht und Verbrauch berechnen.",
      "Beleuchtung, Witterung, Fahrzeugtechnik, Pannen, Unfälle, Erste Hilfe und umweltbewusstes Fahren",
      ["<b>Nebelschlussleuchte</b> nur bei Sicht unter 50 m durch Nebel, dann höchstens 50 km/h.",
       "<b>Winterreifen</b> mit Alpine-Symbol bei Glatteis, Schnee und Matsch. <b>Mindestprofil</b>: 1,6 mm.",
       "<b>Warndreieck</b>: innerorts etwa 50 m, außerorts etwa 100 m, Autobahn etwa 200 m. Notruf <b>112</b>, Polizei <b>110</b>."],
      [("6,5 Liter auf 100 km, 240 km Fahrt. Wie viel Kraftstoff?", ["240 ÷ 100 = 2,4", "2,4 × 6,5 = 15,6"], "15,6 Liter")],
      ["Die Nebelschlussleuchte bei Regen einschalten.", "Bei Aquaplaning kräftig bremsen.", "Nach einem kleinen Parkrempler einfach wegfahren."],
      [("Reichen M+S-Reifen noch als Winterreifen?", "Nein. Seit Oktober 2024 gelten nur Reifen mit Alpine-Symbol als Winterreifen."),
       ("Muss ich bei einem Bagatellschaden die Polizei rufen?", "Nicht immer. Aber du musst die Feststellung deiner Person ermöglichen; sonst ist es Unfallflucht.")],
      dict(qa=LW_QA, tf=LW_TF, topic="Licht, Wetter, Technik und Unfall"),
      [(14, ctx(dreieck, GEN3)), (18, ctx(reifen, GEN3)), (12, ctx(licht, GEN3)), (12, ctx(verbrauch, GEN3)), (12, ctx(unfall, GEN3))]),
]
