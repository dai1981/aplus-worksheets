# -*- coding: utf-8 -*-
"""Vocabulary for DTZ / Goethe B1: words and definitions by theme, words in context,
Nomen-Verb-Verbindungen, word formation, synonyms and opposites."""
from de_b1_c import mc, gap, FN, MN, near

# theme -> [(word with article, definition)]
DEF = {
    "wohnen": [("die Miete", "das Geld, das man jeden Monat für die Wohnung bezahlt"), ("die Kaution", "Geld, das man beim Einzug als Sicherheit bezahlt"),
               ("die Nebenkosten", "Kosten für Wasser, Heizung und Müll zusätzlich zur Miete"), ("der Vermieter", "die Person, der die Wohnung gehört"),
               ("der Mietvertrag", "das Dokument mit den Regeln für das Wohnen in einer Wohnung"), ("der Hausmeister", "die Person, die im Haus kleine Reparaturen macht"),
               ("das Treppenhaus", "der Teil des Hauses mit den Treppen"), ("der Keller", "der Raum unter dem Haus, oft für alte Sachen"),
               ("die Hausordnung", "die Regeln für alle Bewohner eines Hauses"), ("die Ruhezeit", "die Zeit, in der man keinen Lärm machen soll"),
               ("der Umzug", "der Wechsel in eine neue Wohnung"), ("die Einbauküche", "eine Küche, die schon fest in der Wohnung ist"),
               ("die Wohngemeinschaft", "mehrere Personen teilen sich eine Wohnung"), ("der Sperrmüll", "große Sachen wie alte Möbel, die man wegwirft")],
    "arbeit": [("der Arbeitsvertrag", "das Dokument mit Lohn, Arbeitszeit und Urlaub"), ("die Probezeit", "die ersten Monate in einer neuen Stelle"),
               ("das Gehalt", "das Geld, das man jeden Monat für die Arbeit bekommt"), ("die Kündigung", "das Ende eines Vertrags"),
               ("die Bewerbung", "die Unterlagen, mit denen man sich um eine Stelle bemüht"), ("der Lebenslauf", "eine Liste mit Schule, Ausbildung und Berufserfahrung"),
               ("die Überstunden", "Stunden, die man mehr als normal arbeitet"), ("die Schicht", "eine feste Arbeitszeit, z. B. am Morgen oder in der Nacht"),
               ("der Betriebsrat", "eine Gruppe, die die Interessen der Mitarbeiter vertritt"), ("die Ausbildung", "der Weg zu einem Beruf in Betrieb und Berufsschule"),
               ("das Vorstellungsgespräch", "ein Treffen mit der Firma vor der Einstellung"), ("der Urlaubsantrag", "ein Formular, mit dem man freie Tage beantragt"),
               ("die Teilzeit", "man arbeitet weniger Stunden als normal"), ("der Kollege", "eine Person, die in derselben Firma arbeitet")],
    "behoerde": [("der Antrag", "ein Formular, mit dem man bei einem Amt etwas möchte"), ("die Anmeldung", "man sagt dem Bürgeramt die neue Adresse"),
                 ("der Ausweis", "ein Dokument mit Foto, das zeigt, wer man ist"), ("die Unterschrift", "der eigene Name, mit der Hand geschrieben"),
                 ("die Frist", "die Zeit, bis wann man etwas erledigen muss"), ("die Behörde", "ein öffentliches Amt, z. B. das Bürgeramt"),
                 ("die Aufenthaltserlaubnis", "das Dokument, das erlaubt, in Deutschland zu leben"), ("die Wartenummer", "eine Nummer, mit der man im Amt aufgerufen wird"),
                 ("die Bescheinigung", "ein Papier, das etwas offiziell bestätigt"), ("die Gebühr", "Geld, das man für einen Service des Amtes bezahlt"),
                 ("die Steuer", "Geld, das man an den Staat bezahlt"), ("die Versicherung", "eine Firma, die bei einem Schaden Geld bezahlt"),
                 ("das Kindergeld", "Geld vom Staat für Familien mit Kindern"), ("der Bescheid", "die schriftliche Entscheidung eines Amtes")],
    "gesundheit": [("die Krankenkasse", "die Versicherung, die den Arzt und die Medikamente bezahlt"), ("das Rezept", "ein Papier vom Arzt für Medikamente aus der Apotheke"),
                   ("die Krankmeldung", "das Papier vom Arzt für den Arbeitgeber"), ("die Sprechstunde", "die Zeit, in der der Arzt Patienten empfängt"),
                   ("die Überweisung", "ein Papier, mit dem man zu einem anderen Arzt geht"), ("der Notdienst", "Ärzte oder Apotheken, die nachts und am Wochenende helfen"),
                   ("die Versichertenkarte", "eine Karte, die man beim Arzt zeigt"), ("die Nebenwirkung", "eine unerwünschte Wirkung eines Medikaments"),
                   ("die Impfung", "eine Spritze, die vor einer Krankheit schützt"), ("das Wartezimmer", "der Raum, in dem die Patienten warten"),
                   ("die Untersuchung", "der Arzt prüft, ob der Körper gesund ist"), ("die Apotheke", "ein Geschäft für Medikamente"),
                   ("der Facharzt", "ein Arzt für ein spezielles Gebiet"), ("die Notaufnahme", "der Teil des Krankenhauses für Notfälle")],
    "einkaufen": [("die Quittung", "ein Papier, das zeigt, was man bezahlt hat"), ("das Sonderangebot", "eine Ware, die für kurze Zeit billiger ist"),
                  ("der Umtausch", "man gibt eine Ware zurück und bekommt eine andere"), ("die Garantie", "der Verkäufer repariert das Gerät kostenlos, wenn es kaputtgeht"),
                  ("die Lieferung", "die Ware wird zu einem nach Hause gebracht"), ("die Kasse", "der Ort im Geschäft, wo man bezahlt"),
                  ("die Größe", "zeigt, ob ein Kleidungsstück passt, z. B. M oder L"), ("die Umkleidekabine", "ein kleiner Raum, in dem man Kleidung anprobiert"),
                  ("der Rabatt", "ein Preisnachlass, z. B. 20 Prozent"), ("das Pfand", "Geld, das man für leere Flaschen zurückbekommt"),
                  ("die Öffnungszeiten", "die Zeiten, in denen ein Geschäft offen ist"), ("die Rechnung", "ein Papier, auf dem steht, wie viel man bezahlen muss"),
                  ("der Kassenbon", "ein kleiner Zettel von der Kasse"), ("die Bestellung", "man sagt einem Geschäft, welche Ware man haben möchte")],
    "verkehr": [("die Fahrkarte", "ein Ticket für Bus oder Bahn"), ("die Verspätung", "der Zug kommt später als geplant"), ("der Anschluss", "der nächste Zug, in den man umsteigt"),
                ("das Gleis", "der Ort am Bahnhof, wo der Zug hält"), ("die Haltestelle", "der Ort, an dem der Bus hält"), ("der Fahrplan", "eine Liste mit den Abfahrtszeiten"),
                ("die Umleitung", "ein anderer Weg, weil die Straße gesperrt ist"), ("der Stau", "viele Autos stehen auf der Straße und kommen nicht weiter"),
                ("die Monatskarte", "ein Ticket, das einen Monat lang gilt"), ("der Führerschein", "das Dokument, das erlaubt, Auto zu fahren"),
                ("die Ampel", "ein Licht in Rot, Gelb und Grün an der Straße"), ("der Fahrradweg", "ein Weg nur für Fahrräder"),
                ("die Baustelle", "dort wird an einer Straße oder einem Haus gebaut"), ("der Bahnsteig", "dort steht man und wartet auf den Zug")],
    "schule": [("der Elternabend", "ein Treffen von Lehrern und Eltern am Abend"), ("das Zeugnis", "ein Papier mit den Noten am Ende des Schuljahrs"),
               ("die Note", "eine Zahl von 1 bis 6 für eine Leistung in der Schule"), ("die Hausaufgabe", "eine Aufgabe, die man zu Hause macht"),
               ("der Stundenplan", "eine Liste mit den Fächern für jeden Tag"), ("die Kita", "ein Ort, an dem kleine Kinder tagsüber betreut werden"),
               ("die Ferien", "die freie Zeit ohne Schule"), ("der Klassenlehrer", "der Lehrer, der für eine Klasse verantwortlich ist"),
               ("die Klassenfahrt", "eine Reise mit der ganzen Klasse"), ("die Betreuung", "jemand passt auf die Kinder auf"),
               ("der Ausflug", "eine kurze Reise für einen Tag"), ("die Anmeldung zur Schule", "man meldet sein Kind bei einer Schule an"),
               ("die Pause", "eine kurze Zeit zwischen zwei Stunden"), ("das Fach", "ein Thema in der Schule, z. B. Mathematik")],
    "freizeit": [("der Verein", "eine Gruppe von Menschen mit einem gemeinsamen Hobby"), ("der Mitgliedsbeitrag", "Geld, das man jedes Jahr für einen Verein bezahlt"),
                 ("die Volkshochschule", "eine Schule mit Kursen für Erwachsene"), ("die Eintrittskarte", "ein Ticket für ein Konzert oder Museum"),
                 ("die Ermäßigung", "ein niedrigerer Preis für Schüler oder Rentner"), ("das Ehrenamt", "eine Arbeit, für die man kein Geld bekommt"),
                 ("die Ausstellung", "dort zeigt ein Museum Bilder oder Objekte"), ("der Spielplatz", "ein Platz mit Schaukeln und Sandkasten für Kinder"),
                 ("das Schwimmbad", "ein Ort mit Becken zum Schwimmen"), ("die Wanderung", "ein langer Spaziergang in der Natur"),
                 ("die Bibliothek", "dort kann man Bücher ausleihen"), ("die Sporthalle", "ein großes Gebäude für Sport"),
                 ("die Anmeldung zum Kurs", "man sagt der Schule, dass man am Kurs teilnimmt"), ("das Fest", "eine Feier, z. B. ein Straßenfest")],
}
THEME_DE = dict(wohnen="Wohnen", arbeit="Arbeit", behoerde="Ämter und Behörden", gesundheit="Gesundheit", einkaufen="Einkaufen",
                verkehr="Verkehr", schule="Schule und Kita", freizeit="Freizeit")


