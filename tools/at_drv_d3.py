# -*- coding: utf-8 -*-
"""Führerschein-Theorie Klasse B (Österreich), Teil 3: Führerschein und Probezeit, Alkohol und Ablenkung, Kinder und Radfahrer, Licht, Wetter, Panne und Unfall (drv.py at sicheres-fahren)."""
import drv
from sci_common import item
from at_drv_d1 import ctx, pick3, cap
from at_drv_d2 import num


def U(*a, **k):
    return drv.U("at", *a, **k)


GEN3 = ["", "Du fährst mit einem Pkw.", "Du fährst mit zwei Mitfahrern.", "Du fährst ein geliehenes Auto.", "Du bist auf dem Weg zur Arbeit.",
        "Du fährst zu Freunden.", "Du holst jemanden am Bahnhof ab.", "Du fährst am Wochenende aufs Land."]
GENL = ["", "Du bist 18 Jahre alt.", "Du bist 19 Jahre alt.", "Du hast den Führerschein seit einem Jahr.", "Du fährst meistens zur Arbeit.", "Du hast den Führerschein mit L17 gemacht."]

# ================================================================ Führerschein, Probezeit und Vormerksystem
FS_QA = [
    ("Ab welchem Alter darfst du mit dem Führerschein der Klasse B allein fahren, wenn du ihn regulär machst?", "Ab 18 Jahren", ["Ab 16 Jahren", "Ab 17 Jahren", "Ab 21 Jahren"],
     "Regulär gibt es die Klasse B ab 18 Jahren; mit der L17-Ausbildung ab 17."),
    ("Was ist die L17-Ausbildung?", "Die Ausbildung für den B-Führerschein mit 17 Jahren mit Ausbildungsfahrten in Begleitung",
     ["Ein Mopedführerschein", "Ein Führerschein nur für Lkw", "Ein Fahrsicherheitstraining"], "Mit L17 kannst du die Klasse B schon mit 17 Jahren erwerben."),
    ("Wie viele Kilometer Ausbildungsfahrten sind bei L17 mindestens nötig?", "3.000 Kilometer", ["300 Kilometer", "1.000 Kilometer", "10.000 Kilometer"],
     "Bei L17 fährst du mindestens 3.000 Kilometer mit deiner Begleitperson."),
    ("Wie lange muss eine L17-Begleitperson den Führerschein der Klasse B mindestens besitzen?", "Seit mindestens 7 Jahren", ["Seit 1 Jahr", "Seit 3 Jahren", "Seit 15 Jahren"],
     "L17-Begleiter besitzen die Klasse B seit mindestens 7 Jahren und hatten in den letzten 3 Jahren keinen schweren Verstoß."),
    ("Welche Tafel muss bei Ausbildungs- und Übungsfahrten am Auto angebracht sein?", "Eine Tafel mit einem weißen „L“ auf blauem Grund",
     ["Ein rotes Dreieck", "Ein „P“-Schild", "Gar keine"], "Bei Ausbildungs- und Übungsfahrten ist die „L“-Tafel vorgeschrieben."),
    ("Wie lange dauert die Probezeit nach dem Erwerb der Klasse B?", "Drei Jahre", ["Ein Jahr", "Zwei Jahre", "Fünf Jahre"],
     "Jeder neue Führerschein ist drei Jahre ein Probeführerschein; bei L17 mindestens bis zum 21. Geburtstag."),
    ("Welche Alkoholgrenze gilt mit dem Probeführerschein?", "0,1 Promille", ["0,5 Promille", "0,8 Promille", "0,3 Promille"],
     "Im Probeführerschein gilt 0,1 Promille, also praktisch Alkoholverbot."),
    ("Was folgt auf einen schweren Verstoß in der Probezeit?", "Eine Nachschulung und eine Verlängerung der Probezeit um ein Jahr",
     ["Nur eine Ermahnung", "Nichts, wenn niemand verletzt wurde", "Ein neuer Führerschein ohne Probezeit"], "Schwere Verstöße führen zu Nachschulung und Verlängerung der Probezeit."),
    ("Wann ist die erste Perfektionsfahrt bei der Mehrphasenausbildung (ohne L17)?", "2 bis 4 Monate nach dem Erwerb", ["Sofort nach der Prüfung", "Nach 2 Jahren", "6 bis 12 Monate danach"],
     "Erste Perfektionsfahrt: 2 bis 4 Monate nach dem Erwerb."),
    ("Wann machst du das Fahrsicherheitstraining mit verkehrspsychologischem Gruppengespräch?", "3 bis 9 Monate nach dem Erwerb", ["Vor der Prüfung", "Nach 3 Jahren", "12 bis 24 Monate danach"],
     "Das Fahrsicherheitstraining liegt 3 bis 9 Monate nach dem Erwerb."),
    ("Wann ist die (zweite) Perfektionsfahrt?", "6 bis 12 Monate nach dem Erwerb", ["Sofort", "Nach 5 Jahren", "1 bis 2 Monate danach"],
     "Die abschließende Perfektionsfahrt liegt 6 bis 12 Monate nach dem Erwerb."),
    ("Was passiert im Vormerksystem bei der dritten Vormerkung innerhalb von zwei Jahren?", "Der Führerschein wird für mindestens drei Monate entzogen",
     ["Nur eine Verwarnung", "Eine Geldstrafe von 10 Euro", "Die Vormerkungen werden gelöscht"], "Drei Vormerkungen in zwei Jahren führen zu mindestens drei Monaten Entzug."),
    ("Was folgt im Vormerksystem auf die zweite Vormerkung innerhalb von zwei Jahren?", "Eine besondere Maßnahme, zum Beispiel eine Nachschulung",
     ["Sofort ein Entzug für ein Jahr", "Nichts", "Eine Lobesurkunde"], "Bei der zweiten Vormerkung ordnet die Behörde eine besondere Maßnahme an."),
    ("Was musst du beim Fahren mitführen?", "Den Führerschein und den Zulassungsschein", ["Nur den Reisepass", "Den Kaufvertrag des Autos", "Nur die Versicherungspolizze"],
     "Führerschein und Zulassungsschein gehören auf jede Fahrt."),
    ("Was bedeutet die „Pickerl“-Überprüfung (§ 57a KFG) bei einem neuen Pkw?", "Die erste Überprüfung nach 3 Jahren, dann nach 2 Jahren und dann jährlich",
     ["Jedes Jahr ab dem Kauf", "Nur einmal nach 10 Jahren", "Nie für Pkw"], "Für Pkw gilt das Schema 3 – 2 – 1."),
]
FS_TF = [
    "regulär gibt es die Klasse B ab [18|16|17|21] Jahren",
    "mit L17 kannst du die Klasse B schon mit [17|15|16|18] Jahren erwerben",
    "bei L17 fährst du mindestens [3.000|300|1.000|10.000] Kilometer Ausbildungsfahrten",
    "eine L17-Begleitperson besitzt die Klasse B seit mindestens [7|1|3|15] Jahren",
    "die Probezeit dauert [drei Jahre|ein Jahr|zwei Jahre|fünf Jahre]",
    "im Probeführerschein gilt eine Alkoholgrenze von [0,1|0,5|0,8|0,3] Promille",
    "ein schwerer Verstoß in der Probezeit verlängert sie um [ein Jahr|einen Monat|drei Jahre|zwei Jahre]",
    "die erste Perfektionsfahrt findet [2 bis 4|6 bis 12|12 bis 18|0 bis 1] Monate nach dem Erwerb statt",
    "das Fahrsicherheitstraining findet [3 bis 9|0 bis 1|12 bis 24|24 bis 36] Monate nach dem Erwerb statt",
    "die zweite Perfektionsfahrt findet [6 bis 12|2 bis 4|0 bis 2|24 bis 36] Monate nach dem Erwerb statt",
    "drei Vormerkungen in zwei Jahren führen zu einem Entzug von mindestens [drei Monaten|einer Woche|einem Jahr|fünf Jahren]",
    "die „L“-Tafel zeigt ein weißes L auf [blauem|rotem|grünem|gelbem] Grund",
    ("Führerschein und Zulassungsschein gehören auf jede Fahrt", "den Zulassungsschein darfst du immer zu Hause lassen"),
    ("bei L17 entfällt die erste Perfektionsfahrt", "bei L17 gibt es keine Mehrphasenausbildung"),
]


