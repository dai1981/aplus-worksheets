# -*- coding: utf-8 -*-
"""Staatsbürgerschaftstest Österreich, Teil 1: Demokratie und Rechtsstaat (drv.py at-cit demokratie-und-rechtsstaat)."""
import drv
import de_cit_c as C
from sci_common import item


def U(*a, **k):
    return drv.U("at-cit", *a, **k)


NAMES = ["Anna", "Lukas", "Elif", "Jonas", "Marija", "David", "Sophie", "Ahmet", "Lena", "Tobias", "Nadia", "Florian"]

# ================================================================ 1. Verfassung und Grundprinzipien
PRINZ = [
    ("das demokratische Prinzip", "das Recht geht vom Volk aus"),
    ("das republikanische Prinzip", "das Staatsoberhaupt ist ein gewählter Bundespräsident und kein Monarch"),
    ("das bundesstaatliche Prinzip", "Österreich besteht aus neun selbstständigen Bundesländern"),
    ("das rechtsstaatliche Prinzip", "der Staat darf nur auf Grund von Gesetzen handeln"),
    ("das gewaltenteilende Prinzip", "Gesetzgebung, Verwaltung und Gerichtsbarkeit sind getrennt"),
    ("das liberale Prinzip", "die Grund- und Freiheitsrechte schützen den Einzelnen vor dem Staat"),
]
BEGR1 = [
    ("das Bundes-Verfassungsgesetz", "die wichtigste Verfassung Österreichs aus dem Jahr 1920"),
    ("das Staatsgrundgesetz von 1867", "ein altes Verfassungsgesetz mit vielen Grundrechten, das bis heute gilt"),
    ("die Europäische Menschenrechtskonvention", "ein internationaler Vertrag über Menschenrechte, der in Österreich im Verfassungsrang steht"),
    ("die Gesamtänderung der Verfassung", "eine Änderung eines Grundprinzips, über die das Volk abstimmen muss"),
    ("die Zweidrittelmehrheit", "die Mehrheit, die der Nationalrat für Verfassungsgesetze braucht"),
    ("die Gewaltenteilung", "die Aufteilung der staatlichen Macht auf Gesetzgebung, Verwaltung und Gerichte"),
    ("die Grundrechte", "Rechte, die jedem Menschen vom Staat garantiert werden"),
    ("die Volksanwaltschaft", "eine Stelle, an die man sich bei Missständen in der Verwaltung kostenlos wenden kann"),
    ("der Rechnungshof", "eine Behörde, die prüft, ob der Staat das Steuergeld sparsam und richtig verwendet"),
    ("der Föderalismus", "die Aufteilung der Aufgaben zwischen Bund und Ländern"),
]
G_GEW = {
    "ein Teil der Gesetzgebung": ["der Nationalrat", "der Bundesrat", "die Landtage"],
    "ein Teil der Verwaltung (Vollziehung)": ["die Bundesregierung", "die Bezirkshauptmannschaft", "die Landesregierung", "die Bundesministerien", "der Bürgermeister als Behörde"],
    "ein Teil der Gerichtsbarkeit": ["der Verfassungsgerichtshof", "der Oberste Gerichtshof", "der Verwaltungsgerichtshof", "ein Landesgericht", "ein Bezirksgericht"],
}
G_GR = {
    "ein Grundrecht in Österreich": ["die Meinungsfreiheit", "die Religionsfreiheit", "die Versammlungsfreiheit", "die Gleichheit vor dem Gesetz",
                                     "das Recht auf Eigentum", "das Briefgeheimnis", "die Freiheit der Berufswahl", "das Recht auf ein faires Verfahren"],
    "etwas, das in Österreich verboten ist": ["die Todesstrafe", "Folter", "Zwangsarbeit", "Kinderarbeit", "Verhetzung", "nationalsozialistische Wiederbetätigung"],
}
VF_QA = [
    ("In welchem Jahr wurde das Bundes-Verfassungsgesetz beschlossen?", "1920", ["1918", "1945", "1955"], "Es wurde am 1. Oktober 1920 beschlossen."),
    ("Wer gilt als wichtigster Verfasser des Bundes-Verfassungsgesetzes?", "Hans Kelsen", ["Karl Renner", "Bruno Kreisky", "Leopold Figl"],
     "Der Jurist Hans Kelsen prägte die Verfassung von 1920."),
    ("Was ist Österreich laut Verfassung?", "Eine demokratische Republik und ein Bundesstaat", ["Eine Monarchie", "Ein Einheitsstaat ohne Länder", "Ein Kaiserreich"],
     "Artikel 1 B-VG: Österreich ist eine demokratische Republik. Ihr Recht geht vom Volk aus."),
    ("Von wem geht das Recht in Österreich aus?", "Vom Volk", ["Vom Bundespräsidenten", "Von der Kirche", "Vom Bundeskanzler"], "So steht es in Artikel 1 des B-VG."),
    ("Was braucht man im Nationalrat, um ein Verfassungsgesetz zu beschließen?", "Eine Zweidrittelmehrheit bei Anwesenheit der Hälfte der Abgeordneten",
     ["Die Zustimmung des Bundespräsidenten allein", "Eine einfache Mehrheit von einer Stimme", "Eine Unterschrift aller Landeshauptleute"],
     "Verfassungsgesetze brauchen eine breite Mehrheit."),
    ("Wann muss das Volk über eine Verfassungsänderung abstimmen?", "Bei einer Gesamtänderung der Verfassung", ["Bei jedem neuen Gesetz",
     "Nie, das entscheidet nur der Bundespräsident", "Nur bei Änderungen der Landesverfassung"], "So war es 1994 beim EU-Beitritt."),
    ("Welche Grundrechte gelten in Österreich im Verfassungsrang?", "Unter anderem die der Europäischen Menschenrechtskonvention",
     ["Nur die Rechte aus Landesgesetzen", "Nur die Rechte der Staatsbürger aus 1955", "Keine, Grundrechte sind nur Empfehlungen"],
     "Die EMRK hat in Österreich seit 1964 Verfassungsrang."),
    ("Was macht die Volksanwaltschaft?", "Sie prüft Beschwerden über die Verwaltung", ["Sie verurteilt Straftäter", "Sie beschließt Gesetze", "Sie wählt den Bundespräsidenten"],
     "Sie besteht aus drei Volksanwältinnen oder Volksanwälten."),
    ("Was prüft der Rechnungshof?", "Ob öffentliches Geld sparsam und richtig verwendet wird", ["Ob Schüler ihre Hausaufgaben machen", "Ob Wahlen gewonnen werden",
     "Ob Firmen Werbung machen"], "Der Rechnungshof ist ein Organ des Nationalrats."),
    ("Ist die Todesstrafe in Österreich erlaubt?", "Nein, sie ist abgeschafft und verboten", ["Ja, bei schweren Verbrechen", "Ja, nur im Krieg",
     "Ja, wenn der Bundespräsident zustimmt"], "Seit 1968 auch im Ausnahmeverfahren abgeschafft; sie ist verfassungsrechtlich verboten."),
]
VF_TF = [
    "das Bundes-Verfassungsgesetz wurde im Jahr [1920|1918|1945|1955] beschlossen",
    "die Verfassung von 1920 wurde vor allem von [Hans Kelsen|Karl Renner|Leopold Figl|Bruno Kreisky] ausgearbeitet",
    "Österreich besteht aus [neun|sieben|zehn|zwölf] Bundesländern",
    "für ein Verfassungsgesetz braucht der Nationalrat eine [Zweidrittelmehrheit|einfache Mehrheit|Mehrheit von einer Stimme|Mehrheit der Bürgermeister]",
    "eine Gesamtänderung der Verfassung braucht eine [Volksabstimmung|Volksbefragung|Unterschrift des Papstes|Zustimmung des Rechnungshofs]",
    ("Österreich ist eine demokratische Republik.", "Österreich ist eine Monarchie mit einem Kaiser."),
    ("Die staatliche Macht ist auf Gesetzgebung, Verwaltung und Gerichte aufgeteilt.", "Der Bundeskanzler ist gleichzeitig oberster Richter."),
    ("Die Todesstrafe ist in Österreich verboten.", "In Österreich gibt es noch die Todesstrafe."),
    ("Alle Menschen sind vor dem Gesetz gleich.", "Männer haben vor dem Gesetz mehr Rechte als Frauen."),
    ("Die Volksanwaltschaft hilft bei Problemen mit Behörden.", "Die Volksanwaltschaft ist ein Strafgericht."),
]

