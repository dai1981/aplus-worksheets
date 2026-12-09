# -*- coding: utf-8 -*-
"""Deutsch Klasse 5–13: Tabellen zu Begriffen (Literatur, Sprache, Texte)."""

# ---------------------------------------------------------------- Stilmittel: (Beispiel, Stilmittel, Gruppe)
STIL = [
    ("Er ist ein Fuchs.", "Metapher", "b"), ("Das Leben ist eine Reise.", "Metapher", "b"), ("Sie hat ein Herz aus Stein.", "Metapher", "b"),
    ("Der Lehrer ist ein wandelndes Lexikon.", "Metapher", "b"), ("Ein Meer von Blumen bedeckte die Wiese.", "Metapher", "b"),
    ("Er ist stark wie ein Bär.", "Vergleich", "b"), ("Sie schwimmt wie ein Fisch.", "Vergleich", "b"), ("Ihre Augen leuchteten wie Sterne.", "Vergleich", "b"),
    ("Er war schneller als der Wind.", "Vergleich", "b"), ("Die Stadt lag da wie ausgestorben.", "Vergleich", "b"),
    ("Sein Gesicht war weiß wie die Wand.", "Vergleich", "b"), ("Sie ist flink wie ein Wiesel.", "Vergleich", "b"), ("Er schläft wie ein Murmeltier.", "Vergleich", "b"),
    ("Der See glänzte wie ein Spiegel.", "Vergleich", "b"), ("Sie ist ein Engel.", "Metapher", "b"), ("Die Zeit ist Geld.", "Metapher", "b"),
    ("Er hat ein Brett vor dem Kopf.", "Metapher", "b"), ("Der Abend war ein Traum.", "Metapher", "b"), ("Die Blumen tanzen im Wind.", "Personifikation", "b"),
    ("Der Mond schaut durchs Fenster.", "Personifikation", "b"), ("Die Stadt erwacht langsam.", "Personifikation", "b"), ("Das Glück lächelt uns zu.", "Personifikation", "b"),
    ("Die Sonne lacht.", "Personifikation", "b"), ("Der Wind flüstert in den Bäumen.", "Personifikation", "b"), ("Die Zeit rennt davon.", "Personifikation", "b"),
    ("Das Haus schläft noch.", "Personifikation", "b"), ("Der Wecker schreit jeden Morgen.", "Personifikation", "b"),
    ("Milch macht müde Männer munter.", "Alliteration", "k"), ("Kind und Kegel", "Alliteration", "k"), ("Haus und Hof", "Alliteration", "k"),
    ("Mit Mann und Maus", "Alliteration", "k"), ("Bei Wind und Wetter", "Alliteration", "k"),
    ("Wer kämpft, kann verlieren. Wer nicht kämpft, hat schon verloren.", "Anapher", "s"),
    ("Das Wasser rauscht, das Wasser schwoll.", "Anapher", "s"), ("Jeder will es, jeder braucht es, jeder hat es.", "Anapher", "s"),
    ("Wer soll das bezahlen?", "rhetorische Frage", "s"), ("Bin ich denn euer Diener?", "rhetorische Frage", "s"), ("Ist das nicht wunderbar?", "rhetorische Frage", "s"),
    ("Wollen wir etwa aufgeben?", "rhetorische Frage", "s"),
    ("Ich habe dir das schon tausendmal gesagt.", "Hyperbel", "u"), ("Ich bin todmüde.", "Hyperbel", "u"), ("Es regnete in Strömen.", "Hyperbel", "u"),
    ("Er hat Berge von Hausaufgaben.", "Hyperbel", "u"), ("Ich warte schon eine Ewigkeit.", "Hyperbel", "u"),
    ("Das hast du ja toll gemacht! (nach einem Fehler)", "Ironie", "u"), ("Schönes Wetter heute! (bei Regen)", "Ironie", "u"),
    ("Du bist ja ein richtiger Frühaufsteher! (um 12 Uhr)", "Ironie", "u"),
    ("Er kam, sah und siegte.", "Klimax", "s"), ("Gut, besser, am besten.", "Klimax", "s"), ("Zuerst flüsterte sie, dann sprach sie laut, am Ende schrie sie.", "Klimax", "s"),
    ("Tropfen, Bach, Fluss, Strom.", "Klimax", "s"),
    ("Heiß ersehnt und kalt empfangen.", "Antithese", "u"), ("Der Geist ist willig, aber das Fleisch ist schwach.", "Antithese", "u"),
    ("Was heute gebaut wird, reißt man morgen ein.", "Antithese", "u"), ("Er ist reich an Geld, aber arm an Freunden.", "Antithese", "u"),
    ("bittersüß", "Oxymoron", "u"), ("alter Knabe", "Oxymoron", "u"), ("beredtes Schweigen", "Oxymoron", "u"), ("eiskalte Glut", "Oxymoron", "u"),
    ("Er ist von uns gegangen. (für: Er ist gestorben.)", "Euphemismus", "u"), ("Seniorenresidenz (für: Altersheim)", "Euphemismus", "u"),
    ("Freisetzung von Mitarbeitern (für: Entlassung)", "Euphemismus", "u"),
    ("Die Nacht war kalt, der Weg war weit.", "Parallelismus", "k"), ("Ich lese gern Bücher, du siehst gern Filme.", "Parallelismus", "k"),
    ("Heiß war der Tag, lang war der Weg.", "Parallelismus", "k"),
    ("Ich liebe dich, dich liebe ich.", "Chiasmus", "s"), ("Die Kunst ist lang, und kurz ist unser Leben.", "Chiasmus", "s"),
    ("Was ich will, das kann ich nicht; was ich kann, das will ich nicht.", "Chiasmus", "s"),
    ("Je früher, desto besser.", "Ellipse", "k"), ("Ende gut, alles gut.", "Ellipse", "k"), ("Hände hoch!", "Ellipse", "k"),
    ("Kikeriki! rief der Hahn.", "Onomatopoesie", "k"), ("Das Feuer knisterte und zischte.", "Onomatopoesie", "k"), ("Peng! Die Tür flog zu.", "Onomatopoesie", "k"),
    ("Das Wasser plätscherte und gluckerte.", "Onomatopoesie", "k"), ("Die Bienen summten und brummten.", "Onomatopoesie", "k"), ("Ticktack machte die alte Uhr.", "Onomatopoesie", "k"),
    ("ein weißer Schimmel", "Pleonasmus", "k"), ("ein runder Kreis", "Pleonasmus", "k"), ("ein toter Leichnam", "Pleonasmus", "k"),
    ("Das ist nicht schlecht. (für: Das ist gut.)", "Litotes", "u"), ("Er ist nicht gerade klein. (für: Er ist groß.)", "Litotes", "u"),
    ("Sie ist nicht unbegabt.", "Litotes", "u"),
    ("ein schreiendes Rot", "Synästhesie", "b"), ("warme Töne", "Synästhesie", "b"), ("eine süße Stimme", "Synästhesie", "b"),
    ("Ich lese gerade Goethe. (für: ein Buch von Goethe)", "Metonymie", "b"), ("Das Weiße Haus hat entschieden.", "Metonymie", "b"),
    ("Ganz Deutschland jubelte.", "Metonymie", "b"),
]
STIL_D = {"Metapher": "ein bildlicher Ausdruck ohne wie (Bedeutung wird übertragen)", "Vergleich": "ein Bild mit wie oder als",
          "Personifikation": "Dinge oder Tiere handeln wie Menschen", "Alliteration": "Wörter beginnen mit demselben Laut",
          "Anapher": "Wiederholung am Anfang von Sätzen oder Versen", "rhetorische Frage": "eine Frage, auf die man keine Antwort erwartet",
          "Hyperbel": "eine starke Übertreibung", "Ironie": "man meint das Gegenteil von dem, was man sagt", "Klimax": "eine Steigerung in drei oder mehr Schritten",
          "Antithese": "zwei Gegensätze stehen sich gegenüber", "Oxymoron": "zwei Wörter, die sich widersprechen, werden verbunden",
          "Euphemismus": "eine Beschönigung", "Parallelismus": "gleicher Satzbau in aufeinanderfolgenden Sätzen", "Chiasmus": "eine Überkreuzstellung (ab – ba)",
          "Ellipse": "ein unvollständiger Satz", "Onomatopoesie": "Lautmalerei: Wörter ahmen Geräusche nach", "Pleonasmus": "eine doppelte, überflüssige Aussage",
          "Litotes": "Hervorhebung durch Verneinung des Gegenteils", "Synästhesie": "Sinneseindrücke werden vermischt", "Metonymie": "ein Wort steht für etwas eng Verbundenes"}