def def_maker(themes):
    rows = [(w, d, t) for t in themes for w, d in DEF[t]]

    def mk(R, lv):
        w, d, t = R.choice(rows)
        same = [x for x in rows if x[2] == t and x[0] != w]
        if R.random() < 0.5:
            wr = [x[1] for x in near(R, (w, d, t), same, 3)] if False else [x[1] for x in R.sample(same, 3)]
            return mc("Was bedeutet <b>%s</b>?" % w, d, wr, "%s: %s." % (w, d))
        wr = [x[0] for x in R.sample(same, 3)]
        return mc("Welches Wort passt? <i>%s</i>" % d, w, wr, "%s: %s." % (w, d))
    return mk


# words in context: (sentence with ____, answer, [wrong words that do not fit])
CTX = [
    ("Ich muss die ____ für die Wohnung immer am Monatsanfang bezahlen.", "Miete", ["Kaution", "Rechnung", "Gebühr"]),
    ("Beim Einzug bezahlt man oft drei Monatsmieten als ____.", "Kaution", ["Nebenkosten", "Rabatt", "Steuer"]),
    ("Die Heizung ist kaputt. Ich rufe den ____ an.", "Hausmeister", ["Briefträger", "Kollegen", "Kassierer"]),
    ("Nach 22 Uhr beginnt die Nachtruhe. Bitte machen Sie keinen ____.", "Lärm", ["Müll", "Umzug", "Termin"]),
    ("Alte Möbel stellt man zum ____ auf die Straße.", "Sperrmüll", ["Biomüll", "Altpapier", "Pfand"]),
    ("Den ____ für die neue Stelle unterschreibe ich morgen.", "Arbeitsvertrag", ["Lebenslauf", "Kassenbon", "Fahrplan"]),
    ("In den ersten sechs Monaten ist ____, danach ist der Vertrag unbefristet.", "Probezeit", ["Ruhezeit", "Freizeit", "Mittagszeit"]),
    ("Diese Woche habe ich zehn ____ gemacht, weil ein Kollege krank war.", "Überstunden", ["Hausaufgaben", "Ferien", "Pausen"]),
    ("Für die ____ brauche ich einen Lebenslauf und ein Foto.", "Bewerbung", ["Anmeldung", "Kündigung", "Lieferung"]),
    ("Morgen habe ich ein ____ bei einer großen Firma.", "Vorstellungsgespräch", ["Wartezimmer", "Zeugnis", "Sonderangebot"]),
    ("Ich arbeite nur 20 Stunden pro Woche, also in ____.", "Teilzeit", ["Probezeit", "Schicht", "Pause"]),
    ("Nach dem Umzug muss man sich innerhalb von zwei Wochen beim Bürgeramt ____.", "anmelden", ["abmelden", "anrufen", "einkaufen"]),
    ("Bitte vergessen Sie nicht die ____ unten auf dem Formular.", "Unterschrift", ["Überweisung", "Quittung", "Haltestelle"]),
    ("Den Antrag müssen Sie bis zum 30. Juni abgeben. Das ist die ____.", "Frist", ["Gebühr", "Garantie", "Pause"]),
    ("Für den neuen Pass bezahlt man eine ____ von 70 Euro.", "Gebühr", ["Kaution", "Miete", "Strafe"]),
    ("Im Amt zieht man zuerst eine ____ und wartet.", "Wartenummer", ["Hausnummer", "Telefonnummer", "Fahrkarte"]),
    ("Der Arzt hat mir ein ____ für ein Medikament gegeben.", "Rezept", ["Zeugnis", "Ticket", "Formular"]),
    ("Mit dem Rezept geht man in die ____.", "Apotheke", ["Bibliothek", "Bäckerei", "Werkstatt"]),
    ("Beim Arzt muss man die ____ zeigen.", "Versichertenkarte", ["Monatskarte", "Eintrittskarte", "Postkarte"]),
    ("Die Hausärztin schreibt mir eine ____ zum Hautarzt.", "Überweisung", ["Kündigung", "Einladung", "Lieferung"]),
    ("Am Wochenende hat nur die Apotheke mit ____ geöffnet.", "Notdienst", ["Sonderangebot", "Ruhetag", "Rabatt"]),
    ("Das Medikament kann Müdigkeit als ____ haben.", "Nebenwirkung", ["Nebenkosten", "Nebensache", "Nachricht"]),
    ("Heben Sie die ____ auf, falls Sie den Pullover umtauschen möchten.", "Quittung", ["Hausordnung", "Bescheinigung", "Monatskarte"]),
    ("Diese Woche sind Tomaten im ____: ein Kilo kostet nur 1,49 Euro.", "Sonderangebot", ["Umtausch", "Pfand", "Notdienst"]),
    ("Der Fernseher hat zwei Jahre ____. Die Reparatur ist kostenlos.", "Garantie", ["Gebühr", "Frist", "Probezeit"]),
    ("Für jede leere Flasche bekommt man 25 Cent ____ zurück.", "Pfand", ["Rabatt", "Steuer", "Kaution"]),
    ("Die Hose ist zu klein. Haben Sie sie eine ____ größer?", "Nummer", ["Farbe", "Kasse", "Rechnung"]),
    ("Der Zug hat 20 Minuten ____. Ich verpasse meinen Anschluss.", "Verspätung", ["Umleitung", "Baustelle", "Abfahrt"]),
    ("Der ICE nach Hamburg fährt heute von ____ 7.", "Gleis", ["Haltestelle", "Ausgang", "Station"]),
    ("Wegen einer Baustelle fährt der Bus eine ____.", "Umleitung", ["Verspätung", "Haltestelle", "Fahrkarte"]),
    ("Ich fahre jeden Tag mit der Bahn, deshalb kaufe ich eine ____.", "Monatskarte", ["Postkarte", "Eintrittskarte", "Speisekarte"]),
    ("Auf der Autobahn war ein langer ____. Ich bin zu spät gekommen.", "Stau", ["Stuhl", "Strand", "Start"]),
    ("Bei Rot muss man an der ____ warten.", "Ampel", ["Kasse", "Haltestelle", "Baustelle"]),
    ("Am Donnerstag ist ____. Die Lehrerin möchte mit allen Eltern sprechen.", "Elternabend", ["Wandertag", "Feiertag", "Ruhetag"]),
    ("Am Ende des Schuljahrs bekommen die Kinder ein ____.", "Zeugnis", ["Rezept", "Geschenk", "Formular"]),
    ("Unsere Tochter ist drei Jahre alt und geht in die ____.", "Kita", ["Volkshochschule", "Universität", "Berufsschule"]),
    ("Im Sommer haben die Kinder sechs Wochen ____.", "Ferien", ["Pause", "Freizeit", "Feierabend"]),
    ("Die Klasse 7b macht eine ____ an die Ostsee.", "Klassenfahrt", ["Hausaufgabe", "Anmeldung", "Sprechstunde"]),
    ("Ich bin Mitglied in einem ____ und spiele dort jeden Dienstag Tischtennis.", "Verein", ["Amt", "Betrieb", "Geschäft"]),
    ("Schüler und Rentner bekommen im Museum eine ____.", "Ermäßigung", ["Kaution", "Gebühr", "Kündigung"]),
    ("Sie hilft jeden Samstag in der Kleiderkammer, ohne Geld. Das ist ein ____.", "Ehrenamt", ["Hobby", "Beruf", "Nebenjob"]),
    ("In der ____ kann man kostenlos Bücher ausleihen.", "Bibliothek", ["Buchhandlung", "Apotheke", "Werkstatt"]),
    ("Die ____ im Rathaus zeigt alte Fotos von der Stadt.", "Ausstellung", ["Anmeldung", "Bestellung", "Vorstellung"]),
    ("Bitte füllen Sie das ____ vollständig aus.", "Formular", ["Zeugnis", "Gleis", "Rezept"]),
    ("Er hat seinen Job verloren und bekommt jetzt ____.", "Arbeitslosengeld", ["Kindergeld", "Taschengeld", "Trinkgeld"]),
    ("Im Restaurant gibt man in Deutschland oft etwa zehn Prozent ____.", "Trinkgeld", ["Pfand", "Steuer", "Rabatt"]),
    ("Ich habe meinen Schlüssel ____. Jetzt komme ich nicht in die Wohnung.", "verloren", ["gefunden", "bekommen", "geschlossen"]),
    ("Der Kurs ist voll. Ich stehe auf der ____.", "Warteliste", ["Einkaufsliste", "Speisekarte", "Rechnung"]),
    ("Bitte ____ Sie den Termin ab, wenn Sie nicht kommen können.", "sagen", ["machen", "nehmen", "holen"]),
    ("Kannst du mir 20 Euro ____? Ich gebe sie dir morgen zurück.", "leihen", ["schenken", "bezahlen", "verdienen"]),
    ("Ich möchte die Jacke ____. Sie ist mir zu groß.", "umtauschen", ["anziehen", "ausleihen", "bestellen"]),
    ("Der Kühlschrank ist leer. Ich muss noch ____.", "einkaufen", ["aufräumen", "umziehen", "abholen"]),
    ("Um 8 Uhr muss ich die Kinder von der Kita ____.", "abholen", ["abgeben", "anmelden", "aufheben"]),
    ("Kannst du bitte den Müll ____? Der Eimer ist voll.", "rausbringen", ["reinbringen", "mitbringen", "anbringen"]),
    ("Ich habe mich ____ – ich habe Fieber und Husten.", "erkältet", ["entschuldigt", "beschwert", "verabredet"]),
    ("Im Supermarkt an der Ecke ist alles sehr ____. Ich kaufe lieber auf dem Markt.", "teuer", ["frisch", "billig", "günstig"]),
    ("Die Wohnung ist hell, groß und ____: nur fünf Minuten bis zum Bahnhof.", "zentral", ["dunkel", "laut", "teuer"]),
    ("Der Arzt ist heute sehr ____. Sie müssen etwa eine Stunde warten.", "beschäftigt", ["freundlich", "pünktlich", "zufrieden"]),
]


