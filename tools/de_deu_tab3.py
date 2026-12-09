# -*- coding: utf-8 -*-
"""Deutsch Klasse 9–13: Epochen, Kommunikation, Sprache, Rhetorik."""

EP_ZEIT = [("Barock", "etwa 1600–1720"), ("Aufklärung", "etwa 1720–1800"), ("Sturm und Drang", "etwa 1765–1785"), ("Weimarer Klassik", "etwa 1786–1805"),
           ("Romantik", "etwa 1795–1840"), ("Vormärz", "etwa 1830–1848"), ("Realismus", "etwa 1848–1890"), ("Naturalismus", "etwa 1880–1900"),
           ("Expressionismus", "etwa 1910–1925"), ("Neue Sachlichkeit", "etwa 1920–1933"), ("Exilliteratur", "1933–1945"), ("Nachkriegsliteratur", "etwa 1945–1960")]
EP_WERK = [("Andreas Gryphius: Es ist alles eitel", "Barock"), ("Grimmelshausen: Der abenteuerliche Simplicissimus", "Barock"),
           ("Lessing: Nathan der Weise", "Aufklärung"), ("Lessing: Emilia Galotti", "Aufklärung"), ("Lessing: Minna von Barnhelm", "Aufklärung"),
           ("Kant: Beantwortung der Frage: Was ist Aufklärung?", "Aufklärung"),
           ("Goethe: Die Leiden des jungen Werthers", "Sturm und Drang"), ("Goethe: Prometheus", "Sturm und Drang"), ("Schiller: Die Räuber", "Sturm und Drang"),
           ("Schiller: Kabale und Liebe", "Sturm und Drang"),
           ("Goethe: Iphigenie auf Tauris", "Weimarer Klassik"), ("Schiller: Wilhelm Tell", "Weimarer Klassik"), ("Schiller: Maria Stuart", "Weimarer Klassik"),
           ("Schiller: Die Bürgschaft", "Weimarer Klassik"),
           ("Novalis: Heinrich von Ofterdingen", "Romantik"), ("Eichendorff: Aus dem Leben eines Taugenichts", "Romantik"), ("Eichendorff: Mondnacht", "Romantik"),
           ("E. T. A. Hoffmann: Der Sandmann", "Romantik"), ("Brüder Grimm: Kinder- und Hausmärchen", "Romantik"),
           ("Büchner: Woyzeck", "Vormärz"), ("Büchner: Der Hessische Landbote", "Vormärz"), ("Heine: Deutschland. Ein Wintermärchen", "Vormärz"),
           ("Fontane: Effi Briest", "Realismus"), ("Storm: Der Schimmelreiter", "Realismus"), ("Keller: Kleider machen Leute", "Realismus"),
           ("Hauptmann: Die Weber", "Naturalismus"), ("Hauptmann: Bahnwärter Thiel", "Naturalismus"),
           ("Jakob van Hoddis: Weltende", "Expressionismus"), ("Georg Heym: Der Gott der Stadt", "Expressionismus"), ("Georg Trakl: Grodek", "Expressionismus"),
           ("Kästner: Fabian", "Neue Sachlichkeit"), ("Döblin: Berlin Alexanderplatz", "Neue Sachlichkeit"), ("Irmgard Keun: Das kunstseidene Mädchen", "Neue Sachlichkeit"),
           ("Anna Seghers: Das siebte Kreuz", "Exilliteratur"), ("Klaus Mann: Mephisto", "Exilliteratur"), ("Brecht: Leben des Galilei", "Exilliteratur"),
           ("Borchert: Draußen vor der Tür", "Nachkriegsliteratur"), ("Borchert: Das Brot", "Nachkriegsliteratur"), ("Günter Eich: Inventur", "Nachkriegsliteratur"),
           ("Paul Celan: Todesfuge", "Nachkriegsliteratur")]