STIL_D_ROWS = [(k, v) for k, v in STIL_D.items()]
# Grundbestand für Klasse 7
STIL7 = [r for r in STIL if r[1] in ("Metapher", "Vergleich", "Personifikation", "Alliteration", "Anapher", "rhetorische Frage", "Hyperbel", "Ironie", "Klimax", "Onomatopoesie")]

# ---------------------------------------------------------------- Erzähltexte
PERSP = [
    ("Ich öffnete die Tür und erschrak: Das Zimmer war leer.", "Ich-Erzähler"), ("Mir war klar, dass ich zu spät kommen würde.", "Ich-Erzähler"),
    ("Als ich klein war, wohnten wir am Meer.", "Ich-Erzähler"), ("Ich ahnte nicht, wie dieser Tag enden sollte.", "Ich-Erzähler"),
    ("Der Leser ahnt es schon: Tom wird seinen Fehler bald bereuen. Doch davon weiß er noch nichts.", "auktorialer Erzähler"),
    ("Was Lena nicht wusste: Ihr Bruder hatte das Geschenk längst gefunden. Und auch der Nachbar beobachtete alles.", "auktorialer Erzähler"),
    ("In jener Stadt lebten zwei Brüder; der eine war fleißig, der andere faul – und beide sollten bald ihr Glück finden.", "auktorialer Erzähler"),
    ("Sein Herz klopfte. Warum antwortete sie nicht? Hatte er etwas Falsches gesagt?", "personaler Erzähler"),
    ("Lena starrte auf das Blatt. Die Aufgabe kam ihr fremd vor. Sie hatte doch gelernt!", "personaler Erzähler"),
    ("Tom stand am Bahnsteig. Wo blieb der Zug bloß? Er fror.", "personaler Erzähler"),
    ("Der Mann betrat das Café, bestellte einen Kaffee und setzte sich ans Fenster. Er sah auf die Uhr.", "neutraler Erzähler"),
    ("Die Tür ging auf. Zwei Männer kamen herein. Einer trug einen Koffer.", "neutraler Erzähler"),
]
PERSP_D = [("Ich-Erzähler", "eine Figur erzählt selbst in der 1. Person"), ("auktorialer Erzähler", "ein allwissender Erzähler, der kommentiert und vorausdeutet"),
           ("personaler Erzähler", "erzählt in der 3. Person aus der Sicht einer Figur (Gedanken und Gefühle)"),
           ("neutraler Erzähler", "berichtet nur von außen, wie eine Kamera, ohne Gedanken")]