def ctx_maker(R, lv):
    s, a, wr = R.choice(CTX)
    return mc("Welches Wort passt? " + gap(s), a, wr, s.replace("____", a))


# Nomen-Verb-Verbindungen: (noun phrase, infinitive, er-form, partizip, meaning, wrong verbs)
NVV = [("einen Antrag", "stellen", "stellt", "gestellt", "etwas offiziell beantragen", ["machen", "geben", "legen"]),
       ("eine Entscheidung", "treffen", "trifft", "getroffen", "sich entscheiden", ["machen", "nehmen", "stellen"]),
       ("eine Frage", "stellen", "stellt", "gestellt", "fragen", ["machen", "sagen", "legen"]),
       ("Bescheid", "geben", "gibt", "gegeben", "informieren", ["sagen", "machen", "stellen"]),
       ("einen Termin", "vereinbaren", "vereinbart", "vereinbart", "einen Termin ausmachen", ["treffen", "stellen", "geben"]),
       ("Rücksicht", "nehmen", "nimmt", "genommen", "an andere denken", ["geben", "machen", "halten"]),
       ("Platz", "nehmen", "nimmt", "genommen", "sich setzen", ["machen", "stellen", "geben"]),
       ("einen Vorschlag", "machen", "macht", "gemacht", "etwas vorschlagen", ["stellen", "geben", "nehmen"]),
       ("Abschied", "nehmen", "nimmt", "genommen", "sich verabschieden", ["machen", "geben", "halten"]),
       ("eine Rolle", "spielen", "spielt", "gespielt", "wichtig sein", ["machen", "haben", "geben"]),
       ("in Kontakt", "bleiben", "bleibt", "geblieben", "weiter Kontakt haben", ["sein", "halten", "stellen"]),
       ("Kontakt", "aufnehmen", "nimmt … auf", "aufgenommen", "sich zum ersten Mal melden", ["aufmachen", "aufstellen", "aufgeben"]),
       ("einen Fehler", "machen", "macht", "gemacht", "sich irren", ["tun", "stellen", "nehmen"]),
       ("eine Pause", "machen", "macht", "gemacht", "kurz aufhören zu arbeiten", ["nehmen", "halten", "stellen"]),
       ("Sport", "treiben", "treibt", "getrieben", "Sport machen", ["führen", "halten", "geben"]),
       ("einen Rat", "geben", "gibt", "gegeben", "raten", ["sagen", "stellen", "nehmen"]),
       ("Hilfe", "leisten", "leistet", "geleistet", "helfen", ["machen", "geben", "stellen"]),
       ("einen Unfall", "haben", "hat", "gehabt", "in einen Unfall verwickelt sein", ["machen", "nehmen", "geben"]),
       ("zur Verfügung", "stehen", "steht", "gestanden", "verfügbar sein", ["liegen", "sein", "stellen"]),
       ("in Ordnung", "bringen", "bringt", "gebracht", "reparieren, ordnen", ["machen", "stellen", "setzen"]),
       ("Verantwortung", "übernehmen", "übernimmt", "übernommen", "verantwortlich sein", ["machen", "geben", "halten"]),
       ("einen Kompromiss", "schließen", "schließt", "geschlossen", "sich einigen", ["machen", "treffen", "stellen"]),
       ("eine Rechnung", "bezahlen", "bezahlt", "bezahlt", "das Geld überweisen", ["machen", "geben", "nehmen"]),
       ("Wert", "legen", "legt", "gelegt", "etwas wichtig finden", ["stellen", "machen", "setzen"]),
       ("eine Prüfung", "ablegen", "legt … ab", "abgelegt", "eine Prüfung machen", ["abstellen", "abgeben", "abnehmen"]),
       ("Anzeige", "erstatten", "erstattet", "erstattet", "der Polizei eine Straftat melden", ["machen", "stellen", "geben"]),
       ("einen Vertrag", "abschließen", "schließt … ab", "abgeschlossen", "einen Vertrag unterschreiben", ["abmachen", "abgeben", "aufmachen"]),
       ("ein Gespräch", "führen", "führt", "geführt", "miteinander sprechen", ["machen", "halten", "treiben"]),
       ("Kritik", "üben", "übt", "geübt", "kritisieren", ["machen", "geben", "stellen"]),
       ("einen Eindruck", "machen", "macht", "gemacht", "auf andere wirken", ["geben", "stellen", "nehmen"]),
       ("die Geduld", "verlieren", "verliert", "verloren", "ungeduldig werden", ["vergessen", "lassen", "geben"]),
       ("Bescheid", "wissen", "weiß", "gewusst", "informiert sein", ["kennen", "haben", "geben"]),
       ("einen Spaziergang", "machen", "macht", "gemacht", "spazieren gehen", ["gehen", "nehmen", "treiben"]),
       ("Angst", "haben", "hat", "gehabt", "sich fürchten", ["machen", "nehmen", "sein"]),
       ("Erfahrungen", "sammeln", "sammelt", "gesammelt", "etwas erleben und lernen", ["machen", "nehmen", "geben"]),
       ("eine Lösung", "finden", "findet", "gefunden", "ein Problem lösen", ["machen", "stellen", "treffen"])]