# ================================================================ 2. Parlament und Wahlen
PARL = [
    ("der Nationalrat", "die Kammer des Parlaments, die direkt vom Volk gewählt wird"),
    ("der Bundesrat", "die Länderkammer des Parlaments, deren Mitglieder von den Landtagen entsandt werden"),
    ("die Bundesversammlung", "Nationalrat und Bundesrat gemeinsam, zum Beispiel bei der Angelobung des Bundespräsidenten"),
    ("der Klub", "die Gruppe der Abgeordneten einer Partei im Nationalrat"),
    ("die Vier-Prozent-Hürde", "die Grenze, die eine Partei bundesweit erreichen muss, um in den Nationalrat zu kommen"),
    ("die Vorzugsstimme", "eine Stimme für eine bestimmte Person auf der Liste einer Partei"),
    ("die Briefwahl", "die Stimmabgabe mit einer Wahlkarte per Post"),
    ("die Wahlkarte", "ein Dokument, mit dem man außerhalb des eigenen Wahlsprengels oder per Brief wählen kann"),
    ("das Volksbegehren", "ein Antrag von Bürgerinnen und Bürgern, über den der Nationalrat ab 100.000 Unterschriften beraten muss"),
    ("die Volksabstimmung", "eine Abstimmung, deren Ergebnis verbindlich ist"),
    ("die Volksbefragung", "eine Befragung des Volkes zu einer Frage, deren Ergebnis nicht verbindlich ist"),
    ("die Koalition", "eine Zusammenarbeit von Parteien, um gemeinsam eine Regierung zu bilden"),
    ("die Opposition", "die Parteien im Parlament, die nicht in der Regierung sind"),
    ("die Immunität", "der Schutz von Abgeordneten vor Verfolgung wegen ihrer Abstimmungen und Äußerungen im Parlament"),
]
WAHL = [
    ("allgemein", "alle Staatsbürgerinnen und Staatsbürger ab 16 Jahren dürfen wählen"),
    ("gleich", "jede Stimme zählt gleich viel"),
    ("unmittelbar", "die Wähler wählen die Abgeordneten direkt, ohne Wahlmänner"),
    ("geheim", "niemand darf erfahren, wen jemand gewählt hat"),
    ("persönlich", "man muss selbst wählen und darf niemand anderen für sich wählen lassen"),
    ("frei", "niemand darf zu einer bestimmten Wahlentscheidung gezwungen werden"),
]
G_WAHL = {
    "eine Wahl in Österreich": ["die Nationalratswahl", "die Bundespräsidentenwahl", "die Landtagswahl", "die Gemeinderatswahl", "die Wahl zum Europäischen Parlament"],
    "ein Instrument der direkten Demokratie": ["das Volksbegehren", "die Volksabstimmung", "die Volksbefragung"],
}
PW_QA = [
    ("Ab welchem Alter darf man in Österreich wählen?", "Ab 16 Jahren", ["Ab 14 Jahren", "Ab 18 Jahren", "Ab 21 Jahren"], "Österreich senkte das Wahlalter 2007 als erstes EU-Land auf 16."),
    ("Wie viele Abgeordnete hat der Nationalrat?", "183", ["100", "120", "250"], "Die 183 Abgeordneten werden für fünf Jahre gewählt."),
    ("Für wie viele Jahre wird der Nationalrat gewählt?", "Für fünf Jahre", ["Für vier Jahre", "Für sechs Jahre", "Für drei Jahre"], "Die Gesetzgebungsperiode dauert seit 2007 fünf Jahre."),
    ("Wie viel Prozent der Stimmen braucht eine Partei bundesweit für den Nationalrat?", "Mindestens 4 %", ["Mindestens 1 %", "Mindestens 10 %", "Mindestens 50 %"],
     "Alternativ reicht ein Grundmandat in einem Regionalwahlkreis."),
    ("Wer entsendet die Mitglieder des Bundesrates?", "Die Landtage", ["Der Bundespräsident", "Die Gemeinden", "Der Bundeskanzler"],
     "Wie viele Mitglieder ein Land entsendet, hängt von seiner Einwohnerzahl ab."),
    ("Wo tagt das österreichische Parlament?", "Im Parlamentsgebäude an der Ringstraße in Wien", ["In der Hofburg in Innsbruck", "Im Schloss Schönbrunn",
     "Im Rathaus von Graz"], "Das Parlamentsgebäude wurde 2023 nach einer Sanierung wieder eröffnet."),
    ("Ab wie vielen Unterschriften muss der Nationalrat ein Volksbegehren behandeln?", "Ab 100.000 Unterschriften", ["Ab 1.000 Unterschriften",
     "Ab 10.000 Unterschriften", "Ab 1 Million Unterschriften"], "Das Ergebnis ist aber nicht verbindlich."),
    ("Worüber gab es 2013 eine Volksbefragung?", "Über die Wehrpflicht", ["Über den EU-Beitritt", "Über das Atomkraftwerk Zwentendorf", "Über die Neutralität"],
     "Die Mehrheit stimmte für die Beibehaltung der Wehrpflicht."),
    ("Worüber stimmte das Volk 1994 ab?", "Über den Beitritt zur Europäischen Union", ["Über die Abschaffung der Monarchie", "Über die Wehrpflicht",
     "Über eine neue Hymne"], "Rund zwei Drittel stimmten mit Ja."),
    ("Wer darf bei der Nationalratswahl wählen?", "Österreichische Staatsbürgerinnen und Staatsbürger ab 16", ["Alle Menschen, die in Österreich wohnen",
     "Nur Männer", "Nur Personen mit Matura"], "Bei Gemeinderatswahlen dürfen auch EU-Bürger wählen."),
]
PW_TF = [
    "der Nationalrat hat [183|120|100|250] Abgeordnete",
    "man darf in Österreich ab [16|14|18|21] Jahren wählen",
    "der Nationalrat wird für [fünf|vier|sechs|drei] Jahre gewählt",
    "die Mitglieder des Bundesrates werden von [den Landtagen|dem Bundespräsidenten|den Gemeinden|dem Volk direkt] entsandt",
    "ein Volksbegehren muss im Nationalrat ab [100.000|10.000|1.000|1.000.000] Unterschriften behandelt werden",
    "eine Partei braucht bundesweit mindestens [4|1|10|50] Prozent der Stimmen für den Nationalrat",
    ("Die Wahl ist geheim.", "Man muss in Österreich öffentlich sagen, wen man gewählt hat."),
    ("Bei Gemeinderatswahlen dürfen auch EU-Bürger wählen.", "Bei der Nationalratswahl dürfen alle Menschen wählen, die in Österreich wohnen."),
    ("Das Parlament besteht aus Nationalrat und Bundesrat.", "Das Parlament besteht aus Nationalrat und Verfassungsgerichtshof."),
    ("Das Ergebnis einer Volksabstimmung ist verbindlich.", "Das Ergebnis einer Volksbefragung muss immer umgesetzt werden."),
]