ERZ_BEGRIFFE = [("Erzählzeit", "die Zeit, die man zum Lesen braucht"), ("erzählte Zeit", "die Zeit, über die sich die Handlung erstreckt"),
                ("Zeitraffung", "die Erzählzeit ist kürzer als die erzählte Zeit"), ("Zeitdehnung", "die Erzählzeit ist länger als die erzählte Zeit"),
                ("zeitdeckendes Erzählen", "Erzählzeit und erzählte Zeit sind etwa gleich (zum Beispiel im Dialog)"),
                ("Rückblende", "ein Sprung in die Vergangenheit"), ("Vorausdeutung", "ein Hinweis auf spätere Ereignisse"),
                ("innerer Monolog", "Gedanken einer Figur in der Ich-Form und im Präsens"), ("erlebte Rede", "Gedanken einer Figur in der 3. Person und im Präteritum"),
                ("Bewusstseinsstrom", "ungeordnete, assoziative Gedanken ohne Erzählerkommentar")]
ERZ_BSP = [("Ich muss hier raus, sofort, bevor er zurückkommt.", "innerer Monolog"), ("Sollte sie wirklich gehen? Morgen war doch alles anders.", "erlebte Rede"),
           ("Zehn Jahre vergingen.", "Zeitraffung"), ("Drei Jahre zuvor hatte alles ganz harmlos begonnen.", "Rückblende"),
           ("Sie konnte nicht ahnen, dass sie ihn nie wiedersehen würde.", "Vorausdeutung"), ("Ich werde es ihr sagen, heute noch, gleich nach der Schule.", "innerer Monolog"),
           ("War das wirklich sein Ernst? Er würde doch nicht einfach gehen.", "erlebte Rede"), ("Die Wochen bis zu den Ferien vergingen wie im Flug.", "Zeitraffung"),
           ("Damals, als sie noch Kinder waren, hatten sie oft hier gespielt.", "Rückblende"), ("Später sollte er diesen Abend bitter bereuen.", "Vorausdeutung")]

# ---------------------------------------------------------------- Textsorten
GATTUNG = {"der Epik": ["Roman", "Novelle", "Kurzgeschichte", "Märchen", "Fabel", "Sage", "Anekdote", "Erzählung"],
           "der Lyrik": ["Sonett", "Ballade", "Ode", "Hymne", "Elegie", "Haiku", "Volkslied"],
           "der Dramatik": ["Tragödie", "Komödie", "Schauspiel", "Tragikomödie", "Einakter"]}
TEXTSORT = [("Kurzgeschichte", "unvermittelter Anfang, offener Schluss, Alltagssituation"), ("Novelle", "eine unerhörte Begebenheit, oft mit Wendepunkt"),
            ("Fabel", "Tiere mit menschlichen Eigenschaften und eine Lehre"), ("Märchen", "Zauber, Gut und Böse, Es war einmal"),
            ("Sage", "eine Erzählung mit wahrem Kern über Orte oder Personen"), ("Ballade", "ein Gedicht, das eine spannende Geschichte erzählt"),
            ("Anekdote", "eine kurze, pointierte Geschichte über eine bekannte Person"), ("Roman", "eine lange Erzählung mit vielen Figuren und Handlungssträngen"),
            ("Parabel", "eine gleichnishafte Erzählung, die auf etwas anderes übertragen werden muss"), ("Schwank", "eine lustige Geschichte mit Streichen")]
