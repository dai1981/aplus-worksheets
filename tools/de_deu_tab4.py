# -*- coding: utf-8 -*-
"""Deutsch: Tabellen für die Oberstufe (Klasse 11–13)."""

# Werk → Autor (nur gesicherte Zuordnungen)
AUTOR = [
    ("Nathan der Weise", "Gotthold Ephraim Lessing"), ("Emilia Galotti", "Gotthold Ephraim Lessing"), ("Minna von Barnhelm", "Gotthold Ephraim Lessing"),
    ("Die Räuber", "Friedrich Schiller"), ("Kabale und Liebe", "Friedrich Schiller"), ("Maria Stuart", "Friedrich Schiller"), ("Wilhelm Tell", "Friedrich Schiller"),
    ("Die Leiden des jungen Werthers", "Johann Wolfgang von Goethe"), ("Faust. Der Tragödie erster Teil", "Johann Wolfgang von Goethe"),
    ("Iphigenie auf Tauris", "Johann Wolfgang von Goethe"), ("Der Sandmann", "E. T. A. Hoffmann"), ("Aus dem Leben eines Taugenichts", "Joseph von Eichendorff"),
    ("Woyzeck", "Georg Büchner"), ("Dantons Tod", "Georg Büchner"), ("Deutschland. Ein Wintermärchen", "Heinrich Heine"),
    ("Effi Briest", "Theodor Fontane"), ("Der Schimmelreiter", "Theodor Storm"), ("Die Weber", "Gerhart Hauptmann"),
    ("Die Verwandlung", "Franz Kafka"), ("Der Prozess", "Franz Kafka"), ("Der Untertan", "Heinrich Mann"), ("Buddenbrooks", "Thomas Mann"),
    ("Berlin Alexanderplatz", "Alfred Döblin"), ("Fabian", "Erich Kästner"), ("Die Dreigroschenoper", "Bertolt Brecht"),
    ("Mutter Courage und ihre Kinder", "Bertolt Brecht"), ("Schachnovelle", "Stefan Zweig"), ("Draußen vor der Tür", "Wolfgang Borchert"),
    ("Die Physiker", "Friedrich Dürrenmatt"), ("Der Besuch der alten Dame", "Friedrich Dürrenmatt"), ("Homo faber", "Max Frisch"),
    ("Andorra", "Max Frisch"), ("Die Blechtrommel", "Günter Grass"), ("Der Vorleser", "Bernhard Schlink"), ("Todesfuge", "Paul Celan"),
    ("Die verlorene Ehre der Katharina Blum", "Heinrich Böll"), ("Tschick", "Wolfgang Herrndorf"), ("Der Hauptmann von Köpenick", "Carl Zuckmayer"),
]

# Gedicht → Epoche
GEDICHT = [
    ("Andreas Gryphius: Es ist alles eitel", "Barock"), ("Andreas Gryphius: Tränen des Vaterlandes", "Barock"),
    ("Johann Wolfgang von Goethe: Prometheus", "Sturm und Drang"), ("Johann Wolfgang von Goethe: Willkommen und Abschied", "Sturm und Drang"),
    ("Friedrich Schiller: Die Bürgschaft", "Weimarer Klassik"), ("Johann Wolfgang von Goethe: Das Göttliche", "Weimarer Klassik"),
    ("Joseph von Eichendorff: Mondnacht", "Romantik"), ("Novalis: Hymnen an die Nacht", "Romantik"), ("Clemens Brentano: Der Spinnerin Nachtlied", "Romantik"),
    ("Heinrich Heine: Die schlesischen Weber", "Vormärz"), ("Georg Herwegh: Das Lied vom Hasse", "Vormärz"),
    ("Theodor Fontane: Herr von Ribbeck auf Ribbeck im Havelland", "Realismus"), ("Theodor Storm: Die Stadt", "Realismus"),
    ("Jakob van Hoddis: Weltende", "Expressionismus"), ("Georg Heym: Der Gott der Stadt", "Expressionismus"), ("Gottfried Benn: Kleine Aster", "Expressionismus"),
    ("Erich Kästner: Sachliche Romanze", "Neue Sachlichkeit"), ("Kurt Tucholsky: Augen in der Großstadt", "Neue Sachlichkeit"),
    ("Bertolt Brecht: Gedanken über die Dauer des Exils", "Exilliteratur"), ("Günter Eich: Inventur", "Nachkriegsliteratur"),
    ("Paul Celan: Todesfuge", "Nachkriegsliteratur"), ("Rainer Maria Rilke: Der Panther", "Moderne um 1900"),
]