def age_maker(R, lv):
    n = R.choice(NAMES)
    a = R.randint(13, 45)
    k = R.choice(["w", "nr", "bp"])
    if k == "w":
        ok = a >= 16
        q = "%s ist österreichische Staatsbürgerin oder Staatsbürger und %d Jahre alt. Darf %s bei der Nationalratswahl wählen?" % (n, a, n)
        e = "Wählen darf man ab 16 Jahren."
    elif k == "nr":
        ok = a >= 18
        q = "%s ist österreichische Staatsbürgerin oder Staatsbürger und %d Jahre alt. Darf %s für den Nationalrat kandidieren?" % (n, a, n)
        e = "Gewählt werden kann man in den Nationalrat ab 18 Jahren."
    else:
        ok = a >= 35
        q = "%s ist österreichische Staatsbürgerin oder Staatsbürger und %d Jahre alt. Darf %s für das Amt des Bundespräsidenten kandidieren?" % (n, a, n)
        e = "Bundespräsidentin oder Bundespräsident kann man ab 35 Jahren werden."
    a1, a2 = ("Ja", "Nein") if ok else ("Nein", "Ja")
    return item(q, a1, [a2, "Nur mit Zustimmung der Eltern", "Nur wenn %s in Wien wohnt" % n], e)


def year_maker(R, lv):
    k = R.choice(["nr", "bp"])
    if k == "nr":
        y = R.randint(2030, 2060)
        q = "Ein Nationalrat wurde im Herbst %d regulär gewählt und bleibt die volle Zeit. Wann ist die nächste reguläre Nationalratswahl?" % (y - 5)
        e = "Die Gesetzgebungsperiode dauert fünf Jahre: %d + 5 = %d." % (y - 5, y)
        w = [y - 1, y + 1, y - 2]
    else:
        y = R.randint(2030, 2070)
        q = "Eine Bundespräsidentin wurde %d gewählt. In welchem Jahr endet ihre reguläre Amtszeit?" % (y - 6)
        e = "Die Amtszeit dauert sechs Jahre: %d + 6 = %d." % (y - 6, y)
        w = [y - 2, y - 1, y + 2]
    return item(q, str(y), [str(x) for x in w], e)