JOURNAL = [("Nachricht", "kurz und sachlich, beantwortet die W-Fragen, das Wichtigste zuerst"), ("Bericht", "ausführlicher und sachlich, mit Hintergründen"),
           ("Reportage", "lebendig und anschaulich, der Reporter war vor Ort"), ("Kommentar", "eine begründete Meinung eines Journalisten"),
           ("Glosse", "ein kurzer, ironischer Meinungsbeitrag"), ("Interview", "Fragen und Antworten im Wortlaut"),
           ("Leserbrief", "die Meinung eines Lesers zu einem Artikel"), ("Rezension", "die Bewertung eines Buches, Films oder Konzerts")]
JOURNAL_BSP = [("BERLIN (dpa) – Am Montag ist in Berlin ein Feuer in einer Lagerhalle ausgebrochen. Verletzt wurde niemand.", "Nachricht"),
               ("HAMBURG – Der Hamburger Hafen meldet einen neuen Rekord: Über acht Millionen Container wurden umgeschlagen.", "Nachricht"),
               ("MÜNCHEN – Das Freibad öffnet am Samstag um 9 Uhr. Der Eintritt kostet vier Euro.", "Nachricht"),
               ("Es riecht nach Rauch. Feuerwehrmann Jens Klein wischt sich den Schweiß von der Stirn. Seit sechs Stunden kämpft er gegen die Flammen.", "Reportage"),
               ("Die Halle bebt. 20 000 Fans springen auf, als das Tor fällt. Mittendrin steht Lisa, zwölf Jahre alt, und weint vor Glück.", "Reportage"),
               ("Endlich traut sich die Stadt, das Auto aus der Innenstadt zu verbannen. Das ist mutig – und richtig.", "Kommentar"),
               ("Die Entscheidung des Gemeinderats ist ein Fehler. Wer Bäume fällt, um Parkplätze zu bauen, denkt nicht an morgen.", "Kommentar"),
               ("Herrlich! Wieder einmal hat der Bus Verspätung. Wir Fahrgäste lieben es ja, im Regen zu warten.", "Glosse"),
               ("Neulich wollte ich nur schnell Brot kaufen. Drei Apps, zwei Passwörter und eine Stunde später hatte ich – kein Brot.", "Glosse"),
               ("Frage: Wie sind Sie zum Schreiben gekommen? – Antwort: Schon als Kind habe ich Geschichten erfunden.", "Interview"),
               ("Herr Müller, warum haben Sie das Projekt gestartet? – Weil ich etwas für meine Stadt tun wollte.", "Interview"),
               ("Zu Ihrem Artikel über das neue Jugendzentrum möchte ich sagen: Ich finde die Idee großartig.", "Leserbrief"),
               ("Als Anwohnerin der Hauptstraße ärgere ich mich über Ihren Bericht vom Dienstag. Der Lärm ist viel schlimmer.", "Leserbrief"),
               ("Der neue Film überzeugt mit starken Bildern, doch die Handlung zieht sich. Drei von fünf Sternen.", "Rezension"),
               ("Das Buch ist spannend erzählt und eignet sich gut für Jugendliche ab zwölf Jahren.", "Rezension"),
               ("Nach dem Brand in der Lagerhalle ermittelt die Polizei. Wie es zu dem Feuer kam, ist noch unklar. Experten vermuten einen technischen Defekt; die Halle war erst vor zwei Jahren renoviert worden.", "Bericht"),
               ("Der Stadtrat hat am Dienstag den neuen Haushalt beschlossen. Nach einer langen Debatte stimmten 30 von 45 Mitgliedern zu. Vor allem die Ausgaben für Schulen steigen.", "Bericht")]
JOURNAL_G = {"den informierenden Textsorten": ["Nachricht", "Bericht", "Reportage", "Interview", "Meldung", "Feature", "Porträt"],
             "den meinungsbildenden Textsorten": ["Kommentar", "Glosse", "Leserbrief", "Rezension", "Leitartikel", "Kolumne", "Karikatur"]}

# ---------------------------------------------------------------- Lyrik
LYRIK = [("Vers", "eine Zeile eines Gedichts"), ("Strophe", "ein Abschnitt aus mehreren Versen"), ("Reim", "Gleichklang am Versende"),
         ("Paarreim", "aabb"), ("Kreuzreim", "abab"), ("umarmender Reim", "abba"), ("Haufenreim", "aaaa"), ("Schweifreim", "aabccb"),
         ("lyrisches Ich", "der Sprecher im Gedicht (nicht der Dichter selbst)"), ("Enjambement", "der Satz geht über das Versende hinaus"),
         ("Kadenz", "die Endung eines Verses (männlich: betont, weiblich: unbetont)"), ("Metrum", "das Versmaß, die Abfolge von betonten und unbetonten Silben"),
         ("Sonett", "14 Verse: zwei Quartette und zwei Terzette"), ("Refrain", "ein Kehrreim, der sich wiederholt")]