NVV_CTX = ["Wir müssen bis Freitag ____.", "Kannst du mir bitte ____?", "Morgen möchte ich ____.", "Es ist wichtig, ____.", "Ich habe vor, ____."]


def nvv_maker(R, lv):
    n, inf, er, pp, mean, wr = R.choice(NVV)
    k = R.random()
    nm = R.choice(FN + MN)
    if k < 0.35:
        return mc("Welches Verb passt? <b>%s ____</b> (= %s)" % (n, mean), inf, wr, "Die feste Verbindung heißt „%s %s“ (= %s)." % (n, inf, mean))
    if k < 0.7:
        if "…" in er:
            v1, v2 = er.split(" … ")
            s_ = "%s %s heute %s %s." % (nm, v1, n, v2)
            good = v1
            wrf = [{"machen": "macht", "stellen": "stellt", "geben": "gibt", "nehmen": "nimmt", "halten": "hält", "treffen": "trifft", "setzen": "setzt",
                    "legen": "legt", "sein": "ist", "haben": "hat", "führen": "führt", "treiben": "treibt", "tun": "tut", "lassen": "lässt",
                    "vergessen": "vergisst", "kennen": "kennt", "gehen": "geht", "liegen": "liegt", "sagen": "sagt"}.get(w, w) for w in wr]
            wrf = [w.replace("auf", "").replace("ab", "") or w for w in wr]
            wrf = [{"mach": "macht", "stell": "stellt", "geb": "gibt", "nehm": "nimmt"}.get(w[:-2] if w.endswith("en") else w, w) for w in wrf]
            q = s_.replace(" " + v1 + " ", " ____ ", 1)
            return mc("Welches Verb passt? " + gap(q), good, [x for x in wrf if x != good] + ["macht", "stellt", "gibt"], "„%s %s“ (= %s)." % (n, inf, mean))
        good = pp
        s_ = "%s hat letzte Woche %s ____." % (nm, n) if inf not in ("bleiben", "stehen") else None
        if not s_:
            return None
        if inf == "aufnehmen" or inf == "ablegen" or inf == "abschließen":
            pass
        PPW = {"machen": "gemacht", "stellen": "gestellt", "geben": "gegeben", "nehmen": "genommen", "halten": "gehalten", "treffen": "getroffen",
               "setzen": "gesetzt", "legen": "gelegt", "sein": "gewesen", "haben": "gehabt", "führen": "geführt", "treiben": "getrieben", "tun": "getan",
               "lassen": "gelassen", "vergessen": "vergessen", "kennen": "gekannt", "gehen": "gegangen", "liegen": "gelegen", "sagen": "gesagt",
               "aufmachen": "aufgemacht", "aufstellen": "aufgestellt", "aufgeben": "aufgegeben", "abstellen": "abgestellt", "abgeben": "abgegeben",
               "abnehmen": "abgenommen", "abmachen": "abgemacht"}
        return mc("Welches Partizip passt? " + gap(s_), good, [PPW.get(w, w) for w in wr], "„%s %s“ → Perfekt: hat %s %s." % (n, inf, n, pp))
    meanings = [x[4] for x in NVV if x[4] != mean]
    R.shuffle(meanings)
    return mc("Was bedeutet <b>%s %s</b>?" % (n, inf), mean, meanings, "„%s %s“ bedeutet: %s." % (n, inf, mean))