# ================================================================ 3. Bundespräsident, Regierung und Gerichte
AMT = [
    ("der Bundespräsident", "das Staatsoberhaupt, direkt vom Volk für sechs Jahre gewählt"),
    ("der Bundeskanzler", "der Chef der Bundesregierung"),
    ("der Vizekanzler", "der Stellvertreter des Bundeskanzlers"),
    ("die Bundesminister", "die Mitglieder der Bundesregierung, die je ein Ministerium leiten"),
    ("der Landeshauptmann", "der Chef einer Landesregierung"),
    ("der Bürgermeister", "der Chef einer Gemeinde"),
    ("der Präsident des Nationalrates", "die Person, die die Sitzungen des Nationalrates leitet"),
    ("der Bezirkshauptmann", "der Leiter einer Bezirkshauptmannschaft"),
]
GER = [
    ("der Verfassungsgerichtshof", "prüft, ob Gesetze der Verfassung entsprechen und ob Grundrechte verletzt wurden"),
    ("der Verwaltungsgerichtshof", "ist das höchste Gericht in Fragen der Verwaltung, zum Beispiel bei Bescheiden"),
    ("der Oberste Gerichtshof", "ist die höchste Instanz in Zivil- und Strafsachen"),
    ("das Bezirksgericht", "entscheidet zum Beispiel über kleinere Streitigkeiten und Verlassenschaften"),
    ("das Landesverwaltungsgericht", "entscheidet über Beschwerden gegen Bescheide von Landes- und Gemeindebehörden"),
]
G_BP = {
    "eine Aufgabe des Bundespräsidenten": ["den Bundeskanzler ernennen", "Österreich nach außen vertreten", "Bundesgesetze beurkunden",
                                           "den Oberbefehl über das Bundesheer haben", "Staatsverträge abschließen", "die Bundesregierung angeloben"],
    "eine Aufgabe des Nationalrates": ["Bundesgesetze beschließen", "das Budget beschließen", "die Regierung kontrollieren", "Untersuchungsausschüsse einsetzen",
                                       "der Regierung das Misstrauen aussprechen"],
}
BR_QA = [
    ("Wer ist das Staatsoberhaupt Österreichs?", "Der Bundespräsident oder die Bundespräsidentin", ["Der Bundeskanzler", "Der Präsident des Nationalrates",
     "Der Bürgermeister von Wien"], "Das Staatsoberhaupt wird direkt vom Volk gewählt."),
    ("Für wie viele Jahre wird der Bundespräsident gewählt?", "Für sechs Jahre", ["Für vier Jahre", "Für fünf Jahre", "Auf Lebenszeit"],
     "Eine einmalige Wiederwahl ist möglich."),
    ("Wie oft hintereinander darf eine Person Bundespräsident werden?", "Höchstens zweimal hintereinander", ["Beliebig oft", "Nur einmal im Leben",
     "Dreimal hintereinander"], "Danach muss eine andere Person gewählt werden."),
    ("Wo ist der Amtssitz des Bundespräsidenten?", "In der Hofburg in Wien", ["Im Schloss Belvedere", "Im Parlament", "Im Bundeskanzleramt in Graz"],
     "Die Präsidentschaftskanzlei ist im Leopoldinischen Trakt der Hofburg."),
    ("Wer ernennt den Bundeskanzler?", "Der Bundespräsident", ["Der Nationalrat durch Wahl", "Das Volk direkt", "Der Verfassungsgerichtshof"],
     "Die Regierung braucht aber das Vertrauen des Nationalrates."),
    ("Was kann der Nationalrat tun, wenn er der Regierung nicht mehr vertraut?", "Ihr das Misstrauen aussprechen", ["Den Bundespräsidenten verhaften",
     "Die Verfassung abschaffen", "Die Landtage auflösen"], "Dann muss der Bundespräsident die Regierung entheben."),
    ("Wer hat den Oberbefehl über das Bundesheer?", "Der Bundespräsident", ["Der Bürgermeister von Wien", "Der Präsident des Obersten Gerichtshofes",
     "Der Rechnungshof"], "Die Verfügung über das Heer hat der Verteidigungsminister."),
    ("Welches Gericht prüft, ob ein Gesetz der Verfassung entspricht?", "Der Verfassungsgerichtshof", ["Das Bezirksgericht", "Der Oberste Gerichtshof",
     "Der Rechnungshof"], "Er kann verfassungswidrige Gesetze aufheben."),
    ("Wo haben die drei Höchstgerichte ihren Sitz?", "In Wien", ["In Graz", "In Salzburg", "In Linz"], "Verfassungsgerichtshof, Verwaltungsgerichtshof und Oberster Gerichtshof."),
    ("Wer leitet eine Gemeinde?", "Der Bürgermeister oder die Bürgermeisterin", ["Der Landeshauptmann", "Der Bundespräsident", "Der Pfarrer"],
     "Österreich hat rund 2.100 Gemeinden."),
]
BR_TF = [
    "der Bundespräsident wird für [sechs|vier|fünf|acht] Jahre gewählt",
    "der Amtssitz des Bundespräsidenten ist die [Hofburg|Albertina|Burg Hochosterwitz|Festung Hohensalzburg]",
    "den Bundeskanzler ernennt [der Bundespräsident|das Volk|der Bundesrat|der Oberste Gerichtshof]",
    "ob Gesetze verfassungsgemäß sind, prüft [der Verfassungsgerichtshof|das Bezirksgericht|der Rechnungshof|die Volksanwaltschaft]",
    "die höchste Instanz in Zivil- und Strafsachen ist [der Oberste Gerichtshof|der Verwaltungsgerichtshof|das Bezirksgericht|der Bundesrat]",
    "die Landesregierung wird von [dem Landeshauptmann|dem Bundespräsidenten|dem Bezirkshauptmann|dem Bürgermeister] geleitet",
    ("Der Bundespräsident wird direkt vom Volk gewählt.", "Der Bundespräsident wird vom Bundeskanzler ernannt."),
    ("Die Bundesregierung braucht das Vertrauen des Nationalrates.", "Die Bundesregierung muss vom Verfassungsgerichtshof gewählt werden."),
    ("Richterinnen und Richter sind unabhängig.", "Der Bundeskanzler darf Richtern sagen, wie sie entscheiden sollen."),
    ("Gegen einen Bescheid einer Behörde kann man Beschwerde erheben.", "Gegen einen Bescheid einer Behörde darf man sich nie wehren."),
]
SC_AMT = [
    ("Sie wollen einen neuen Reisepass beantragen.", "Bei der Bezirkshauptmannschaft oder dem Magistrat"),
    ("Sie sind umgezogen und müssen sich anmelden.", "Beim Meldeamt der Gemeinde"),
    ("Sie wollen wissen, ob Sie die Staatsbürgerschaft bekommen können.", "Bei der Staatsbürgerschaftsbehörde des Landes"),
    ("Ein Nachbar wurde bestohlen.", "Bei der Polizei"),
    ("Sie haben ein Problem mit einer Behörde und niemand hilft Ihnen.", "Bei der Volksanwaltschaft"),
    ("Sie wollen Ihre Arbeitnehmerveranlagung machen.", "Beim Finanzamt (FinanzOnline)"),
    ("Sie sind arbeitslos geworden.", "Beim Arbeitsmarktservice (AMS)"),
    ("Sie wollen heiraten.", "Beim Standesamt"),
]
SC_AMT_O = [x[1] for x in SC_AMT]

