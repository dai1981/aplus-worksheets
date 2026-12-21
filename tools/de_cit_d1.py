# -*- coding: utf-8 -*-
"""Einbürgerungstest, Teil 1: Leben in der Demokratie (drv.py de-cit leben-in-der-demokratie)."""
import drv
import de_cit_c as C
from sci_common import item


def U(*a, **k):
    return drv.U("de-cit", *a, **k)


# ================================================================ 1. Grundgesetz und Grundrechte
ART = [
    ("Artikel 1", "die Würde des Menschen ist unantastbar"),
    ("Artikel 2", "jeder hat das Recht auf die freie Entfaltung seiner Persönlichkeit"),
    ("Artikel 3", "alle Menschen sind vor dem Gesetz gleich"),
    ("Artikel 4", "die Freiheit des Glaubens und des Gewissens ist unverletzlich"),
    ("Artikel 5", "jeder darf seine Meinung frei sagen, schreiben und verbreiten"),
    ("Artikel 6", "Ehe und Familie stehen unter dem besonderen Schutz des Staates"),
    ("Artikel 7", "das gesamte Schulwesen steht unter der Aufsicht des Staates"),
    ("Artikel 8", "alle Deutschen dürfen sich friedlich und ohne Waffen versammeln"),
    ("Artikel 9", "alle Deutschen dürfen Vereine und Gesellschaften gründen"),
    ("Artikel 10", "das Brief-, Post- und Fernmeldegeheimnis ist unverletzlich"),
    ("Artikel 11", "alle Deutschen dürfen im ganzen Bundesgebiet frei wohnen"),
    ("Artikel 12", "alle Deutschen dürfen Beruf und Arbeitsplatz frei wählen"),
    ("Artikel 13", "die Wohnung ist unverletzlich"),
    ("Artikel 14", "das Eigentum und das Erbrecht werden gewährleistet"),
    ("Artikel 16a", "politisch Verfolgte genießen Asylrecht"),
    ("Artikel 20", "Deutschland ist ein demokratischer und sozialer Bundesstaat"),
    ("Artikel 21", "die Parteien wirken bei der politischen Willensbildung des Volkes mit"),
    ("Artikel 38", "die Abgeordneten werden in allgemeiner, unmittelbarer, freier, gleicher und geheimer Wahl gewählt"),
    ("Artikel 102", "die Todesstrafe ist abgeschafft"),
]
PRINZ = [
    ("Demokratie", "alle Staatsgewalt geht vom Volke aus"),
    ("Rechtsstaat", "der Staat und alle Bürger müssen sich an die Gesetze halten"),
    ("Sozialstaat", "der Staat sorgt für soziale Sicherheit und hilft Menschen in Not"),
    ("Bundesstaat", "Deutschland besteht aus 16 Ländern mit eigenen Parlamenten"),
    ("Gewaltenteilung", "Gesetzgebung, Regierung und Rechtsprechung sind voneinander getrennt"),
    ("Menschenwürde", "jeder Mensch muss vom Staat geachtet und geschützt werden"),
    ("Ewigkeitsklausel", "die Grundsätze aus Artikel 1 und Artikel 20 dürfen nie geändert werden"),
]
G_GR = {
    "ein Grundrecht im Grundgesetz": ["Meinungsfreiheit", "Glaubensfreiheit", "Pressefreiheit", "Versammlungsfreiheit", "Vereinigungsfreiheit",
                                       "Berufsfreiheit", "Gleichheit vor dem Gesetz", "Unverletzlichkeit der Wohnung", "Briefgeheimnis", "Asylrecht für politisch Verfolgte"],
    "im Grundgesetz nicht als Grundrecht genannt": ["Recht auf ein Auto", "Recht auf einen Lottogewinn", "Recht auf einen Garten",
                                                      "Recht auf kostenlosen Urlaub", "Recht auf ein eigenes Haus", "Recht auf ein Smartphone"],
    "ein Grundsatz der Verfassung aus Artikel 20": ["Demokratie", "Rechtsstaat", "Sozialstaat", "Bundesstaat", "Republik"],
}
G_LIMIT = {
    "von der Meinungsfreiheit gedeckt": ["die Regierung öffentlich kritisieren", "einen Leserbrief an eine Zeitung schreiben",
                                         "im Internet seine politische Meinung sagen", "ein Plakat für eine Partei aufhängen", "eine Satire über Politiker zeichnen"],
    "verboten, obwohl es Meinungsfreiheit gibt": ["zum Hass gegen eine Religionsgruppe aufrufen", "den Holocaust öffentlich leugnen",
                                                  "andere Menschen beleidigen", "zu Gewalt gegen Politiker aufrufen", "Lügen über den Nachbarn verbreiten"],
}
GG_QA = [
    ("Wie heißt die deutsche Verfassung?", "Grundgesetz", ["Volksgesetz", "Bundesgesetz", "Staatsgesetz"], "Das Grundgesetz trat am 23. Mai 1949 in Kraft."),
    ("Wann trat das Grundgesetz in Kraft?", "Am 23. Mai 1949", ["Am 3. Oktober 1990", "Am 8. Mai 1945", "Am 9. November 1989"], "Der 23. Mai gilt als Geburtstag der Bundesrepublik."),
    ("Was steht in Artikel 1 des Grundgesetzes?", "Die Würde des Menschen ist unantastbar", ["Alle Deutschen sind Christen", "Jeder muss arbeiten",
     "Deutschland ist eine Monarchie"], "Mit diesem Satz beginnt das Grundgesetz."),
    ("Welches Recht gehört zu den Grundrechten in Deutschland?", "Die Glaubensfreiheit", ["Das Recht auf Waffenbesitz", "Das Faustrecht", "Das Recht auf Selbstjustiz"],
     "Die Grundrechte stehen in den Artikeln 1 bis 19."),
    ("Was bedeutet Pressefreiheit?", "Zeitungen und Sender dürfen frei berichten", ["Die Regierung kontrolliert alle Zeitungen", "Nur staatliche Sender sind erlaubt",
     "Zeitungen müssen die Regierung loben"], "Eine Zensur findet nicht statt (Artikel 5)."),
    ("Was bedeutet Glaubensfreiheit?", "Jeder darf eine Religion haben oder keine", ["Alle müssen in die Kirche gehen", "Nur das Christentum ist erlaubt",
     "Der Staat bestimmt die Religion"], "Man darf seine Religion auch wechseln."),
    ("Wer kontrolliert, ob Gesetze mit dem Grundgesetz übereinstimmen?", "Das Bundesverfassungsgericht", ["Der Bundespräsident allein", "Die Polizei",
     "Der Bundesrat allein"], "Das Gericht hat seinen Sitz in Karlsruhe."),
    ("Wie kann das Grundgesetz geändert werden?", "Mit Zweidrittelmehrheit in Bundestag und Bundesrat", ["Durch einen Befehl des Kanzlers",
     "Durch eine Mehrheit im Stadtrat", "Durch eine Volksabstimmung im Internet"], "Artikel 1 und 20 dürfen gar nicht geändert werden."),
    ("Welche Artikel des Grundgesetzes dürfen nie geändert werden?", "Die Grundsätze in Artikel 1 und Artikel 20", ["Alle Artikel über Steuern",
     "Nur Artikel 102", "Die Artikel über die Feiertage"], "Das nennt man Ewigkeitsklausel (Artikel 79 Absatz 3)."),
    ("Was bedeutet „Gleichheit vor dem Gesetz“?", "Für alle Menschen gelten dieselben Gesetze", ["Alle verdienen gleich viel Geld",
     "Alle müssen dieselbe Partei wählen", "Reiche haben mehr Rechte"], "Niemand darf wegen Herkunft, Religion oder Geschlecht benachteiligt werden."),
    ("Wer darf in Deutschland nach Artikel 16a Asyl bekommen?", "Politisch Verfolgte", ["Alle Touristen", "Nur reiche Menschen", "Nur Menschen aus der EU"],
     "Das Asylrecht ist ein Grundrecht."),
    ("Was ist in Deutschland durch Artikel 102 abgeschafft?", "Die Todesstrafe", ["Die Steuerpflicht", "Die Schulpflicht", "Das Wahlrecht"],
     "Die Todesstrafe ist seit 1949 abgeschafft."),
    ("Was schützt das Briefgeheimnis?", "Niemand darf fremde Briefe ohne Erlaubnis öffnen", ["Briefe müssen immer kurz sein",
     "Die Post darf jeden Brief lesen", "Briefe dürfen nur auf Deutsch sein"], "Ausnahmen braucht ein Gesetz, oft mit richterlicher Erlaubnis."),
    ("Was heißt „Die Wohnung ist unverletzlich“?", "Niemand darf ohne Erlaubnis in die Wohnung", ["Wohnungen dürfen nie verkauft werden",
     "Die Polizei darf immer hinein", "Wohnungen müssen groß sein"], "Eine Durchsuchung ordnet grundsätzlich ein Richter an."),
    ("Wie heißt die Grundordnung, zu der man sich bei der Einbürgerung bekennen muss?", "Freiheitliche demokratische Grundordnung", ["Christliche nationale Ordnung",
     "Wirtschaftliche Grundordnung", "Militärische Staatsordnung"], "Dazu gehören Menschenwürde, Demokratie und Rechtsstaat."),
    ("Was bedeutet „Deutschland ist eine Republik“?", "Das Staatsoberhaupt wird gewählt und ist kein König", ["Deutschland hat einen Kaiser",
     "Es gibt keine Wahlen", "Die Länder sind selbstständige Staaten"], "Das Staatsoberhaupt ist der Bundespräsident."),
]
GG_TF = [
    "das Grundgesetz trat im Jahr [1949|1945|1990|1919] in Kraft",
    "das Grundgesetz beginnt mit dem Satz: „Die [Würde|Freiheit|Arbeit|Familie] des Menschen ist unantastbar.“",
    "die Meinungsfreiheit steht in Artikel [5|1|20|38]",
    "die Grundsätze aus Artikel 1 und Artikel [20|5|12|102] dürfen nie geändert werden",
    "für eine Änderung des Grundgesetzes braucht man eine [Zweidrittelmehrheit|einfache Mehrheit|Einstimmigkeit|Volksabstimmung] in Bundestag und Bundesrat",
    "das Bundesverfassungsgericht hat seinen Sitz in [Karlsruhe|Berlin|Bonn|Frankfurt am Main]",
    "die Todesstrafe ist in Deutschland [abgeschafft|nur für Mord erlaubt|nur im Krieg erlaubt|Sache der Länder]",
    "Ehe und Familie stehen unter dem besonderen Schutz [des Staates|der Kirche|der Polizei|der Arbeitgeber]",
    ("In Deutschland darf jeder seine Religion frei wählen oder keine haben.", "In Deutschland muss jeder einer Religion angehören."),
    ("Auch die Regierung muss sich an das Grundgesetz halten.", "Die Regierung steht über dem Grundgesetz."),
    ("Die Meinungsfreiheit hat Grenzen, zum Beispiel bei Beleidigung.", "Mit der Meinungsfreiheit darf man jeden Menschen beleidigen."),
    ("Männer und Frauen sind nach dem Grundgesetz gleichberechtigt.", "Nach dem Grundgesetz haben Männer mehr Rechte als Frauen."),
    ("In Deutschland gibt es keine Zensur der Presse.", "In Deutschland prüft die Regierung jeden Zeitungsartikel vorher."),
    ("Die Grundrechte gelten auch gegenüber dem Staat.", "Die Grundrechte gelten nur zwischen Nachbarn, nicht gegenüber dem Staat."),
    ("Deutschland ist ein demokratischer und sozialer Bundesstaat.", "Deutschland ist eine Monarchie mit einem König."),
]

