# -*- coding: utf-8 -*-
"""Deutsch: Tabellen für Wortschatz-Übungen (K.P / K.G)."""

GEGENTEIL = [("groß", "klein", "a"), ("hell", "dunkel", "a"), ("laut", "leise", "a"), ("schnell", "langsam", "a"), ("warm", "kalt", "a"),
             ("hoch", "tief", "a"), ("dick", "dünn", "a"), ("lang", "kurz", "a"), ("nass", "trocken", "a"), ("voll", "leer", "a"),
             ("hart", "weich", "a"), ("schwer", "leicht", "a"), ("süß", "sauer", "a"), ("früh", "spät", "a"), ("fröhlich", "traurig", "a"),
             ("mutig", "ängstlich", "a"), ("sauber", "schmutzig", "a"), ("reich", "arm", "a"), ("billig", "teuer", "a"), ("stark", "schwach", "a"),
             ("fleißig", "faul", "a"), ("gesund", "krank", "a"), ("richtig", "falsch", "a"), ("eng", "weit", "a"), ("jung", "alt", "a"),
             ("oben", "unten", "o"), ("innen", "außen", "o"), ("vorn", "hinten", "o"), ("immer", "nie", "o"), ("viel", "wenig", "o"),
             ("Tag", "Nacht", "n"), ("Sommer", "Winter", "n"), ("Anfang", "Ende", "n"), ("Freund", "Feind", "n"), ("Frage", "Antwort", "n"),
             ("Krieg", "Frieden", "n"), ("Himmel", "Hölle", "n"),
             ("lachen", "weinen", "v"), ("kommen", "gehen", "v"), ("öffnen", "schließen", "v"), ("geben", "nehmen", "v"), ("fragen", "antworten", "v"),
             ("kaufen", "verkaufen", "v"), ("gewinnen", "verlieren", "v"), ("einschalten", "ausschalten", "v"), ("ziehen", "drücken", "v"), ("sitzen", "stehen", "v")]

WORTFAMILIE = {
    "der Wortfamilie fahren": ["Fahrer", "Fahrrad", "Fahrt", "abfahren", "Fahrschule", "Fahrkarte"],
    "der Wortfamilie spielen": ["Spieler", "Spielplatz", "Spielzeug", "verspielt", "Kartenspiel", "mitspielen"],
    "der Wortfamilie schreiben": ["Schreibtisch", "Schrift", "aufschreiben", "Schreibheft", "unterschreiben", "Schreiber"],
    "der Wortfamilie lesen": ["Leser", "Lesebuch", "vorlesen", "lesbar", "Lesezeichen", "Leseratte"],
    "der Wortfamilie backen": ["Bäcker", "Bäckerei", "Backofen", "Gebäck", "Backblech", "Backpulver"],
    "der Wortfamilie wohnen": ["Wohnung", "Bewohner", "Wohnzimmer", "Wohnort", "Wohnwagen", "bewohnt"],
    "der Wortfamilie fliegen": ["Flieger", "Flug", "Flugzeug", "abfliegen", "Flughafen", "Flugbegleiterin"],
    "der Wortfamilie singen": ["Sänger", "Gesang", "Singvogel", "mitsingen", "Sängerin", "vorsingen"],
    "der Wortfamilie Haus": ["Hausaufgabe", "häuslich", "Haustür", "Hausmeister", "Gartenhaus", "Häuschen"],
}

WORTFELD = {
    "dem Wortfeld gehen": ["laufen", "rennen", "schlendern", "eilen", "spazieren", "stolpern", "humpeln", "marschieren"],
    "dem Wortfeld sagen": ["flüstern", "rufen", "schreien", "erzählen", "antworten", "murmeln", "berichten", "erklären"],
    "dem Wortfeld sehen": ["schauen", "blicken", "beobachten", "gucken", "starren", "betrachten", "glotzen", "zuschauen"],
    "dem Wortfeld essen": ["kauen", "schlucken", "knabbern", "naschen", "futtern", "speisen", "verschlingen", "schmatzen"],
    "dem Wortfeld lachen": ["kichern", "grinsen", "lächeln", "schmunzeln", "prusten", "gackern"],
    "dem Wortfeld Wetter": ["Regen", "Sonne", "Wind", "Nebel", "Gewitter", "Schnee", "Hagel", "Sturm"],
}