EP_MERK = [("Vergänglichkeit (Vanitas), memento mori und carpe diem", "Barock"), ("das Sonett und starke Gegensätze (Antithetik)", "Barock"),
           ("Vernunft, Toleranz und Erziehung des Menschen", "Aufklärung"), ("Sapere aude! – Habe Mut, dich deines eigenen Verstandes zu bedienen!", "Aufklärung"),
           ("das bürgerliche Trauerspiel und die Fabel als Lehrdichtung", "Aufklärung"),
           ("Gefühl, Genie und Auflehnung gegen Regeln", "Sturm und Drang"), ("leidenschaftliche Natur- und Freiheitsdarstellung junger Autoren", "Sturm und Drang"),
           ("Humanität, Harmonie und Maß nach dem Vorbild der Antike", "Weimarer Klassik"), ("das Ideal des edlen, guten Menschen", "Weimarer Klassik"),
           ("Sehnsucht, Fernweh und die blaue Blume", "Romantik"), ("Nacht, Traum, Mittelalter und das Unheimliche", "Romantik"),
           ("politische Literatur gegen Zensur und Obrigkeit", "Vormärz"),
           ("genaue, aber poetisch verklärte Darstellung der bürgerlichen Wirklichkeit", "Realismus"),
           ("Sekundenstil, soziale Not, Dialekt; der Mensch ist von Milieu und Vererbung bestimmt", "Naturalismus"),
           ("Großstadt, Weltuntergang, Ich-Zerfall und Reihungsstil", "Expressionismus"),
           ("nüchterne Sprache, Großstadtroman und Montagetechnik", "Neue Sachlichkeit"),
           ("Werke von Autoren, die vor den Nationalsozialisten fliehen mussten", "Exilliteratur"),
           ("Trümmerliteratur, Kahlschlag, einfache Sprache und die Gruppe 47", "Nachkriegsliteratur")]
EP_A = ["Barock", "Aufklärung", "Sturm und Drang", "Weimarer Klassik"]
EP_B = ["Romantik", "Vormärz", "Realismus", "Naturalismus", "Expressionismus", "Neue Sachlichkeit", "Exilliteratur", "Nachkriegsliteratur"]

KOMM_4 = [("Sachinhalt", "worüber ich informiere"), ("Selbstoffenbarung", "was ich von mir selbst zeige"),
          ("Beziehung", "was ich von dir halte und wie wir zueinander stehen"), ("Appell", "wozu ich dich bringen möchte")]
KOMM_BSP = [
    ("„Du, da vorne ist grün!“ – Die Ampel ist grün.", "Sachinhalt"), ("„Du, da vorne ist grün!“ – Ich habe es eilig.", "Selbstoffenbarung"),
    ("„Du, da vorne ist grün!“ – Du brauchst meine Hilfe beim Fahren.", "Beziehung"), ("„Du, da vorne ist grün!“ – Fahr endlich los!", "Appell"),
    ("„Der Müll ist voll.“ – Im Mülleimer ist kein Platz mehr.", "Sachinhalt"), ("„Der Müll ist voll.“ – Mich stört der Geruch.", "Selbstoffenbarung"),
    ("„Der Müll ist voll.“ – Du kümmerst dich nie um den Haushalt.", "Beziehung"), ("„Der Müll ist voll.“ – Bring den Müll raus!", "Appell"),
    ("„Es ist kalt hier.“ – Die Temperatur im Raum ist niedrig.", "Sachinhalt"), ("„Es ist kalt hier.“ – Ich friere.", "Selbstoffenbarung"),
    ("„Es ist kalt hier.“ – Ich traue mich, dich darum zu bitten.", "Beziehung"), ("„Es ist kalt hier.“ – Mach bitte das Fenster zu!", "Appell"),
    ("„Die Hausaufgaben sind noch nicht fertig.“ – Die Aufgaben sind unvollständig.", "Sachinhalt"),
    ("„Die Hausaufgaben sind noch nicht fertig.“ – Ich mache mir Sorgen.", "Selbstoffenbarung"),
    ("„Die Hausaufgaben sind noch nicht fertig.“ – Ich muss dich kontrollieren.", "Beziehung"),
    ("„Die Hausaufgaben sind noch nicht fertig.“ – Setz dich an deine Aufgaben!", "Appell")]
WATZ = [("Man kann nicht nicht kommunizieren.", "1. Axiom"), ("Jede Kommunikation hat einen Inhalts- und einen Beziehungsaspekt.", "2. Axiom"),
        ("Die Natur einer Beziehung ist durch die Interpunktion der Kommunikationsabläufe bedingt.", "3. Axiom"),
        ("Menschliche Kommunikation bedient sich digitaler und analoger Modalitäten.", "4. Axiom"),
        ("Kommunikation ist symmetrisch oder komplementär.", "5. Axiom")]