def begleit(R, lv):
    yrs = R.choice([2, 3, 5, 6, 7, 8, 10, 20])
    bad = R.random() < 0.35
    rel = R.choice(["Dein Vater", "Deine Mutter", "Dein Onkel", "Deine Tante", "Dein Großvater", "Deine Schwester"])
    ok = yrs >= 7 and not bad
    a = "Ja, die Person erfüllt die Voraussetzungen" if ok else "Nein, die Person erfüllt die Voraussetzungen nicht"
    w = [x for x in ["Ja, die Person erfüllt die Voraussetzungen", "Nein, die Person erfüllt die Voraussetzungen nicht", "Ja, aber nur im Ortsgebiet", "Nur, wenn ein Fahrlehrer dabei ist"] if x != a]
    return item("%s besitzt die Klasse B seit %d Jahren%s. Darf diese Person dich bei L17-Ausbildungsfahrten begleiten?"
                % (rel, yrs, " und hatte vor einem Jahr einen schweren Verkehrsverstoß" if bad else " und hatte keine schweren Verstöße"), a, w,
                "L17-Begleiter besitzen die Klasse B seit mindestens 7 Jahren und dürfen in den letzten 3 Jahren keinen schweren Verstoß begangen haben.")


SCHWER = [("bist mit 0,3 Promille gefahren", True), ("bist im Ortsgebiet 25 km/h zu schnell gefahren", True), ("bist auf der Freilandstraße 45 km/h zu schnell gefahren", True),
          ("bist bei Rot über die Kreuzung gefahren", True), ("hast einem Auto von rechts den Vorrang genommen", True), ("bist im Ortsgebiet 12 km/h zu schnell gefahren", False),
          ("bist auf der Freilandstraße 25 km/h zu schnell gefahren", False), ("hast einmal zu lange in der Kurzparkzone geparkt", False),
          ("bist mit 0,05 Promille gefahren", False), ("hast einen Fußgänger auf dem Schutzweg nicht queren lassen", True)]


def probe(R, lv):
    s, sv = R.choice(SCHWER)
    a = "Nachschulung und Verlängerung der Probezeit um ein Jahr" if sv else "Eine Strafe, aber keine Nachschulung und keine Verlängerung der Probezeit"
    w = [x for x in ["Nachschulung und Verlängerung der Probezeit um ein Jahr", "Eine Strafe, aber keine Nachschulung und keine Verlängerung der Probezeit",
                     "Sofortiger Verlust des Führerscheins für fünf Jahre", "Nichts, weil ich noch Anfänger bin"] if x != a]
    return item("Du hast den Probeführerschein und %s. Was folgt für deine Probezeit?" % s, a, w,
                "Schwere Verstöße in der Probezeit sind zum Beispiel mehr als 0,1 Promille, mehr als 20 km/h zu schnell im Ortsgebiet oder 40 km/h außerhalb, "
                "Rotlicht- und Vorrangverletzungen. Sie führen zu Nachschulung und einem Jahr Verlängerung.")


MONATE = ["Jänner", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]
PHASES = [("die erste Perfektionsfahrt", 2, 4), ("das Fahrsicherheitstraining", 3, 9), ("die zweite Perfektionsfahrt", 6, 12)]