SYNONYM = [("beginnen", "anfangen", "v"), ("schauen", "gucken", "v"), ("sprechen", "reden", "v"), ("bekommen", "erhalten", "v"),
           ("brauchen", "benötigen", "v"), ("verstecken", "verbergen", "v"), ("rennen", "sausen", "v"), ("kaputtgehen", "zerbrechen", "v"),
           ("klug", "schlau", "a"), ("schnell", "rasch", "a"), ("leise", "still", "a"), ("toll", "prima", "a"), ("riesig", "gewaltig", "a"),
           ("schwierig", "schwer", "a"), ("froh", "fröhlich", "a"), ("winzig", "sehr klein", "a"), ("ängstlich", "furchtsam", "a"),
           ("Auto", "Wagen", "n"), ("Fahrrad", "Rad", "n"), ("Arzt", "Doktor", "n"), ("Angst", "Furcht", "n"), ("Ende", "Schluss", "n"),
           ("Geschenk", "Präsent", "n"), ("Pferd", "Ross", "n"), ("Junge", "Bub", "n"), ("Fotoapparat", "Kamera", "n")]

NACHSILBE = [("Freiheit", "-heit", "n"), ("Kindheit", "-heit", "n"), ("Gesundheit", "-heit", "n"), ("Krankheit", "-heit", "n"), ("Dunkelheit", "-heit", "n"),
             ("Schönheit", "-heit", "n"), ("Freundlichkeit", "-keit", "n"), ("Sauberkeit", "-keit", "n"), ("Fröhlichkeit", "-keit", "n"),
             ("Müdigkeit", "-keit", "n"), ("Ehrlichkeit", "-keit", "n"), ("Wohnung", "-ung", "n"), ("Rechnung", "-ung", "n"), ("Zeitung", "-ung", "n"),
             ("Hoffnung", "-ung", "n"), ("Übung", "-ung", "n"), ("Meinung", "-ung", "n"), ("Freundschaft", "-schaft", "n"), ("Mannschaft", "-schaft", "n"),
             ("Landschaft", "-schaft", "n"), ("Nachbarschaft", "-schaft", "n"), ("Ergebnis", "-nis", "n"), ("Erlebnis", "-nis", "n"),
             ("Geheimnis", "-nis", "n"), ("Zeugnis", "-nis", "n"),
             ("freundlich", "-lich", "a"), ("herrlich", "-lich", "a"), ("ängstlich", "-lich", "a"), ("glücklich", "-lich", "a"), ("sportlich", "-lich", "a"),
             ("sonnig", "-ig", "a"), ("windig", "-ig", "a"), ("lustig", "-ig", "a"), ("hungrig", "-ig", "a"), ("salzig", "-ig", "a"),
             ("essbar", "-bar", "a"), ("lesbar", "-bar", "a"), ("waschbar", "-bar", "a"), ("furchtbar", "-bar", "a"), ("dankbar", "-bar", "a"),
             ("hilflos", "-los", "a"), ("arbeitslos", "-los", "a"), ("wolkenlos", "-los", "a"), ("kostenlos", "-los", "a"), ("schlaflos", "-los", "a"),
             ("kindisch", "-isch", "a"), ("tierisch", "-isch", "a"), ("launisch", "-isch", "a"), ("neidisch", "-isch", "a")]

VORSILBE = [("verlieren", "ver-", "v"), ("verstecken", "ver-", "v"), ("verkaufen", "ver-", "v"), ("vergessen", "ver-", "v"),
            ("bezahlen", "be-", "v"), ("besuchen", "be-", "v"), ("bemalen", "be-", "v"), ("beginnen", "be-", "v"),
            ("entdecken", "ent-", "v"), ("entfernen", "ent-", "v"), ("entkommen", "ent-", "v"), ("entlaufen", "ent-", "v"),
            ("zerbrechen", "zer-", "v"), ("zerreißen", "zer-", "v"), ("zerschneiden", "zer-", "v"), ("zerdrücken", "zer-", "v"),
            ("abfahren", "ab-", "v"), ("abschreiben", "ab-", "v"), ("anrufen", "an-", "v"), ("anziehen", "an-", "v"),
            ("vorlesen", "vor-", "v"), ("vorbereiten", "vor-", "v"), ("mitkommen", "mit-", "v"), ("mitspielen", "mit-", "v"),
            ("aufräumen", "auf-", "v"), ("aufstehen", "auf-", "v"),
            ("unfreundlich", "un-", "a"), ("ungesund", "un-", "a"), ("unordentlich", "un-", "a"), ("unehrlich", "un-", "a"),
            ("Unglück", "un-", "n"), ("Unordnung", "un-", "n"), ("Misserfolg", "miss-", "n"), ("missverstehen", "miss-", "v")]