LYRIK_TF_T = ["Ein Vers ist eine Zeile eines Gedichts.", "Beim Kreuzreim reimen sich der erste und der dritte Vers.", "Das lyrische Ich ist nicht automatisch der Dichter.",
              "Ein Sonett hat 14 Verse.", "Ein Enjambement verbindet zwei Verse über das Versende hinweg.", "Ein Jambus beginnt mit einer unbetonten Silbe.",
              "Eine Strophe besteht aus mehreren Versen.", "Ein Trochäus beginnt mit einer betonten Silbe."]
LYRIK_TF_F = [("Eine Strophe ist eine einzelne Zeile.", "Eine Zeile heißt Vers. Eine Strophe besteht aus mehreren Versen."),
              ("Beim Paarreim reimen sich der erste und der vierte Vers.", "Beim Paarreim reimen sich zwei aufeinanderfolgende Verse (aabb)."),
              ("Das lyrische Ich ist immer der Dichter.", "Das lyrische Ich ist eine Sprecherinstanz, nicht der Autor."),
              ("Ein Sonett hat drei Strophen.", "Ein Sonett hat vier Strophen: zwei Quartette und zwei Terzette."),
              ("Ein Jambus beginnt mit einer betonten Silbe.", "Ein Jambus ist unbetont – betont (x X)."),
              ("Jedes Gedicht muss sich reimen.", "Es gibt auch Gedichte ohne Reim, zum Beispiel freie Rhythmen.")]

# ---------------------------------------------------------------- Drama
DRAMA = [("Akt", "ein großer Abschnitt eines Dramas (Aufzug)"), ("Szene", "ein kleiner Abschnitt, oft durch Auf- oder Abtritt einer Figur begrenzt"),
         ("Monolog", "eine Figur spricht allein"), ("Dialog", "ein Gespräch zwischen zwei oder mehr Figuren"), ("Regieanweisung", "Hinweise zu Ort, Bewegung und Sprechweise"),
         ("Exposition", "die Einführung in Figuren, Ort und Konflikt"), ("Peripetie", "der Wendepunkt der Handlung"), ("Katastrophe", "der Untergang des Helden im letzten Akt (Tragödie)"),
         ("retardierendes Moment", "eine Verzögerung kurz vor dem Ende"), ("Beiseitesprechen", "eine Figur spricht zum Publikum, die anderen hören es nicht"),
         ("Botenbericht", "eine Figur berichtet von Ereignissen, die nicht gezeigt werden"), ("Verfremdungseffekt", "Mittel des epischen Theaters, das Distanz schafft")]
DRAMA_FORM = {"dem aristotelischen (geschlossenen) Drama": ["Einheit von Ort, Zeit und Handlung", "fünf Akte mit klarem Aufbau", "Ziel: Furcht und Mitleid (Katharsis)", "Einfühlung des Zuschauers"],
              "dem epischen Theater (Brecht)": ["Verfremdungseffekt", "Songs und Kommentare unterbrechen die Handlung", "der Zuschauer soll kritisch nachdenken", "lose Folge einzelner Szenen"]}

# ---------------------------------------------------------------- Argumentieren
ARG = [("These", "die Behauptung, die man vertritt"), ("Argument", "die Begründung für eine These"), ("Beleg", "ein Beispiel, eine Zahl oder ein Zitat, das das Argument stützt"),
       ("Gegenargument", "ein Argument der Gegenseite"), ("Schlussfolgerung", "das Ergebnis am Ende der Argumentation"),
       ("lineare Erörterung", "eine Frage wird nur von einer Seite betrachtet (steigernder Aufbau)"),
       ("dialektische Erörterung", "Pro- und Kontra-Argumente werden abgewogen"), ("Einleitung", "führt zum Thema hin und nennt die Frage"),
       ("Hauptteil", "enthält die Argumente"), ("Schluss", "fasst zusammen und nennt die eigene Meinung"), ("Stellungnahme", "die eigene begründete Meinung zu einer Frage"),
       ("Entkräftung", "ein Gegenargument wird widerlegt"), ("Überleitung", "verbindet zwei Teile oder Argumente")]
ARG_TYP = [("Laut einer Studie von 2024 sitzen Jugendliche täglich drei Stunden am Handy.", "Faktenargument"),
           ("Der Kinderarzt Dr. Weber rät, Bildschirmzeit zu begrenzen.", "Autoritätsargument"),
           ("Jeder Mensch hat das Recht auf Bildung.", "normatives Argument"),
           ("Ich habe selbst erlebt, dass Sport gegen Stress hilft.", "Erfahrungsargument"),
           ("So wie ein Muskel trainiert wird, wird auch das Gedächtnis durch Übung stärker.", "Analogieargument"),
           ("Die meisten Schüler unserer Klasse wünschen sich längere Pausen.", "Faktenargument"),
           ("Die Weltgesundheitsorganisation empfiehlt täglich eine Stunde Bewegung.", "Autoritätsargument"),
           ("Es ist ungerecht, wenn einige mehr arbeiten müssen als andere.", "normatives Argument"),
           ("In meinem Praktikum habe ich gemerkt, wie wichtig Pünktlichkeit ist.", "Erfahrungsargument"),
           ("Wie ein Garten Pflege braucht, braucht auch eine Freundschaft Zeit.", "Analogieargument"),
           ("78 Prozent der Befragten sind für ein Tempolimit.", "Faktenargument"), ("Die Klimaforscherin Prof. Dr. Lang hält das für erwiesen.", "Autoritätsargument")]