# ================================================================ 2. Wahlen und Parteien
WAHL = [
    ("allgemein", "alle Staatsbürger ab einem bestimmten Alter dürfen wählen"),
    ("unmittelbar", "die Wähler wählen die Abgeordneten direkt"),
    ("frei", "niemand darf zu einer bestimmten Wahl gezwungen werden"),
    ("gleich", "jede Stimme zählt gleich viel"),
    ("geheim", "niemand darf sehen oder erfahren, wen man gewählt hat"),
]
WAHL2 = [
    ("Erststimme", "Stimme für eine Kandidatin oder einen Kandidaten im Wahlkreis"),
    ("Zweitstimme", "Stimme für die Landesliste einer Partei"),
    ("Fünf-Prozent-Hürde", "eine Partei braucht mindestens 5 % der Zweitstimmen für Sitze im Bundestag"),
    ("Briefwahl", "man wählt vor dem Wahltag per Post"),
    ("Wahlbenachrichtigung", "Brief, der sagt, wann und wo man wählen kann"),
    ("Wahlkreis", "Gebiet, in dem eine Person direkt in den Bundestag gewählt wird"),
    ("Wahlkabine", "Ort im Wahllokal, an dem man allein und geheim ankreuzt"),
    ("Koalition", "Zusammenarbeit von Parteien, um gemeinsam zu regieren"),
    ("Opposition", "Parteien im Parlament, die nicht zur Regierung gehören"),
    ("Legislaturperiode", "Zeit, für die ein Parlament gewählt ist"),
    ("Grundmandatsklausel", "eine Partei mit drei Direktmandaten kommt auch unter 5 % in den Bundestag"),
]
G_TEIL = {
    "eine Möglichkeit, sich politisch zu beteiligen": ["an einer Demonstration teilnehmen", "in eine Partei eintreten", "eine Petition unterschreiben",
                                                       "in einer Bürgerinitiative mitarbeiten", "für den Gemeinderat kandidieren", "einen Brief an Abgeordnete schreiben",
                                                       "bei der Bundestagswahl wählen"],
    "in Deutschland verboten": ["Wählerstimmen kaufen", "jemanden zur Wahl einer Partei zwingen", "Stimmzettel fälschen",
                                "bei der Bundestagswahl zweimal wählen", "Wahlhelfer bedrohen", "Gewalt gegen Demonstranten anwenden"],
}
G_WER = {
    "wer bei der Bundestagswahl wählen darf": ["deutsche Staatsbürger ab 18 Jahren", "eingebürgerte Deutsche ab 18 Jahren"],
    "wer bei der Europawahl wählen darf": ["deutsche Staatsbürger ab 16 Jahren", "EU-Bürger ab 16 Jahren, die in Deutschland wohnen"],
}
WAHL_QA = [
    ("Ab welchem Alter darf man in Deutschland den Bundestag wählen?", "Ab 18 Jahren", ["Ab 16 Jahren", "Ab 21 Jahren", "Ab 14 Jahren"],
     "Das aktive Wahlrecht für den Bundestag beginnt mit 18."),
    ("Ab welchem Alter darf man in Deutschland an der Europawahl teilnehmen?", "Ab 16 Jahren", ["Ab 18 Jahren", "Ab 21 Jahren", "Ab 14 Jahren"],
     "Seit der Europawahl 2024 dürfen in Deutschland schon 16-Jährige wählen."),
    ("Wie oft wird der Bundestag normalerweise gewählt?", "Alle vier Jahre", ["Alle zwei Jahre", "Alle fünf Jahre", "Jedes Jahr"],
     "Eine Wahlperiode dauert vier Jahre."),
    ("Wie oft wird das Europäische Parlament gewählt?", "Alle fünf Jahre", ["Alle vier Jahre", "Alle zwei Jahre", "Alle sieben Jahre"], "Die letzte Europawahl war 2024."),
    ("Wie viele Stimmen hat man bei der Bundestagswahl?", "Zwei Stimmen", ["Eine Stimme", "Drei Stimmen", "Vier Stimmen"],
     "Mit der Erststimme wählt man eine Person, mit der Zweitstimme eine Partei."),
    ("Was wählt man mit der Zweitstimme?", "Eine Partei", ["Den Bundespräsidenten", "Den Bürgermeister", "Einen Richter"],
     "Die Zweitstimmen entscheiden, wie viele Sitze eine Partei bekommt."),
    ("Was bedeutet „geheime Wahl“?", "Niemand erfährt, wen man gewählt hat", ["Die Wahl findet nachts statt", "Man darf nicht über die Wahl sprechen",
     "Der Ort der Wahl ist geheim"], "Deshalb kreuzt man allein in der Wahlkabine an."),
    ("Was bedeutet „freie Wahl“?", "Niemand darf zu einer bestimmten Wahl gezwungen werden", ["Die Wahl kostet nichts", "Man darf mehrmals wählen",
     "Man muss keinen Ausweis zeigen"], "Auch der Arbeitgeber darf keinen Druck machen."),
    ("Was bedeutet „gleiche Wahl“?", "Jede Stimme zählt gleich viel", ["Alle wählen dieselbe Partei", "Alle wählen am selben Ort",
     "Männer und Frauen wählen getrennt"], "Die Stimme eines Arbeiters zählt so viel wie die eines Ministers."),
    ("Wie viele Prozent der Zweitstimmen braucht eine Partei normalerweise für den Bundestag?", "Mindestens 5 Prozent", ["Mindestens 10 Prozent",
     "Mindestens 1 Prozent", "Mindestens 50 Prozent"], "Das ist die Fünf-Prozent-Hürde."),
    ("Wie viele Sitze hat der Bundestag seit der Wahl 2025 höchstens?", "630", ["598", "709", "736"], "Die Wahlrechtsreform von 2023 begrenzt die Größe des Bundestags."),
    ("Was ist eine Koalition?", "Ein Bündnis von Parteien, die zusammen regieren", ["Eine Gruppe von Richtern", "Ein Streik von Arbeitnehmern",
     "Eine Versammlung der Bundesländer"], "Oft braucht eine Partei Partner für eine Mehrheit."),
    ("Was ist die Opposition?", "Die Parteien im Parlament, die nicht regieren", ["Die Polizei", "Die Regierungsparteien", "Das Bundesverfassungsgericht"],
     "Die Opposition kontrolliert und kritisiert die Regierung."),
    ("Wer kann eine Partei verbieten?", "Das Bundesverfassungsgericht", ["Der Bundeskanzler", "Die Polizei", "Ein Bürgermeister"],
     "Nur das Gericht kann eine verfassungsfeindliche Partei verbieten."),
    ("Was ist eine Bürgerinitiative?", "Bürger setzen sich gemeinsam für ein Anliegen ein", ["Eine Partei im Bundestag", "Ein Gericht für Bürger",
     "Ein Amt der Stadtverwaltung"], "Zum Beispiel für einen Spielplatz oder gegen eine Straße."),
    ("Was muss man vor einer Demonstration in der Regel tun?", "Sie bei der zuständigen Behörde anmelden", ["Den Bundespräsidenten fragen",
     "Eine Gebühr an eine Partei zahlen", "Eine Erlaubnis der Kirche holen"], "Demonstrationen unter freiem Himmel meldet man vorher an."),
    ("Wer darf in Deutschland bei Kommunalwahlen wählen?", "Deutsche und EU-Bürger, die dort wohnen", ["Nur Deutsche über 21", "Nur Beamte",
     "Alle Touristen"], "Bürger anderer EU-Staaten dürfen in ihrer Gemeinde mitwählen."),
    ("Ist es in Deutschland Pflicht, zur Wahl zu gehen?", "Nein, es gibt keine Wahlpflicht", ["Ja, sonst muss man Strafe zahlen", "Ja, aber nur für Männer",
     "Ja, für alle ab 16"], "Wählen ist ein Recht, aber keine Pflicht."),
    ("Was ist eine Petition?", "Eine Bitte oder Beschwerde an das Parlament", ["Ein neues Gesetz der Regierung", "Ein Urteil eines Gerichts",
     "Ein Vertrag zwischen Parteien"], "Jeder darf sich mit einer Petition an den Bundestag wenden."),
]
WAHL_TF = [
    "für den Bundestag darf man ab [18|16|21|14] Jahren wählen",
    "bei der Europawahl darf man in Deutschland ab [16|18|21|14] Jahren wählen",
    "der Bundestag wird alle [vier|fünf|zwei|sechs] Jahre gewählt",
    "eine Partei braucht in der Regel mindestens [5|10|3|15] Prozent der Zweitstimmen",
    "mit der [Zweitstimme|Erststimme|Briefwahl|Wahlbenachrichtigung] wählt man eine Partei",
    "Wahlen in Deutschland sind allgemein, unmittelbar, frei, gleich und [geheim|öffentlich|schriftlich|freiwillig]",
    "der Bundestag hat seit der Wahl 2025 höchstens [630|598|709|736] Sitze",
    "eine Partei verbieten kann nur [das Bundesverfassungsgericht|der Bundeskanzler|der Bundesrat|die Polizei]",
    ("In Deutschland gibt es keine Wahlpflicht.", "In Deutschland muss jeder zur Wahl gehen, sonst gibt es eine Strafe."),
    ("Man darf vor dem Wahltag per Briefwahl wählen.", "Man darf nur persönlich im Wahllokal wählen."),
    ("Der Arbeitgeber darf nicht bestimmen, wen man wählt.", "Der Arbeitgeber darf verlangen, eine bestimmte Partei zu wählen."),
    ("Die Opposition hat die Aufgabe, die Regierung zu kontrollieren.", "Die Opposition muss allen Plänen der Regierung zustimmen."),
    ("Parteien müssen über die Herkunft ihrer Gelder öffentlich Rechenschaft geben.", "Parteien müssen niemandem sagen, woher ihr Geld kommt."),
    ("Jeder darf sich mit einer Petition an den Bundestag wenden.", "Nur Abgeordnete dürfen sich mit einer Petition an den Bundestag wenden."),
]