# word formation
NOMEN = [("wohnen", "die Wohnung"), ("lösen", "die Lösung"), ("bestellen", "die Bestellung"), ("einladen", "die Einladung"), ("erklären", "die Erklärung"),
         ("bewerben", "die Bewerbung"), ("entscheiden", "die Entscheidung"), ("erfahren", "die Erfahrung"), ("anmelden", "die Anmeldung"), ("üben", "die Übung"),
         ("rechnen", "die Rechnung"), ("öffnen", "die Öffnung"), ("beraten", "die Beratung"), ("zahlen", "die Zahlung"), ("prüfen", "die Prüfung"),
         ("frei", "die Freiheit"), ("gesund", "die Gesundheit"), ("krank", "die Krankheit"), ("sicher", "die Sicherheit"), ("schön", "die Schönheit"),
         ("pünktlich", "die Pünktlichkeit"), ("freundlich", "die Freundlichkeit"), ("möglich", "die Möglichkeit"), ("schwierig", "die Schwierigkeit"),
         ("ehrlich", "die Ehrlichkeit"), ("gleich", "die Gleichheit"), ("zufrieden", "die Zufriedenheit"), ("einsam", "die Einsamkeit"),
         ("Freund", "die Freundschaft"), ("Nachbar", "die Nachbarschaft"), ("Mann", "die Mannschaft"), ("wissen", "die Wissenschaft"),
         ("fahren", "die Fahrt"), ("ankommen", "die Ankunft"), ("abfahren", "die Abfahrt"), ("helfen", "die Hilfe"), ("fragen", "die Frage"),
         ("arbeiten", "die Arbeit"), ("sprechen", "die Sprache"), ("besuchen", "der Besuch"), ("anrufen", "der Anruf"), ("beginnen", "der Beginn"),
         ("verkaufen", "der Verkauf"), ("schlafen", "der Schlaf"), ("träumen", "der Traum"), ("kaufen", "der Kauf"), ("fliegen", "der Flug")]
