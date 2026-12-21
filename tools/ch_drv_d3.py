# -*- coding: utf-8 -*-
"""Theorieprüfung Kategorie B (Schweiz), Teil 3: Führerausweis und Massnahmen, Alkohol und Ablenkung, Kinder und Velos, Licht, Wetter, Panne und Unfall (drv.py ch sicher-fahren)."""
import drv
from sci_common import item
from ch_drv_d1 import ctx, pick3
from ch_drv_d2 import num


def U(*a, **k):
    return drv.U("ch", *a, **k)


GEN3 = ["", "Du fährst mit einem Personenwagen.", "Du fährst mit zwei Mitfahrern.", "Du fährst ein geliehenes Auto.", "Du bist auf dem Weg zur Arbeit.",
        "Du fährst zu Freunden.", "Du holst jemanden am Bahnhof ab."]
GENL = ["", "Du bist 19 Jahre alt.", "Du bist 22 Jahre alt.", "Du hast die praktische Prüfung vor einem Jahr bestanden.", "Du fährst meistens zur Arbeit."]


# ================================================================ Führerausweis, Probezeit und Massnahmen
FS_QA = [
    ("Ab welchem Alter kannst du den Lernfahrausweis für die Kategorie B erhalten?", "Ab 17 Jahren", ["Ab 16 Jahren", "Ab 18 Jahren", "Ab 20 Jahren"],
     "Den Lernfahrausweis der Kategorie B gibt es ab 17 Jahren, nach bestandener Basistheorieprüfung."),
    ("Was brauchst du, bevor du den Lernfahrausweis erhältst?", "Den Nothelferkurs, den Sehtest und die bestandene Basistheorieprüfung",
     ["Nur einen Pass", "Den Verkehrskundeunterricht und die praktische Prüfung", "Zehn Fahrstunden"],
     "Für den Lernfahrausweis brauchst du einen Sehtest, den Nothelferkurs und die bestandene Theorieprüfung."),
    ("Wie lange ist der Lernfahrausweis gültig?", "24 Monate", ["6 Monate", "12 Monate", "Unbegrenzt"], "Der Lernfahrausweis der Kategorie B ist 24 Monate gültig."),
    ("Wie lange musst du den Lernfahrausweis mindestens haben, wenn du unter 20 bist, bevor du zur praktischen Prüfung darfst?", "12 Monate", ["1 Monat", "6 Monate", "24 Monate"],
     "Wer jünger als 20 ist, muss den Lernfahrausweis mindestens 12 Monate haben, bevor er zur praktischen Prüfung antreten darf."),
    ("Welche Voraussetzungen muss eine Begleitperson auf Lernfahrten erfüllen?", "Mindestens 23 Jahre alt und seit mindestens 3 Jahren im Besitz des definitiven Führerausweises",
     ["Mindestens 18 Jahre alt", "Mindestens 21 Jahre alt und seit einem Jahr Führerausweis", "Irgendeine Person mit Führerausweis auf Probe"],
     "Die Begleitperson muss mindestens 23 Jahre alt sein und den Führerausweis der Kategorie seit mindestens 3 Jahren besitzen, nicht mehr auf Probe."),
    ("Welches Kennzeichen muss auf Lernfahrten am Auto angebracht sein?", "Ein „L“-Schild gut sichtbar hinten", ["Ein „P“-Schild", "Ein rotes Dreieck", "Nichts"],
     "Auf Lernfahrten muss hinten ein gut sichtbares „L“ angebracht sein."),
    ("Wie lange dauert die Probezeit mit dem Führerausweis auf Probe?", "3 Jahre", ["1 Jahr", "2 Jahre", "5 Jahre"], "Der Führerausweis auf Probe gilt drei Jahre."),
    ("Was musst du nach dem Erhalt des Führerausweises auf Probe innerhalb von 12 Monaten besuchen?", "Einen eintägigen Weiterausbildungskurs (WAB)",
     ["Einen zweiten Nothelferkurs", "Eine zweite Theorieprüfung", "Nichts"],
     "Neulenkerinnen und Neulenker besuchen innerhalb von 12 Monaten einen eintägigen Weiterausbildungskurs."),
    ("Was passiert, wenn dir in der Probezeit der Führerausweis entzogen wird?", "Die Probezeit verlängert sich um ein Jahr", ["Nichts weiter", "Die Probezeit endet", "Du musst nur eine Busse zahlen"],
     "Ein Entzug in der Probezeit verlängert sie um ein Jahr. Ein zweiter Entzug lässt den Führerausweis auf Probe verfallen."),
    ("Was passiert bei einem zweiten Entzug während der Probezeit?", "Der Führerausweis auf Probe verfällt", ["Die Probezeit wird um ein Jahr verlängert", "Nur eine Verwarnung", "Nichts"],
     "Nach einem zweiten Entzug verfällt der Führerausweis auf Probe. Ein neuer Lernfahrausweis ist frühestens nach einem Jahr und mit einem verkehrspsychologischen Gutachten möglich."),
    ("Was bedeutet eine mittelschwere Widerhandlung beim ersten Mal?", "Entzug des Führerausweises für mindestens einen Monat", ["Nur eine Verwarnung", "Entzug für mindestens ein Jahr", "Keine Massnahme"],
     "Nach einer mittelschweren Widerhandlung wird der Führerausweis für mindestens einen Monat entzogen."),
    ("Was bedeutet eine schwere Widerhandlung beim ersten Mal?", "Entzug des Führerausweises für mindestens drei Monate", ["Nur eine Verwarnung", "Entzug für mindestens einen Monat", "Nur eine Ordnungsbusse"],
     "Nach einer schweren Widerhandlung wird der Führerausweis für mindestens drei Monate entzogen."),
    ("Ab welchem Alter musst du dich alle zwei Jahre ärztlich untersuchen lassen, um den Führerausweis zu behalten?", "Ab 75 Jahren", ["Ab 60 Jahren", "Ab 70 Jahren", "Ab 80 Jahren"],
     "Ab 75 Jahren ist alle zwei Jahre eine verkehrsmedizinische Kontrolle nötig."),
    ("Welche Dokumente musst du beim Fahren mitführen?", "Den Führerausweis und den Fahrzeugausweis", ["Nur den Pass", "Den Kaufvertrag des Autos", "Nur die Versicherungspolice"],
     "Führerausweis und Fahrzeugausweis musst du auf jeder Fahrt dabeihaben."),
]
FS_TF = [
    "den Lernfahrausweis der Kategorie B gibt es ab [17|16|18|20] Jahren",
    "der Lernfahrausweis ist [24|6|12|36] Monate gültig",
    "wer unter 20 ist, muss den Lernfahrausweis vor der praktischen Prüfung mindestens [12|1|3|24] Monate haben",
    "eine Begleitperson muss mindestens [23|18|20|25] Jahre alt sein",
    "die Begleitperson muss den definitiven Führerausweis seit mindestens [3|1|2|5] Jahren besitzen",
    "die Probezeit dauert [drei Jahre|zwei Jahre|ein Jahr|fünf Jahre]",
    "der Weiterausbildungskurs dauert [einen Tag|eine Woche|zwei Stunden|zwei Tage]",
    "ein Entzug in der Probezeit verlängert sie um [ein Jahr|einen Monat|drei Jahre|zwei Jahre]",
    "nach einer schweren Widerhandlung wird der Führerausweis beim ersten Mal für mindestens [drei Monate|einen Monat|ein Jahr|eine Woche] entzogen",
    "ab [75|60|70|80] Jahren ist alle zwei Jahre eine verkehrsmedizinische Kontrolle nötig",
    ("auf Lernfahrten muss ein „L“-Schild hinten am Auto sein", "auf Lernfahrten braucht es kein Kennzeichen am Auto"),
    ("Führerausweis und Fahrzeugausweis gehören auf jede Fahrt mit", "den Fahrzeugausweis darfst du immer zu Hause lassen"),
]