def seats_maker(R, lv):
    tot = 630
    a = R.randrange(120, 330)
    b = R.randrange(60, 200)
    if a + b in (315, 316):
        return None
    maj = tot // 2 + 1
    ok = a + b >= maj
    q = ("Der Bundestag hat %d Sitze. Partei A hat %d Sitze, Partei B hat %d Sitze. Hätten A und B zusammen eine Mehrheit?" % (tot, a, b))
    w = ["Nein, sie hätten %d Sitze, gebraucht werden %d" % (a + b, maj)] if ok else ["Ja, sie hätten %d Sitze, gebraucht werden %d" % (a + b, maj)]
    a_ = ("Ja, sie hätten %d Sitze, gebraucht werden %d" if ok else "Nein, sie hätten %d Sitze, gebraucht werden %d") % (a + b, maj)
    w += ["%s, sie hätten %d Sitze, gebraucht werden %d" % ("Ja" if ok else "Nein", a + b, d) for d in (420, 300)]
    return item(q, a_, w, "Für eine Mehrheit braucht man mehr als die Hälfte: %d von %d Sitzen. A und B haben %d." % (maj, tot, a + b))


def hurdle_maker(R, lv):
    p = R.choice([1.8, 2.7, 3.4, 4.1, 4.6, 4.9, 5.0, 5.3, 6.2, 7.8, 9.5, 12.4])
    d = R.choice([0, 0, 1, 2, 3])
    ok = p >= 5 or d >= 3
    pz = ("%.1f" % p).replace(".", ",")
    q = "Eine Partei bekommt %s %% der Zweitstimmen und gewinnt %d %s. Zieht sie in den Bundestag ein?" % (pz, d, "Wahlkreis" if d == 1 else "Wahlkreise")
    if p >= 5:
        a = "Ja, sie hat 5 % oder mehr"
    elif d >= 3:
        a = "Ja, wegen drei gewonnener Wahlkreise"
    else:
        a = "Nein, sie scheitert an der Fünf-Prozent-Hürde"
    w = [x for x in ("Ja, sie hat 5 % oder mehr", "Ja, wegen drei gewonnener Wahlkreise", "Nein, sie scheitert an der Fünf-Prozent-Hürde",
                     "Nein, dafür braucht man 10 %") if x != a][:3]
    return item(q, a, w, "Man braucht mindestens 5 % der Zweitstimmen oder drei gewonnene Wahlkreise (Grundmandatsklausel).")