ADJ_FROM = [("die Freude", "freundlich"), ("die Gesundheit", "gesund"), ("das Glück", "glücklich"), ("die Sonne", "sonnig"), ("der Regen", "regnerisch"),
            ("der Wind", "windig"), ("die Ruhe", "ruhig"), ("die Mode", "modisch"), ("der Sport", "sportlich"), ("die Gefahr", "gefährlich"),
            ("der Erfolg", "erfolgreich"), ("die Hilfe", "hilfsbereit"), ("der Durst", "durstig"), ("der Hunger", "hungrig"), ("die Ehrlichkeit", "ehrlich"),
            ("die Kälte", "kalt"), ("die Pünktlichkeit", "pünktlich"), ("der Ärger", "ärgerlich"), ("die Wolke", "wolkig"), ("die Praxis", "praktisch")]
UN = [("freundlich", "unfreundlich"), ("pünktlich", "unpünktlich"), ("bequem", "unbequem"), ("zufrieden", "unzufrieden"), ("ehrlich", "unehrlich"),
      ("möglich", "unmöglich"), ("wichtig", "unwichtig"), ("gesund", "ungesund"), ("sicher", "unsicher"), ("glücklich", "unglücklich"),
      ("ordentlich", "unordentlich"), ("bekannt", "unbekannt"), ("praktisch", "unpraktisch"), ("abhängig", "unabhängig"), ("höflich", "unhöflich")]