WATZ_BSP = [("Ein Schüler schweigt und schaut aus dem Fenster. Auch das sagt etwas.", "Man kann nicht nicht kommunizieren."),
            ("Wie man etwas sagt, zeigt, wie man zum anderen steht.", "Jede Kommunikation hat einen Inhalts- und einen Beziehungsaspekt."),
            ("Sie meckert, weil er sich zurückzieht. Er zieht sich zurück, weil sie meckert.", "Die Natur einer Beziehung ist durch die Interpunktion der Kommunikationsabläufe bedingt."),
            ("Worte (digital) und Tonfall, Mimik und Gestik (analog) wirken zusammen.", "Menschliche Kommunikation bedient sich digitaler und analoger Modalitäten."),
            ("Zwei Freunde sprechen auf Augenhöhe, Lehrer und Schüler eher nicht.", "Kommunikation ist symmetrisch oder komplementär.")]
BUEHLER = [("Darstellung", "das Zeichen als Symbol für Gegenstände und Sachverhalte"), ("Ausdruck", "das Zeichen als Symptom für die Innerlichkeit des Senders"),
           ("Appell", "das Zeichen als Signal an den Empfänger")]
KOMM_BEGR = [("Sender", "die Person, die eine Nachricht übermittelt"), ("Empfänger", "die Person, die eine Nachricht aufnimmt"),
             ("Nachricht", "das, was übermittelt wird"), ("Feedback", "die Rückmeldung des Empfängers"), ("nonverbale Kommunikation", "Mimik, Gestik und Körperhaltung"),
             ("paraverbale Kommunikation", "Tonfall, Lautstärke und Sprechtempo"), ("Ich-Botschaft", "eine Aussage über eigene Gefühle statt eines Vorwurfs"),
             ("aktives Zuhören", "Nachfragen und Zusammenfassen, um den anderen zu verstehen"), ("Missverständnis", "die Nachricht wird anders verstanden als gemeint"),
             ("symmetrische Kommunikation", "Gesprächspartner sind gleichberechtigt"), ("komplementäre Kommunikation", "ein Partner ist über-, der andere untergeordnet")]

VARIETAET = [("Ey, das ist voll krass, Alter!", "Jugendsprache"), ("Lass mal chillen, ich hab keinen Bock.", "Jugendsprache"),
             ("Das Spiel war echt cringe.", "Jugendsprache"), ("Das ist safe der beste Song.", "Jugendsprache"),
             ("I hob heit koa Zeit.", "Dialekt"), ("Wat is dat denn?", "Dialekt"), ("Moin, wie geiht di dat?", "Dialekt"), ("Ich han keen Zick.", "Dialekt"),
             ("Der Patient hat eine Fraktur des Radius.", "Fachsprache"), ("Die Funktion hat an der Stelle x = 2 eine Nullstelle.", "Fachsprache"),
             ("Der Angeklagte legte Revision gegen das Urteil ein.", "Fachsprache"), ("Die Platine ist mit dem Mainboard verbunden.", "Fachsprache"),
             ("Sehr geehrte Damen und Herren, hiermit bewerbe ich mich.", "Standardsprache"), ("Der Zug nach München hat zehn Minuten Verspätung.", "Standardsprache"),
             ("Die Bundesregierung hat ein neues Gesetz beschlossen.", "Standardsprache"), ("Bitte schließen Sie die Tür.", "Standardsprache"),
             ("Haste mal ’nen Euro?", "Umgangssprache"), ("Ich geh jetzt mal heim.", "Umgangssprache"), ("Na, alles klar bei dir?", "Umgangssprache"),
             ("Kommste nachher noch vorbei?", "Umgangssprache")]
VAR_D = [("Standardsprache", "überregionale, genormte Sprache in Schule, Medien und Ämtern"), ("Umgangssprache", "lockere, alltägliche Sprache"),
         ("Dialekt", "an eine Region gebundene Sprachform"), ("Jugendsprache", "Sprache von Jugendlichen zur Abgrenzung und Gruppenbildung"),
         ("Fachsprache", "genaue Sprache eines Fachgebiets mit Fachbegriffen"), ("Soziolekt", "Sprache einer sozialen Gruppe"), ("Idiolekt", "die persönliche Sprache eines Menschen")]

SPRACHSTUFE = [("Althochdeutsch", "etwa 750–1050"), ("Mittelhochdeutsch", "etwa 1050–1350"), ("Frühneuhochdeutsch", "etwa 1350–1650"), ("Neuhochdeutsch", "seit etwa 1650")]
SPRACHWANDEL = [("Luthers Bibelübersetzung", "prägte das Frühneuhochdeutsche"), ("das Nibelungenlied", "ein Werk des Mittelhochdeutschen"),
                ("das Hildebrandslied", "ein Werk des Althochdeutschen"), ("die zweite Lautverschiebung", "trennt das Hochdeutsche vom Niederdeutschen"),
                ("der Buchdruck mit beweglichen Lettern", "verbreitete eine einheitlichere Schriftsprache"), ("Anglizismen", "Wörter aus dem Englischen"),
                ("Lehnwörter", "fremde Wörter, die sich ganz an das Deutsche angepasst haben"), ("Fremdwörter", "Wörter, die als fremd erkennbar bleiben"),
                ("Bedeutungserweiterung", "ein Wort bekommt eine allgemeinere Bedeutung"), ("Bedeutungsverengung", "ein Wort bekommt eine engere Bedeutung")]