def age_maker(R, lv):
    n = R.choice([15, 16, 17, 18, 19, 25])
    el = R.choice(["Bundestagswahl", "Europawahl"])
    lim = 18 if el == "Bundestagswahl" else 16
    a = "Ja" if n >= lim else "Nein"
    q = "Eine deutsche Staatsbürgerin ist %d Jahre alt. Darf sie bei der nächsten %s wählen?" % (n, el)
    return item(q, a + (", ab %d darf man das" % lim if a == "Ja" else ", sie ist noch keine %d" % lim),
                [("Nein, sie ist noch keine %d" % x) if a == "Ja" else ("Ja, ab %d darf man das" % x) for x in (21, 25, 16 if lim == 18 else 14)],
                "Bei der %s darf man in Deutschland ab %d Jahren wählen." % (el, lim))


# ================================================================ 3. Staatsorgane
ORGAN = [
    ("Bundestag", "Parlament, das die Bundesgesetze beschließt und den Kanzler wählt", "o"),
    ("Bundesrat", "Vertretung der 16 Bundesländer bei der Gesetzgebung des Bundes", "o"),
    ("Bundesregierung", "Bundeskanzler und Bundesminister, die das Land regieren", "o"),
    ("Bundespräsident", "Staatsoberhaupt der Bundesrepublik Deutschland", "o"),
    ("Bundesverfassungsgericht", "oberstes Gericht, das über die Einhaltung des Grundgesetzes wacht", "o"),
    ("Bundesversammlung", "Versammlung, die den Bundespräsidenten wählt", "o"),
    ("Bundeskanzler", "Chef der Bundesregierung, der die Richtlinien der Politik bestimmt", "o"),
    ("Bundesminister", "Mitglieder der Regierung, die je ein Ministerium leiten", "o"),
    ("Bundestagspräsident", "Person, die die Sitzungen des Bundestags leitet", "o"),
]
G_GEW = {
    "Teil der gesetzgebenden Gewalt (Legislative)": ["Bundestag", "Bundesrat", "Landtage"],
    "Teil der ausführenden Gewalt (Exekutive)": ["Bundesregierung", "Polizei", "Landesregierungen", "Ausländerbehörde", "Finanzamt"],
    "Teil der rechtsprechenden Gewalt (Judikative)": ["Bundesverfassungsgericht", "Amtsgericht", "Landgericht", "Bundesgerichtshof", "Verwaltungsgericht"],
}
G_EBENE = {
    "eine Aufgabe des Bundes": ["Außenpolitik", "Verteidigung", "Bundeswehr", "Staatsangehörigkeit", "Währung und Geld", "Bundesautobahnen"],
    "eine Aufgabe der Länder": ["Schulen", "Polizei", "Hochschulen", "Kultur und Theater der Länder", "Rundfunkgesetze der Länder"],
    "eine Aufgabe der Gemeinden": ["Müllabfuhr", "Kindergärten der Stadt", "Friedhöfe", "Gemeindestraßen", "Bebauungspläne", "Stadtbücherei"],
}
STAAT_QA = [
    ("Wer wählt den Bundeskanzler oder die Bundeskanzlerin?", "Der Bundestag", ["Das Volk direkt", "Der Bundesrat", "Der Bundespräsident allein"],
     "Der Bundespräsident schlägt eine Person vor, der Bundestag wählt."),
    ("Wer wählt den Bundespräsidenten?", "Die Bundesversammlung", ["Das Volk direkt", "Der Bundestag allein", "Die Bundesregierung"],
     "Die Bundesversammlung besteht aus den Bundestagsabgeordneten und ebenso vielen Vertretern der Länder."),
    ("Für wie viele Jahre wird der Bundespräsident gewählt?", "Für fünf Jahre", ["Für vier Jahre", "Für sechs Jahre", "Auf Lebenszeit"],
     "Eine Wiederwahl ist einmal möglich."),
    ("Wie oft darf ein Bundespräsident direkt wiedergewählt werden?", "Einmal", ["Gar nicht", "Zweimal", "Beliebig oft"], "Höchstens zwei Amtszeiten nacheinander."),
    ("Wie alt muss man mindestens sein, um Bundespräsident zu werden?", "40 Jahre", ["18 Jahre", "35 Jahre", "50 Jahre"], "Außerdem muss man Deutscher sein."),
    ("Wer ist das Staatsoberhaupt der Bundesrepublik Deutschland?", "Der Bundespräsident", ["Der Bundeskanzler", "Der Bundestagspräsident", "Der Bundesratspräsident"],
     "Der Bundeskanzler ist der Chef der Regierung."),
    ("Wer bestimmt die Richtlinien der Politik in der Bundesregierung?", "Der Bundeskanzler", ["Der Bundespräsident", "Der Bundesrat", "Die Länder"],
     "Das nennt man Richtlinienkompetenz."),
    ("Wie viele Stimmen hat der Bundesrat insgesamt?", "69", ["16", "100", "630"], "Jedes Land hat je nach Einwohnerzahl 3 bis 6 Stimmen."),
    ("Wie viele Stimmen hat ein Bundesland im Bundesrat mindestens?", "3", ["1", "2", "6"], "Große Länder haben bis zu 6 Stimmen."),
    ("Wie viele Stimmen hat ein Bundesland im Bundesrat höchstens?", "6", ["3", "10", "16"], "Länder mit über 7 Millionen Einwohnern haben 6 Stimmen."),
    ("Wo tagt der Bundestag?", "Im Reichstagsgebäude in Berlin", ["Im Schloss Bellevue in Berlin", "Im Bundeshaus in Bonn", "In der Paulskirche in Frankfurt"],
     "Die Glaskuppel kann man besuchen."),
    ("Wo ist der Amtssitz des Bundespräsidenten?", "Im Schloss Bellevue in Berlin", ["Im Reichstagsgebäude", "Im Kanzleramt", "In Karlsruhe"],
     "Ein zweiter Amtssitz ist die Villa Hammerschmidt in Bonn."),
    ("Was ist ein konstruktives Misstrauensvotum?", "Der Bundestag wählt einen neuen Kanzler und setzt so den alten ab", ["Der Bundesrat entlässt einen Minister",
     "Das Volk stimmt über den Kanzler ab", "Der Bundespräsident entlässt den Bundestag"], "So soll es immer eine handlungsfähige Regierung geben."),
    ("Was bedeutet Gewaltenteilung?", "Gesetzgebung, Regierung und Gerichte sind getrennt", ["Die Polizei teilt sich die Arbeit mit der Armee",
     "Die Länder teilen sich die Steuern", "Mann und Frau teilen sich die Hausarbeit"], "So kontrollieren sich die Gewalten gegenseitig."),
    ("Was ist Deutschland nach seinem Aufbau?", "Ein Bundesstaat mit 16 Ländern", ["Ein Zentralstaat ohne Länder", "Ein Staatenbund unabhängiger Staaten",
     "Eine Monarchie mit Fürstentümern"], "Bund und Länder teilen sich die Aufgaben."),
    ("Wer ist für die Schulen zuständig?", "Die Bundesländer", ["Der Bund", "Die Europäische Union", "Die Kirchen"],
     "Bildung ist Ländersache, deshalb gibt es unterschiedliche Schulsysteme."),
    ("Wer führt eine Gemeinde oder Stadt?", "Ein Bürgermeister oder eine Bürgermeisterin", ["Ein Ministerpräsident", "Der Bundespräsident", "Ein Landrat"],
     "Ein Landrat leitet die Verwaltung eines Landkreises."),
    ("Was macht der Bundespräsident mit Gesetzen?", "Er prüft und unterschreibt sie", ["Er schreibt alle Gesetze selbst", "Er lässt das Volk abstimmen",
     "Er schickt sie an die EU"], "Erst dann kann ein Gesetz verkündet werden."),
]
STAAT_TF = [
    "der Bundeskanzler wird vom [Bundestag|Volk direkt|Bundesrat|Bundespräsidenten allein] gewählt",
    "der Bundespräsident wird von der [Bundesversammlung|Bundesregierung|Bevölkerung direkt|Polizei] gewählt",
    "der Bundespräsident wird für [fünf|vier|sechs|zehn] Jahre gewählt",
    "der Bundesrat hat insgesamt [69|16|100|630] Stimmen",
    "der Bundestag tagt im [Reichstagsgebäude|Schloss Bellevue|Bundeskanzleramt|Rathaus] in Berlin",
    "die Polizei gehört zur [ausführenden Gewalt|gesetzgebenden Gewalt|rechtsprechenden Gewalt|Opposition]",
    "für die Schulen sind [die Bundesländer|der Bund|die Gemeinden allein|die Kirchen] zuständig",
    "Bundespräsident kann man ab [40|18|35|50] Jahren werden",
    ("Der Bundesrat vertritt die Interessen der Bundesländer.", "Der Bundesrat ist das Parlament der Städte und Gemeinden."),
    ("Der Bundeskanzler bestimmt die Richtlinien der Politik.", "Der Bundespräsident bestimmt die Richtlinien der Politik."),
    ("Gerichte sind in Deutschland unabhängig.", "Gerichte müssen in Deutschland tun, was die Regierung sagt."),
    ("Die Bundeswehr ist eine Aufgabe des Bundes.", "Jedes Bundesland hat seine eigene Armee."),
    ("Deutschland ist ein Bundesstaat aus 16 Ländern.", "Deutschland ist ein Zentralstaat ohne eigene Länder."),
]