# Gedichtformen
GFORM = [
    ("Sonett", "14 Verse: zwei Quartette und zwei Terzette"), ("Ode", "feierliches, reimloses Gedicht in festen Strophen"),
    ("Hymne", "begeisterter Lobgesang, oft in freien Rhythmen"), ("Elegie", "Klagegedicht über Verlust und Trauer"),
    ("Ballade", "erzählendes Gedicht mit Handlung und oft wörtlicher Rede"), ("Volkslied", "schlichte Strophen, Kreuzreim, leicht zu singen"),
    ("Epigramm", "kurzes, zugespitztes Sinngedicht"), ("freie Rhythmen", "Verse ohne festes Metrum und ohne Reim"),
    ("Haiku", "japanische Form mit drei Versen (5, 7, 5 Silben)"), ("Dinggedicht", "beschreibt einen Gegenstand oder ein Tier so, dass sein Wesen sichtbar wird"),
    ("Lautgedicht", "spielt mit dem Klang von Lauten ohne Wortbedeutung"), ("Konkrete Poesie", "das Schriftbild selbst wird zur Aussage"),
]

# Erzähltheorie
ERZ_T = [
    ("auktoriales Erzählverhalten", "der Erzähler weiß mehr als die Figuren und kommentiert"), ("personales Erzählverhalten", "erzählt wird aus der Sicht einer Figur"),
    ("neutrales Erzählverhalten", "der Erzähler berichtet nur, was man von außen sehen und hören kann"),
    ("Nullfokalisierung", "der Erzähler weiß mehr als jede Figur"), ("interne Fokalisierung", "der Erzähler weiß so viel wie eine Figur"),
    ("externe Fokalisierung", "der Erzähler weiß weniger als die Figuren"), ("zeitdeckendes Erzählen", "Erzählzeit und erzählte Zeit sind etwa gleich lang"),
    ("zeitraffendes Erzählen", "die Erzählzeit ist kürzer als die erzählte Zeit"), ("zeitdehnendes Erzählen", "die Erzählzeit ist länger als die erzählte Zeit"),
    ("Rückblende (Analepse)", "ein früheres Geschehen wird nachgeholt"), ("Vorausdeutung (Prolepse)", "ein späteres Geschehen wird vorweggenommen"),
    ("Zeitsprung", "ein Zeitraum wird ganz ausgelassen"), ("Rahmenerzählung", "eine Erzählung umschließt eine oder mehrere Binnenerzählungen"),
    ("unzuverlässiges Erzählen", "der Erzähler gibt das Geschehen erkennbar falsch oder einseitig wieder"),
]
# Darstellungsform → Beispiel
DARST = [
    ("Sie fragte: „Kommst du morgen?“", "direkte Rede"), ("Sie fragte, ob er morgen komme.", "indirekte Rede"),
    ("Kam er morgen? Sie wusste es nicht.", "erlebte Rede"), ("Ich komme zu spät, ich weiß es, warum fährt der Bus nicht weiter.", "innerer Monolog"),
    ("Er ging durch die Stadt. Es regnete seit Stunden.", "Erzählerbericht"), ("Der Raum war hoch, die Wände waren weiß und kahl.", "Beschreibung"),
    ("Sie würde morgen fahren. Warum eigentlich nicht?", "erlebte Rede"), ("Er sagte, er habe keine Zeit.", "indirekte Rede"),
    ("„Ich habe keine Zeit“, sagte er.", "direkte Rede"), ("Wenn ich das schaffe, dann zeige ich es allen, dann sehen sie es endlich.", "innerer Monolog"),
    ("Drei Jahre vergingen, ohne dass sie sich schrieben.", "Erzählerbericht"), ("Das Haus hatte ein rotes Dach und grüne Fensterläden.", "Beschreibung"),
]
DARST_D = [("direkte Rede", "wörtliche Wiedergabe in Anführungszeichen"), ("indirekte Rede", "Wiedergabe im Konjunktiv I"),
           ("erlebte Rede", "Gedanken einer Figur in der 3. Person und im Präteritum"), ("innerer Monolog", "Gedanken einer Figur in der 1. Person und im Präsens"),
           ("Erzählerbericht", "der Erzähler schildert Handlungen und Ereignisse"), ("Beschreibung", "der Erzähler schildert Orte, Figuren oder Dinge genau")]