COMP = [("die Haustür", "die"), ("der Schreibtisch", "der"), ("das Kinderzimmer", "das"), ("die Bushaltestelle", "die"), ("der Kühlschrank", "der"),
        ("das Fußballspiel", "das"), ("die Geburtstagsparty", "die"), ("der Wohnungsschlüssel", "der"), ("das Wochenende", "das"), ("die Arbeitszeit", "die"),
        ("der Arbeitsvertrag", "der"), ("das Schlafzimmer", "das"), ("die Telefonnummer", "die"), ("der Kindergarten", "der"), ("das Krankenhaus", "das"),
        ("die Hausaufgabe", "die"), ("der Hausmeister", "der"), ("das Hallenbad", "das"), ("die Sprachschule", "die"), ("der Fahrradweg", "der"),
        ("das Lieblingsessen", "das"), ("die Küchenlampe", "die"), ("der Taschenrechner", "der"), ("das Zugticket", "das")]


def wortbildung(R, lv):
    k = R.random()
    if k < 0.35:
        base, n = R.choice(NOMEN)
        art, noun = n.split()
        alt = [n2 for b2, n2 in NOMEN if n2 != n]
        forms = {noun + "en", noun[:-1] if noun.endswith("e") else noun + "e", base.capitalize() + "ung" if not noun.endswith("ung") else base.capitalize() + "heit"}
        wr = [w for w in forms if w != noun]
        wr = ["%s %s" % (art, w) for w in wr] + [a for a in alt if a.split()[0] != art][:2]
        return mc("Welches Nomen gehört zu <b>%s</b>?" % base, n, wr, "%s → %s." % (base, n))
    if k < 0.55:
        n, adj = R.choice(ADJ_FROM)
        stem = adj
        wr = [w for w in {adj + "lich" if not adj.endswith("lich") else adj[:-4] + "ig", adj.rstrip("ig") + "isch", adj + "ig" if not adj.endswith("ig") else adj[:-2] + "lich"} if w != adj]
        wr += [a for _, a in ADJ_FROM if a != adj][:3]
        return mc("Welches Adjektiv gehört zu <b>%s</b>?" % n, adj, wr, "%s → %s." % (n, adj))
    if k < 0.75:
        a, neg = R.choice(UN)
        stem = a
        wr = ["nicht" + a, "miss" + a, "ent" + a, "ohne" + a] if True else []
        return mc("Was ist das Gegenteil von <b>%s</b>?" % a, neg, wr, "Mit „un-“: %s → %s." % (a, neg))
    w, art = R.choice(COMP)
    noun = w.split()[1]
    return mc("Welcher Artikel passt? <b>____ %s</b>" % noun, art, [x for x in ["der", "die", "das"] if x != art] + ["den"], "Bei zusammengesetzten Nomen bestimmt das letzte Wort den Artikel: %s." % w)