def bundesrat_maker(R, lv):
    land, st = R.choice([("Bayern", 6), ("Nordrhein-Westfalen", 6), ("Baden-Württemberg", 6), ("Niedersachsen", 6), ("Hessen", 5), ("Berlin", 4),
                         ("Sachsen", 4), ("Rheinland-Pfalz", 4), ("Schleswig-Holstein", 4), ("Brandenburg", 4), ("Thüringen", 4), ("Sachsen-Anhalt", 4),
                         ("Hamburg", 3), ("Bremen", 3), ("Saarland", 3), ("Mecklenburg-Vorpommern", 3)])
    w = [str(x) for x in (3, 4, 5, 6) if x != st]
    return item("Wie viele Stimmen hat %s im Bundesrat?" % land, str(st), w,
                "%s hat %d Stimmen. Jedes Land hat je nach Einwohnerzahl 3 bis 6 Stimmen, zusammen 69." % (land, st))


# ================================================================ 4. Rechtsstaat und Sozialstaat
GERICHT = [
    ("Arbeitsgericht", "Streit mit dem Arbeitgeber, zum Beispiel über eine Kündigung"),
    ("Familiengericht", "Scheidung, Sorgerecht und Unterhalt"),
    ("Verwaltungsgericht", "Streit mit einer Behörde, zum Beispiel über einen Bescheid"),
    ("Sozialgericht", "Streit mit der Krankenkasse oder der Rentenversicherung"),
    ("Finanzgericht", "Streit mit dem Finanzamt über Steuern"),
    ("Amtsgericht", "kleinere Zivilstreitigkeiten, etwa mit dem Vermieter, und leichtere Straftaten"),
    ("Bundesverfassungsgericht", "Prüfung, ob Gesetze mit dem Grundgesetz übereinstimmen"),
]
VERS = [
    ("Krankenversicherung", "bezahlt Arztbesuche, Medikamente und Krankenhaus"),
    ("Rentenversicherung", "zahlt Geld im Alter"),
    ("Arbeitslosenversicherung", "zahlt Arbeitslosengeld, wenn man die Arbeit verliert"),
    ("Pflegeversicherung", "hilft, wenn man dauerhaft gepflegt werden muss"),
    ("Unfallversicherung", "hilft nach einem Unfall bei der Arbeit oder auf dem Arbeitsweg"),
]
G_RS = {
    "ein Merkmal des Rechtsstaats": ["unabhängige Gerichte", "jeder hat das Recht auf einen Anwalt", "niemand steht über dem Gesetz",
                                     "man ist unschuldig, bis ein Gericht das Gegenteil feststellt", "der Staat hält sich an die Gesetze"],
    "in einem Rechtsstaat nicht erlaubt": ["Selbstjustiz", "Strafe ohne Gerichtsurteil", "Folter bei der Vernehmung",
                                           "Verhaftung ohne gesetzliche Grundlage", "Urteile auf Befehl der Regierung"],
    "eine Leistung des Sozialstaats": ["Kindergeld", "Bürgergeld", "Arbeitslosengeld", "Wohngeld", "Elterngeld", "Rente"],
}
RS_QA = [
    ("Was bedeutet Rechtsstaat?", "Der Staat und alle Bürger müssen sich an die Gesetze halten", ["Der Staat darf alles tun", "Nur Bürger müssen Gesetze befolgen",
     "Die Polizei macht die Gesetze"], "Auch Regierung und Behörden sind an Recht und Gesetz gebunden."),
    ("Wer darf in Deutschland jemanden zu einer Strafe verurteilen?", "Nur ein Gericht", ["Die Polizei", "Der Bürgermeister", "Der Nachbar"],
     "Strafen spricht nur ein unabhängiges Gericht aus."),
    ("Was heißt Unschuldsvermutung?", "Man gilt als unschuldig, bis ein Gericht die Schuld feststellt", ["Die Polizei muss jeden freilassen",
     "Angeklagte müssen ihre Unschuld beweisen", "Wer schweigt, ist schuldig"], "Ein Beschuldigter muss nicht gegen sich selbst aussagen."),
    ("Was sind Schöffen?", "Ehrenamtliche Richter aus der Bevölkerung", ["Polizisten in Zivil", "Anwälte des Staates", "Gefängnisbeamte"],
     "Sie entscheiden zusammen mit Berufsrichtern."),
    ("Wohin geht man bei einem Streit mit dem Arbeitgeber?", "Zum Arbeitsgericht", ["Zum Familiengericht", "Zum Finanzgericht", "Zum Standesamt"],
     "Zuvor kann man Hilfe beim Betriebsrat oder der Gewerkschaft suchen."),
    ("Was ist Selbstjustiz?", "Jemand bestraft andere selbst, ohne Gericht", ["Ein Richter spricht ein Urteil", "Die Polizei nimmt einen Dieb fest",
     "Ein Anwalt verteidigt einen Angeklagten"], "Selbstjustiz ist in Deutschland verboten."),
    ("Wer kann helfen, wenn man sich keinen Anwalt leisten kann?", "Beratungshilfe und Prozesskostenhilfe vom Staat", ["Niemand, man muss selbst zahlen",
     "Nur die Polizei", "Nur der Arbeitgeber"], "Den Antrag stellt man beim Amtsgericht."),
    ("Welche Versicherung zahlt Geld im Alter?", "Die Rentenversicherung", ["Die Krankenversicherung", "Die Unfallversicherung", "Die Haftpflichtversicherung"],
     "Arbeitnehmer und Arbeitgeber zahlen Beiträge."),
    ("Wer bezahlt die Beiträge zur gesetzlichen Unfallversicherung?", "Der Arbeitgeber allein", ["Der Arbeitnehmer allein", "Beide je zur Hälfte",
     "Die Krankenkasse"], "Sie hilft bei Unfällen bei der Arbeit und auf dem Arbeitsweg."),
    ("Wer gründete im 19. Jahrhundert die ersten Sozialversicherungen in Deutschland?", "Otto von Bismarck", ["Konrad Adenauer", "Willy Brandt", "Helmut Kohl"],
     "Die Krankenversicherung begann 1883."),
    ("Was bedeutet Sozialstaat?", "Der Staat hilft Menschen in Not und sorgt für soziale Sicherheit", ["Jeder bekommt gleich viel Geld",
     "Der Staat besitzt alle Firmen", "Nur Reiche zahlen Steuern"], "Das steht in Artikel 20 des Grundgesetzes."),
    ("Wofür bezahlt man Steuern?", "Für staatliche Aufgaben wie Schulen, Straßen und Polizei", ["Für die Parteien", "Für die Kirchen allein",
     "Für private Firmen"], "Steuern sind Pflicht für alle, die Einkommen haben oder einkaufen."),
    ("Was ist die Mehrwertsteuer?", "Eine Steuer, die beim Einkaufen im Preis enthalten ist", ["Eine Steuer auf Hunde", "Eine Steuer nur für Firmen",
     "Eine Gebühr für den Personalausweis"], "Der normale Satz beträgt 19 Prozent."),
    ("Welche Steuer zahlen in Deutschland nur Mitglieder bestimmter Religionsgemeinschaften?", "Die Kirchensteuer", ["Die Lohnsteuer", "Die Hundesteuer",
     "Die Mehrwertsteuer"], "Sie wird zusammen mit der Lohnsteuer eingezogen."),
    ("Was ist das staatliche Gewaltmonopol?", "Nur der Staat darf Gewalt anwenden, etwa die Polizei", ["Jeder darf sich mit Waffen verteidigen",
     "Private Firmen dürfen Strafen verhängen", "Die Armee regiert das Land"], "Bürger dürfen sich nur in Notwehr wehren."),
]
BEGRIFF = [
    ("Staatsanwalt", "erhebt im Strafverfahren die Anklage"),
    ("Verteidiger", "Anwalt, der den Angeklagten vor Gericht vertritt"),
    ("Schöffe", "ehrenamtlicher Richter aus der Bevölkerung"),
    ("Widerspruch", "Einwand gegen einen Bescheid einer Behörde"),
    ("Bescheid", "schriftliche Entscheidung einer Behörde"),
    ("Notwehr", "Verteidigung gegen einen gegenwärtigen Angriff"),
    ("Berufung", "Prüfung eines Urteils durch ein höheres Gericht"),
    ("Bürgergeld", "Grundsicherung für Arbeitsuchende, die ihren Lebensunterhalt nicht selbst sichern können"),
    ("Kindergeld", "monatliches Geld vom Staat für Eltern mit Kindern"),
    ("Wohngeld", "Zuschuss zur Miete für Menschen mit geringem Einkommen"),
    ("Lohnsteuer", "Steuer, die der Arbeitgeber direkt vom Lohn abzieht"),
    ("Sozialabgaben", "Beiträge zu den Sozialversicherungen, die vom Lohn abgehen"),
]
G_ZAHL = {
    "ein Beitrag, den Arbeitnehmer und Arbeitgeber teilen": ["Beitrag zur Rentenversicherung", "Beitrag zur Arbeitslosenversicherung",
                                                              "Beitrag zur gesetzlichen Krankenversicherung", "Beitrag zur Pflegeversicherung"],
    "eine Steuer": ["Einkommensteuer", "Mehrwertsteuer", "Kirchensteuer", "Hundesteuer", "Grundsteuer", "Gewerbesteuer"],
    "eine Behörde": ["Finanzamt", "Ausländerbehörde", "Bürgeramt", "Jobcenter", "Standesamt", "Agentur für Arbeit"],
}
RS_TF = [
    "bei einem Streit mit dem Arbeitgeber ist das [Arbeitsgericht|Familiengericht|Finanzgericht|Sozialgericht] zuständig",
    "über eine Scheidung entscheidet das [Familiengericht|Arbeitsgericht|Verwaltungsgericht|Finanzgericht]",
    "bei einem Streit mit dem Finanzamt ist das [Finanzgericht|Sozialgericht|Familiengericht|Arbeitsgericht] zuständig",
    "die Beiträge zur Unfallversicherung zahlt [der Arbeitgeber allein|der Arbeitnehmer allein|der Staat allein|die Krankenkasse]",
    "die ersten Sozialversicherungen gründete [Otto von Bismarck|Konrad Adenauer|Willy Brandt|Ludwig Erhard]",
    "der normale Satz der Mehrwertsteuer beträgt [19|7|16|25] Prozent",
    "Strafen darf in Deutschland nur [ein Gericht|die Polizei|der Bürgermeister|die Familie] verhängen",
    ("Jeder Angeklagte hat das Recht auf einen Verteidiger.", "Angeklagte dürfen keinen Anwalt haben."),
    ("Auch die Polizei muss sich an die Gesetze halten.", "Die Polizei steht über dem Gesetz."),
    ("Folter ist in Deutschland verboten.", "Bei schweren Straftaten erlaubt die Polizei in Deutschland Folter."),
    ("Wer Einkommen hat, muss in der Regel Steuern zahlen.", "Steuern zahlen in Deutschland nur Beamte."),
    ("Die Krankenversicherung ist für fast alle Menschen in Deutschland Pflicht.", "In Deutschland braucht niemand eine Krankenversicherung."),
    ("Gegen einen Bescheid einer Behörde kann man Widerspruch einlegen.", "Gegen einen Bescheid einer Behörde kann man sich nicht wehren."),
]