# ================================================================ 4. Grundrechte, Neutralität und Staatssymbole
SYM = [
    ("die Bundesflagge", "rot-weiß-rot"),
    ("das Bundeswappen", "ein Adler mit Mauerkrone, Sichel, Hammer und gesprengten Ketten"),
    ("die Bundeshymne", "„Land der Berge, Land am Strome“"),
    ("der Nationalfeiertag", "der 26. Oktober"),
    ("die Hauptstadt", "Wien"),
    ("die Amtssprache", "Deutsch"),
    ("die Währung", "der Euro"),
]
NEU_QA = [
    ("Woran erinnert der Nationalfeiertag am 26. Oktober?", "An das Neutralitätsgesetz vom 26. Oktober 1955", ["An die Gründung der Republik 1918",
     "An das Ende des Zweiten Weltkriegs", "An den EU-Beitritt"], "Am 26. Oktober 1955 beschloss der Nationalrat die immerwährende Neutralität."),
    ("Was bedeutet die immerwährende Neutralität?", "Österreich tritt keinem Militärbündnis bei und erlaubt keine fremden Militärstützpunkte",
     ["Österreich hat keine Armee", "Österreich darf keine Verträge schließen", "Österreich ist kein Mitglied der UNO"],
     "Österreich ist trotzdem Mitglied der UNO und der EU."),
    ("Welche Farben hat die österreichische Flagge?", "Rot-Weiß-Rot", ["Schwarz-Rot-Gold", "Rot-Weiß", "Grün-Weiß-Rot"], "Rot oben und unten, Weiß in der Mitte."),
    ("Welche Werkzeuge hält der Adler im Bundeswappen?", "Sichel und Hammer", ["Schwert und Schild", "Zepter und Reichsapfel", "Pinsel und Feder"],
     "Sie stehen für die Bauern und Arbeiter, die Mauerkrone für das Bürgertum."),
    ("Wofür stehen die gesprengten Ketten im Bundeswappen?", "Für die Befreiung Österreichs 1945", ["Für die Monarchie", "Für den EU-Beitritt",
     "Für die Habsburger"], "Sie wurden 1945 ins Wappen aufgenommen."),
    ("Wie beginnt die österreichische Bundeshymne?", "„Land der Berge, Land am Strome“", ["„Einigkeit und Recht und Freiheit“", "„Gott erhalte Franz den Kaiser“",
     "„Freude schöner Götterfunken“"], "Der Text stammt von Paula von Preradović."),
    ("Was wurde 2012 an der Bundeshymne geändert?", "Die Töchter wurden in den Text aufgenommen", ["Die Melodie wurde neu komponiert",
     "Die Hymne wurde abgeschafft", "Sie wird nun auf Englisch gesungen"], "Seither heißt es „Heimat großer Töchter und Söhne“."),
    ("Seit wann ist Österreich Mitglied der Vereinten Nationen?", "Seit 1955", ["Seit 1945", "Seit 1995", "Seit 1920"], "Der Beitritt war am 14. Dezember 1955."),
    ("Wie lange dauert der Grundwehrdienst im Bundesheer?", "Sechs Monate", ["Zwei Monate", "Zwei Jahre", "Zwölf Monate"],
     "Statt des Grundwehrdienstes kann man neun Monate Zivildienst leisten."),
    ("Welche Notrufnummer hat die Rettung in Österreich?", "144", ["122", "133", "140"], "122 ist die Feuerwehr, 133 die Polizei, 112 der Euro-Notruf."),
]
NEU_TF = [
    "der Nationalfeiertag ist am [26. Oktober|12. November|1. Mai|8. Dezember]",
    "das Neutralitätsgesetz wurde im Jahr [1955|1945|1918|1995] beschlossen",
    "die Bundesflagge ist [rot-weiß-rot|schwarz-rot-gold|rot-weiß|grün-weiß-rot]",
    "der Adler im Bundeswappen trägt eine [Mauerkrone|Kaiserkrone|Papstkrone|Blumenkrone]",
    "der Text der Bundeshymne stammt von [Paula von Preradović|Maria Theresia|Bertha von Suttner|Ingeborg Bachmann]",
    "Österreich ist Mitglied der UNO seit [1955|1945|1995|1920]",
    "die Notrufnummer der Feuerwehr ist [122|133|144|140]",
    "die Notrufnummer der Polizei ist [133|122|144|112]",
    ("Österreich ist ein neutraler Staat.", "Österreich ist Mitglied der NATO."),
    ("Männer müssen Grundwehrdienst oder Zivildienst leisten.", "In Österreich gibt es keinen Wehrdienst."),
    ("Seit 2012 nennt die Bundeshymne auch die Töchter.", "Die Bundeshymne nennt nur die Söhne."),
]
G_NOT = [("Es brennt in Ihrer Küche.", "122"), ("Jemand bricht in Ihre Wohnung ein.", "133"), ("Ein Kind hat sich schwer verletzt.", "144"),
         ("Bei einer Wanderung ist jemand im Gebirge abgestürzt.", "140"), ("Sie sind im Ausland in der EU und brauchen Hilfe.", "112"),
         ("Bei einem Autounfall ist jemand bewusstlos.", "144"), ("Ein Baum ist bei einem Sturm auf ein Haus gestürzt.", "122"),
         ("Sie sehen einen Mann, der Autos beschädigt.", "133")]