SYN = [("beginnen", "anfangen", ["aufhören", "beenden", "aufstehen"]), ("schnell", "rasch", ["langsam", "spät", "ruhig"]), ("bekommen", "erhalten", ["geben", "schicken", "verlieren"]),
       ("gern", "mit Freude", ["ungern", "selten", "nie"]), ("kaufen", "erwerben", ["verkaufen", "leihen", "bezahlen"]), ("schauen", "sehen", ["hören", "riechen", "fühlen"]),
       ("billig", "günstig", ["teuer", "kostenlos", "wertvoll"]), ("prima", "toll", ["schlecht", "normal", "langweilig"]), ("der Job", "die Stelle", ["die Stadt", "der Urlaub", "die Schule"]),
       ("reparieren", "in Ordnung bringen", ["kaputtmachen", "wegwerfen", "kaufen"]), ("sofort", "gleich", ["später", "nie", "manchmal"]), ("die Arbeitsstelle", "der Arbeitsplatz", ["der Spielplatz", "der Parkplatz", "der Sitzplatz"]),
       ("telefonieren", "anrufen", ["anmelden", "anfangen", "ankommen"]), ("der Termin", "die Verabredung", ["die Adresse", "die Rechnung", "die Pause"]),
       ("traurig", "unglücklich", ["fröhlich", "zufrieden", "müde"]), ("ungefähr", "etwa", ["genau", "immer", "sicher"]), ("beenden", "abschließen", ["anfangen", "öffnen", "beginnen"]),
       ("verstehen", "begreifen", ["vergessen", "erklären", "fragen"]), ("helfen", "unterstützen", ["stören", "warten", "verbieten"]), ("das Problem", "die Schwierigkeit", ["die Lösung", "die Antwort", "der Erfolg"])]
ANT = [("früh", "spät"), ("laut", "leise"), ("hell", "dunkel"), ("voll", "leer"), ("teuer", "billig"), ("schwer", "leicht"), ("alt", "neu"), ("dick", "dünn"),
       ("öffnen", "schließen"), ("ankommen", "abfahren"), ("gewinnen", "verlieren"), ("einschalten", "ausschalten"), ("einsteigen", "aussteigen"), ("kaufen", "verkaufen"),
       ("der Anfang", "das Ende"), ("die Abfahrt", "die Ankunft"), ("erlauben", "verbieten"), ("sich anmelden", "sich abmelden"), ("fleißig", "faul"), ("eng", "weit"),
       ("nass", "trocken"), ("sauber", "schmutzig"), ("ehrlich", "unehrlich"), ("immer", "nie"), ("vorne", "hinten"), ("lachen", "weinen")]


def synant(R, lv):
    if R.random() < 0.5:
        a, b, wr = R.choice(SYN)
        return mc("Welches Wort hat (fast) die gleiche Bedeutung wie <b>%s</b>?" % a, b, wr, "%s = %s." % (a, b))
    a, b = R.choice(ANT)
    if R.random() < 0.5:
        a, b = b, a
    pool = [x for p in ANT for x in p if x not in (a, b)]
    kind = lambda w: "n" if w.startswith(("der ", "die ", "das ")) else ("v" if w.startswith("sich ") or (w.endswith("en") and w not in ("trocken", "offen", "hinten")) else "a")
    same_kind = [x for x in pool if kind(x) == kind(b)]
    R.shuffle(same_kind)
    return mc("Was ist das Gegenteil von <b>%s</b>?" % a, b, same_kind, "%s ↔ %s." % (a, b))


MAKERS = dict(definition_all=def_maker(list(DEF)), definition_alltag=def_maker(["wohnen", "einkaufen", "verkehr", "freizeit"]),
              definition_amt=def_maker(["arbeit", "behoerde", "gesundheit", "schule"]), kontext=ctx_maker, nvv=nvv_maker, wortbildung=wortbildung, synant=synant)


def odd_maker(themes):
    def mk(R, lv):
        t = R.choice(themes)
        u = R.choice([x for x in DEF if x != t])
        ins = [w for w, _ in R.sample(DEF[t], 3)]
        out = R.choice(DEF[u])[0]
        opts = ins + [out]
        R.shuffle(opts)
        q = "Welches Wort passt nicht zu den anderen? %s" % " – ".join("<b>%s</b>" % o for o in opts)
        return mc(q, out, ins, "„%s“, „%s“ und „%s“ gehören zum Thema %s. „%s“ gehört zum Thema %s." % (ins[0], ins[1], ins[2], THEME_DE[t], out, THEME_DE[u]))
    return mk


def thema_maker(themes):
    rows = [(w, t) for t in themes for w, _ in DEF[t]]

    def mk(R, lv):
        w, t = R.choice(rows)
        return mc("Zu welchem Thema passt das Wort <b>%s</b>?" % w, THEME_DE[t], [THEME_DE[x] for x in R.sample([x for x in DEF if x != t], 5)],
                  "„%s“ gehört zum Thema %s." % (w, THEME_DE[t]))
    return mk


MAKERS.update(odd_all=odd_maker(list(DEF)), odd_alltag=odd_maker(["wohnen", "einkaufen", "verkehr", "freizeit"]),
              odd_amt=odd_maker(["arbeit", "behoerde", "gesundheit", "schule"]), thema=thema_maker(list(DEF)))