def ins_case(R, lv):
    cases = [("Frau Yilmaz verliert ihre Arbeit.", "Arbeitslosenversicherung"), ("Herr Novak geht mit 67 Jahren in den Ruhestand.", "Rentenversicherung"),
             ("Ein Kind hat Fieber und geht zum Arzt.", "Krankenversicherung"), ("Eine alte Frau braucht jeden Tag Hilfe beim Waschen und Anziehen.", "Pflegeversicherung"),
             ("Ein Bauarbeiter fällt bei der Arbeit vom Gerüst.", "Unfallversicherung"), ("Herr Schulz hat auf dem Weg zur Arbeit einen Unfall.", "Unfallversicherung"),
             ("Frau Petrova muss ins Krankenhaus.", "Krankenversicherung"), ("Ein Mann wird nach 20 Jahren im Betrieb gekündigt.", "Arbeitslosenversicherung"),
             ("Ein Großvater ist dauerhaft pflegebedürftig.", "Pflegeversicherung"), ("Eine Lehrerin ist 66 und arbeitet nicht mehr.", "Rentenversicherung"),
             ("Eine Schülerin verletzt sich im Sportunterricht.", "Unfallversicherung"), ("Ein Rentner braucht neue Medikamente.", "Krankenversicherung")]
    s, a = R.choice(cases)
    w = [k for k, _ in VERS if k != a]
    R.shuffle(w)
    return item("%s Welche Sozialversicherung ist hier zuständig?" % s, a, w[:3], "%s: %s." % (a, dict(VERS)[a]))