WER = [
    ("ein Bundesgesetz beschließen", "der Nationalrat"), ("das Budget des Bundes beschließen", "der Nationalrat"),
    ("einen Untersuchungsausschuss einsetzen", "der Nationalrat"), ("der Bundesregierung das Misstrauen aussprechen", "der Nationalrat"),
    ("ein Gesetz des Nationalrates wegen Länderinteressen beeinspruchen", "der Bundesrat"),
    ("den Bundeskanzler ernennen", "der Bundespräsident"), ("Österreich gegenüber anderen Staaten vertreten", "der Bundespräsident"),
    ("die Bundesregierung angeloben", "der Bundespräsident"), ("das Zustandekommen eines Bundesgesetzes beurkunden", "der Bundespräsident"),
    ("ein verfassungswidriges Gesetz aufheben", "der Verfassungsgerichtshof"), ("über eine Grundrechtsbeschwerde gegen ein Verwaltungsgericht entscheiden", "der Verfassungsgerichtshof"),
    ("ein Landesgesetz beschließen", "der Landtag"), ("die Mitglieder des Bundesrates entsenden", "der Landtag"), ("den Landeshauptmann wählen", "der Landtag"),
    ("den Gemeindehaushalt beschließen", "der Gemeinderat"), ("über den Bau eines Gemeindekindergartens entscheiden", "der Gemeinderat"),
    ("Verordnungen zur Durchführung von Bundesgesetzen erlassen", "die Bundesregierung"), ("einen Gesetzesentwurf in den Nationalrat einbringen", "die Bundesregierung"),
    ("prüfen, ob ein Ministerium Steuergeld sparsam ausgibt", "der Rechnungshof"), ("eine Beschwerde über eine säumige Behörde prüfen", "die Volksanwaltschaft"),
]
WER_O = sorted({x[1] for x in WER})


def wer_maker(R, lv):
    t, a = R.choice(WER)
    w = [x for x in WER_O if x != a]
    R.shuffle(w)
    cap = lambda x: x[:1].upper() + x[1:]
    return item("Wer ist dafür zuständig: %s?" % t, cap(a), [cap(x) for x in w[:3]], "Zuständig ist %s." % a)


FT = [("Neujahr", 1, 1), ("Heilige Drei Könige", 1, 6), ("Staatsfeiertag", 5, 1), ("Mariä Himmelfahrt", 8, 15), ("Nationalfeiertag", 10, 26),
      ("Allerheiligen", 11, 1), ("Mariä Empfängnis", 12, 8), ("Christtag", 12, 25), ("Stefanitag", 12, 26)]
MON = ["Jänner", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]
WT = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]


def ft_maker(R, lv):
    import datetime as dt
    n, m, d = R.choice(FT)
    if R.random() < 0.45:
        w = ["%d. %s" % (x[2], MON[x[1] - 1]) for x in FT if x[0] != n]
        R.shuffle(w)
        return item("An welchem Tag ist der gesetzliche Feiertag „%s“?" % n, "%d. %s" % (d, MON[m - 1]), w[:3], "%s ist am %d. %s." % (n, d, MON[m - 1]))
    y = R.randint(2027, 2060)
    wd = dt.date(y, m, d).weekday()
    w = [WT[(wd + k) % 7] for k in (1, 2, 5)]
    return item("Auf welchen Wochentag fällt der %s (%d. %s) im Jahr %d?" % (n, d, MON[m - 1], y), WT[wd], w,
                "Der %d. %s %d ist ein %s." % (d, MON[m - 1], y, WT[wd]))


G_SYM = {
    "ein Staatssymbol Österreichs": ["die rot-weiß-rote Flagge", "das Bundeswappen mit dem Adler", "die Bundeshymne", "das Staatssiegel"],
    "ein gesetzlicher Feiertag in Österreich": ["der Nationalfeiertag", "der Staatsfeiertag am 1. Mai", "Allerheiligen", "Mariä Empfängnis", "der Stefanitag"],
    "eine Mitgliedschaft Österreichs": ["die Vereinten Nationen", "die Europäische Union", "der Europarat", "die OSZE"],
}


KAND = ["Berger", "Huber", "Gruber", "Wagner", "Pichler", "Steiner", "Moser", "Mayer", "Hofer", "Leitner", "Bauer", "Fuchs"]


def _split(R, n, lo=3):
    while True:
        cut = sorted(R.sample(range(lo, 100 - lo), n - 1))
        v = [b - a for a, b in zip([0] + cut, cut + [100])]
        if min(v) >= lo and len(set(v)) == n:
            return v