LAUTV = [("Appel (niederdeutsch)", "Apfel"), ("Water (niederdeutsch)", "Wasser"), ("maken (niederdeutsch)", "machen"), ("Pund (niederdeutsch)", "Pfund"),
         ("Tid (niederdeutsch)", "Zeit"), ("Dorp (niederdeutsch)", "Dorf"), ("Schipp (niederdeutsch)", "Schiff"), ("eten (niederdeutsch)", "essen")]
LEHN = [("Fenster", "lateinisch fenestra"), ("Mauer", "lateinisch murus"), ("Wein", "lateinisch vinum"), ("Straße", "lateinisch strata"),
        ("Keller", "lateinisch cellarium"), ("Ziegel", "lateinisch tegula"), ("Schule", "lateinisch schola"), ("Kirsche", "lateinisch cerasia")]

SPRACHERWERB = [("Behaviorismus", "Burrhus F. Skinner: Sprache wird durch Nachahmung und Verstärkung gelernt"),
                ("Nativismus", "Noam Chomsky: eine angeborene Universalgrammatik (Spracherwerbsmechanismus, LAD)"),
                ("Kognitivismus", "Jean Piaget: Sprache entwickelt sich mit dem Denken"),
                ("Interaktionismus", "Jerome Bruner: Bezugspersonen unterstützen den Spracherwerb (LASS)")]
ERWERB_PHASE = [("Schreien und Gurren", "in den ersten Lebensmonaten"), ("Lallphase", "etwa ab dem 6. Monat (ba-ba, da-da)"),
                ("Einwortphase", "etwa ab 12 Monaten (Wau, Ball)"), ("Zweiwortphase", "etwa ab 18 Monaten (Papa weg)"),
                ("Mehrwortphase", "etwa ab zwei Jahren (Mama Ball holen)")]
SPRACHDENKEN = [("Sapir-Whorf-Hypothese", "die Sprache beeinflusst, wie Menschen denken und die Welt wahrnehmen"),
                ("Wilhelm von Humboldt", "jede Sprache enthält eine eigene Weltansicht"),
                ("Ludwig Wittgenstein", "Die Grenzen meiner Sprache bedeuten die Grenzen meiner Welt."),
                ("Ferdinand de Saussure", "das sprachliche Zeichen besteht aus Ausdruck (Signifikant) und Inhalt (Signifikat)"),
                ("Framing", "die Wortwahl rahmt ein Thema und lenkt die Deutung")]

FEHL = [("Wer so eine Frisur hat, kann doch nichts von Politik verstehen.", "Argument gegen die Person (ad hominem)"),
        ("Seit ich diesen Glücksbringer trage, schreibe ich gute Noten.", "Scheinkausalität"),
        ("Alle machen das, also kann es nicht falsch sein.", "Mitläuferargument"),
        ("Entweder wir verbieten Autos ganz, oder die Umwelt geht zugrunde.", "falsches Dilemma"),
        ("Wenn wir heute die Hausaufgaben abschaffen, lernt bald niemand mehr etwas.", "Dammbruchargument"),
        ("Mein Nachbar hatte einen Unfall mit dem Rad. Radfahren ist also gefährlich.", "unzulässige Verallgemeinerung"),
        ("Sie wollen also, dass Kinder nie mehr Süßes essen dürfen?", "Strohmann-Argument"),
        ("Das Buch ist gut, weil es ein gutes Buch ist.", "Zirkelschluss"),
        ("Der Schauspieler sagt, dieses Medikament wirkt.", "falsches Autoritätsargument"),
        ("Du findest die Regel schlecht? Du bist doch nur zu faul.", "Argument gegen die Person (ad hominem)"),
        ("Nach dem neuen Logo stiegen die Verkaufszahlen. Das Logo ist der Grund.", "Scheinkausalität"),
        ("Millionen Menschen kaufen dieses Handy. Es muss das beste sein.", "Mitläuferargument"),
        ("Entweder du bist für mich oder gegen mich.", "falsches Dilemma"),
        ("Ein Jugendlicher war unhöflich. Die Jugend von heute hat keine Manieren.", "unzulässige Verallgemeinerung"),
        ("Er ist dagegen, den Schulhof umzugestalten? Dann will er wohl, dass alles kaputtgeht.", "Strohmann-Argument"),
        ("Erlauben wir das Handy in der Pause, kommt es bald in jeder Stunde auf den Tisch.", "Dammbruchargument")]