def mpa(R, lv):
    m = R.randrange(12)
    y = R.choice([2025, 2026, 2027])
    p, a0, a1 = R.choice(PHASES)
    m1, m2 = m + a0, m + a1

    def fm(x):
        return "%s %d" % (MONATE[x % 12], y + x // 12)
    a = "Zwischen %s und %s" % (fm(m1), fm(m2))
    w = list(dict.fromkeys("Zwischen %s und %s" % (fm(m + x0), fm(m + x1)) for x0, x1 in [(2, 4), (3, 9), (6, 12), (0, 2), (12, 18)] if (x0, x1) != (a0, a1)))[:3]
    return item("Du hast den B-Führerschein im %s %d bekommen (ohne L17). In welchem Zeitraum absolvierst du %s?" % (MONATE[m], y, p), a, w,
                "Mehrphasenausbildung: erste Perfektionsfahrt 2 bis 4 Monate, Fahrsicherheitstraining 3 bis 9 Monate, zweite Perfektionsfahrt 6 bis 12 Monate nach dem Erwerb.")


VMK = [(1, "Die Vormerkung wird eingetragen, weitere Folgen gibt es noch nicht"), (2, "Die Behörde ordnet eine besondere Maßnahme an, zum Beispiel eine Nachschulung"),
       (3, "Der Führerschein wird für mindestens drei Monate entzogen")]
VDEL = ["mit 0,6 Promille gefahren", "ein Kind ohne Kindersitz mitgenommen", "einen Fußgänger auf dem Schutzweg gefährdet", "mit weniger als 0,2 Sekunden Abstand aufgefahren",
        "an einer Eisenbahnkreuzung trotz Rotlicht weitergefahren"]


def vormerk(R, lv):
    n, a = R.choice(VMK)
    d = R.choice(VDEL)
    w = [x[1] for x in VMK if x[1] != a] + ["Alle Vormerkungen werden sofort gelöscht"]
    R.shuffle(w)
    return item("Du hast %s. Das ist deine %s Vormerkung innerhalb von zwei Jahren. Was folgt im Vormerksystem?" % (d, {1: "erste", 2: "zweite", 3: "dritte"}[n]), a, w[:3],
                "Vormerksystem: zweite Vormerkung in zwei Jahren – besondere Maßnahme; dritte – Entzug für mindestens drei Monate. Für das Delikt selbst gibt es zusätzlich eine Strafe.")


def pickerl(R, lv):
    y0 = R.choice([2019, 2020, 2021, 2022, 2023, 2024, 2025])
    k = R.randrange(3)
    dates = [y0 + 3, y0 + 5, y0 + 6]
    a = str(dates[k])
    w = list(dict.fromkeys(str(x) for x in (y0 + 1, y0 + 2, y0 + 3, y0 + 4, y0 + 5, y0 + 6, y0 + 7) if str(x) != a))
    R.shuffle(w)
    return item("Ein neuer Pkw wurde %d zum ersten Mal zugelassen. In welchem Jahr ist die %s „Pickerl“-Überprüfung fällig?" % (y0, ["erste", "zweite", "dritte"][k]), a, w[:3],
                "Pkw: erste Überprüfung nach 3 Jahren, die zweite 2 Jahre später, danach jährlich. Erste %d, zweite %d, dritte %d." % tuple(dates))



def probe_end(R, lv):
    m = R.randrange(12)
    y = R.choice([2024, 2025, 2026, 2027])
    l17 = R.random() < 0.35
    ext = R.choice([0, 0, 1, 2]) if not l17 else 0
    if l17:
        age = 17
        end21 = y + 4
        a = "%s %d" % (MONATE[m], end21)
        w = ["%s %d" % (MONATE[m], y + k) for k in (3, 2, 5)]
        q = "Du hast den B-Führerschein mit L17 im %s %d bekommen, genau an deinem 17. Geburtstag. Wann endet deine Probezeit frühestens (ohne Verstöße)?" % (MONATE[m], y)
        e = "Mit L17 dauert die Probezeit drei Jahre, jedenfalls aber bis zum 21. Geburtstag: %s %d." % (MONATE[m], end21)
    else:
        a = "%s %d" % (MONATE[m], y + 3 + ext)
        w = ["%s %d" % (MONATE[m], y + k) for k in (2, 3, 4, 5, 6) if y + k != y + 3 + ext]
        R.shuffle(w)
        q = ("Du hast den B-Führerschein im %s %d bekommen (ohne L17). %s Wann endet deine Probezeit?"
             % (MONATE[m], y, {0: "Du hast keine schweren Verstöße.", 1: "Ein schwerer Verstoß hat sie einmal verlängert.",
                                2: "Zwei schwere Verstöße haben sie zweimal verlängert."}[ext]))
        e = "Die Probezeit dauert drei Jahre; jeder schwere Verstoß verlängert sie um ein Jahr: %d + 3 + %d = %d." % (y, ext, y + 3 + ext)
    return item(q, a, w[:3], e)


def doc_valid(R, lv):
    y = R.choice(range(2014, 2027))
    a = str(y + 15)
    w = [str(y + k) for k in (5, 10, 20)]
    return item("Dein Scheckkartenführerschein wurde %d ausgestellt. Bis zu welchem Jahr ist das Dokument gültig?" % y, a, w,
                "Der Scheckkartenführerschein ist als Dokument 15 Jahre gültig; danach brauchst du ein neues Dokument, aber keine neue Prüfung.")


# ================================================================ Alkohol, Drogen und Ablenkung
AL_QA = [
    ("Welche Alkoholgrenze gilt allgemein für Lenker von Pkw?", "0,5 Promille", ["0,0 Promille", "0,8 Promille", "1,0 Promille"], "Allgemein gilt 0,5 Promille."),
    ("Für wen gilt 0,1 Promille?", "Für Probeführerscheinbesitzer und Lenker von Lkw und Bussen", ["Für alle über 65", "Nur für Taxifahrer am Wochenende", "Für niemanden"],
     "0,1 Promille gilt zum Beispiel im Probeführerschein und für Berufslenker schwerer Fahrzeuge."),
    ("Was droht beim ersten Mal ab 0,8 Promille?", "Geldstrafe von 800 bis 3.700 Euro und ein Monat Führerscheinentzug", ["Nur eine Vormerkung", "Ein Organmandat von 30 Euro", "Nur ein Gespräch"],
     "0,8 bis unter 1,2 Promille: 800 bis 3.700 Euro und mindestens ein Monat Entzug."),
    ("Was droht ab 1,6 Promille?", "Geldstrafe von 1.600 bis 5.900 Euro und mindestens sechs Monate Entzug", ["Nur eine Verwarnung", "Ein Monat Entzug ohne Strafe", "Eine Vormerkung"],
     "Ab 1,6 Promille: 1.600 bis 5.900 Euro, mindestens sechs Monate Entzug, Nachschulung und Untersuchungen."),
    ("Was gilt bei 0,5 bis unter 0,8 Promille (ohne Probeführerschein)?", "Geldstrafe und eine Vormerkung", ["Nichts", "Sofort sechs Monate Entzug", "Nur ein Hinweis"],
     "0,5 bis unter 0,8 Promille: 300 bis 3.700 Euro und eine Vormerkung."),
    ("Was passiert, wenn du den Alkoholtest verweigerst?", "Du wirst so bestraft wie bei mindestens 1,6 Promille", ["Nichts", "Du darfst sofort weiterfahren", "Nur eine Verwarnung"],
     "Eine Verweigerung wird wie die höchste Alkoholstufe bestraft."),
    ("Wie schnell baut der Körper Alkohol etwa ab?", "Etwa 0,1 Promille pro Stunde", ["Etwa 1 Promille pro Stunde", "Sofort nach einem Kaffee", "Durch Schlaf in zehn Minuten"],
     "Der Abbau ist langsam; Kaffee, Duschen oder frische Luft beschleunigen ihn nicht."),
    ("Was gilt für Drogen am Steuer?", "Wer durch Suchtgift beeinträchtigt fährt, wird bestraft und verliert den Führerschein", ["Kleine Mengen sind erlaubt", "Nur bei Unfällen strafbar", "Nichts"],
     "Fahren unter Suchtgifteinfluss ist verboten und führt zum Entzug."),
    ("Darfst du beim Fahren mit dem Handy in der Hand telefonieren?", "Nein, nur mit einer Freisprecheinrichtung", ["Ja, im Ortsgebiet", "Ja, wenn kurz", "Ja, an der Ampel immer"],
     "Telefonieren ist nur mit Freisprecheinrichtung erlaubt."),
    ("Was hilft wirklich gegen Müdigkeit beim Fahren?", "Eine Pause machen und, wenn nötig, kurz schlafen", ["Laute Musik", "Fenster öffnen und weiterfahren", "Schneller fahren, um früher anzukommen"],
     "Nur eine Pause hilft; andere Tricks wirken kaum."),
    ("Wie oft solltest du auf langen Fahrten eine Pause machen?", "Etwa alle zwei Stunden", ["Nur alle acht Stunden", "Nie, wenn man sich gut fühlt", "Alle zehn Minuten"],
     "Empfohlen ist eine Pause etwa alle zwei Stunden."),
    ("Was solltest du bei Medikamenten mit einem Warnhinweis tun?", "Den Beipacktext lesen und im Zweifel nicht fahren", ["Die doppelte Menge nehmen", "Mit Alkohol kombinieren", "Nur nachts fahren"],
     "Viele Medikamente beeinträchtigen die Fahrtüchtigkeit."),
]
AL_TF = [
    "für Pkw-Lenker gilt allgemein [0,5|0,0|0,8|1,0] Promille",
    "im Probeführerschein gilt [0,1|0,5|0,8|0,3] Promille",
    "ab 0,8 Promille wird der Führerschein beim ersten Mal für mindestens [einen Monat|eine Woche|ein Jahr|zehn Jahre] entzogen",
    "ab 1,6 Promille wird der Führerschein für mindestens [sechs Monate|einen Monat|zwei Wochen|zehn Jahre] entzogen",
    "von 0,5 bis unter 0,8 Promille gibt es eine Geldstrafe und eine [Vormerkung|Auszeichnung|Ermäßigung|Belohnung]",
    "der Körper baut etwa [0,1|1,0|0,5|2,0] Promille pro Stunde ab",
    "telefonieren beim Fahren ist nur mit einer [Freisprecheinrichtung|Handyhalterung ohne Freisprechen|Sonnenbrille|Navi-Taste] erlaubt",
    "auf langen Fahrten machst du etwa alle [zwei Stunden|acht Stunden|zehn Minuten|zwölf Stunden] eine Pause",
    ("Kaffee macht nicht schneller nüchtern", "Kaffee baut Alkohol schneller ab"),
    ("eine Verweigerung des Alkotests wird wie mindestens 1,6 Promille bestraft", "wer den Alkotest verweigert, hat keine Folgen"),
]
STUFE = [(0.5, "Geldstrafe von 300 bis 3.700 Euro und eine Vormerkung"), (0.8, "Geldstrafe von 800 bis 3.700 Euro und mindestens 1 Monat Entzug"),
         (1.2, "Geldstrafe von 1.200 bis 4.400 Euro, mindestens 4 Monate Entzug und Nachschulung"),
         (1.6, "Geldstrafe von 1.600 bis 5.900 Euro, mindestens 6 Monate Entzug, Nachschulung und Untersuchungen")]
OK0 = "Keine Strafe wegen Alkohol, aber Vorsicht: schon geringe Mengen wirken"


def promille(R, lv):
    p = R.choice([0.2, 0.4, 0.55, 0.6, 0.7, 0.85, 0.9, 1.0, 1.1, 1.3, 1.5, 1.7, 2.0])
    probe_ = R.random() < 0.3 and p < 0.8
    if probe_ and p > 0.1:
        a = "Strafe, Nachschulung und Verlängerung der Probezeit, weil 0,1 Promille überschritten sind"
    else:
        a = OK0
        for lim, txt in STUFE:
            if p >= lim:
                a = txt
    w = [x for x in [OK0, "Strafe, Nachschulung und Verlängerung der Probezeit, weil 0,1 Promille überschritten sind"] + [t for _, t in STUFE] if x != a]
    R.shuffle(w)
    return item("Du %s und wirst mit %s Promille angehalten (erstes Mal). Was droht dir?" % ("hast den Probeführerschein" if probe_ else "hast den Führerschein seit zehn Jahren",
                                                                                          num(p)), a, w[:3],
                "Stufen: ab 0,5 Promille Geldstrafe und Vormerkung; ab 0,8 mindestens 1 Monat Entzug; ab 1,2 mindestens 4 Monate; ab 1,6 mindestens 6 Monate. "
                "Im Probeführerschein gilt schon 0,1 Promille.")


DRINKS = [("eine Flasche Bier (0,5 l, 5 %)", 500, 5), ("ein Glas Wein (0,25 l, 12 %)", 250, 12), ("ein Achtel Wein (0,125 l, 12 %)", 125, 12),
          ("ein Stamperl Schnaps (2 cl, 40 %)", 20, 40), ("ein Seidl Bier (0,3 l, 5 %)", 300, 5), ("ein Spritzer (0,25 l, 6 %)", 250, 6)]


def widmark(R, lv):
    d, ml, vol = R.choice(DRINKS)
    n = R.choice([1, 2, 3, 4])
    kg = R.choice([55, 60, 70, 80, 90])
    sex = R.choice([("Frau", 0.6), ("Mann", 0.7)])
    g = n * ml * vol / 100 * 0.8
    p = g / (kg * sex[1])
    a = "Etwa %s Promille" % num(round(p, 1))
    w = list(dict.fromkeys("Etwa %s Promille" % num(round(x, 1)) for x in (p * 2, p / 2, p + 0.3, max(0.1, p - 0.3), p * 3) if abs(round(x, 1) - round(p, 1)) > 0.05))[:3]
    if len(w) < 3:
        return None
    return item("%s mit %d kg trinkt %d × %s. Wie hoch ist ungefähr der Blutalkohol nach der Widmark-Formel (Mann 0,7, Frau 0,6)?" % ({"Frau": "Eine Frau", "Mann": "Ein Mann"}[sex[0]], kg, n, d), a, w,
                "Alkohol in Gramm: %d × %d ml × %d %% × 0,8 = %s g. %s ÷ (%d × %s) ≈ %s Promille."
                % (n, ml, vol, num(g), num(g), kg, num(sex[1]), num(round(p, 1))))


def abbau(R, lv):
    p = R.choice([0.4, 0.6, 0.8, 1.0, 1.2, 1.5])
    h = R.choice([2, 3, 4, 5, 6])
    r = max(0, p - 0.1 * h)
    a = "Etwa %s Promille" % num(round(r, 1))
    w = list(dict.fromkeys("Etwa %s Promille" % num(round(x, 1)) for x in (p, max(0, p - 0.5 * h), p / 2, r + 0.3, r + 0.2) if abs(round(x, 1) - round(r, 1)) > 0.05))[:3]
    if len(w) < 3:
        return None
    return item("Um 23 Uhr hast du %s Promille. Wie viel ist es nach etwa %d Stunden noch, wenn der Körper 0,1 Promille pro Stunde abbaut?" % (num(p), h), a, w,
                "%s − %d × 0,1 = %s Promille." % (num(p), h, num(round(r, 1))))


DIST = [("Du willst an der roten Ampel eine Nachricht tippen.", "Nicht tippen; das Handy auch beim Stehen an der Ampel nicht in die Hand nehmen"),
        ("Dein Handy klingelt, du hast keine Freisprecheinrichtung.", "Nicht abheben; bei Bedarf an geeigneter Stelle anhalten und zurückrufen"),
        ("Du willst während der Fahrt ein neues Ziel ins Navi tippen.", "Vorher oder im Stand eingeben"),
        ("Deine Augen fallen auf der Autobahn immer wieder zu.", "Beim nächsten Rastplatz eine Pause und kurz schlafen"),
        ("Du hast am Abend ein starkes Schlafmittel genommen.", "Am nächsten Morgen erst fahren, wenn die Wirkung sicher vorbei ist"),
        ("Ein Mitfahrer will dir unbedingt ein Video zeigen.", "Nicht hinschauen und weiter auf den Verkehr achten")]


def ablenk(R, lv):
    s, a = R.choice(DIST)
    w = pick3(R, [x[1] for x in DIST] + ["Kurz schauen, das ist ungefährlich", "Lautere Musik einschalten und weiterfahren"], a)
    return item(s + " Was tust du?", a, w, "Ablenkung und Müdigkeit verlängern die Reaktionszeit stark. Telefonieren nur mit Freisprecheinrichtung, Eingaben nur im Stand.")


def blind(R, lv):
    v = R.choice([30, 50, 70, 100, 130])
    t = R.choice([1, 2, 3, 4])
    m = v / 3.6 * t
    a = "Etwa %d m" % round(m)
    w = list(dict.fromkeys("Etwa %d m" % round(x) for x in (m / 2, m * 2, v * t / 10, m + 20) if abs(round(x) - round(m)) > 2))[:3]
    if len(w) < 3:
        return None
    return item("Du schaust bei %d km/h %d Sekunde%s auf das Handy. Wie weit fährst du dabei ungefähr „blind“?" % (v, t, "" if t == 1 else "n"), a, w,
                "%d km/h ≈ %s m/s; mal %d s ≈ %d m." % (v, num(v / 3.6), t, round(m)))


# ================================================================ Kinder, Radfahrer und Fußgänger
SI_QA = [
    ("Welche Kinder müssen in einem Kindersitz oder auf einer Sitzerhöhung gesichert werden?", "Kinder unter 14 Jahren, die kleiner als 135 cm sind",
     ["Nur Kinder unter 3 Jahren", "Alle Kinder bis 18 Jahre", "Kinder unter 150 kg"], "Unter 14 Jahren und unter 135 cm: geeignetes Kinderrückhaltesystem."),
    ("Wer ist verantwortlich, dass Kinder unter 14 richtig gesichert sind?", "Der Lenker oder die Lenkerin", ["Das Kind selbst", "Die Mitfahrer", "Niemand"],
     "Für die Sicherung von Kindern unter 14 ist der Lenker verantwortlich; ab 14 jede Person selbst."),
    ("Was musst du tun, wenn ein Kind in einem rückwärts gerichteten Kindersitz auf dem Beifahrersitz sitzt?", "Den Beifahrer-Airbag abschalten", ["Den Airbag eingeschaltet lassen", "Den Sitz ganz nach vorne schieben", "Nichts"],
     "Ein auslösender Airbag kann das Kind schwer verletzen."),
    ("Ab welchem Alter dürfen Kinder allein mit dem Fahrrad auf der Straße fahren?", "Ab 12 Jahren, mit Radfahrausweis schon ab 10", ["Ab 6 Jahren", "Ab 16 Jahren", "Ab 8 Jahren ohne Prüfung"],
     "Ohne Begleitung dürfen Kinder ab 12 Jahren Rad fahren, mit Radfahrausweis ab 10."),
    ("Wer muss beim Radfahren einen Helm tragen?", "Kinder unter 12 Jahren", ["Alle Erwachsenen", "Niemand", "Nur Rennradfahrer"], "In Österreich gilt Helmpflicht für Kinder unter 12 Jahren."),
    ("Wie verhältst du dich gegenüber einer Person mit weißem Stock?", "Anhalten und ihr das Überqueren ermöglichen", ["Hupen", "Rasch vorbeifahren", "Mit Lichthupe warnen"],
     "Der weiße Stock zeigt eine blinde oder sehbehinderte Person; du musst besondere Rücksicht nehmen."),
    ("Was gilt gegenüber Kindern am Fahrbahnrand?", "Langsamer fahren und bremsbereit sein, weil sie unberechenbar sind", ["Hupen und weiterfahren", "Normal weiterfahren", "Beschleunigen"],
     "Kinder können plötzlich auf die Fahrbahn laufen."),
    ("Wie schnell dürfen Radfahrer an eine Radfahrerüberfahrt ohne Ampel heranfahren?", "Höchstens 10 km/h", ["Höchstens 30 km/h", "Beliebig schnell", "Höchstens 50 km/h"],
     "Radfahrer nähern sich ungeregelten Radfahrerüberfahrten mit höchstens 10 km/h."),
    ("Worauf achtest du beim Rechtsabbiegen besonders?", "Auf Radfahrer und Fußgänger, die geradeaus weiterfahren oder gehen", ["Nur auf den Gegenverkehr", "Auf den Verkehr hinter dir", "Auf nichts Besonderes"],
     "Beim Rechtsabbiegen übersieht man leicht Radfahrer im toten Winkel."),
    ("Wie schnell darf ein E-Scooter höchstens fahren?", "25 km/h", ["10 km/h", "45 km/h", "60 km/h"], "E-Scooter sind wie Fahrräder geregelt und fahren höchstens 25 km/h."),
    ("Was tust du, wenn ein Schulbus an der Haltestelle hält und Kinder aussteigen?", "Langsam vorbeifahren und jederzeit anhalten können", ["Schnell überholen", "Hupen", "Ohne Rücksicht weiterfahren"],
     "Aussteigende Kinder laufen oft hinter oder vor dem Bus über die Straße."),
    ("Muss man auf den Rücksitzen den Gurt anlegen?", "Ja, auf allen Sitzen mit Gurten", ["Nein, nur vorne", "Nur auf der Autobahn", "Nur bei Kindern"], "Die Gurtpflicht gilt auf allen Plätzen mit Gurten."),
]
SI_TF = [
    "Kinder unter 14 Jahren und kleiner als [135 cm|100 cm|150 cm|120 cm] brauchen einen Kindersitz",
    "für die Sicherung von Kindern unter [14|10|18|6] Jahren ist der Lenker verantwortlich",
    "bei einem rückwärts gerichteten Kindersitz vorne schaltest du den [Airbag|Motor|Tempomat|Scheibenwischer] ab",
    "ohne Begleitung dürfen Kinder ab [12|6|8|16] Jahren Rad fahren",
    "mit Radfahrausweis dürfen Kinder schon ab [10|6|8|5] Jahren allein Rad fahren",
    "Helmpflicht beim Radfahren gilt für Kinder unter [12|18|6|16] Jahren",
    "E-Scooter fahren höchstens [25|45|10|60] km/h",
    "an ungeregelte Radfahrerüberfahrten fahren Radfahrer mit höchstens [10|30|50|5] km/h heran",
    ("ein weißer Stock zeigt eine blinde oder sehbehinderte Person", "ein weißer Stock bedeutet, dass die Person Vorrang geben muss"),
    ("die Gurtpflicht gilt auch auf den Rücksitzen", "auf den Rücksitzen muss man sich nicht anschnallen"),
]


def kindersitz(R, lv):
    age = R.choice([3, 5, 7, 9, 10, 11, 12, 13, 14, 15])
    h = R.choice([105, 115, 125, 130, 134, 135, 138, 145, 155])
    need = age < 14 and h < 135
    a = "Ja, ein Kindersitz oder eine Sitzerhöhung ist nötig" if need else "Nein, der Sicherheitsgurt reicht"
    w = [x for x in ["Ja, ein Kindersitz oder eine Sitzerhöhung ist nötig", "Nein, der Sicherheitsgurt reicht", "Nein, das Kind muss gar nicht gesichert werden",
                     "Nur auf der Autobahn"] if x != a]
    return item("Ein Kind ist %d Jahre alt und %d cm groß. Braucht es im Auto ein Kinderrückhaltesystem?" % (age, h), a, w,
                "Kinder unter 14 Jahren, die kleiner als 135 cm sind, brauchen ein geeignetes Kinderrückhaltesystem; sonst den Gurt.")


WEAK = [("Ein älterer Mann geht langsam am Schutzweg los.", "Anhalten und ihn in Ruhe queren lassen"),
        ("Ein Ball rollt zwischen parkenden Autos auf die Fahrbahn.", "Sofort bremsbereit sein, weil gleich ein Kind folgen kann"),
        ("Eine Person mit weißem Stock steht am Fahrbahnrand.", "Anhalten und ihr das Überqueren ermöglichen"),
        ("Ein Radfahrer fährt vor dir und schaut über die Schulter nach links.", "Damit rechnen, dass er nach links abbiegt, und Abstand halten"),
        ("Du willst rechts abbiegen, rechts neben dir fährt ein Radfahrer geradeaus.", "Den Radfahrer geradeaus fahren lassen"),
        ("Kinder stehen an einer Bushaltestelle und raufen.", "Langsamer fahren und damit rechnen, dass ein Kind auf die Straße stolpert"),
        ("Ein E-Scooter fährt nachts ohne Licht vor dir.", "Mit großem Abstand und angepasster Geschwindigkeit vorsichtig überholen")]


def weak(R, lv):
    s, a = R.choice(WEAK)
    w = pick3(R, [x[1] for x in WEAK] + ["Hupen und weiterfahren", "Mit Lichthupe warnen"], a)
    return item(s + " Was tust du?", a, w, "Kinder, ältere Menschen, Menschen mit Behinderungen und Radfahrer brauchen besondere Rücksicht.")


def seat(R, lv):
    n = R.choice([1, 2, 3])
    k = R.choice(["Kinder unter 14 mit weniger als 135 cm", "Erwachsene", "Kinder über 135 cm"])
    a = "%d Kindersitz%s" % (n, "" if n == 1 else "e") if k.startswith("Kinder unter") else "Keinen Kindersitz"
    w = list(dict.fromkeys(["Keinen Kindersitz", "1 Kindersitz", "2 Kindersitze", "3 Kindersitze", "Einen für alle zusammen"]))
    w = [x for x in w if x != a]
    R.shuffle(w)
    return item("Du nimmst %d %s auf der Rückbank mit. Wie viele Kindersitze oder Sitzerhöhungen brauchst du?" % (n, k), a, w[:3],
                "Jedes Kind unter 14 und unter 135 cm braucht sein eigenes passendes Rückhaltesystem; größere Kinder und Erwachsene nutzen den Gurt.")


def velokind(R, lv):
    age = R.choice([7, 8, 9, 10, 11, 12, 13])
    aus = R.random() < 0.5
    ok = age >= 12 or (age >= 10 and aus)
    a = "Ja" if ok else "Nein, nur in Begleitung"
    w = [x for x in ["Ja", "Nein, nur in Begleitung", "Ja, aber nur auf der Fahrbahnmitte", "Nur am Wochenende"] if x != a]
    return item("Ein Kind ist %d Jahre alt und hat %s Radfahrausweis. Darf es allein mit dem Fahrrad auf der Straße fahren?" % (age, "einen" if aus else "keinen"), a, w,
                "Allein Rad fahren dürfen Kinder ab 12 Jahren, mit Radfahrausweis ab 10 Jahren. Kinder unter 12 müssen einen Helm tragen.")


# ================================================================ Licht, Wetter, Panne und Unfall
LW_QA = [
    ("Wann darfst du die Nebelschlussleuchte einschalten?", "Nur bei Nebel oder Schneefall mit einer Sicht unter 50 Metern", ["Bei jedem Regen", "Immer in der Nacht", "In Tunneln"],
     "Die Nebelschlussleuchte blendet nachfolgende Fahrer und ist nur bei Sicht unter 50 m erlaubt."),
    ("Wann musst du vom Fernlicht abblenden?", "Bei Gegenverkehr und hinter anderen Fahrzeugen", ["Nie", "Nur in Tunneln", "Nur bei Regen"], "Fernlicht darf andere nicht blenden."),
    ("In welchem Zeitraum gilt in Österreich die situative Winterausrüstungspflicht für Pkw?", "Vom 1. November bis 15. April", ["Vom 1. Dezember bis 1. März", "Das ganze Jahr", "Vom 1. Oktober bis 30. April"],
     "Vom 1. November bis 15. April brauchst du bei winterlichen Verhältnissen Winterreifen."),
    ("Welche Mindestprofiltiefe brauchen Winterreifen (Radialreifen) in Österreich?", "4 mm", ["1,6 mm", "2 mm", "8 mm"], "Winterreifen gelten nur mit mindestens 4 mm Profil."),
    ("Welche gesetzliche Mindestprofiltiefe gilt für Sommerreifen?", "1,6 mm", ["4 mm", "0,5 mm", "3 mm"], "Gesetzlich gelten 1,6 mm; empfohlen sind mehr."),
    ("Was tust du bei Aquaplaning?", "Auskuppeln, nicht bremsen und das Lenkrad gerade halten", ["Stark bremsen", "Kräftig lenken", "Gas geben"],
     "So gewinnen die Reifen am schnellsten wieder Haftung."),
    ("Was ziehst du an, bevor du bei einer Panne auf der Freilandstraße oder Autobahn aussteigst?", "Die Warnweste", ["Eine Sonnenbrille", "Eine dunkle Jacke", "Nichts"],
     "Die Warnweste muss im Fahrzeug griffbereit sein und beim Aussteigen getragen werden."),
    ("Was gehört in Österreich vorgeschrieben in jeden Pkw?", "Warnweste, Pannendreieck und Verbandszeug", ["Ein Feuerlöscher", "Ein Ersatzführerschein", "Ein Abschleppseil"],
     "Warnweste, Pannendreieck und Verbandszeug sind Pflicht."),
    ("Welche Notrufnummer hat die Rettung in Österreich?", "144", ["122", "133", "140"], "Rettung 144, Feuerwehr 122, Polizei 133, Bergrettung 140, Euro-Notruf 112."),
    ("Welche Notrufnummer hat die Feuerwehr?", "122", ["133", "144", "112 nur im Ausland"], "Die Feuerwehr erreichst du unter 122."),
    ("Welche Notrufnummer hat die Polizei?", "133", ["122", "144", "141"], "Die Polizei erreichst du unter 133."),
    ("Was machst du bei einer bewusstlosen Person, die normal atmet?", "Sie in die stabile Seitenlage bringen und Hilfe rufen", ["Ihr zu trinken geben", "Sie aufsetzen", "Nichts"],
     "Die stabile Seitenlage hält die Atemwege frei."),
    ("Was machst du bei einer Person, die nicht atmet?", "Notruf wählen und mit der Herzdruckmassage beginnen (30-mal drücken, 2-mal beatmen)", ["Auf den Rücken klopfen", "Nur warten", "In die Seitenlage bringen"],
     "Ohne Atmung: Notruf, Herzdruckmassage und, wenn vorhanden, Defibrillator."),
    ("Was musst du nach einem Unfall mit nur Sachschaden tun?", "Anhalten, absichern und mit dem anderen die Daten austauschen oder die Polizei verständigen",
     ["Einfach weiterfahren", "Nur einen Zettel ohne Namen hinterlassen", "Am nächsten Tag zur Versicherung gehen"], "Ohne Datenaustausch musst du die Polizei ohne unnötigen Aufschub verständigen."),
    ("Wann musst du die Polizei nach einem Unfall jedenfalls verständigen?", "Wenn Personen verletzt sind", ["Nie", "Nur bei Totalschaden", "Nur nachts"],
     "Bei einem Unfall mit Personenschaden ist die Polizei sofort zu verständigen."),
]
LW_TF = [
    "die Nebelschlussleuchte darfst du nur bei Sicht unter [50 m|200 m|500 m|1 km] einschalten",
    "die situative Winterausrüstungspflicht gilt vom 1. November bis [15. April|1. März|31. Dezember|1. Mai]",
    "Winterreifen (Radial) brauchen mindestens [4 mm|1,6 mm|2 mm|8 mm] Profil",
    "die gesetzliche Mindestprofiltiefe für Sommerreifen beträgt [1,6 mm|4 mm|0,5 mm|6 mm]",
    "die Rettung erreichst du unter [144|122|133|140]",
    "die Feuerwehr erreichst du unter [122|133|144|141]",
    "die Polizei erreichst du unter [133|122|144|140]",
    "bei der Herzdruckmassage drückst du [30|10|5|100]-mal und beatmest dann 2-mal",
    "bei Aquaplaning [kuppelst du aus|bremst du stark|lenkst du kräftig|gibst du Gas]",
    "beim Aussteigen auf der Autobahn nach einer Panne trägst du eine [Warnweste|Sonnenbrille|dunkle Jacke|Kappe]",
    ("nach einem Unfall mit Verletzten verständigst du die Polizei", "nach einem Unfall mit Verletzten musst du nur die Versicherung informieren"),
    ("Warnweste, Pannendreieck und Verbandszeug sind im Pkw Pflicht", "ein Pannendreieck ist in Österreich nur eine Empfehlung"),
]


def winter(R, lv):
    m = R.choice(["Oktober", "November", "Dezember", "Jänner", "Februar", "März", "April", "Mai"])
    d = R.choice([10, 20, 28])
    snow = R.random() < 0.6
    inper = (m in ("November", "Dezember", "Jänner", "Februar", "März")) or (m == "April" and d <= 15)
    need = inper and snow
    a = "Ja, Winterreifen (oder bei durchgehender Schneedecke Schneeketten) sind Pflicht" if need else "Nein, eine Pflicht besteht dann nicht, aber Winterreifen sind sinnvoll"
    w = [x for x in ["Ja, Winterreifen (oder bei durchgehender Schneedecke Schneeketten) sind Pflicht", "Nein, eine Pflicht besteht dann nicht, aber Winterreifen sind sinnvoll",
                     "Ja, das ganze Jahr", "Nein, Winterreifen gibt es in Österreich nicht als Pflicht"] if x != a]
    return item("Es ist der %d. %s. Die Straße ist %s. Musst du mit deinem Pkw Winterreifen haben?" % (d, m, "schneebedeckt und glatt" if snow else "trocken und frei"), a, w,
                "Vom 1. November bis 15. April gilt bei winterlichen Fahrbahnverhältnissen die Winterausrüstungspflicht.")


def profil(R, lv):
    t = R.choice(["Winterreifen", "Sommerreifen"])
    mm = R.choice([1.0, 1.5, 1.6, 2.0, 3.0, 3.5, 4.0, 5.0])
    lim = 4.0 if t == "Winterreifen" else 1.6
    ok = mm >= lim
    a = "Ja" if ok else "Nein"
    w = [x for x in ["Ja", "Nein", "Nur im Sommer", "Nur auf der Autobahn"] if x != a]
    return item("Deine %s haben noch %s mm Profil. Erfüllen sie die gesetzliche Mindestprofiltiefe%s?" % (t, num(mm), " für Winterreifen" if t == "Winterreifen" else ""), a, w,
                "Winterreifen gelten nur mit mindestens 4 mm Profil (Radialreifen); für andere Reifen gelten mindestens 1,6 mm.")


LICHT = [("Es dämmert stark.", "Abblendlicht"), ("Nachts auf einer leeren Landstraße ohne Gegenverkehr.", "Fernlicht"),
         ("Nachts kommt dir ein Auto entgegen.", "Abblendlicht"), ("Dichter Nebel, Sicht 40 Meter.", "Abblendlicht, Nebelscheinwerfer und Nebelschlussleuchte"),
         ("Starker Regen am Tag, Sicht 150 Meter.", "Abblendlicht"), ("Du fährst nachts hinter einem anderen Auto her.", "Abblendlicht"),
         ("Du parkst nachts auf einer schlecht beleuchteten Freilandstraße am Fahrbahnrand.", "Parklicht")]


def licht(R, lv):
    s, a = R.choice(LICHT)
    w = pick3(R, [x[1] for x in LICHT] + ["Kein Licht", "Warnblinkanlage"], a)
    return item(s + " Welches Licht verwendest du?", a, w, "Abblendlicht bei Dämmerung und schlechter Sicht, Fernlicht nur ohne Blendung anderer, Nebelschlussleuchte nur unter 50 m Sicht.")


NUM = [("die Rettung", "144"), ("die Feuerwehr", "122"), ("die Polizei", "133"), ("die Bergrettung", "140"), ("den Euro-Notruf", "112")]


def nummer(R, lv):
    who, a = R.choice(NUM)
    sit = R.choice(["Es hat einen Unfall gegeben.", "Ein Auto brennt am Straßenrand.", "Jemand ist auf einer Bergstraße schwer verletzt.", "Du siehst einen Geisterfahrer.", ""])
    w = [x[1] for x in NUM if x[1] != a] + ["141"]
    R.shuffle(w)
    return item(("%s " % sit if sit else "") + "Welche Nummer wählst du, wenn du %s erreichen willst?" % who, a, w[:3],
                "Feuerwehr 122, Polizei 133, Rettung 144, Bergrettung 140, Euro-Notruf 112.")


UNF = [("Bei einem Unfall liegt eine Person bewusstlos da und atmet normal.", "Stabile Seitenlage und Notruf 144"),
       ("Eine Person atmet nach einem Unfall nicht mehr.", "Notruf und Herzdruckmassage mit 30-mal Drücken und 2-mal Beatmen"),
       ("Du hast beim Ausparken ein anderes Auto beschädigt, niemand ist da.", "Die Polizei ohne unnötigen Aufschub verständigen"),
       ("Auf der Autobahn hast du eine Panne.", "Warnweste anziehen, Pannendreieck aufstellen und hinter die Leitschiene gehen"),
       ("Du kommst als Erster zu einem Unfall.", "Absichern, Erste Hilfe leisten und den Notruf wählen"),
       ("Nach einem Unfall mit Blechschaden tauschst du mit dem anderen Lenker alle Daten aus.", "Den Europäischen Unfallbericht ausfüllen; die Polizei ist dann nicht nötig")]


def unfall(R, lv):
    s, a = R.choice(UNF)
    w = pick3(R, [x[1] for x in UNF] + ["Weiterfahren, weil schon andere helfen", "Den Verletzten sofort aus dem Auto ziehen, auch ohne Gefahr"], a)
    return item(s + " Was tust du?", a, w, "Absichern, Erste Hilfe leisten, Notruf. Bei Sachschaden ohne Datenaustausch die Polizei verständigen.")


def verbrauch(R, lv):
    l100 = R.choice([5, 6, 7, 8, 9])
    km = R.choice([120, 250, 300, 450, 600])
    p = R.choice([1.5, 1.6, 1.7, 1.8])
    l = l100 * km / 100
    c = l * p
    a = "Etwa %s Euro" % num(round(c, 1))
    w = list(dict.fromkeys("Etwa %s Euro" % num(round(x, 1)) for x in (c * 2, c / 2, l, c + 10) if abs(x - c) > 0.5))[:3]
    if len(w) < 3:
        return None
    return item("Dein Auto braucht %d l pro 100 km. Du fährst %d km, der Liter kostet %s Euro. Was kostet der Treibstoff ungefähr?" % (l100, km, num(p)), a, w,
                "%d l × %d ÷ 100 = %s l; %s l × %s Euro = %s Euro. Wer gleichmäßig und vorausschauend fährt, spart Treibstoff." % (l100, km, num(l), num(l), num(p), num(round(c, 1))))


def cpr(R, lv):
    n = R.choice([30, 60, 90, 120])
    cyc = n // 30
    a = "%d-mal beatmen" % (cyc * 2)
    w = list(dict.fromkeys("%d-mal beatmen" % x for x in (cyc, cyc * 3, cyc * 2 + 2, 30) if x != cyc * 2))[:3]
    return item("Du machst Wiederbelebung im Verhältnis 30:2. Du hast insgesamt %d-mal gedrückt. Wie oft hast du dabei beatmet?" % n, a, w,
                "Je 30 Herzdruckmassagen folgen 2 Beatmungen: %d ÷ 30 = %d Durchgänge, also %d Beatmungen." % (n, cyc, cyc * 2))


UNITS = [
    U("fuehrerschein-probezeit-und-vormerksystem", 1, "Führerschein, L17, Probezeit, Mehrphasenausbildung und Vormerksystem", "Führerschein und Probezeit",
      "Führerschein-Theorie Klasse B Österreich: Klasse B ab 18 oder L17, Begleiter, Probeführerschein 3 Jahre und 0,1 Promille, Mehrphasenausbildung, Vormerksystem, Pickerl. 1000 Fragen.",
      "Probeführerschein: 3 Jahre, 0,1 Promille", "L17 und Begleitperson, Probezeit und schwere Verstöße, Perfektionsfahrten, Fahrsicherheitstraining, Vormerkungen und Pickerl.",
      "Führerscheingesetz (FSG): Probeführerschein, Mehrphasenausbildung und Vormerksystem; Kraftfahrgesetz (KFG)",
      ["Die Klasse B gibt es ab <b>18</b>, mit <b>L17</b> ab 17. L17-Begleiter haben die Klasse B seit mindestens <b>7 Jahren</b>.",
       "Der <b>Probeführerschein</b> gilt drei Jahre, mit <b>0,1 Promille</b>. Schwere Verstöße: Nachschulung und ein Jahr Verlängerung.",
       "<b>Mehrphasenausbildung</b>: Perfektionsfahrt nach 2–4 Monaten, Fahrsicherheitstraining nach 3–9, zweite Perfektionsfahrt nach 6–12 Monaten."],
      [("Führerschein im März 2026. Wann ist das Fahrsicherheitstraining?", ["3 bis 9 Monate danach", "Juni 2026 bis Dezember 2026"], "Zwischen Juni und Dezember 2026")],
      ["Glauben, im Probeführerschein gelte 0,5 Promille.", "Die zweite Perfektionsfahrt vergessen.", "Mit einem Begleiter üben, der erst drei Jahre den Führerschein hat."],
      [("Was ist ein Vormerkdelikt?", "Ein besonders gefährlicher Verstoß, der zusätzlich zur Strafe im Führerscheinregister vorgemerkt wird, zum Beispiel 0,5 bis 0,79 Promille oder ein ungesichertes Kind."),
       ("Was passiert, wenn ich die Mehrphasenausbildung nicht mache?", "Die Behörde fordert dich auf, sie nachzuholen. Wer das nicht tut, riskiert den Entzug des Führerscheins.")],
      dict(qa=FS_QA, tf=FS_TF, topic="den Führerschein und die Probezeit"),
      [(16, ctx(begleit, GEN3)), (18, ctx(probe, GENL)), (20, mpa), (18, ctx(vormerk, GEN3)), (10, pickerl), (18, probe_end), (8, doc_valid)]),
    U("alkohol-drogen-und-ablenkung", 2, "Alkohol, Drogen, Müdigkeit und Handy am Steuer", "Alkohol und Ablenkung",
      "Führerschein-Theorie Klasse B Österreich: 0,5 und 0,1 Promille, Strafstufen 0,8/1,2/1,6, Alkotest, Widmark, Abbau 0,1 Promille pro Stunde, Drogen, Müdigkeit und Handy. 1000 Fragen.",
      "0,5 Promille – im Probeführerschein 0,1", "Promillegrenzen und Strafstufen, Blutalkohol schätzen und abbauen, Drogen, Medikamente, Müdigkeit und Handy am Steuer.",
      "Alkohol und Suchtgift (§ 5 und § 99 StVO), Telefonieren am Steuer (§ 102 KFG)",
      ["Allgemein gilt <b>0,5 Promille</b>, im Probeführerschein <b>0,1</b>. Ab <b>0,8</b> ist der Führerschein weg, ab <b>1,6</b> mindestens sechs Monate.",
       "Der Körper baut nur etwa <b>0,1 Promille pro Stunde</b> ab. Wer den Alkotest verweigert, wird wie bei 1,6 Promille bestraft.",
       "<b>Telefonieren</b> nur mit Freisprecheinrichtung. Bei Müdigkeit hilft nur eine Pause."],
      [("Zwei Seidl Bier (je 0,3 l, 5 %): Wie viel Gramm Alkohol?", ["2 × 300 ml × 5 % = 30 ml", "30 ml × 0,8 g/ml = 24 g"], "Etwa 24 g")],
      ["Glauben, Kaffee mache schneller nüchtern.", "Mit dem Probeführerschein „ein Glas“ trinken und fahren.", "An der roten Ampel eine Nachricht tippen."],
      [("Wie viel darf ich trinken, wenn ich noch fahren will?", "Am besten nichts. Mit dem Probeführerschein gilt ohnehin 0,1 Promille."),
       ("Darf ich das Handy in eine Halterung stecken und das Navi benützen?", "Ja, wenn du es nicht in der Hand hältst. Eingaben machst du vor der Fahrt oder im Stand.")],
      dict(qa=AL_QA, tf=AL_TF, topic="den Alkohol und die Ablenkung"),
      [(22, ctx(promille, GEN3)), (20, widmark), (12, abbau), (14, ctx(ablenk, GEN3)), (12, blind)]),
    U("kinder-radfahrer-und-fussgaenger", 3, "Kinder im Auto, Radfahrer, Fußgänger und E-Scooter", "Kinder, Radfahrer und Fußgänger",
      "Führerschein-Theorie Klasse B Österreich: Kindersitz unter 14 Jahren und 135 cm, Airbag, Gurtpflicht, Kinder auf dem Rad ab 12 oder 10 mit Ausweis, Helmpflicht, weißer Stock, E-Scooter. 1000 Fragen.",
      "Unter 14 und unter 135 cm: Kindersitz", "Kindersitz und Gurt, Airbag, Verantwortung des Lenkers, Kinder auf dem Fahrrad, Helmpflicht, Radfahrerüberfahrt, ältere und blinde Menschen.",
      "Sicherung von Kindern (§ 106 KFG), Radfahrer (§§ 65–68 StVO) und Fußgänger",
      ["Kinder unter <b>14 Jahren</b> und kleiner als <b>135 cm</b> brauchen ein Kinderrückhaltesystem. Rückwärts gerichtet vorne nur mit abgeschaltetem Airbag.",
       "Für die Sicherung von Kindern unter 14 ist der <b>Lenker</b> verantwortlich.",
       "Kinder dürfen ab <b>12</b> (mit Radfahrausweis ab 10) allein Rad fahren; unter 12 gilt <b>Helmpflicht</b>."],
      [("Ein Kind ist 13 Jahre alt und 138 cm groß. Kindersitz nötig?", ["Pflicht nur, wenn beide Bedingungen zutreffen", "138 cm ist nicht kleiner als 135 cm"], "Nein, der Gurt reicht")],
      ["Den rückwärts gerichteten Kindersitz bei eingeschaltetem Airbag vorne verwenden.", "Blinde Menschen durch Hupen warnen.", "Beim Rechtsabbiegen den Radfahrer im toten Winkel übersehen."],
      [("Muss ich mich auf dem Rücksitz angurten?", "Ja. Die Gurtpflicht gilt auf allen Sitzen mit Gurten."),
       ("Darf mein 11-jähriges Kind allein mit dem Rad zur Schule fahren?", "Ja, wenn es den Radfahrausweis hat. Es muss einen Helm tragen.")],
      dict(qa=SI_QA, tf=SI_TF, topic="die Kinder und die Radfahrer"),
      [(22, ctx(kindersitz, GEN3)), (16, ctx(velokind, GEN3)), (18, ctx(weak, GEN3)), (12, ctx(seat, GEN3))]),
    U("licht-wetter-panne-und-unfall", 4, "Licht, Winter, Reifen, Panne, Erste Hilfe und Unfall", "Licht, Wetter, Panne und Unfall",
      "Führerschein-Theorie Klasse B Österreich: Abblend- und Fernlicht, Nebelschlussleuchte unter 50 m, Winterreifen 1.11.–15.4. und 4 mm, Warnweste, Notrufe 122/133/144, Erste Hilfe und Unfall. 1000 Fragen.",
      "Absichern, Erste Hilfe, Notruf 144", "Licht richtig wählen, Winterausrüstung, Profiltiefe, Aquaplaning, Warnweste und Pannendreieck, Notrufnummern, Erste Hilfe und Verhalten nach Unfällen.",
      "Beleuchtung, Winterausrüstung (§ 102 KFG), Ausrüstung, Unfälle (§ 4 StVO) und Erste Hilfe",
      ["<b>Nebelschlussleuchte</b> nur bei Sicht unter 50 m. Vom <b>1. November bis 15. April</b> gilt bei winterlichen Verhältnissen die Winterausrüstungspflicht.",
       "Winterreifen brauchen mindestens <b>4 mm</b> Profil. <b>Warnweste, Pannendreieck und Verbandszeug</b> sind Pflicht.",
       "Notruf: <b>122</b> Feuerwehr, <b>133</b> Polizei, <b>144</b> Rettung, <b>112</b> Euro-Notruf."],
      [("Wie viel Treibstoff brauchst du für 250 km bei 6 l pro 100 km?", ["6 × 250 ÷ 100", "= 15 Liter"], "15 Liter")],
      ["Die Nebelschlussleuchte bei Regen einschalten.", "Bei Aquaplaning kräftig bremsen.", "Nach einem Parkschaden einfach wegfahren."],
      [("Reichen Ganzjahresreifen im Winter?", "Ja, wenn sie als M+S gekennzeichnet sind und mindestens 4 mm Profil haben."),
       ("Muss ich nach einem Blechschaden die Polizei rufen?", "Nur, wenn ihr die Daten nicht austauschen könnt. Dann musst du die Polizei ohne unnötigen Aufschub verständigen.")],
      dict(qa=LW_QA, tf=LW_TF, topic="das Licht, das Wetter und die Unfälle"),
      [(16, ctx(winter, GEN3)), (12, ctx(profil, GEN3)), (14, ctx(licht, GEN3)), (14, ctx(unfall, GEN3)), (12, ctx(nummer, GEN3)), (12, ctx(verbrauch, GEN3)), (10, cpr)]),
]