# Drama
DRAMA_W = [("Woyzeck", "offene Form"), ("Die Dreigroschenoper", "offene Form"), ("Mutter Courage und ihre Kinder", "offene Form"),
           ("Draußen vor der Tür", "offene Form"), ("Dantons Tod", "offene Form"),
           ("Emilia Galotti", "geschlossene Form"), ("Maria Stuart", "geschlossene Form"), ("Iphigenie auf Tauris", "geschlossene Form"),
           ("Kabale und Liebe", "geschlossene Form"), ("Nathan der Weise", "geschlossene Form"), ("Die Physiker", "geschlossene Form")]
DRAMA_FORM2 = {"der geschlossenen Form": ["Einheit von Ort, Zeit und Handlung", "wenige Figuren aus einem Stand", "fünf Akte mit klarem Spannungsbogen",
                                          "gehobene, einheitliche Sprache", "jede Szene treibt die Haupthandlung voran", "Ende mit Katastrophe oder Lösung"],
               "der offenen Form": ["viele Orte und lange Zeiträume", "viele Figuren aus verschiedenen Schichten", "lose Folge eigenständiger Szenen",
                                    "unterschiedliche Sprachebenen, auch Dialekt", "Nebenhandlungen stehen gleichwertig neben der Haupthandlung", "offenes Ende ohne Lösung"]}
DRAMA_B = [("Ständeklausel", "die Tragödie war adligen Figuren vorbehalten"), ("bürgerliches Trauerspiel", "Tragödie mit Figuren aus dem Bürgertum"),
           ("Katharsis", "Reinigung des Zuschauers durch Furcht und Mitleid"), ("Verfremdungseffekt", "Brechts Mittel, damit der Zuschauer kritisch Abstand hält"),
           ("Botenbericht", "eine Figur erzählt, was hinter der Bühne geschah"), ("Mauerschau (Teichoskopie)", "eine Figur beschreibt, was sie gleichzeitig außerhalb der Bühne sieht"),
           ("Beiseitesprechen", "eine Figur spricht zum Publikum, die anderen hören es nicht"), ("Stichomythie", "schneller Wechsel von Versen zwischen zwei Figuren"),
           ("Exposition", "Einführung in Figuren, Ort, Zeit und Konflikt"), ("retardierendes Moment", "Verzögerung vor der Katastrophe"),
           ("Peripetie", "der Wendepunkt der Handlung"), ("Groteske", "Verbindung von Komischem und Grauenhaftem, typisch für Dürrenmatt")]

# Argumentation
TOULMIN = [("These (Behauptung)", "die Aussage, die bewiesen werden soll"), ("Argument (Begründung)", "der Grund, der die These stützt"),
           ("Beleg (Beispiel)", "Fakt, Zahl oder Beispiel, das das Argument veranschaulicht"), ("Schlussregel", "die allgemeine Annahme, die Argument und These verbindet"),
           ("Einschränkung", "eine Bedingung, unter der die These gilt"), ("Gegenargument", "ein Grund, der gegen die These spricht"),
           ("Entkräftung", "die Widerlegung eines Gegenarguments")]