def court_case(R, lv):
    cases = [("Eine Firma kündigt einer Mitarbeiterin ohne Grund.", "Arbeitsgericht"), ("Ein Ehepaar will sich scheiden lassen.", "Familiengericht"),
             ("Das Finanzamt verlangt zu viel Steuern.", "Finanzgericht"), ("Die Krankenkasse will eine Behandlung nicht bezahlen.", "Sozialgericht"),
             ("Die Stadt lehnt einen Bauantrag ab.", "Verwaltungsgericht"), ("Ein Vermieter behält die Kaution ohne Grund.", "Amtsgericht"),
             ("Eltern streiten nach der Trennung über das Sorgerecht.", "Familiengericht"), ("Die Rentenversicherung berechnet die Rente falsch.", "Sozialgericht"),
             ("Ein Arbeitgeber zahlt den Lohn nicht.", "Arbeitsgericht"), ("Die Ausländerbehörde lehnt einen Antrag ab.", "Verwaltungsgericht"),
             ("Ein Nachbar zahlt geliehenes Geld (800 Euro) nicht zurück.", "Amtsgericht")]
    s, a = R.choice(cases)
    w = [x for x in ("Arbeitsgericht", "Familiengericht", "Finanzgericht", "Sozialgericht", "Verwaltungsgericht", "Amtsgericht") if x != a]
    R.shuffle(w)
    return item("%s Welches Gericht ist zuständig?" % s, a, w[:3], "%s: %s." % (a, dict(GERICHT)[a]))