ARG_TYP += [("Seit Einführung des Fahrradwegs gibt es 30 Prozent weniger Unfälle.", "Faktenargument"),
            ("Der Deutsche Wetterdienst meldet für dieses Jahr einen Hitzerekord.", "Autoritätsargument"),
            ("Wer anderen hilft, handelt verantwortungsvoll.", "normatives Argument"), ("Als ich in London war, habe ich viel Englisch gelernt.", "Erfahrungsargument"),
            ("So wie ein Auto Benzin braucht, braucht der Körper ein gutes Frühstück.", "Analogieargument"),
            ("Die Hälfte aller Schüler kommt mit dem Bus zur Schule.", "Faktenargument"), ("Eine Ernährungsexpertin empfiehlt fünf Portionen Obst am Tag.", "Autoritätsargument"),
            ("Niemand darf wegen seiner Herkunft benachteiligt werden.", "normatives Argument"), ("Meine Schwester hat im Austauschjahr viele Freunde gefunden.", "Erfahrungsargument"),
            ("Wie ein Haus ein festes Fundament braucht, braucht Lernen gute Grundlagen.", "Analogieargument"), ("Im Jahr 2023 wurden 1200 Bäume in der Stadt gepflanzt.", "Faktenargument"),
            ("Das Umweltbundesamt rät, weniger Plastik zu verwenden.", "Autoritätsargument"), ("Tiere zu quälen ist moralisch falsch.", "normatives Argument"),
            ("Bei unserem Klassenfest habe ich gemerkt, wie gut Teamarbeit funktioniert.", "Erfahrungsargument"),
            ("Wie ein Sportler trainieren muss, muss ein Musiker täglich üben.", "Analogieargument"), ("Zwei Drittel der Eltern unterstützen den Vorschlag.", "Faktenargument"),
            ("Ein bekannter Hirnforscher sagt, dass Schlaf das Lernen fördert.", "Autoritätsargument"), ("Alle Menschen sollten die gleichen Chancen haben.", "normatives Argument")]
ARG_TYP_D = [("Faktenargument", "stützt sich auf überprüfbare Zahlen und Tatsachen"), ("Autoritätsargument", "beruft sich auf Fachleute oder Institutionen"),
             ("normatives Argument", "beruft sich auf Werte und Normen"), ("Erfahrungsargument", "beruft sich auf eigene Erlebnisse"),
             ("Analogieargument", "zieht einen Vergleich mit einem ähnlichen Fall")]

# ---------------------------------------------------------------- Fremdwörter: (Fremdwort, Bedeutung)
FREMD = [("Bibliothek", "Bücherei"), ("Biografie", "Lebensbeschreibung"), ("Dialog", "Gespräch"), ("Information", "Auskunft"), ("Fantasie", "Vorstellungskraft"),
         ("Hobby", "Freizeitbeschäftigung"), ("Konflikt", "Streit, Auseinandersetzung"), ("Problem", "schwierige Frage"), ("Thema", "Gegenstand eines Gesprächs"),
         ("Tradition", "Überlieferung, Brauch"), ("Kompromiss", "Einigung durch gegenseitiges Nachgeben"), ("Diskussion", "Meinungsaustausch"),
         ("Initiative", "der erste Schritt, Entschlusskraft"), ("Motivation", "Antrieb, Beweggrund"), ("Kritik", "Beurteilung, Tadel"),
         ("ignorieren", "nicht beachten"), ("analysieren", "genau untersuchen"), ("akzeptieren", "annehmen, hinnehmen"), ("diskriminieren", "benachteiligen"),
         ("interpretieren", "deuten, auslegen"), ("präsentieren", "vorstellen, vorführen"), ("organisieren", "planen und vorbereiten"),
         ("spontan", "ohne Planung, aus dem Augenblick heraus"), ("optimistisch", "zuversichtlich"), ("pessimistisch", "schwarzseherisch"),
         ("tolerant", "duldsam, offen gegenüber anderen"), ("aktuell", "gegenwärtig, neu"), ("exakt", "genau"), ("relevant", "bedeutsam, wichtig"),
         ("objektiv", "sachlich, unparteiisch"), ("subjektiv", "persönlich, von der eigenen Sicht bestimmt")]