ARG_STR = [("Zwar … aber …", "Gegenargument nennen und entkräften"), ("Erstens … zweitens … schließlich …", "Argumente ordnen und steigern"),
           ("Folglich", "eine Schlussfolgerung ziehen"), ("Beispielsweise", "ein Argument mit einem Beispiel belegen"),
           ("Demgegenüber", "einen Gegensatz einleiten"), ("Abschließend lässt sich festhalten", "das Fazit einleiten"),
           ("Kritiker wenden ein", "eine Gegenposition wiedergeben"), ("Entscheidend ist jedoch", "das stärkste Argument hervorheben")]

# Sprache
SPRACHE_D = [
    ("Sapir-Whorf-Hypothese", "die Sprache beeinflusst, wie Menschen denken und die Welt wahrnehmen"),
    ("Wilhelm von Humboldt", "jede Sprache enthält eine eigene Weltansicht"),
    ("Ludwig Wittgenstein", "Die Grenzen meiner Sprache bedeuten die Grenzen meiner Welt."),
    ("Ferdinand de Saussure", "das sprachliche Zeichen besteht aus Ausdruck (Signifikant) und Inhalt (Signifikat)"),
    ("Framing", "die Wortwahl rahmt ein Thema und lenkt die Deutung"),
    ("Arbitrarität", "die Verbindung von Lautbild und Bedeutung ist willkürlich"),
    ("Konvention", "die Bedeutung eines Zeichens beruht auf Übereinkunft"),
    ("Denotation", "die sachliche Grundbedeutung eines Wortes"), ("Konnotation", "die mitschwingende, wertende Nebenbedeutung eines Wortes"),
    ("Euphemismus", "beschönigende Bezeichnung für etwas Unangenehmes"), ("Dysphemismus", "abwertende Bezeichnung für etwas Neutrales"),
    ("Neologismus", "neu gebildetes Wort"), ("Anglizismus", "Wort aus dem Englischen"),
]
EUPH = [("Kollateralschaden", "Tötung von Zivilisten im Krieg"), ("Freisetzung von Mitarbeitern", "Entlassung von Mitarbeitern"),
        ("Minuswachstum", "Rückgang der Wirtschaft"), ("Preisanpassung", "Preiserhöhung"), ("entschlafen", "sterben"),
        ("Seniorenresidenz", "Altenheim"), ("Raumpflegerin", "Putzfrau"), ("vollschlank", "dick"),
        ("Entsorgungspark", "Mülldeponie"), ("Nullrunde", "keine Lohnerhöhung"), ("Personalabbau", "Entlassungen"),
        ("bildungsfern", "mit wenig Schulbildung")]
SPRACH_ENTW = [("Anglizismus", "Meeting, Homeoffice, downloaden"), ("Neologismus", "Smartphone-Zombie, Wutbürger"),
               ("Bedeutungsverengung", "Hochzeit (früher jedes hohe Fest, heute nur die Heirat)"),
               ("Bedeutungserweiterung", "Maus (heute auch ein Gerät am Computer)"),
               ("Bedeutungsverschlechterung", "Weib (früher neutral, heute abwertend)"),
               ("Bedeutungsverbesserung", "Marschall (früher Pferdeknecht, heute hoher Offizier)"),
               ("Kurzwort", "Kita, Abi, Uni"), ("Lehnübersetzung", "Wolkenkratzer aus skyscraper")]

# Gesprächsanalyse
GESPR = [("Sprecherwechsel", "der Übergang des Rederechts von einer Person zur anderen"), ("symmetrische Kommunikation", "die Gesprächspartner sind gleichberechtigt"),
         ("komplementäre Kommunikation", "ein Gesprächspartner ist über- und der andere untergeordnet"),
         ("aktives Zuhören", "nachfragen, zusammenfassen und Verständnis zeigen"), ("Ich-Botschaft", "eigene Gefühle aussprechen statt Vorwürfe machen"),
         ("Du-Botschaft", "dem anderen einen Vorwurf machen"), ("Metakommunikation", "über die Kommunikation selbst sprechen"),
         ("Unterbrechung", "einem anderen ins Wort fallen"), ("Gesprächsstrategie", "planvolles Vorgehen, um ein Ziel im Gespräch zu erreichen"),
         ("paraverbale Signale", "Tonfall, Lautstärke und Sprechtempo"), ("nonverbale Signale", "Mimik, Gestik und Körperhaltung")]