RHET = [("Ethos", "Überzeugung durch die Glaubwürdigkeit des Redners"), ("Pathos", "Überzeugung durch Gefühle"), ("Logos", "Überzeugung durch Gründe und Logik"),
        ("Captatio Benevolentiae", "das Werben um das Wohlwollen des Publikums zu Beginn"), ("Peroratio", "der eindringliche Redeschluss"),
        ("Exordium", "die Einleitung einer Rede")]
RHET_BSP = [("Als Ärztin mit 20 Jahren Erfahrung weiß ich, wovon ich spreche.", "Ethos"), ("Denken Sie an die Kinder, die heute hungern müssen!", "Pathos"),
            ("Die Zahlen zeigen: Seit dem Tempolimit gibt es ein Drittel weniger Unfälle.", "Logos"),
            ("Ich bin selbst seit 30 Jahren Lehrer an dieser Schule.", "Ethos"), ("Stellen Sie sich die Angst der Familien vor!", "Pathos"),
            ("Wenn jeder zehn Prozent spart, sinkt der Verbrauch deutlich.", "Logos"), ("Als Trainer habe ich hunderte Spiele begleitet.", "Ethos"),
            ("Unsere Heimat, unser Wald – sollen wir das alles verlieren?", "Pathos"), ("Drei Studien kommen zum gleichen Ergebnis.", "Logos")]

OPERATOR = [("nennen", "Informationen ohne Erklärung aufzählen"), ("beschreiben", "Sachverhalte genau und sachlich wiedergeben"),
            ("zusammenfassen", "das Wesentliche knapp und strukturiert wiedergeben"), ("erläutern", "etwas mit Beispielen und Zusammenhängen verständlich machen"),
            ("analysieren", "einen Text unter bestimmten Aspekten untersuchen und auswerten"), ("interpretieren", "einen literarischen Text deuten und die Deutung am Text belegen"),
            ("erörtern", "eine Frage abwägen und zu einem begründeten Urteil kommen"), ("beurteilen", "ein begründetes Sachurteil fällen"),
            ("bewerten", "ein begründetes Werturteil fällen"), ("vergleichen", "Gemeinsamkeiten und Unterschiede herausarbeiten"),
            ("gestalten", "einen eigenen Text nach Vorgaben verfassen"), ("charakterisieren", "die Eigenschaften einer Figur beschreiben und belegen")]

BEWERB = [("Betreffzeile", "nennt die Stelle, um die man sich bewirbt"), ("Anrede", "Sehr geehrte Frau Krause,"), ("Grußformel", "Mit freundlichen Grüßen"),
          ("Einleitung des Anschreibens", "Bezug auf die Anzeige und Grund für die Bewerbung"), ("Hauptteil des Anschreibens", "eigene Stärken, Erfahrungen und Interessen"),
          ("Schluss des Anschreibens", "Bitte um ein Vorstellungsgespräch"), ("Lebenslauf", "tabellarische Übersicht über Schule, Praktika und Kenntnisse"),
          ("Anlagen", "Zeugnisse und Bescheinigungen"), ("Motivationsschreiben", "erklärt ausführlich, warum man sich bewirbt")]
ZITAT = [("Ein wörtliches Zitat steht …", "in Anführungszeichen mit Zeilenangabe, zum Beispiel (Z. 12)."),
         ("Wenn man im Zitat Wörter weglässt, kennzeichnet man das mit …", "eckigen Klammern und drei Punkten: […]."),
         ("Eine eigene Ergänzung im Zitat steht …", "in eckigen Klammern."), ("Ein Zitat im Zitat steht …", "in einfachen Anführungszeichen: ‚…‘."),
         ("Gibt man einen Gedanken sinngemäß wieder, …", "verweist man mit vgl. auf die Textstelle."), ("Ein Zitat muss …", "wörtlich genau übernommen werden."),
         ("Erstreckt sich ein Zitat über mehrere Zeilen, schreibt man …", "zum Beispiel (Z. 12 f.) oder (Z. 12–15)."),
         ("Ein Zitat sollte …", "grammatisch in den eigenen Satz passen.")]