# ---------------------------------------------------------------- Attribute: (Nominalgruppe mit markiertem Attribut, Art)
ATTR = [("das <u>rote</u> Auto", "Adjektivattribut"), ("ein <u>spannendes</u> Buch", "Adjektivattribut"), ("der <u>alte</u> Mann", "Adjektivattribut"),
        ("die <u>frische</u> Milch", "Adjektivattribut"), ("ein <u>lauter</u> Knall", "Adjektivattribut"), ("die <u>kleinen</u> Kinder", "Adjektivattribut"),
        ("das Haus <u>am See</u>", "Präpositionalattribut"), ("die Frau <u>mit dem Hut</u>", "Präpositionalattribut"), ("ein Buch <u>über Pferde</u>", "Präpositionalattribut"),
        ("der Weg <u>zur Schule</u>", "Präpositionalattribut"), ("die Angst <u>vor Hunden</u>", "Präpositionalattribut"), ("das Bild <u>an der Wand</u>", "Präpositionalattribut"),
        ("das Auto <u>meines Vaters</u>", "Genitivattribut"), ("der Name <u>des Hundes</u>", "Genitivattribut"), ("die Farbe <u>des Himmels</u>", "Genitivattribut"),
        ("das Ende <u>des Films</u>", "Genitivattribut"), ("die Tür <u>des Hauses</u>", "Genitivattribut"), ("der Beginn <u>der Ferien</u>", "Genitivattribut"),
        ("das Buch, <u>das ich lese</u>", "Attributsatz (Relativsatz)"), ("der Junge, <u>der dort steht</u>", "Attributsatz (Relativsatz)"),
        ("die Stadt, <u>in der ich wohne</u>", "Attributsatz (Relativsatz)"), ("das Lied, <u>das wir singen</u>", "Attributsatz (Relativsatz)"),
        ("Herr Meier, <u>unser Nachbar</u>", "Apposition"), ("Berlin, <u>die Hauptstadt</u>", "Apposition"), ("Bello, <u>mein Hund</u>", "Apposition"),
        ("die Zeitung <u>von gestern</u>", "Präpositionalattribut"), ("das Haus <u>dort</u>", "Adverbattribut"), ("der Baum <u>hier</u>", "Adverbattribut"),
        ("das Treffen <u>morgen</u>", "Adverbattribut")]

# ---------------------------------------------------------------- Konjunktionen
KONJ_G = {"den nebenordnenden Konjunktionen": ["und", "oder", "aber", "denn", "sondern", "doch"],
          "den unterordnenden Konjunktionen": ["weil", "dass", "obwohl", "wenn", "als", "nachdem", "damit", "ob", "während", "bevor", "falls"]}
HNS = [("Ich bleibe zu Hause, weil ich krank bin.", "weil ich krank bin"), ("Als es dunkel wurde, gingen wir heim.", "Als es dunkel wurde"),
       ("Er fragt, ob du mitkommst.", "ob du mitkommst"), ("Wir hoffen, dass es morgen schneit.", "dass es morgen schneit"),
       ("Obwohl sie müde war, las sie weiter.", "Obwohl sie müde war"), ("Das Buch, das du mir geliehen hast, ist toll.", "das du mir geliehen hast"),
       ("Wenn du willst, helfe ich dir.", "Wenn du willst"), ("Ich weiß nicht, wo er wohnt.", "wo er wohnt"),
       ("Sie lachte, nachdem er den Witz erzählt hatte.", "nachdem er den Witz erzählt hatte"), ("Der Hund, der dort bellt, gehört mir.", "der dort bellt"),
       ("Bevor wir losfahren, tanken wir.", "Bevor wir losfahren"), ("Er spart, damit er ein Rad kaufen kann.", "damit er ein Rad kaufen kann"),
       ("Ich glaube, dass er recht hat.", "dass er recht hat"), ("Während er kochte, deckte sie den Tisch.", "Während er kochte"),
       ("Sie fragt, warum der Bus nicht kommt.", "warum der Bus nicht kommt"), ("Falls es regnet, nehmen wir Schirme mit.", "Falls es regnet"),
       ("Der Film, den wir gesehen haben, war lang.", "den wir gesehen haben"), ("Wir gehen raus, sobald die Sonne scheint.", "sobald die Sonne scheint"),
       ("Seit sie in Köln wohnt, fährt sie Rad.", "Seit sie in Köln wohnt"), ("Er weiß nicht, wann die Ferien beginnen.", "wann die Ferien beginnen"),
       ("Obgleich es spät war, blieben alle.", "Obgleich es spät war"), ("Die Stadt, in der ich wohne, ist klein.", "in der ich wohne"),
       ("Ich lerne, damit ich die Prüfung bestehe.", "damit ich die Prüfung bestehe"), ("Wenn es schneit, bauen wir einen Schneemann.", "Wenn es schneit"),
       ("Er lief so schnell, dass er stolperte.", "dass er stolperte"), ("Nachdem die Glocke geläutet hatte, gingen alle hinein.", "Nachdem die Glocke geläutet hatte"),
       ("Sie wusste nicht, ob sie kommen sollte.", "ob sie kommen sollte")]