GESPR_BSP = [("„Lass mich doch mal ausreden!“", "Metakommunikation"), ("„Wir sollten nicht so laut werden, sonst kommen wir nicht weiter.“", "Metakommunikation"),
             ("„Ich bin enttäuscht, weil du nicht angerufen hast.“", "Ich-Botschaft"), ("„Du bist immer so unzuverlässig!“", "Du-Botschaft"),
             ("„Habe ich dich richtig verstanden, dass du mehr Zeit brauchst?“", "aktives Zuhören"),
             ("Eine Lehrerin erteilt einem Schüler Anweisungen.", "komplementäre Kommunikation"), ("Zwei Freundinnen planen gemeinsam einen Ausflug.", "symmetrische Kommunikation"),
             ("Ein Chef gibt seiner Angestellten Aufgaben.", "komplementäre Kommunikation"), ("„Ich fühle mich übergangen, wenn ich nicht gefragt werde.“", "Ich-Botschaft"),
             ("„Du hörst mir nie zu!“", "Du-Botschaft"), ("„Wenn ich dich richtig verstehe, ärgert dich vor allem der Termin?“", "aktives Zuhören"),
             ("Zwei Kollegen tauschen gleichberechtigt Ideen aus.", "symmetrische Kommunikation")]

# Abitur
AFB = [("nennen", "Anforderungsbereich I"), ("wiedergeben", "Anforderungsbereich I"), ("beschreiben", "Anforderungsbereich I"),
       ("zusammenfassen", "Anforderungsbereich I"),
       ("analysieren", "Anforderungsbereich II"), ("erläutern", "Anforderungsbereich II"), ("einordnen", "Anforderungsbereich II"),
       ("vergleichen", "Anforderungsbereich II"), ("charakterisieren", "Anforderungsbereich II"), ("erklären", "Anforderungsbereich II"),
       ("beurteilen", "Anforderungsbereich III"), ("bewerten", "Anforderungsbereich III"), ("erörtern", "Anforderungsbereich III"),
       ("Stellung nehmen", "Anforderungsbereich III"), ("interpretieren", "Anforderungsbereich III"), ("gestalten", "Anforderungsbereich III")]
AUFG = [("Interpretation", "einen literarischen Text deuten und die Deutung am Text belegen"),
        ("Gedichtvergleich", "zwei Gedichte unter einem Aspekt untersuchen und vergleichen"),
        ("Sachtextanalyse", "Aufbau, Argumentation und sprachliche Mittel eines Sachtextes untersuchen"),
        ("textgebundene Erörterung", "die Position eines Textes prüfen und selbst Stellung nehmen"),
        ("freie Erörterung", "ein Thema ohne Textvorlage diskutieren"), ("gestaltende Interpretation", "einen Text weiterschreiben oder umschreiben und so deuten"),
        ("materialgestütztes Schreiben", "mit Hilfe mehrerer Materialien einen eigenen Text verfassen"),
        ("Essay", "einen Gedanken frei, persönlich und reflektiert entwickeln"), ("Rezension", "ein Buch, einen Film oder ein Stück vorstellen und bewerten")]
EINL = [("Einleitung einer Interpretation", "Autor, Titel, Textsorte, Erscheinungsjahr und Thema"), ("Hauptteil einer Interpretation", "Analyse von Inhalt, Form und Sprache mit Textbelegen"),
        ("Schluss einer Interpretation", "Ergebnis zusammenfassen und die Deutungshypothese prüfen"), ("Deutungshypothese", "eine erste Vermutung zur Aussage des Textes"),
        ("Überleitung", "verbindet zwei Abschnitte eines Aufsatzes"), ("Textbeleg", "Zitat mit Zeilenangabe, das eine Aussage stützt"),
        ("Fazit einer Erörterung", "eigene, begründete Position nach Abwägung der Argumente"), ("Aspekt eines Vergleichs", "der Gesichtspunkt, unter dem man zwei Texte vergleicht")]