SILBE_ART = [("-heit", "macht aus einem Adjektiv ein Nomen"), ("-keit", "macht aus einem Adjektiv ein Nomen (oft nach -ig, -lich)"),
             ("-ung", "macht aus einem Verb ein Nomen"), ("-lich", "macht ein Adjektiv"), ("-bar", "macht aus einem Verb ein Adjektiv: man kann es tun"),
             ("-los", "macht ein Adjektiv: ohne etwas"), ("un-", "macht das Gegenteil"), ("zer-", "zeigt: etwas geht kaputt"), ("ent-", "zeigt: weg oder los")]

PERSON = [("ich", "1. Person Einzahl"), ("du", "2. Person Einzahl"), ("er", "3. Person Einzahl (männlich)"), ("sie (die Frau)", "3. Person Einzahl (weiblich)"),
          ("es", "3. Person Einzahl (sächlich)"), ("wir", "1. Person Mehrzahl"), ("ihr", "2. Person Mehrzahl"), ("sie (die Kinder)", "3. Person Mehrzahl")]

MAERCHEN = [("Es war einmal …", "typischer Märchenanfang"), ("Und wenn sie nicht gestorben sind, dann leben sie noch heute.", "typischer Märchenschluss"),
            ("Drei Wünsche, sieben Zwerge, zwölf Feen", "magische Zahlen im Märchen"), ("Die böse Stiefmutter", "eine böse Figur im Märchen"),
            ("Ein sprechender Frosch", "ein Zaubertier im Märchen"), ("Die Brüder Grimm", "sammelten im 19. Jahrhundert Märchen"),
            ("Der Fuchs und der Rabe", "Tiere mit menschlichen Eigenschaften in der Fabel"), ("Die Lehre am Ende", "die Moral der Fabel"),
            ("Äsop", "erzählte im alten Griechenland Fabeln"), ("Der schlaue Fuchs", "eine typische Fabelfigur"),
            ("Eine Hexe oder ein Zauberer", "eine Figur mit Zauberkräften im Märchen"), ("Ein Königssohn rettet die Prinzessin", "eine typische Märchenhandlung"),
            ("Der Held muss drei Aufgaben lösen", "eine Prüfung im Märchen"), ("Gut und Böse sind klar getrennt", "ein Merkmal der Figuren im Märchen"),
            ("Der stolze Rabe lässt den Käse fallen", "die Handlung einer Fabel"), ("Hochmut kommt vor dem Fall.", "eine typische Lehre einer Fabel"),
            ("Ein Zauberspruch wie Spieglein, Spieglein an der Wand", "ein Zauberspruch im Märchen"), ("Ein verwunschener Wald oder ein Schloss", "ein typischer Ort im Märchen"),
            ("Jean de La Fontaine", "ein französischer Fabeldichter"), ("Der Löwe als König der Tiere", "ein Tier mit einer typischen Rolle in der Fabel")]
TEXTSORT_GRUPPE = {
    "den Märchen": ["Rotkäppchen", "Hänsel und Gretel", "Schneewittchen", "Frau Holle", "Der Froschkönig", "Aschenputtel", "Dornröschen", "Rapunzel", "Rumpelstilzchen",
                  "Die Bremer Stadtmusikanten", "Der Wolf und die sieben Geißlein", "Tischlein, deck dich!", "Die Sterntaler", "Brüderchen und Schwesterchen"],
    "den Fabeln": ["Der Fuchs und der Rabe", "Der Fuchs und der Storch", "Die Grille und die Ameise", "Der Löwe und die Maus", "Der Wolf und das Lamm", "Die Stadtmaus und die Feldmaus", "Der Fuchs und die Trauben",
                   "Die Schildkröte und der Hase", "Der Wolf und der Kranich", "Der Frosch und der Ochse", "Die Ameise und die Taube"],
}