# ---------------------------------------------------------------- Bericht, Beschreibung
BERICHT_T = ["Ein Bericht ist sachlich und genau.", "Ein Bericht steht meist im Präteritum.", "Ein Bericht beantwortet die W-Fragen.",
             "In einem Bericht stehen keine eigenen Gefühle.", "Eine Vorgangsbeschreibung steht meist im Präsens.", "Eine Personenbeschreibung beginnt mit dem Gesamteindruck.",
             "Bei einer Wegbeschreibung hält man die richtige Reihenfolge ein.", "Ein Unfallbericht nennt Ort und Zeit genau."]
BERICHT_F = [("In einem Bericht schreibt man spannend und mit wörtlicher Rede.", "Ein Bericht ist sachlich; wörtliche Rede gehört in die Erzählung."),
             ("Ein Bericht steht im Futur.", "Ein Bericht über Vergangenes steht im Präteritum."),
             ("Eine Vorgangsbeschreibung steht im Präteritum.", "Eine Vorgangsbeschreibung steht im Präsens."),
             ("Im Bericht stehen Vermutungen und eigene Meinungen.", "Ein Bericht enthält nur Tatsachen."),
             ("Die Reihenfolge ist in einer Beschreibung egal.", "Eine Beschreibung folgt einer sinnvollen Reihenfolge (zum Beispiel von oben nach unten)."),
             ("Ein Bericht beginnt mit dem Schluss.", "Ein Bericht beginnt mit dem Wichtigsten: Wer? Was? Wann? Wo?")]
WFRAGEN = [("Wer?", "die beteiligten Personen"), ("Was?", "das Ereignis"), ("Wann?", "der Zeitpunkt"), ("Wo?", "der Ort"), ("Wie?", "der Ablauf"),
           ("Warum?", "der Grund"), ("Welche Folgen?", "die Auswirkungen")]
SACHLICH = [("Der Radfahrer stürzte gegen 8 Uhr an der Kreuzung.", "sachlich"), ("Der Unfall ereignete sich am Montag auf der Hauptstraße.", "sachlich"),
            ("Der Schüler wurde leicht am Arm verletzt.", "sachlich"), ("Die Feuerwehr war nach zehn Minuten vor Ort.", "sachlich"),
            ("Das Fest fand in der Turnhalle statt.", "sachlich"), ("Zwei Fahrzeuge wurden beschädigt.", "sachlich"),
            ("Oh nein, das war der schrecklichste Moment meines Lebens!", "nicht sachlich"), ("Der arme, total geschockte Junge heulte wie verrückt.", "nicht sachlich"),
            ("Ich glaube, der Fahrer war bestimmt betrunken.", "nicht sachlich"), ("Plötzlich – krach! – knallte es fürchterlich.", "nicht sachlich"),
            ("Das Fest war einfach mega cool!", "nicht sachlich"), ("Der blöde Bus kam natürlich wieder zu spät.", "nicht sachlich"),
            ("Der Rettungswagen brachte die Frau ins Krankenhaus.", "sachlich"), ("Die Polizei sperrte die Straße für eine Stunde.", "sachlich"),
            ("Am Sportfest nahmen 240 Kinder teil.", "sachlich"), ("Der Brand wurde gegen 22 Uhr entdeckt.", "sachlich"), ("Der Schaden beträgt etwa 5000 Euro.", "sachlich"),
            ("Die Klasse 5b gewann den Staffellauf.", "sachlich"), ("Der Hund lief über die Fahrbahn.", "sachlich"), ("Die Veranstaltung begann um 14 Uhr.", "sachlich"),
            ("Zeugen meldeten den Unfall sofort.", "sachlich"), ("Der Busfahrer bremste rechtzeitig.", "sachlich"), ("Die Turnhalle bleibt bis Freitag geschlossen.", "sachlich"),
            ("Das war der beste Tag aller Zeiten!", "nicht sachlich"), ("Der Dieb war bestimmt ein total fieser Typ.", "nicht sachlich"),
            ("Wahnsinn, was da los war!", "nicht sachlich"), ("Die Feuerwehr kam endlich, viel zu spät natürlich.", "nicht sachlich"),
            ("Mir zitterten vor Angst die Knie.", "nicht sachlich"), ("Der Schiedsrichter war blind wie ein Maulwurf.", "nicht sachlich"),
            ("Ich fand die Siegerehrung voll langweilig.", "nicht sachlich"), ("Bestimmt hat der andere Fahrer gedrängelt.", "nicht sachlich"),
            ("Puh, das hätte auch schlimmer ausgehen können!", "nicht sachlich"), ("Die arme alte Oma tat mir so leid.", "nicht sachlich"),
            ("Es war ein unglaublich spannendes Spiel!", "nicht sachlich")]