def begleit(R, lv):
    age = R.choice([18, 19, 20, 22, 23, 24, 26, 30, 45, 60])
    yrs = R.choice([1, 2, 3, 4, 6, 10, 20])
    yrs = min(yrs, age - 18)
    probe = yrs < 3 and R.random() < 0.6
    rel = R.choice(["dein Bruder", "deine Mutter", "dein Onkel", "deine Kollegin", "dein Nachbar", "deine Cousine"])
    ok = age >= 23 and yrs >= 3 and not probe
    a = "Ja, die Person erfüllt die Bedingungen" if ok else "Nein, die Person erfüllt die Bedingungen nicht"
    w = [x for x in ["Ja, die Person erfüllt die Bedingungen", "Nein, die Person erfüllt die Bedingungen nicht", "Ja, aber nur innerorts", "Nur, wenn ein Fahrlehrer dabei ist"] if x != a]
    return item("Du hast den Lernfahrausweis. %s ist %d Jahre alt und hat den Führerausweis seit %d Jahr%s%s. Darf diese Person dich auf einer Lernfahrt begleiten?"
                % (rel[:1].upper() + rel[1:], age, yrs, "" if yrs == 1 else "en", " (noch auf Probe)" if probe else ""), a, w,
                "Begleitpersonen müssen mindestens 23 Jahre alt sein und den definitiven Führerausweis seit mindestens 3 Jahren besitzen.")


def wait_exam(R, lv):
    age = R.choice([17, 18, 19, 20, 21, 25])
    months = R.choice([2, 4, 6, 8, 10, 11, 12, 14])
    ok = age >= 20 or months >= 12
    a = "Ja" if ok else "Nein, ich muss den Lernfahrausweis zuerst 12 Monate haben"
    w = [x for x in ["Ja", "Nein, ich muss den Lernfahrausweis zuerst 12 Monate haben", "Nein, ich muss zuerst 24 Monate warten", "Nur mit Begleitperson über 30"] if x != a]
    return item("Du bist %d Jahre alt und hast den Lernfahrausweis seit %d Monaten. Darfst du dich zur praktischen Prüfung anmelden (VKU besucht)?" % (age, months), a, w,
                "Wer bei der Erteilung des Lernfahrausweises unter 20 ist, muss ihn mindestens 12 Monate besitzen, bevor er zur praktischen Prüfung darf. Ab 20 gilt diese Frist nicht.")


VERST = [("die erste mittelschwere Widerhandlung", "Entzug für mindestens 1 Monat und Verlängerung der Probezeit um 1 Jahr"),
         ("die erste schwere Widerhandlung", "Entzug für mindestens 3 Monate und Verlängerung der Probezeit um 1 Jahr"),
         ("eine zweite Widerhandlung mit Entzug", "Der Führerausweis auf Probe verfällt"),
         ("eine Ordnungsbusse für 5 km/h zu schnell innerorts", "Nur die Busse, keine Massnahme gegen den Führerausweis")]


def probe(R, lv):
    what, a = R.choice(VERST)
    w = pick3(R, [x[1] for x in VERST] + ["Nur eine schriftliche Verwarnung"], a)
    return item("Du hast den Führerausweis auf Probe. Du begehst %s. Was folgt?" % what, a, w,
                "Ein Entzug in der Probezeit verlängert sie um ein Jahr. Bei einem zweiten Entzug verfällt der Führerausweis auf Probe.")


MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]


def fristen(R, lv):
    m = R.randrange(12)
    y = R.choice([2024, 2025, 2026, 2027])
    k = R.randrange(4)
    if k == 0:
        a = "%s %d" % (MONATE[m], y + 3)
        w = ["%s %d" % (MONATE[m], y + d) for d in (1, 2, 4)]
        return item("Du hast deinen Führerausweis auf Probe im %s %d erhalten und keine Widerhandlungen begangen. Wann endet die Probezeit ungefähr?" % (MONATE[m], y), a, w,
                    "Die Probezeit dauert drei Jahre: %s %d." % (MONATE[m], y + 3))
    if k == 1:
        a = "%s %d" % (MONATE[m], y + 4)
        w = ["%s %d" % (MONATE[m], y + d) for d in (3, 5, 6)]
        return item("Du hast den Führerausweis auf Probe im %s %d erhalten. Der Führerausweis wird dir in der Probezeit einmal entzogen. Wann endet die Probezeit nun ungefähr?"
                    % (MONATE[m], y), a, w, "Drei Jahre Probezeit plus ein Jahr Verlängerung wegen des Entzugs: %s %d (die Dauer des Entzugs kommt noch dazu)." % (MONATE[m], y + 4))
    if k == 2:
        a = "Bis %s %d" % (MONATE[m], y + 2)
        w = ["Bis %s %d" % (MONATE[m], y + d) for d in (1, 3)] + ["Bis %s %d" % (MONATE[(m + 6) % 12], y + (1 if m + 6 >= 12 else 0))]
        return item("Dein Lernfahrausweis wurde im %s %d ausgestellt. Bis wann ist er gültig?" % (MONATE[m], y), a, w,
                    "Der Lernfahrausweis ist 24 Monate gültig: bis %s %d." % (MONATE[m], y + 2))
    a = "Bis %s %d" % (MONATE[m], y + 1)
    w = ["Bis %s %d" % (MONATE[m], y + d) for d in (2, 3)] + ["Bis %s %d" % (MONATE[(m + 6) % 12], y + (1 if m + 6 >= 12 else 0))]
    return item("Du hast den Führerausweis auf Probe im %s %d erhalten. Bis wann musst du den Weiterausbildungskurs (WAB) besucht haben?" % (MONATE[m], y), a, w,
                "Den eintägigen WAB-Kurs besuchst du innerhalb von 12 Monaten: bis %s %d." % (MONATE[m], y + 1))


def alter(R, lv):
    born = R.choice([1990, 1995, 2000, 2003, 2005, 2006, 2007, 2008, 2009, 2010])
    now = R.choice([2025, 2026, 2027])
    age = now - born
    k = R.randrange(2)
    if k == 0:
        ok = age >= 17
        a = "Ja" if ok else "Nein, erst ab 17 Jahren"
        w = [x for x in ["Ja", "Nein, erst ab 17 Jahren", "Nein, erst ab 18 Jahren", "Ja, aber nur mit Fahrlehrer"] if x != a]
        return item("Jemand ist %d geboren und hat im Jahr %d schon Geburtstag gehabt. Darf diese Person in diesem Jahr den Lernfahrausweis der Kategorie B erhalten?" % (born, now),
                    a, w, "%d − %d = %d Jahre. Den Lernfahrausweis gibt es ab 17 Jahren." % (now, born, age))
    t = R.choice([70, 74, 75, 76, 80])
    b2 = now - t
    ok = t >= 75
    a = "Ja, ab 75 Jahren alle zwei Jahre" if ok else "Nein, erst ab 75 Jahren"
    w = [x for x in ["Ja, ab 75 Jahren alle zwei Jahre", "Nein, erst ab 75 Jahren", "Ja, ab 70 Jahren jedes Jahr", "Nein, nie"] if x != a]
    return item("Ein Autofahrer ist %d geboren. Muss er im Jahr %d (er hat schon Geburtstag gehabt) zur verkehrsmedizinischen Kontrolle?" % (b2, now), a, w,
                "%d − %d = %d Jahre. Ab 75 Jahren ist alle zwei Jahre eine verkehrsmedizinische Kontrolle nötig." % (now, b2, t))


def mfk(R, lv):
    y = R.choice([2018, 2019, 2020, 2021, 2022, 2023])
    k = R.randrange(2)
    first = y + 4
    if k == 0:
        a = "Im Jahr %d" % first
        w = ["Im Jahr %d" % x for x in (y + 1, y + 2, y + 3, y + 5, y + 6) if x != first]
        R.shuffle(w)
        return item("Ein neuer Personenwagen wird %d zum ersten Mal in Verkehr gesetzt. Wann muss er zum ersten Mal zur Motorfahrzeugkontrolle (MFK)?" % y, a, w[:3],
                    "Personenwagen gehen erstmals nach 4 Jahren zur MFK, dann nach 3 Jahren und danach alle 2 Jahre: %d." % first)
    a = "Im Jahr %d" % (first + 3)
    w = ["Im Jahr %d" % x for x in (first + 1, first + 2, first + 4, first + 5) if x != first + 3]
    R.shuffle(w)
    return item("Ein Personenwagen war %d zum ersten Mal bei der Motorfahrzeugkontrolle (4 Jahre nach der ersten Inverkehrsetzung). Wann ist die zweite Kontrolle fällig?" % first,
                a, w[:3], "Nach der ersten MFK folgt die zweite nach 3 Jahren, danach alle 2 Jahre: %d." % (first + 3))