def stich_maker(R, lv):
    n = R.randint(3, 6)
    v = _split(R, n)
    if R.random() < 0.3:
        v[0] = R.randint(51, 64)
        rest = _split(R, n - 1, 2) if n > 2 else [100]
        tot = 100 - v[0]
        v[1:] = [max(1, x * tot // 100) for x in rest]
        v[-1] += 100 - sum(v)
        if len(set(v)) < n or min(v) < 1:
            return None
    names = R.sample(KAND, n)
    rows = sorted(zip(v, names), reverse=True)
    txt = ", ".join("%s %d %%" % (b, a) for a, b in sorted(zip(v, names), key=lambda x: x[1]))
    q = "Ergebnis des ersten Wahlgangs einer Bundespräsidentenwahl: %s. Was passiert?" % txt
    if rows[0][0] > 50:
        a = "%s ist gewählt" % rows[0][1]
        w = ["Stichwahl zwischen %s und %s" % (rows[0][1], rows[1][1]), "%s ist gewählt" % rows[1][1], "Die Wahl wird ohne Stichwahl wiederholt"]
        e = "%s hat mehr als die Hälfte der gültigen Stimmen und ist damit gewählt." % rows[0][1]
    else:
        a = "Stichwahl zwischen %s und %s" % (rows[0][1], rows[1][1])
        w = ["%s ist gewählt" % rows[0][1], "Stichwahl zwischen %s und %s" % (rows[0][1], rows[2][1]), "Stichwahl zwischen %s und %s" % (rows[1][1], rows[2][1])]
        e = "Niemand hat mehr als 50 %%. In die Stichwahl kommen die zwei mit den meisten Stimmen: %s und %s." % (rows[0][1], rows[1][1])
    return item(q, a, w, e)


PART = ["Partei A", "Partei B", "Partei C", "Partei D", "Partei E", "Partei F", "Partei G"]


def hurdle_maker(R, lv):
    n = R.randint(5, 7)
    v = _split(R, n, 1)
    names = PART[:n]
    inn = [p for p, x in zip(names, v) if x >= 4]
    out = [p for p, x in zip(names, v) if x < 4]
    if not out or len(inn) < 2:
        return None
    txt = ", ".join("%s %d %%" % (p, x) for p, x in zip(names, v))
    k = R.random() < 0.5
    q = "Ergebnis einer Nationalratswahl: %s. Keine Partei hat ein Grundmandat. Welche Partei kommt %s in den Nationalrat?" % (txt, "NICHT" if k else "")
    if k:
        a = R.choice(out)
        w = R.sample(inn, min(3, len(inn)))
    else:
        a = R.choice(inn)
        w = out + [x for x in inn if x != a]
        w = w[:3]
    if len(w) < 3:
        return None
    return item(q.replace("kommt  in", "kommt in"), a, w, "Nur Parteien mit mindestens 4 %% der Stimmen kommen in den Nationalrat: %s." % ", ".join(inn))


UNITS = [
    U("verfassung-und-grundprinzipien", 1, "Verfassung und Grundprinzipien: Staatsbürgerschaftstest", "Verfassung und Grundprinzipien",
      "Übungsfragen zur Staatsbürgerschaftsprüfung über das Bundes-Verfassungsgesetz 1920, die Grundprinzipien, die Gewaltenteilung und die Grundrechte.",
      "B-VG 1920: Recht geht vom Volk aus", "Demokratie, Republik, Bundesstaat, Rechtsstaat, Gewaltenteilung, Grundrechte, Rechnungshof und Volksanwaltschaft.",
      "Die österreichische Bundesverfassung und ihre Grundprinzipien",
      ["Die Verfassung ist das <b>Bundes-Verfassungsgesetz</b> (B-VG) von <b>1920</b>, ausgearbeitet von Hans Kelsen. Artikel 1: Das Recht geht vom <b>Volk</b> aus.",
       "Grundprinzipien: <b>demokratisch</b>, <b>republikanisch</b>, <b>bundesstaatlich</b>, <b>rechtsstaatlich</b>, <b>gewaltenteilend</b> und <b>liberal</b>.",
       "Die <b>Grundrechte</b> stehen im Staatsgrundgesetz 1867 und in der Europäischen Menschenrechtskonvention (Verfassungsrang)."],
      [("Wer beschließt Verfassungsgesetze?", ["Der Nationalrat", "mit Zweidrittelmehrheit"], "Der Nationalrat mit Zweidrittelmehrheit")],
      ["Die Verfassung von 1920 mit dem Staatsvertrag 1955 verwechseln.", "Denken, dass der Bundeskanzler auch Richter ist.",
       "Volksabstimmung (verbindlich) und Volksbefragung (nicht verbindlich) verwechseln."],
      [("Wie läuft die Staatsbürgerschaftsprüfung ab?", "Es ist ein schriftlicher Test mit Fragen zur Demokratie, zur Geschichte Österreichs und zum Bundesland. Die Behörde stellt Lernunterlagen bereit."),
       ("Warum gibt es Grundrechte?", "Sie schützen jeden Menschen vor Eingriffen des Staates, zum Beispiel die Meinungs- und Religionsfreiheit.")],
      dict(qa=VF_QA, tf=VF_TF, topic="die Verfassung", w_roman=2, w_count=1),
      [C.pr(PRINZ, "Was bedeutet %s?", "Welches Grundprinzip bedeutet: %s?", 16), C.pr(BEGR1, "Was ist %s?", "Wie nennt man das: %s?", 18),
       (16, age_maker)] + C.grp(G_GEW, 16, 10) + C.grp(G_GR, 14, 8)),
    U("parlament-und-wahlen", 2, "Parlament und Wahlen: Staatsbürgerschaftstest", "Parlament und Wahlen",
      "Übungsfragen zur Staatsbürgerschaftsprüfung über Nationalrat und Bundesrat, Wahlrecht ab 16, Wahlgrundsätze, Volksbegehren, Volksabstimmung und Volksbefragung.",
      "183 Abgeordnete, wählen ab 16", "Nationalrat und Bundesrat, Wahlgrundsätze, Vier-Prozent-Hürde, Briefwahl und die Instrumente der direkten Demokratie.",
      "Das österreichische Parlament, die Wahlen und die direkte Demokratie",
      ["Das Parlament besteht aus dem <b>Nationalrat</b> (183 Abgeordnete, gewählt für 5 Jahre) und dem <b>Bundesrat</b> (Länderkammer).",
       "Wählen darf man ab <b>16 Jahren</b>. Die Wahl ist allgemein, gleich, unmittelbar, geheim, persönlich und frei. Eine Partei braucht <b>4 %</b>.",
       "Direkte Demokratie: <b>Volksbegehren</b> (ab 100.000 Unterschriften im Nationalrat), <b>Volksabstimmung</b> (verbindlich), <b>Volksbefragung</b> (nicht verbindlich)."],
      [("Der Nationalrat wurde 2029 gewählt. Wann ist die nächste reguläre Wahl?", ["Die Periode dauert fünf Jahre", "2029 + 5"], "2034")],
      ["Nationalrat (vom Volk gewählt) und Bundesrat (von den Landtagen entsandt) verwechseln.", "Das Wahlalter 18 mit dem Wahlalter 16 verwechseln.",
       "Denken, dass ein Volksbegehren sofort Gesetz wird."],
      [("Kann ich mit einer Wahlkarte wählen, wenn ich am Wahltag verreist bin?", "Ja. Die Wahlkarte beantragen Sie bei Ihrer Gemeinde und wählen per Brief oder in einem anderen Wahllokal."),
       ("Was ist das Grundmandat?", "Wer in einem Regionalwahlkreis genug Stimmen für ein Mandat bekommt, zieht auch unter 4 % in den Nationalrat ein.")],
      dict(qa=PW_QA, tf=PW_TF, topic="Parlament und Wahlen", w_roman=2, w_count=1),
      [C.pr(PARL, "Was ist %s?", "Wie nennt man das: %s?", 20), C.pr(WAHL, "Was bedeutet der Wahlgrundsatz „%s“?", "Welcher Wahlgrundsatz bedeutet: %s?", 14),
       (14, year_maker), (16, age_maker), (5, hurdle_maker)] + C.grp(G_WAHL, 12, 6)),
    U("bundespraesident-regierung-und-gerichte", 3, "Bundespräsident, Regierung und Gerichte: Staatsbürgerschaftstest", "Bundespräsident und Regierung",
      "Übungsfragen zur Staatsbürgerschaftsprüfung über Bundespräsident, Bundesregierung, Landesregierungen, Gemeinden, die Höchstgerichte und die Behörden.",
      "Bundespräsident: 6 Jahre, Hofburg", "Staatsoberhaupt, Bundeskanzler und Minister, Landeshauptmann, Bürgermeister, VfGH, VwGH, OGH und wohin man sich wendet.",
      "Die Vollziehung und die Gerichtsbarkeit in Österreich",
      ["Das Staatsoberhaupt ist der <b>Bundespräsident</b>: direkt gewählt für <b>6 Jahre</b>, Amtssitz in der <b>Hofburg</b>. Er ernennt den Bundeskanzler.",
       "Die <b>Bundesregierung</b> (Bundeskanzler, Vizekanzler, Minister) braucht das Vertrauen des Nationalrates. Jedes Land hat einen <b>Landeshauptmann</b>.",
       "Höchstgerichte in Wien: <b>Verfassungsgerichtshof</b>, <b>Verwaltungsgerichtshof</b> und <b>Oberster Gerichtshof</b>."],
      [("Wer prüft, ob ein Gesetz gegen die Verfassung verstößt?", ["Es geht um die Verfassung", "Zuständig ist der Verfassungsgerichtshof"], "Der Verfassungsgerichtshof")],
      ["Bundespräsident (Staatsoberhaupt) und Bundeskanzler (Regierungschef) verwechseln.", "Die drei Höchstgerichte verwechseln.",
       "Denken, dass der Bundespräsident nur vier Jahre im Amt ist."],
      [("Wer leitet die Regierung eines Bundeslandes?", "Der Landeshauptmann oder die Landeshauptfrau; in Wien ist es der Bürgermeister."),
       ("Was ist ein Bescheid?", "Eine schriftliche Entscheidung einer Behörde. Dagegen kann man Beschwerde an ein Verwaltungsgericht erheben.")],
      dict(qa=BR_QA, tf=BR_TF, topic="die Staatsorgane", w_roman=2, w_count=2),
      [C.pr(AMT, "Wer ist %s?", "Wie nennt man dieses Amt: %s?", 16), C.pr(GER, "Was macht %s?", "Welches Gericht %s?", 12),
       (16, C.scen(SC_AMT, SC_AMT_O, "%s Wohin wenden Sie sich?", "Zuständig: %s.")), (14, year_maker), (30, wer_maker), (3, stich_maker)] + C.grp(G_BP, 16, 10)),
    U("grundrechte-neutralitaet-und-staatssymbole", 4, "Neutralität und Staatssymbole: Staatsbürgerschaftstest", "Neutralität und Staatssymbole",
      "Übungsfragen zur Staatsbürgerschaftsprüfung über die immerwährende Neutralität, den Nationalfeiertag, Flagge, Wappen und Bundeshymne, Bundesheer und Notrufe.",
      "Neutral seit 26. Oktober 1955", "Neutralität, Nationalfeiertag, Rot-Weiß-Rot, Bundeswappen, Bundeshymne, UNO und EU, Grundwehrdienst und Notrufnummern.",
      "Neutralität, Staatssymbole und Pflichten im Alltag",
      ["Am <b>26. Oktober 1955</b> beschloss der Nationalrat die <b>immerwährende Neutralität</b>. Daran erinnert der Nationalfeiertag.",
       "Die Flagge ist <b>rot-weiß-rot</b>. Das Wappen zeigt einen <b>Adler</b> mit Mauerkrone, Sichel, Hammer und gesprengten Ketten.",
       "Die Bundeshymne beginnt mit „<b>Land der Berge, Land am Strome</b>“. Notrufe: <b>122</b> Feuerwehr, <b>133</b> Polizei, <b>144</b> Rettung."],
      [("In Ihrer Küche brennt es. Welche Nummer wählen Sie?", ["Feuer: Feuerwehr", "Feuerwehr = 122"], "122")],
      ["Den Nationalfeiertag (26. Oktober) mit dem Tag der Republik 1918 (12. November) verwechseln.", "Die Notrufnummern 122, 133 und 144 vertauschen.",
       "Denken, dass Österreich wegen der Neutralität keine Armee hat."],
      [("Ist Österreich trotz Neutralität in der EU?", "Ja. Österreich ist seit 1995 Mitglied der EU und seit 1955 der UNO, aber keinem Militärbündnis beigetreten."),
       ("Muss ich die Bundeshymne auswendig können?", "Für die Prüfung ist es gut, ihren Anfang und ihre Geschichte zu kennen.")],
      dict(qa=NEU_QA, tf=NEU_TF, topic="Neutralität und Staatssymbole", w_roman=2, w_count=1),
      [C.pr(SYM, "Was ist in Österreich %s?", "Wofür steht: %s?", 14), (16, C.scen(G_NOT, ["122", "133", "144", "140", "112"], "%s Welche Nummer wählen Sie?", "Richtig ist %s.")),
       (30, ft_maker)] + C.grp(G_SYM, 14, 8)),
]