UNITS = [
    U("grundgesetz-und-grundrechte", 1, "Grundgesetz und Grundrechte: Einbürgerungstest", "Grundgesetz und Grundrechte",
      "Übungsfragen für den Einbürgerungstest zum Grundgesetz: Menschenwürde, Grundrechte, Meinungs- und Glaubensfreiheit, Artikel 20 und die freiheitliche demokratische Grundordnung.",
      "Die Würde des Menschen ist unantastbar", "Grundgesetz seit 1949, Grundrechte in Artikel 1 bis 19, Artikel 20 mit Demokratie, Rechtsstaat, Sozialstaat und Bundesstaat.",
      "Das Grundgesetz, die Grundrechte und die Grundsätze der Verfassung",
      ["Das <b>Grundgesetz</b> ist die Verfassung Deutschlands. Es gilt seit dem <b>23. Mai 1949</b> und beginnt mit dem Satz: „Die Würde des Menschen ist unantastbar.“",
       "Die <b>Grundrechte</b> stehen in den Artikeln 1 bis 19: zum Beispiel Gleichheit, Glaubensfreiheit, Meinungsfreiheit, Versammlungsfreiheit und Berufsfreiheit.",
       "<b>Artikel 20</b>: Deutschland ist ein demokratischer und sozialer Bundesstaat und ein Rechtsstaat. Diese Grundsätze und Artikel 1 dürfen nie geändert werden."],
      [("Darf man in Deutschland die Regierung öffentlich kritisieren?", ["Das ist von der Meinungsfreiheit (Artikel 5) gedeckt", "Verboten sind aber Beleidigung und Volksverhetzung"], "Ja")],
      ["Denken, die Meinungsfreiheit erlaube Beleidigungen oder Hetze.", "Das Grundgesetz mit der Wiedervereinigung (1990) verwechseln; es gilt seit 1949.",
       "Denken, das Grundgesetz könne mit einfacher Mehrheit geändert werden."],
      [("Wie viele Fragen hat der Einbürgerungstest?", "33 Fragen: 30 allgemeine Fragen und 3 Fragen zu dem Bundesland, in dem man wohnt. Man braucht mindestens 17 richtige Antworten."),
       ("Muss ich das ganze Grundgesetz auswendig lernen?", "Nein. Wichtig sind die Grundrechte, Artikel 1 und Artikel 20 und was sie im Alltag bedeuten.")],
      dict(qa=GG_QA, tf=GG_TF, topic="das Grundgesetz", w_roman=5, w_count=3),
      [C.pr(ART, "Was steht in %s des Grundgesetzes?", "In welchem Artikel des Grundgesetzes steht das: %s?", 22),
       C.pr(PRINZ, "Was bedeutet „%s“?", "Welcher Begriff passt dazu: %s?", 16)] + C.grp(G_GR, 14, 8) + C.grp(G_LIMIT, 12, 8)),
    U("wahlen-und-parteien", 2, "Wahlen und Parteien: Einbürgerungstest", "Wahlen und Parteien",
      "Übungsfragen für den Einbürgerungstest zu Wahlen in Deutschland: Wahlgrundsätze, Erst- und Zweitstimme, Fünf-Prozent-Hürde, Parteien, Koalition und politische Beteiligung.",
      "Allgemein, unmittelbar, frei, gleich, geheim", "Bundestagswahl ab 18 alle vier Jahre, Europawahl ab 16, zwei Stimmen, 5-Prozent-Hürde, Koalition, Opposition und Mitbestimmung.",
      "Wahlen, Parteien und politische Beteiligung in Deutschland",
      ["Die fünf <b>Wahlgrundsätze</b>: allgemein, unmittelbar, frei, gleich und geheim (Artikel 38 Grundgesetz).",
       "Bei der <b>Bundestagswahl</b> (ab 18, alle vier Jahre) hat man <b>zwei Stimmen</b>: die Erststimme für eine Person im Wahlkreis und die Zweitstimme für eine Partei.",
       "Eine Partei braucht mindestens <b>5 %</b> der Zweitstimmen oder drei Wahlkreise. Regierungsparteien bilden oft eine <b>Koalition</b>, die anderen sind die <b>Opposition</b>."],
      [("Eine Partei hat 4,2 % der Zweitstimmen und keinen Wahlkreis gewonnen. Kommt sie in den Bundestag?", ["Sie liegt unter 5 %", "Sie hat keine drei Wahlkreise gewonnen"], "Nein")],
      ["Erst- und Zweitstimme verwechseln: Mit der Zweitstimme wählt man eine Partei.", "Denken, es gebe eine Wahlpflicht.",
       "Denken, der Bundeskanzler werde vom Volk direkt gewählt; ihn wählt der Bundestag."],
      [("Dürfen eingebürgerte Deutsche wählen?", "Ja. Wer Deutscher ist, hat ab 18 Jahren das volle Wahlrecht, egal wo er geboren ist."),
       ("Was ist der Unterschied zwischen Bundestags- und Europawahl?", "Die Bundestagswahl ist alle vier Jahre ab 18, die Europawahl alle fünf Jahre und in Deutschland schon ab 16.")],
      dict(qa=WAHL_QA, tf=WAHL_TF, topic="Wahlen in Deutschland", w_roman=4, w_count=2),
      [C.pr(WAHL, "Was bedeutet der Wahlgrundsatz „%s“?", "Welcher Wahlgrundsatz bedeutet: %s?", 16),
       C.pr(WAHL2, "Was ist mit „%s“ gemeint?", "Wie nennt man das: %s?", 18), (6, C.limit(seats_maker, 110)), (12, hurdle_maker), (10, age_maker)]
      + C.grp(G_TEIL, 14, 8)),
    U("staatsorgane-und-foederalismus", 3, "Staatsorgane und Föderalismus: Einbürgerungstest", "Staatsorgane",
      "Übungsfragen für den Einbürgerungstest zu Bundestag, Bundesrat, Bundesregierung, Bundespräsident, Bundesverfassungsgericht, Gewaltenteilung und den Aufgaben von Bund, Ländern und Gemeinden.",
      "Bundestag wählt Kanzler, Bundesversammlung Präsident", "Wer wählt wen, Gewaltenteilung, 69 Stimmen im Bundesrat und die Aufgaben von Bund, Ländern und Gemeinden.",
      "Die Staatsorgane und der Föderalismus in Deutschland",
      ["Der <b>Bundestag</b> beschließt Gesetze und wählt den <b>Bundeskanzler</b>. Der Bundeskanzler bestimmt die Richtlinien der Politik.",
       "Der <b>Bundespräsident</b> ist Staatsoberhaupt. Ihn wählt die <b>Bundesversammlung</b> für fünf Jahre. Im <b>Bundesrat</b> (69 Stimmen) wirken die Länder mit.",
       "<b>Gewaltenteilung</b>: Parlamente machen Gesetze, Regierung und Verwaltung führen sie aus, Gerichte sprechen Recht. Schulen und Polizei sind Sache der <b>Länder</b>."],
      [("Wer schlägt den Bundeskanzler zur Wahl vor, und wer wählt ihn?", ["Der Bundespräsident macht den Vorschlag", "Der Bundestag stimmt ab"], "Vorschlag: Bundespräsident, Wahl: Bundestag")],
      ["Bundespräsident (Staatsoberhaupt) und Bundeskanzler (Regierungschef) verwechseln.", "Denken, der Bundesrat sei eine zweite Kammer für die Städte; er vertritt die Länder.",
       "Denken, die Polizei sei Sache des Bundes; meist ist sie Ländersache."],
      [("Wer leitet ein Bundesland?", "In den meisten Ländern ein Ministerpräsident oder eine Ministerpräsidentin. In Berlin, Hamburg und Bremen heißen die Ämter anders."),
       ("Warum gibt es den Bundesrat?", "Damit die Länder bei Gesetzen des Bundes mitwirken. Viele Gesetze brauchen seine Zustimmung.")],
      dict(qa=STAAT_QA, tf=STAAT_TF, topic="die Staatsorgane", w_roman=4, w_count=2),
      [(22, C.people(ORGAN, "Wie heißt dieses Staatsorgan oder Amt: %s?", "Was beschreibt den Begriff „%s“?")), (10, bundesrat_maker)]
      + C.grp(G_GEW, 16, 10) + C.grp(G_EBENE, 16, 10)),
    U("rechtsstaat-und-sozialstaat", 4, "Rechtsstaat und Sozialstaat: Einbürgerungstest", "Rechtsstaat und Sozialstaat",
      "Übungsfragen für den Einbürgerungstest zum Rechtsstaat, zu Gerichten, Rechten im Strafverfahren, Sozialversicherungen und Steuern in Deutschland.",
      "Nur Gerichte dürfen bestrafen", "Unabhängige Gerichte, Unschuldsvermutung, welches Gericht wofür, die fünf Sozialversicherungen und Steuern.",
      "Der Rechtsstaat und der Sozialstaat in Deutschland",
      ["Im <b>Rechtsstaat</b> sind alle an die Gesetze gebunden, auch Regierung und Polizei. Strafen verhängen nur unabhängige <b>Gerichte</b>; Selbstjustiz ist verboten.",
       "Für jeden Streit gibt es ein <b>Gericht</b>: Arbeitsgericht, Familiengericht, Verwaltungsgericht, Sozialgericht, Finanzgericht und Amtsgericht.",
       "Der <b>Sozialstaat</b> hat fünf Sozialversicherungen: Kranken-, Renten-, Arbeitslosen-, Pflege- und Unfallversicherung."],
      [("Die Stadt lehnt einen Antrag auf einen Kita-Platz ab. Wohin kann man klagen?", ["Gegner ist eine Behörde", "Streit mit Behörden gehört vor das Verwaltungsgericht"], "Zum Verwaltungsgericht")],
      ["Arbeitsgericht und Sozialgericht verwechseln.", "Denken, die Polizei dürfe selbst Strafen verhängen; das darf nur ein Gericht.",
       "Denken, die Unfallversicherung zahle der Arbeitnehmer; sie zahlt der Arbeitgeber."],
      [("Was mache ich, wenn ich mit einem Bescheid nicht einverstanden bin?", "Man kann innerhalb der Frist Widerspruch einlegen und danach vor Gericht klagen."),
       ("Muss ich Kirchensteuer zahlen?", "Nur wenn man Mitglied einer Religionsgemeinschaft ist, die Kirchensteuer erhebt.")],
      dict(qa=RS_QA, tf=RS_TF, topic="Rechtsstaat und Sozialstaat", w_roman=3, w_count=1),
      [C.pr(GERICHT, "Wofür ist das %s zuständig?", "Welches Gericht ist zuständig für: %s?", 14),
       C.pr(VERS, "Was leistet die %s?", "Welche Versicherung %s?", 14), (16, ins_case), (16, court_case), C.pr(BEGRIFF, "Was ist mit „%s“ gemeint?", "Wie nennt man das: %s?", 18)] + C.grp(G_RS, 16, 10) + C.grp(G_ZAHL, 14, 8)),
]