# ================================================================ Alkohol, Drogen und Ablenkung
AL_QA = [
    ("Welche Blutalkoholgrenze gilt für erfahrene Lenkerinnen und Lenker?", "0.5 Promille", ["0.0 Promille", "0.8 Promille", "1.0 Promille"],
     "Ab 0.5 Promille (0.25 mg/l in der Atemluft) giltst du als fahrunfähig."),
    ("Welche Grenze gilt für Neulenker mit dem Führerausweis auf Probe?", "Alkoholverbot: höchstens 0.1 Promille", ["0.5 Promille", "0.3 Promille", "0.8 Promille"],
     "Für Neulenker, Lernfahrer, Begleitpersonen, Fahrlehrer und Berufschauffeure gilt ein Alkoholverbot (0.1 Promille)."),
    ("Ab wie viel Promille gilt Alkohol am Steuer als qualifiziert, also als schwere Widerhandlung?", "Ab 0.8 Promille", ["Ab 0.5 Promille", "Ab 1.1 Promille", "Ab 1.6 Promille"],
     "Ab 0.8 Promille (0.4 mg/l) liegt eine schwere Widerhandlung vor; der Führerausweis wird für mindestens drei Monate entzogen."),
    ("Wie schnell baut der Körper Alkohol ungefähr ab?", "Etwa 0.1 Promille pro Stunde", ["Etwa 0.5 Promille pro Stunde", "Etwa 1 Promille pro Stunde", "Gar nicht ohne Kaffee"],
     "Der Körper baut nur etwa 0.1 Promille pro Stunde ab. Kaffee, kalte Duschen oder Schlaf beschleunigen das nicht."),
    ("Was gilt bei Drogen wie Cannabis am Steuer?", "Nulltoleranz: Schon kleine Mengen im Blut führen zur Fahrunfähigkeit", ["Bis 5 Joints pro Woche ist erlaubt", "Nur wenn man Ausfallerscheinungen hat", "Cannabis ist am Steuer erlaubt"],
     "Für Cannabis, Kokain, Heroin und weitere Drogen gilt Nulltoleranz."),
    ("Darfst du beim Fahren mit dem Handy in der Hand telefonieren?", "Nein", ["Ja, wenn du langsam fährst", "Ja, innerorts", "Ja, an Lichtsignalen"],
     "Telefonieren ohne Freisprecheinrichtung ist während der Fahrt verboten; die Ordnungsbusse beträgt 100 Franken."),
    ("Wie oft solltest du auf langen Fahrten eine Pause machen?", "Etwa alle zwei Stunden", ["Alle sechs Stunden", "Nur wenn du einschläfst", "Nie, Pausen verlängern die Fahrt"],
     "Müdigkeit kommt schleichend. Plane etwa alle zwei Stunden eine Pause ein."),
    ("Was tust du, wenn du am Steuer müde wirst?", "Bei der nächsten Gelegenheit anhalten und eine Pause machen", ["Lauter Musik hören", "Das Fenster öffnen und weiterfahren", "Schneller fahren, um früher anzukommen"],
     "Gegen Müdigkeit hilft nur eine Pause oder ein kurzer Schlaf. Musik und frische Luft wirken nur kurz."),
    ("Was gilt bei Medikamenten, die müde machen können?", "Du darfst nicht fahren, wenn sie deine Fahrfähigkeit beeinträchtigen", ["Medikamente sind immer erlaubt", "Nur Schmerzmittel sind verboten", "Nur nachts nicht fahren"],
     "Lies den Beipackzettel und frage im Zweifel die Ärztin oder den Apotheker."),
]
AL_TF = [
    "für erfahrene Lenker gilt eine Grenze von [0.5|0.8|0.3|1.0] Promille",
    "für Neulenker mit Führerausweis auf Probe gilt höchstens [0.1|0.5|0.3|0.8] Promille",
    "ab [0.8|0.5|1.1|1.6] Promille ist Alkohol am Steuer eine schwere Widerhandlung",
    "der Körper baut etwa [0.1|0.5|1.0|0.3] Promille pro Stunde ab",
    "für Cannabis am Steuer gilt [Nulltoleranz|eine Grenze von 5 Joints|keine Regel|eine Grenze von 0.5 Promille]",
    "für das Telefonieren mit dem Handy in der Hand beträgt die Ordnungsbusse [100|40|250|20] Franken",
    "auf langen Fahrten machst du etwa alle [zwei|sechs|acht|zehn] Stunden eine Pause",
    ("Kaffee beschleunigt den Alkoholabbau nicht", "Kaffee macht in wenigen Minuten nüchtern"),
    ("auch Begleitpersonen auf Lernfahrten dürfen höchstens 0.1 Promille haben", "Begleitpersonen dürfen beliebig viel getrunken haben"),
]

DRINKS = [("ein Glas Bier (3 dl, 5 %)", 300, 5), ("eine Stange Bier (3 dl, 5 %)", 300, 5), ("eine Flasche Bier (5 dl, 5 %)", 500, 5), ("ein Glas Wein (2 dl, 12 %)", 200, 12),
          ("ein Glas Prosecco (1 dl, 11 %)", 100, 11), ("ein Schnaps (2 cl, 40 %)", 20, 40), ("ein Panaché (5 dl, 2.5 %)", 500, 2.5)]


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
        return item("Wie viel reiner Alkohol steckt ungefähr in %s? (Faustregel: Milliliter × Volumenprozent ÷ 100 × 0.8)" % d, a, w[:3],
                    "%d ml × %s %% ÷ 100 × 0.8 = %s g Alkohol." % (ml, num(vol), num(g)))
    if k == 1:
        d, ml, vol = R.choice(DRINKS[:5])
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
        return item("%s mit %d kg trinkt %d × %s, insgesamt %s g Alkohol. Wie hoch ist der Blutalkohol nach der Widmark-Faustregel höchstens "
                    "(Gramm ÷ (Körpergewicht × %s))?" % (sex[:1].upper() + sex[1:], kg, n, d, num(g), num(r)), a, w[:3],
                    "%s g ÷ (%d × %s) ≈ %s Promille. Das ist nur eine Schätzung; wer fährt, trinkt am besten gar nicht." % (num(g), kg, num(r), num(round(p, 1))))
    p = R.choice([0.4, 0.5, 0.6, 0.8, 1.0, 1.2])
    h = round(p / 0.1)
    a = "Etwa %d Stunden" % h
    w = ["Etwa %d Stunden" % x for x in sorted({max(1, h // 2), h * 2, 1, h + 3}) if x != h]
    R.shuffle(w)
    return item("Jemand hat um Mitternacht %s Promille. Wie lange dauert es ungefähr, bis der Alkohol abgebaut ist, wenn der Körper etwa 0.1 Promille pro Stunde abbaut?"
                % num(p), a, w[:3], "%s Promille ÷ 0.1 pro Stunde = etwa %d Stunden. Kaffee oder Schlaf beschleunigen den Abbau nicht." % (num(p), h))


def promille(R, lv):
    who, kind = R.choice([("Du hast den Führerausweis auf Probe", "nov"), ("Du bist Lernfahrer mit Begleitperson", "nov"),
                          ("Du hast seit zehn Jahren den definitiven Führerausweis", "exp"), ("Du begleitest als Begleitperson eine Lernfahrt", "beg"),
                          ("Du fährst seit fünf Jahren Auto, die Probezeit ist vorbei", "exp")])
    if kind == "nov":
        p = R.choice([0.0, 0.2, 0.3, 0.4, 0.9, 1.2, 1.7])
    elif kind == "beg":
        p = R.choice([0.0, 0.2, 0.3, 0.4, 0.6])
    else:
        p = R.choice([0.0, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.9, 1.2, 1.7])
    if p == 0:
        a = "Erlaubt, der Wert liegt unter 0.1 Promille"
    elif p >= 0.8:
        a = "Schwere Widerhandlung: Entzug des Führerausweises für mindestens 3 Monate"
    elif kind == "beg":
        a = "Nicht erlaubt: Für Begleitpersonen gilt das Alkoholverbot"
    elif kind == "nov":
        a = "Verstoss gegen das Alkoholverbot für Neulenker und Lernfahrer"
    elif p >= 0.5:
        a = "Fahren in angetrunkenem Zustand ab 0.5 Promille"
    else:
        a = "Erlaubt, solange keine Ausfallerscheinungen vorliegen"
    w = pick3(R, ["Erlaubt, der Wert liegt unter 0.1 Promille", "Nicht erlaubt: Für Begleitpersonen gilt das Alkoholverbot",
                  "Verstoss gegen das Alkoholverbot für Neulenker und Lernfahrer", "Schwere Widerhandlung: Entzug des Führerausweises für mindestens 3 Monate",
                  "Fahren in angetrunkenem Zustand ab 0.5 Promille", "Erlaubt, solange keine Ausfallerscheinungen vorliegen"], a)
    return item("%s. Bei einer Kontrolle hast du %s Promille, ohne Fahrfehler. Was gilt?" % (who, num(p) if p else "0.0"), a, w,
                "Alkoholverbot (weniger als 0.1 Promille) für Lernfahrer, Begleitpersonen und Neulenker. Sonst gilt 0.5 Promille, ab 0.8 Promille ist es eine schwere Widerhandlung.")


DIST = [("das Handy in der Hand hältst und telefonierst", "Verboten"), ("über die Freisprecheinrichtung telefonierst", "Erlaubt"),
        ("an einem roten Lichtsignal mit laufendem Motor eine Nachricht tippst", "Verboten"),
        ("am Strassenrand parkiert hast und telefonierst", "Erlaubt"),
        ("das Navigationsgerät per Sprachbefehl bedienst", "Erlaubt"), ("während der Fahrt eine lange Adresse ins Navi tippst", "Verboten"),
        ("ein Tablet in der Hand hältst, um ein Video zu schauen", "Verboten"), ("ein Gerät verwendest, das vor Radarkontrollen warnt", "Verboten")]


def handy(R, lv):
    sit, a = R.choice(DIST)
    w = [x for x in ["Verboten", "Erlaubt", "Erlaubt, wenn du langsam fährst", "Erlaubt, wenn niemand vor dir fährt"] if x != a]
    return item("Ist es erlaubt, wenn du am Steuer %s?" % sit, a, w,
                "Während der Fahrt darfst du kein Telefon in der Hand halten. Freisprechen und Sprachbefehle sind erlaubt. Radarwarngeräte sind verboten.")


OB2 = [("mit dem Handy in der Hand telefoniert", 100), ("die Sicherheitsgurte nicht getragen", 60), ("am Tag ohne Licht gefahren", 40),
       ("den Fahrzeugausweis nicht mitgeführt", 20), ("ein rotes Lichtsignal missachtet", 250)]


def ob_fine(R, lv):
    what, chf = R.choice(OB2)
    a = "%d Franken" % chf
    w = ["%d Franken" % x for x in (20, 40, 60, 100, 120, 250) if x != chf]
    R.shuffle(w)
    return item("Ein Autofahrer hat %s. Welche Ordnungsbusse bezahlt er?" % what, a, w[:3],
                "Handy in der Hand 100 Franken, Gurt nicht getragen 60 Franken, kein Licht am Tag 40 Franken, Fahrzeugausweis vergessen 20 Franken, Rotlicht missachtet 250 Franken.")


def pause(R, lv):
    km = R.choice([300, 400, 500, 600, 700, 800, 900])
    hours = km // 100
    p = (hours - 1) // 2
    a = "Mindestens %d Pause%s" % (p, "" if p == 1 else "n")
    w = ["Mindestens %d Pause%s" % (x, "" if x == 1 else "n") for x in sorted({0, p + 1, p + 2, max(0, p - 1), 5}) if x != p]
    R.shuffle(w)
    return item("Du fährst %d km und brauchst etwa %d Stunden. Du willst spätestens alle zwei Stunden eine Pause machen. Wie viele Pausen sind das mindestens?"
                % (km, hours), a, w[:3], "Bei %d Stunden Fahrt und einer Pause nach jeweils zwei Stunden sind es %d Pause%s." % (hours, p, "" if p == 1 else "n"))


# ================================================================ Kinder, Velos und Fussgänger
SI_QA = [
    ("Bis wann brauchen Kinder im Auto einen Kindersitz?", "Bis 12 Jahre, wenn sie kleiner als 150 cm sind", ["Bis 6 Jahre", "Bis 10 Jahre, unabhängig von der Grösse", "Bis 14 Jahre oder 160 cm"],
     "Kinder unter 12 Jahren, die kleiner als 150 cm sind, müssen in einem geeigneten Kindersitz gesichert sein."),
    ("Darfst du einen rückwärtsgerichteten Kindersitz auf dem Beifahrersitz verwenden?", "Nur wenn der Beifahrer-Airbag ausgeschaltet ist", ["Immer", "Nie", "Nur innerorts"],
     "Ein auslösender Airbag ist für ein Kind im rückwärtsgerichteten Sitz lebensgefährlich."),
    ("Wer ist dafür verantwortlich, dass Kinder unter 12 Jahren im Auto richtig gesichert sind?", "Die Person am Steuer", ["Die Eltern, auch wenn sie nicht im Auto sind", "Das Kind selbst", "Der Fahrzeughalter"],
     "Für die Sicherung von Kindern unter 12 Jahren ist der Fahrzeugführer verantwortlich."),
    ("Bis zu welchem Alter dürfen Kinder auf dem Trottoir Velo fahren, wenn es keinen Radweg oder Radstreifen gibt?", "Bis 12 Jahre", ["Bis 6 Jahre", "Bis 8 Jahre", "Bis 16 Jahre"],
     "Kinder bis 12 Jahre dürfen auf dem Trottoir Velo fahren, wenn kein Radweg oder Radstreifen vorhanden ist. Sie nehmen Rücksicht auf Fussgänger."),
    ("Wie verhältst du dich, wenn Kinder am Strassenrand stehen?", "Langsamer fahren und bremsbereit sein", ["Hupen, damit sie stehen bleiben", "Schneller vorbeifahren", "Nichts Besonderes tun"],
     "Kinder sind unberechenbar. Fahre langsamer und sei bereit, sofort anzuhalten."),
    ("Wie viel seitlichen Abstand hältst du beim Überholen von Velofahrern?", "Genug, ausserorts empfohlen etwa 1.5 Meter", ["30 Zentimeter genügen", "Gar keinen, wenn sie am Rand fahren", "Genau 50 Zentimeter"],
     "Velofahrer können wegen Wind oder Schlaglöchern ausweichen. Halte genug Abstand und überhole nur, wenn es sicher ist."),
    ("Wie öffnest du die Fahrertür, um Velofahrer nicht zu gefährden?", "Mit der rechten Hand und mit Blick nach hinten", ["Schnell mit der linken Hand", "Erst öffnen, dann schauen", "Nur mit offenem Fenster"],
     "Mit der rechten Hand drehst du dich automatisch und siehst, ob ein Velo kommt."),
    ("Wer hat in einer Begegnungszone Vortritt?", "Fussgänger", ["Autos", "Velos vor Fussgängern", "Wer von rechts kommt, auch vor Fussgängern"],
     "In der Begegnungszone haben Fussgänger Vortritt; es gilt höchstens 20 km/h."),
]
SI_TF = [
    "einen Kindersitz brauchen Kinder bis [12|6|10|14] Jahre, wenn sie kleiner als 150 cm sind",
    "die Grösse, ab der kein Kindersitz mehr nötig ist, beträgt [150|135|120|160] cm",
    "rückwärtsgerichtete Kindersitze vorne nur mit [ausgeschaltetem Beifahrer-Airbag|eingeschaltetem Airbag|offenem Fenster|Warnblinker]",
    "für die Sicherung von Kindern unter 12 Jahren ist [die Person am Steuer|das Kind selbst|der Fahrzeughalter|die Versicherung] verantwortlich",
    "Kinder dürfen ohne Radweg oder Radstreifen bis [12|6|8|16] Jahre auf dem Trottoir Velo fahren",
    "Blinde mit weissem Stock haben [immer|nur am Fussgängerstreifen|nie|nur nachts] Vortritt",
    ("die Gurtpflicht gilt auf allen Sitzen mit Gurt", "auf den Rücksitzen muss man sich nie angurten"),
    ("gegenüber Kindern fährst du besonders vorsichtig und bremsbereit", "Kinder müssen immer warten, bis die Autos vorbei sind"),
]

BASE = {3: 96, 4: 104, 5: 111, 6: 117, 7: 124, 8: 130, 9: 135, 10: 141, 11: 147, 12: 152, 13: 157}


def kindersitz(R, lv):
    age = R.choice(list(BASE))
    cm = BASE[age] + R.randint(-7, 7)
    need = age < 12 and cm < 150
    a = "Ja, ein passender Kindersitz ist Pflicht" if need else "Nein, die normale Sicherheitsgurte genügt"
    w = [x for x in ["Ja, ein passender Kindersitz ist Pflicht", "Nein, die normale Sicherheitsgurte genügt", "Nur auf der Autobahn", "Nur wenn das Kind vorne sitzt"] if x != a]
    return item("Ein Kind ist %d Jahre alt und %d cm gross. Braucht es im Auto einen Kindersitz?" % (age, cm), a, w,
                "Kindersitz ist Pflicht für Kinder unter 12 Jahren, die kleiner als 150 cm sind. Ist eine der beiden Grenzen erreicht, genügt die Sicherheitsgurte.")


SEATS = [("auf dem Beifahrersitz in einer rückwärtsgerichteten Babyschale, der Airbag ist eingeschaltet", False, "Rückwärtsgerichtete Kindersitze vorne nur mit ausgeschaltetem Beifahrer-Airbag."),
         ("auf dem Beifahrersitz in einer rückwärtsgerichteten Babyschale, der Airbag ist ausgeschaltet", True, "Mit ausgeschaltetem Airbag ist das erlaubt."),
         ("auf dem Rücksitz im passenden Kindersitz, angegurtet", True, "Das ist richtig gesichert."),
         ("auf dem Rücksitz nur mit der Erwachsenengurte, das Kind ist 7 Jahre alt und 125 cm gross", False, "Unter 12 Jahren und unter 150 cm braucht es einen Kindersitz."),
         ("auf dem Schoss eines Erwachsenen auf dem Rücksitz", False, "Kinder müssen in einem eigenen, geeigneten Kindersitz gesichert sein."),
         ("auf dem Rücksitz auf einer Sitzerhöhung mit Gurte, 9 Jahre alt und 135 cm gross", True, "Eine zugelassene Sitzerhöhung ist ein Kindersitz für grössere Kinder.")]


def seat(R, lv):
    sit, ok, why = R.choice(SEATS)
    a = "Ja, so ist es erlaubt" if ok else "Nein, so ist es nicht erlaubt"
    w = [x for x in ["Ja, so ist es erlaubt", "Nein, so ist es nicht erlaubt", "Ja, aber nur innerorts", "Ja, wenn du langsam fährst"] if x != a]
    return item("Ein Kind fährt %s. Ist das erlaubt?" % sit, a, w, why)


BELT = [("Dein erwachsener Beifahrer ist nicht angegurtet.", "Der Beifahrer selbst"), ("Ein 6-jähriges Kind auf dem Rücksitz ist nicht gesichert.", "Du als Lenker"),
        ("Ein 30-jähriger Mitfahrer auf dem Rücksitz ist nicht angegurtet.", "Der Mitfahrer selbst"),
        ("Ein 10-jähriges Kind (138 cm) sitzt ohne Kindersitz nur mit Gurte.", "Du als Lenker")]


def belt(R, lv):
    sit, a = R.choice(BELT)
    w = pick3(R, ["Der Beifahrer selbst", "Du als Lenker", "Der Mitfahrer selbst", "Der Fahrzeughalter", "Niemand"], a)
    return item("Du fährst und wirst kontrolliert. %s Wer ist dafür verantwortlich?" % sit, a, w,
                "Erwachsene Mitfahrer sind für ihre Gurte selbst verantwortlich. Für die Sicherung von Kindern unter 12 Jahren ist die Person am Steuer verantwortlich.")


def velokind(R, lv):
    age = R.choice([6, 8, 9, 10, 11, 12, 13, 14, 15])
    lane = R.choice([True, False])
    if age <= 12 and not lane:
        a = "Ja, es darf auf dem Trottoir fahren und nimmt Rücksicht auf Fussgänger"
    else:
        a = "Nein, es fährt auf dem Radweg, dem Radstreifen oder der Fahrbahn"
    w = pick3(R, ["Ja, es darf auf dem Trottoir fahren und nimmt Rücksicht auf Fussgänger", "Nein, es fährt auf dem Radweg, dem Radstreifen oder der Fahrbahn",
                  "Ja, aber nur mit Helm und Licht", "Nein, Kinder dürfen gar nicht Velo fahren"], a)
    return item("Ein %d-jähriges Kind fährt Velo. %s Darf es auf dem Trottoir fahren?" % (age, "Es gibt einen Radstreifen." if lane else "Es gibt weder Radweg noch Radstreifen."),
                a, w, "Kinder bis 12 Jahre dürfen auf dem Trottoir fahren, wenn kein Radweg oder Radstreifen vorhanden ist. Sie fahren vorsichtig und lassen Fussgängern den Vortritt.")


WEAK = [("Am Strassenrand steht ein Kind und schaut auf sein Handy.", "Langsamer fahren und bremsbereit sein"),
        ("Ein älterer Mann mit Gehstock überquert langsam den Fussgängerstreifen.", "Anhalten und ihn in Ruhe gehen lassen"),
        ("Ein Fussgänger mit weissem Stock steht am Trottoirrand.", "Anhalten und ihn überqueren lassen, nicht hupen"),
        ("Vor dir rollt ein Ball auf die Strasse.", "Sofort bremsbereit sein, weil ein Kind hinterherlaufen kann"),
        ("Ein Velofahrer vor dir schaut über die linke Schulter.", "Damit rechnen, dass er nach links ausschwenkt, und Abstand halten"),
        ("Eine Gruppe Kinder steht an einem Fussgängerstreifen.", "Anhalten und die Kinder über die Strasse lassen"),
        ("Ein Reiter auf einem Pferd ist auf der Strasse.", "Langsam und mit grossem Abstand vorbeifahren, nicht hupen")]


def weak(R, lv):
    sit, a = R.choice(WEAK)
    w = pick3(R, [x[1] for x in WEAK] + ["Hupen, damit sie stehen bleiben", "Mit gleicher Geschwindigkeit weiterfahren"], a)
    return item("%s Wie verhältst du dich?" % sit, a, w, "Richtig: %s. Gegenüber Kindern, älteren und behinderten Menschen bist du besonders vorsichtig." % a)


# ================================================================ Licht, Wetter, Panne und Unfall
LW_QA = [
    ("Musst du am Tag mit Licht fahren?", "Ja, mit Abblendlicht oder Tagfahrlicht", ["Nein, nur nachts", "Nur auf der Autobahn", "Nur im Winter"],
     "In der Schweiz gilt Licht am Tag: Abblendlicht oder Tagfahrlicht. Ohne Licht kostet es 40 Franken Ordnungsbusse."),
    ("Wann darfst du das Nebelschlusslicht einschalten?", "Nur wenn die Sichtweite unter 50 Meter liegt", ["Bei jedem Regen", "Nachts immer", "Wenn hinter dir jemand dicht auffährt"],
     "Das Nebelschlusslicht blendet stark. Es ist nur bei Sichtweiten unter 50 Metern erlaubt."),
    ("Wie tief muss das Reifenprofil mindestens sein?", "1.6 mm", ["1 mm", "3 mm", "4 mm"],
     "Gesetzlich sind 1.6 mm vorgeschrieben. Für Winterreifen werden mindestens 4 mm empfohlen."),
    ("Gilt in der Schweiz eine allgemeine Winterreifenpflicht?", "Nein, aber dein Fahrzeug muss den Verhältnissen angepasst ausgerüstet sein",
     ["Ja, von Oktober bis Ostern", "Ja, ab dem ersten Schnee", "Ja, nur in den Bergkantonen"],
     "Es gibt keine allgemeine Winterreifenpflicht. Wer aber mit ungeeigneter Ausrüstung den Verkehr behindert oder einen Unfall verursacht, wird bestraft."),
    ("Wie weit hinter dem Fahrzeug stellst du das Pannendreieck ausserorts mindestens auf?", "50 Meter", ["10 Meter", "20 Meter", "200 Meter"],
     "Das Pannendreieck stellst du ausserorts mindestens 50 Meter, auf Autobahnen mindestens 100 Meter hinter dem Fahrzeug auf."),
    ("Wie weit hinter dem Fahrzeug stellst du das Pannendreieck auf der Autobahn mindestens auf?", "100 Meter", ["50 Meter", "20 Meter", "300 Meter"],
     "Auf Autobahnen gehört das Pannendreieck mindestens 100 Meter hinter das Fahrzeug."),
    ("Welche Nummer wählst du, um die Polizei zu rufen?", "117", ["118", "144", "1414"], "Polizei 117, Feuerwehr 118, Sanität 144, Rega 1414, europäischer Notruf 112."),
    ("Welche Nummer hat die Sanität (Ambulanz)?", "144", ["117", "118", "140"], "Sanitätsnotruf: 144."),
    ("Welche Nummer hat die Feuerwehr?", "118", ["117", "144", "112"], "Feuerwehr: 118."),
    ("Was tust du bei Aquaplaning?", "Auskuppeln, nicht bremsen und das Lenkrad gerade halten", ["Stark bremsen", "Kräftig Gas geben", "Stark lenken"],
     "Bei Aquaplaning verlieren die Reifen den Kontakt zur Strasse. Gas weg, auskuppeln, gerade halten, bis die Reifen wieder greifen."),
    ("Was musst du nach einem Unfall mit Verletzten tun?", "Sofort anhalten, die Unfallstelle sichern, Erste Hilfe leisten und die Polizei benachrichtigen",
     ["Weiterfahren und später anrufen", "Nur die Versicherung informieren", "Fotos machen und gehen"],
     "Bei Unfällen mit Verletzten musst du halten, helfen und sofort die Polizei benachrichtigen."),
    ("Du hast ein parkiertes Auto beschädigt und findest den Halter nicht. Was tust du?", "Sofort die Polizei benachrichtigen", ["Einen Zettel hinterlassen und wegfahren", "Nichts, der Schaden ist klein", "Am nächsten Tag die Versicherung anrufen"],
     "Bei Sachschaden musst du sofort den Geschädigten benachrichtigen. Ist das nicht möglich, informierst du sofort die Polizei."),
    ("In welchem Rhythmus machst du bei der Herz-Lungen-Wiederbelebung Herzdruckmassage und Beatmung?", "30-mal drücken, 2-mal beatmen", ["15-mal drücken, 2-mal beatmen", "5-mal drücken, 1-mal beatmen", "Nur beatmen"],
     "Bei Erwachsenen gilt 30 Kompressionen und 2 Beatmungen, 100 bis 120 Kompressionen pro Minute."),
]
LW_TF = [
    "das Nebelschlusslicht ist nur bei Sichtweiten unter [50|100|200|20] Metern erlaubt",
    "das Reifenprofil muss mindestens [1.6|1|3|4] mm tief sein",
    "das Pannendreieck stellst du ausserorts mindestens [50|10|20|200] Meter hinter dem Fahrzeug auf",
    "auf der Autobahn stellst du das Pannendreieck mindestens [100|50|20|300] Meter hinter dem Fahrzeug auf",
    "die Polizei erreichst du unter der Nummer [117|118|144|140]",
    "die Sanität erreichst du unter der Nummer [144|117|118|1414]",
    "die Feuerwehr erreichst du unter der Nummer [118|117|144|145]",
    "bei der Wiederbelebung von Erwachsenen drückst du [30|15|5|50]-mal, dann beatmest du 2-mal",
    "am Tag fährst du mit [Abblendlicht oder Tagfahrlicht|ausgeschaltetem Licht|Nebelschlusslicht|Fernlicht]",
    ("bei Aquaplaning bremst du nicht und hältst das Lenkrad gerade", "bei Aquaplaning bremst du so stark wie möglich"),
    ("bei Gegenverkehr blendest du das Fernlicht rechtzeitig ab", "Fernlicht darfst du auch bei Gegenverkehr eingeschaltet lassen"),
]


def dreieck(R, lv):
    wo, d = R.choice([("ausserorts auf einer Hauptstrasse", 50), ("auf der Autobahn", 100), ("ausserorts kurz nach einer Kurve", 50)])
    extra = R.choice(["", " Es ist dunkel.", " Es regnet stark.", " Es ist neblig."])
    a = "Mindestens %d Meter" % d
    w = ["Mindestens %d Meter" % x for x in (10, 20, 50, 100, 300) if x != d]
    R.shuffle(w)
    return item("Dein Auto ist %s liegen geblieben.%s Wie weit hinter dem Fahrzeug stellst du das Pannendreieck auf?" % (wo, extra), a, w[:3],
                "Ausserorts mindestens 50 Meter, auf Autobahnen mindestens 100 Meter hinter dem Fahrzeug, so dass es früh zu sehen ist, auch vor Kurven.")


def pfosten(R, lv):
    d = R.choice([50, 100])
    n = d // 50
    a = "%d Leitpfosten" % n if n > 1 else "1 Leitpfosten"
    w = [("%d Leitpfosten" % x if x > 1 else "1 Leitpfosten") for x in (1, 2, 3, 4, 5) if x != n]
    R.shuffle(w)
    return item("Du stellst das Pannendreieck %s auf. Die Leitpfosten am Strassenrand stehen ausserorts in der Regel 50 Meter auseinander. "
                "An wie vielen Leitpfosten gehst du ungefähr vorbei, um %d Meter zu erreichen?" % ("auf der Autobahn" if d == 100 else "ausserorts", d), a, w[:3],
                "%d m ÷ 50 m = %d Leitpfosten." % (d, n))


def reifen(R, lv):
    mm = R.choice([1.0, 1.2, 1.5, 1.6, 2.0, 2.5, 3.0, 4.0, 6.0])
    ok = mm >= 1.6
    a = "Ja, gesetzlich ist das genug" if ok else "Nein, unter 1.6 mm ist verboten"
    w = [x for x in ["Ja, gesetzlich ist das genug", "Nein, unter 1.6 mm ist verboten", "Nein, vorgeschrieben sind 4 mm", "Ja, das Profil ist nicht vorgeschrieben"] if x != a]
    return item("Deine Reifen haben noch %s mm Profil. Darfst du damit fahren?" % num(mm), a, w,
                "Mindestprofiltiefe: 1.6 mm. Empfohlen ist mehr, für Winterreifen 4 mm, weil der Bremsweg bei Nässe und Schnee stark wächst.")


def licht(R, lv):
    s, a = R.choice([("Nebel, Sichtweite 40 Meter", "Abblendlicht und Nebelschlusslicht, Geschwindigkeit stark verringern"),
                     ("Nebel, Sichtweite 120 Meter", "Abblendlicht, aber kein Nebelschlusslicht"),
                     ("Dämmerung auf der Hauptstrasse", "Abblendlicht"),
                     ("Nacht auf einer leeren Strasse ausserorts ohne Gegenverkehr", "Fernlicht, aber bei Gegenverkehr rechtzeitig abblenden"),
                     ("Fahrt durch einen Tunnel am Tag", "Abblendlicht"),
                     ("Sonniger Tag auf der Autobahn", "Abblendlicht oder Tagfahrlicht")])
    w = pick3(R, ["Abblendlicht und Nebelschlusslicht, Geschwindigkeit stark verringern", "Abblendlicht, aber kein Nebelschlusslicht", "Abblendlicht",
                  "Fernlicht, aber bei Gegenverkehr rechtzeitig abblenden", "Abblendlicht oder Tagfahrlicht", "Gar kein Licht", "Nur das Parklicht"], a)
    return item("Welche Beleuchtung ist richtig? Situation: %s." % s, a, w,
                "Am Tag Abblendlicht oder Tagfahrlicht, bei Dämmerung, Nacht und in Tunneln Abblendlicht. Nebelschlusslicht nur unter 50 Metern Sicht.")


ACC = [("Bei einem Unfall ist jemand verletzt.", "Unfallstelle sichern, Erste Hilfe leisten und die Sanität (144) und die Polizei benachrichtigen"),
       ("Du hast beim Ausparkieren ein leeres Auto leicht beschädigt.", "Den Halter suchen und, wenn das nicht geht, sofort die Polizei benachrichtigen"),
       ("Nach einem leichten Blechschaden ohne Verletzte sind alle einverstanden.", "Die Unfallstelle sichern und gemeinsam das Europäische Unfallprotokoll ausfüllen"),
       ("Ein Motorradfahrer liegt bewusstlos auf der Strasse und atmet nicht normal.", "Notruf 144 wählen und mit der Herzdruckmassage beginnen"),
       ("Du kommst an eine Unfallstelle, Hilfe ist schon da und die Stelle ist gesichert.", "Langsam vorbeifahren, nicht gaffen und nicht filmen"),
       ("Ein verletzter Mensch ist bei Bewusstsein und blutet stark am Arm.", "Die Blutung mit Druck stillen und den Notruf 144 wählen")]


def unfall(R, lv):
    sit, a = R.choice(ACC)
    w = pick3(R, [x[1] for x in ACC] + ["Sofort weiterfahren", "Den Verletzten ohne Not bewegen und ins Auto setzen"], a)
    return item("%s Was ist richtig?" % sit, a, w, "Richtig: %s." % a)


def verbrauch(R, lv):
    km = R.choice([150, 200, 250, 320, 400, 450, 600])
    l100 = R.choice([4.5, 5, 5.5, 6, 6.5, 7, 8])
    price = R.choice([1.75, 1.85, 1.95])
    lit = km * l100 / 100
    if R.random() < 0.5:
        a = "%s Liter" % num(lit)
        w = ["%s Liter" % num(x) for x in sorted({round(lit * 2, 1), round(lit / 2, 1), round(km / l100, 1), round(lit + 5, 1)}) if abs(x - lit) > 0.4]
        R.shuffle(w)
        return item("Dein Auto verbraucht %s Liter auf 100 km. Wie viel Benzin brauchst du für %d km?" % (num(l100), km), a, w[:3],
                    "%d km ÷ 100 × %s l = %s l." % (km, num(l100), num(lit)))
    cost = lit * price
    a = "Etwa %d Franken" % round(cost)
    w = ["Etwa %d Franken" % x for x in sorted({round(cost * 2), round(cost / 2), round(lit), round(cost + 15)}) if x != round(cost)]
    R.shuffle(w)
    return item("Dein Auto verbraucht %s Liter auf 100 km, der Liter Benzin kostet %.2f Franken. Was kosten %d km ungefähr?" % (num(l100), price, km), a, w[:3],
                "%s l × %.2f Franken ≈ %d Franken. Gleichmässig und vorausschauend fahren spart Treibstoff." % (num(lit), price, round(cost)))


def cpr(R, lv):
    rate = R.choice([100, 105, 110, 115, 120])
    k = R.randrange(2)
    if k == 0:
        mins = R.choice([1, 2, 3])
        n = rate * mins
        a = "Etwa %d Kompressionen" % n
        w = ["Etwa %d Kompressionen" % x for x in sorted({n // 2, n * 2, n + 30, max(30, n - 40)}) if x != n]
        R.shuffle(w)
        return item("Du machst eine Herzdruckmassage mit %d Kompressionen pro Minute, ohne Pause. Wie viele Kompressionen sind das in %d Minute%s?"
                    % (rate, mins, "n" if mins > 1 else ""), a, w[:3], "%d pro Minute × %d = %d Kompressionen. Empfohlen sind 100 bis 120 pro Minute." % (rate, mins, n))
    t = round(30 / rate * 60)
    a = "Etwa %d Sekunden" % t
    w = ["Etwa %d Sekunden" % x for x in sorted({t // 2, t * 2, t + 10, 60}) if x != t]
    R.shuffle(w)
    return item("Du drückst 30-mal mit %d Kompressionen pro Minute. Wie lange dauern diese 30 Kompressionen ungefähr?" % rate, a, w[:3],
                "30 ÷ %d × 60 Sekunden ≈ %d Sekunden. Danach folgen 2 Beatmungen." % (rate, t))


def sicht(R, lv):
    m = R.choice([20, 30, 40, 45, 60, 80, 100, 150, 200])
    ok = m < 50
    a = "Ja, die Sichtweite liegt unter 50 Metern" if ok else "Nein, erst bei weniger als 50 Metern Sicht"
    w = [x for x in ["Ja, die Sichtweite liegt unter 50 Metern", "Nein, erst bei weniger als 50 Metern Sicht", "Ja, bei Nebel immer", "Nein, nur auf der Autobahn"] if x != a]
    return item("Es ist neblig. Die Leitpfosten am Strassenrand stehen 50 Meter auseinander, und du siehst etwa %d Meter weit. Darfst du das Nebelschlusslicht einschalten?" % m, a, w,
                "Das Nebelschlusslicht ist nur bei Sichtweiten unter 50 Metern erlaubt. Die Leitpfosten helfen beim Schätzen.")


NUM = [("die Polizei", "117"), ("die Feuerwehr", "118"), ("die Sanität (Ambulanz)", "144"), ("die Rega (Rettungshelikopter)", "1414"), ("den europäischen Notruf", "112")]


def nummer(R, lv):
    who, a = R.choice(NUM)
    sit = R.choice(["Es hat einen Unfall gegeben.", "Ein Auto brennt am Strassenrand.", "Jemand ist auf einer Bergstrasse schwer verletzt.", "Du siehst einen Geisterfahrer.", ""])
    w = [x[1] for x in NUM if x[1] != a] + ["140"]
    R.shuffle(w)
    return item(("%s " % sit if sit else "") + "Welche Nummer wählst du, wenn du %s erreichen willst?" % who, a, w[:3],
                "Polizei 117, Feuerwehr 118, Sanität 144, Rega 1414, europäischer Notruf 112.")


UNITS = [
    U("fuehrerausweis-probezeit-und-massnahmen", 1, "Lernfahrausweis, Führerausweis auf Probe und Massnahmen", "Führerausweis und Massnahmen",
      "Theorieprüfung Kategorie B (Schweiz): Lernfahrausweis ab 17, Begleitperson, 12 Monate unter 20, Führerausweis auf Probe 3 Jahre, WAB, Verwarnung und Entzug, MFK. 1000 Übungsfragen.",
      "Probezeit 3 Jahre, ein WAB-Kurstag", "Lernfahrausweis und Begleitperson, Wartefrist unter 20, Probezeit und Weiterausbildung, Entzug und Verfall, MFK-Termine.",
      "Lernfahrausweis, Führerausweis auf Probe, Weiterausbildung, Administrativmassnahmen und Fahrzeugprüfung",
      ["Den <b>Lernfahrausweis</b> gibt es ab <b>17 Jahren</b> nach Nothelferkurs, Sehtest und Basistheorie. Unter 20 hast du ihn mindestens <b>12 Monate</b> vor der Prüfung.",
       "<b>Begleitpersonen</b>: mindestens 23 Jahre alt und seit mindestens 3 Jahren definitiver Führerausweis.",
       "Die <b>Probezeit</b> dauert 3 Jahre. Ein Entzug verlängert sie um 1 Jahr, ein zweiter Entzug lässt den Führerausweis auf Probe verfallen."],
      [("Ein Auto wurde 2022 zum ersten Mal in Verkehr gesetzt. Wann ist die zweite MFK?", ["Erste MFK nach 4 Jahren: 2026", "Zweite nach weiteren 3 Jahren: 2029"], "2029")],
      ["Glauben, die Probezeit dauere nur zwei Jahre.", "Mit einer Begleitperson fahren, die selbst noch auf Probe ist.", "Den Weiterausbildungskurs vergessen."],
      [("Was ist der WAB?", "Der Weiterausbildungskurs: ein Kurstag, den du innerhalb von 12 Monaten nach dem Erhalt des Führerausweises auf Probe besuchst."),
       ("Was passiert bei einem zweiten Entzug in der Probezeit?", "Der Führerausweis auf Probe verfällt. Ein neuer Lernfahrausweis ist frühestens nach einem Jahr und mit verkehrspsychologischem Gutachten möglich.")],
      dict(qa=FS_QA, tf=FS_TF, topic="den Führerausweis und die Probezeit", w_roman=3, w_count=2),
      [(22, begleit), (16, wait_exam), (16, ctx(probe, GENL)), (14, mfk), (24, fristen), (14, alter)]),
    U("alkohol-drogen-und-ablenkung", 2, "Alkohol, Drogen, Müdigkeit und Handy am Steuer", "Alkohol und Ablenkung",
      "Theorieprüfung Kategorie B (Schweiz): 0.5 und 0.8 Promille, Alkoholverbot für Neulenker und Lernfahrer, Blutalkohol schätzen, Abbau, Drogen, Müdigkeit, Handy und Ordnungsbussen. 1000 Fragen.",
      "0.1 Promille für Neulenker, sonst 0.5", "Promillegrenzen 0.1, 0.5 und 0.8, Alkohol schätzen und abbauen, Nulltoleranz bei Drogen, Müdigkeit, Handy am Steuer und Ordnungsbussen.",
      "Alkohol, Drogen, Medikamente, Müdigkeit und Ablenkung am Steuer",
      ["Neulenker, Lernfahrer und Begleitpersonen: <b>Alkoholverbot (0.1 Promille)</b>. Sonst gilt <b>0.5 Promille</b>, ab <b>0.8 Promille</b> ist es eine schwere Widerhandlung.",
       "Der Körper baut nur etwa <b>0.1 Promille pro Stunde</b> ab. Bei Drogen gilt <b>Nulltoleranz</b>.",
       "<b>Telefonieren</b> nur mit Freisprecheinrichtung. Mit dem Handy in der Hand: 100 Franken Ordnungsbusse."],
      [("Eine Flasche Bier (5 dl, 5 %): Wie viel Gramm Alkohol?", ["500 ml × 5 ÷ 100 = 25 ml Alkohol", "25 ml × 0.8 g/ml = 20 g"], "Etwa 20 g")],
      ["Glauben, Kaffee mache schneller nüchtern.", "Als Begleitperson einer Lernfahrt Alkohol trinken.", "Am roten Lichtsignal eine Nachricht tippen."],
      [("Wie viel darf ich trinken, wenn ich noch fahren will?", "Am besten nichts. Mit dem Führerausweis auf Probe gilt ohnehin das Alkoholverbot."),
       ("Darf ich das Navi bedienen?", "Nur per Sprachbefehl oder mit einem kurzen Blick. Längere Eingaben nur im Stand.")],
      dict(qa=AL_QA, tf=AL_TF, topic="den Alkohol und die Ablenkung"),
      [(22, ctx(widmark, GEN3)), (22, ctx(promille, GEN3)), (14, ctx(handy, GEN3)), (10, ctx(ob_fine, GEN3)), (6, ctx(pause, GEN3))]),
    U("kinder-velos-und-fussgaenger", 3, "Kinder im Auto, Velofahrer und Fussgänger", "Kinder, Velos und Fussgänger",
      "Theorieprüfung Kategorie B (Schweiz): Gurte und Kindersitz bis 12 Jahre oder 150 cm, Airbag, Kinder, ältere und blinde Menschen, Velofahrer und Kinder auf dem Trottoir. 1000 Übungsfragen.",
      "Unter 12 und unter 150 cm: Kindersitz", "Gurten und Kindersitz, Airbag, Verantwortung des Lenkers, Rücksicht auf Kinder, ältere und blinde Menschen, Velos und Begegnungszone.",
      "Sicherheit im Fahrzeug und Verhalten gegenüber Kindern, älteren und behinderten Menschen, Velofahrern und Fussgängern",
      ["<b>Kindersitz</b> für Kinder unter 12 Jahren und kleiner als 150 cm. Rückwärtsgerichtet vorne nur mit <b>ausgeschaltetem Airbag</b>.",
       "Für die Sicherung von Kindern unter 12 ist die <b>Person am Steuer</b> verantwortlich, Erwachsene für sich selbst.",
       "Kinder bis <b>12 Jahre</b> dürfen auf dem Trottoir Velo fahren, wenn kein Radweg oder Radstreifen vorhanden ist."],
      [("Ein Kind ist 11 Jahre alt und 152 cm gross. Kindersitz nötig?", ["Pflicht gilt nur, wenn beide Bedingungen zutreffen", "152 cm ist nicht kleiner als 150 cm"], "Nein")],
      ["Den rückwärtsgerichteten Kindersitz vorne bei eingeschaltetem Airbag verwenden.", "Blinde Menschen durch Hupen warnen.", "Velos mit zu wenig seitlichem Abstand überholen."],
      [("Muss ich mich auf dem Rücksitz angurten?", "Ja. Die Gurtpflicht gilt auf allen Sitzen mit Gurten. Ohne Gurte: 60 Franken Ordnungsbusse."),
       ("Dürfen Kinder auf dem Trottoir Velo fahren?", "Ja, bis 12 Jahre, wenn kein Radweg oder Radstreifen vorhanden ist. Sie nehmen Rücksicht auf Fussgänger.")],
      dict(qa=SI_QA, tf=SI_TF, topic="die Kinder und die Velofahrer"),
      [(20, ctx(kindersitz, GEN3)), (16, ctx(velokind, GEN3)), (18, ctx(weak, GEN3)), (14, ctx(seat, GEN3)), (12, ctx(belt, GEN3))]),
    U("licht-wetter-panne-und-unfall", 4, "Licht, Wetter, Reifen, Panne, Nothilfe und Unfall", "Licht, Wetter, Panne und Unfall",
      "Theorieprüfung Kategorie B (Schweiz): Licht am Tag, Nebelschlusslicht, Winterausrüstung, Profiltiefe, Aquaplaning, Pannendreieck 50 und 100 m, Notrufnummern, Nothilfe und Unfall. 1000 Fragen.",
      "Sichern, helfen, alarmieren: 117, 118, 144", "Licht am Tag, Nebelschlusslicht unter 50 m, Reifen und 1.6 mm, Pannendreieck, Notrufnummern, Nothilfe und richtiges Verhalten nach Unfällen.",
      "Beleuchtung, Witterung, Fahrzeugausrüstung, Pannen, Unfälle und Nothilfe",
      ["<b>Licht am Tag</b> ist Pflicht. Das <b>Nebelschlusslicht</b> nur bei Sicht unter 50 Metern.",
       "<b>Pannendreieck</b>: ausserorts mindestens 50 m, auf Autobahnen mindestens 100 m hinter dem Fahrzeug.",
       "Notruf: <b>117</b> Polizei, <b>118</b> Feuerwehr, <b>144</b> Sanität, <b>1414</b> Rega, <b>112</b> europäischer Notruf."],
      [("Wie viele Leitpfosten weit gehst du auf der Autobahn mit dem Pannendreieck?", ["Mindestens 100 m", "Leitpfosten alle 50 m: 100 ÷ 50 = 2"], "Etwa 2 Leitpfosten")],
      ["Das Nebelschlusslicht bei Regen einschalten.", "Bei Aquaplaning kräftig bremsen.", "Nach einem kleinen Parkschaden einfach wegfahren."],
      [("Brauche ich im Winter Winterreifen?", "Es gibt keine allgemeine Pflicht. Wer aber mit ungeeigneter Ausrüstung den Verkehr behindert oder einen Unfall verursacht, wird bestraft."),
       ("Muss ich nach einem Blechschaden die Polizei rufen?", "Nicht immer. Du musst aber sofort den Geschädigten benachrichtigen; geht das nicht, die Polizei. Sonst ist es pflichtwidriges Verhalten nach einem Unfall.")],
      dict(qa=LW_QA, tf=LW_TF, topic="das Licht, das Wetter und die Unfälle", w_roman=3, w_count=2),
      [(14, ctx(dreieck, GEN3)), (8, pfosten), (14, ctx(reifen, GEN3)), (14, ctx(licht, GEN3)), (14, ctx(unfall, GEN3)), (12, ctx(nummer, GEN3)),
       (12, ctx(verbrauch, GEN3)), (10, cpr), (12, ctx(sicht, GEN3))]),
]
