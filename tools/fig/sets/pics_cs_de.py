"""Bilder für Informatik (Deutschland): eigene Zeichnungen (EVA, Dateibaum, ER-Diagramm, UML-Klassenkarte, Von-Neumann-Rechner, Struktogramm, neuronales Netz,
Halbaddierer, verkettete Liste, Turingmaschine, Grafikobjekte) und die gemeinsamen Bilder aus pics_cs.py / pics_cs_gb.py mit deutschen Wörtern."""
from pics_sci import P, E, R, T, HIT, K
from pics_cs import M, SC, G3, BLU, PIC as BASE, cv, CV as CB
import pics_cs_gb
GB = pics_cs_gb.PIC
PIC, CV = {}, {}
def again(new, src, title, words, sub=()):
    t, b, p = (BASE.get(src) or GB[src]); assert {x[0] for x in p} == set(words), (src, {x[0] for x in p} ^ set(words))
    def f(s):
        for a, c in sub: s = s.replace(a, c)
        return s
    PIC[new] = (title, f(b), [(x[0],) + words[x[0]] + (f(x[3]),) + tuple(x[4:]) for x in p])
again("pc_de", "pc", "Ein Computer-Arbeitsplatz", {"mon": ("Monitor", "gibt Bilder und Texte aus"), "tow": ("Rechner", "verarbeitet die Daten"), "key": ("Tastatur", "ist zum Eingeben von Zeichen da"), "mou": ("Maus", "meldet Bewegungen und Klicks"), "spk": ("Lautsprecher", "geben Töne aus")})
again("inside_de", "inside", "Blick in den Computer", {"mbo": ("Hauptplatine", "verbindet alle Bauteile miteinander"), "cpu": ("Prozessor (CPU)", "führt die Befehle aus"), "ram": ("Arbeitsspeicher (RAM)", "hält Programme und Daten bereit, solange der Strom an ist"), "gpu": ("Grafikkarte", "berechnet das Bild für den Monitor"), "ssd": ("SSD", "behält deine Dateien auch ohne Strom"), "psu": ("Netzteil", "macht aus 230 Volt die kleinen Spannungen für die Bauteile")})
again("homenet_de", "homenet", "Ein Heimnetz", {"cloud": ("Internet", "ist das weltweite Netz draußen"), "rou": ("Router", "verbindet das Heimnetz mit dem Internet"), "wifi": ("WLAN", "überträgt die Daten per Funk"), "pho": ("Smartphone", "ist hier ohne Kabel im Netz"), "cab": ("Netzwerkkabel", "überträgt die Daten schnell und störungsarm"), "pc": ("Computer", "hängt hier am Kabel"), "pri": ("Drucker", "steht allen Geräten im Netz zur Verfügung")})
again("browser_de", "browser", "Ein Browserfenster", {"tab": ("Tab", "hält eine geöffnete Seite bereit"), "back": ("Zurück-Knopf", "führt zur vorigen Seite"), "url": ("Adresszeile", "zeigt die URL der Seite"), "lock": ("Schloss", "zeigt, dass die Verbindung verschlüsselt ist"), "link": ("Hyperlink", "führt per Klick zu einer anderen Seite"), "img": ("Bild", "wird als eigene Datei geladen"), "scr": ("Bildlaufleiste", "verschiebt eine lange Seite nach oben und unten")}, [("www.zoo.org", "www.zoo.example"), ("Our tigers", "Zu den Tigern"), ("M44,138H121", "M34,138H131")])
again("url_de", "url", "Die Teile einer URL", {"pro": ("Protokoll", "sagt, nach welchen Regeln übertragen wird (hier verschlüsselt)"), "dom": ("Domain", "ist der Name des Webservers"), "pat": ("Pfad", "führt zu einer Datei auf dem Server")}, [("https://www.nasa.gov/mission/apollo.html", "https://www.zoo.test/info/tiger.html"), ("nasa.gov", "zoo.test"), ("/mission/apollo.html", "/info/tiger.html")])
again("webpage_de", "webpage", "Eine Webseite und ihre HTML-Tags", {"h1": ("&lt;h1&gt;", "zeichnet die Hauptüberschrift aus"), "p": ("&lt;p&gt;", "umschließt einen Absatz"), "img": ("&lt;img&gt;", "bindet ein Bild ein"), "ul": ("&lt;ul&gt;", "enthält eine Liste mit Punkten"), "a": ("&lt;a&gt;", "macht einen Text zum Verweis")}, [("Penguins", "Pinguine"), ("More about seabirds", "Mehr zu Seevögeln")])
again("phish_de", "phish", "Eine Phishing-Mail", {"sen": ("falscher Absender", "hat eine Adresse, die deine Bank nie benutzt"), "hey": ("unpersönliche Anrede", "passt für Tausende Empfänger zugleich"), "urg": ("Zeitdruck", "soll dich vom Nachdenken abhalten"), "lin": ("gefälschter Link", "führt auf eine nachgebaute Seite"), "ask": ("Frage nach dem Passwort", "würde eine echte Bank nie stellen"), "att": ("gefährlicher Anhang", "ist in Wahrheit ein Programm")}, [("From: MyBank &lt;help@mybnk-333.biz&gt;", "Von: DeineBank &lt;hilfe@d-bnk33.biz&gt;"), ("Dear customer,", "Lieber Kunde,"), ("Act NOW or lose your account!", "SOFORT handeln! Konto gesperrt!"), ("Click here to log in", "Hier anmelden"), ("Send us your password", "Passwort bestätigen"), ("bill.pdf.exe", "rechnung.pdf.exe")])
again("sheet_de", "sheet", "Eine Tabellenkalkulation", {"bar": ("Bearbeitungsleiste", "zeigt die Formel hinter der Zahl"), "col": ("Spaltenkopf", "trägt einen Buchstaben"), "row": ("Zeilenkopf", "trägt eine Nummer"), "act": ("ausgewählte Zelle", "zeigt hier das Ergebnis der Formel"), "lab": ("Zelle mit Text", "erklärt, was in der Spalte steht")}, [("Item", "Ware"), ("Price", "Preis"), ("pens", "Stifte"), ("glue", "Kleber"), ("total", "Summe")])
again("ide_de", "ide", "Eine Entwicklungsumgebung", {"run": ("Startknopf", "führt das Programm aus"), "num": ("Zeilennummern", "helfen, eine Fehlermeldung zuzuordnen"), "ed": ("Editor", "ist der Platz für den Quelltext"), "err": ("Fehlermarkierung", "zeigt auf einen Tippfehler"), "out": ("Ausgabefenster", "zeigt, was print liefert")}, [("Hello!", "Hallo!"), ("Bye", "Tschau")])
again("func_de", "func", "Eine Funktion in Python", {"nam": ("Funktionsname", "sagt, was die Funktion berechnet"), "par": ("Parameter", "sind Platzhalter für die übergebenen Werte"), "bod": ("Rumpf", "wird erst beim Aufruf ausgeführt"), "ret": ("Rückgabe", "liefert das Ergebnis an die Aufrufstelle"), "cal": ("Aufruf", "startet die Funktion"), "arg": ("Argumente", "sind die konkreten Werte")}, [("area(", "wand("), (">area<", ">wand<"), ("(width, height)", "(breite, hoehe)"), ("result = width * height", "f = breite * hoehe"), ("return result", "return f")])
again("layers_de", "layers", "Das TCP/IP-Schichtenmodell", {"app": ("Anwendungsschicht", "hier sprechen Browser und Mailprogramm: HTTP, SMTP, DNS"), "tra": ("Transportschicht", "hier wird nummeriert und nachgefordert: TCP (oder schnell ohne Quittung: UDP)"), "int": ("Internetschicht", "hier wird der Weg von Adresse zu Adresse gesucht: IP"), "lnk": ("Netzzugangsschicht", "hier gehen die Bits über Kabel oder Funk: Ethernet, WLAN")}, [(">Application<", ">Anwendung<"), (">Link<", ">Netzzugang<"), (">send<", ">ab<"), (">get<", ">auf<")])
again("packet_de", "packet", "Ein Datenpaket", {"src": ("Absenderadresse", "sagt, wohin die Antwort soll"), "dst": ("Zieladresse", "ist das, was ein Router zum Weiterleiten braucht"), "num": ("Paketnummer", "bringt die Teile wieder in Reihenfolge"), "dat": ("Nutzdaten", "sind das eigentliche Stück der Nachricht"), "chk": ("Prüfsumme", "verrät Übertragungsfehler")}, [("from", "von"), (">to<", ">an<"), ("see you", "bis bald")])
again("sensors_de", "sensors", "Ein Roboter mit Sensoren und Aktoren", {"cam": ("Kamera", "ist ein Sensor für Licht"), "lamp": ("Lampe", "ist ein Aktor, der leuchtet"), "proc": ("Prozessor", "verarbeitet die Messwerte nach dem Programm"), "whe": ("Räder mit Motor", "sind Aktoren, die den Roboter bewegen"), "bum": ("Berührungssensor", "meldet einen Zusammenstoß"), "spk": ("Lautsprecher", "ist ein Aktor, der piept")})
again("storage_de", "storage", "Wo Daten bleiben", {"ssd": ("SSD", "speichert mit elektrischen Ladungen, ohne bewegte Teile"), "hdd": ("Festplatte", "speichert magnetisch auf einer drehenden Scheibe"), "usb": ("USB-Stick", "passt an den Schlüsselbund"), "dvd": ("DVD", "wird mit einem Laser gelesen"), "clo": ("Cloud-Speicher", "liegt auf fremden Servern, erreichbar über das Internet")})
again("flow_de", "flow", "Ein Programmablaufplan", {"ter": ("Grenzstelle", "ist der Start oder das Ende"), "io": ("Eingabe oder Ausgabe", "tauscht Daten mit der Nutzerin aus"), "pro": ("Anweisung", "rechnet oder speichert etwas"), "dec": ("Verzweigung", "stellt eine Ja-Nein-Frage"), "sub": ("Ablauflinie", "zeigt, wo es weitergeht")}, [("INPUT age", "Alter lesen"), ("years = 18 − age", "n = 18 − Alter"), ("years &gt; 0?", "n &gt; 0?"), (">Yes<", ">Ja<"), (">No<", ">Nein<")])
again("schoolnet_de", "schoolnet", "Ein Schulnetz", {"wan": ("Internetanschluss", "führt nach draußen"), "rou": ("Router", "verbindet das Schulnetz mit dem Internet"), "srv": ("Server", "stellt allen Dateien und Dienste bereit"), "sw": ("Switch", "verteilt die Daten im lokalen Netz an das richtige Gerät"), "wap": ("Access Point", "bringt Tablets per Funk ins Netz"), "nic": ("Netzwerkkarte", "hat eine eigene MAC-Adresse"), "pc": ("Client", "fragt beim Server an")})
again("microbit_de", "microbit", "Eine Mikrocontroller-Platine", {"led": ("LED-Matrix", "zeigt Symbole und Texte"), "a": ("Knopf A", "ist eine Eingabe von links"), "b": ("Knopf B", "ist eine Eingabe von rechts"), "usb": ("USB-Buchse", "bringt das Programm auf die Platine"), "pin": ("Anschlusspin", "verbindet weitere Sensoren und Motoren"), "bat": ("Batterieanschluss", "macht das Gerät unabhängig vom Computer")})
again("topo_de", "topo", "Zwei Netzwerk-Topologien", {"star": ("Sterntopologie", "führt jedes Kabel zu einem Mittelpunkt"), "sw": ("Switch", "ist hier der wunde Punkt: Fällt er aus, steht alles still"), "mesh": ("Maschentopologie", "bietet mehrere Wege zwischen zwei Geräten")})
# ---- eigene Zeichnungen
def box(x, y, w, h, f, t="", z=15, s=2.2, r=6): return R(x, y, w, h, f, s, r) + (T(x + w / 2, y + h / 2 + 1, t, z) if t else "")
def ar(x1, y1, x2, y2, c="#6b7a84", w=3.5):
    import math
    a = math.atan2(y2 - y1, x2 - x1); q = lambda d: "%.1f,%.1f" % (x2 - 11 * math.cos(a + d), y2 - 11 * math.sin(a + d))
    return P("M%s,%sL%s,%sM%sL%s,%sL%s" % (x1, y1, x2, y2, q(.5), x2, y2, q(-.5)), "none", w, c)
PIC["eva_de"] = ("Das EVA-Prinzip", ar(108, 92, 128, 92) + ar(232, 92, 252, 92) + ar(166, 134, 166, 164) + ar(194, 164, 194, 134), [
 ("e", "Eingabe", "nimmt Daten auf: Tastatur, Mikrofon, Scanner", box(8, 56, 98, 74, "#ffd89a", "Mikrofon"), 57, 42),
 ("v", "Verarbeitung", "rechnet und entscheidet nach dem Programm", box(130, 56, 100, 74, "#bfe6cb", "Prozessor"), 180, 42),
 ("a", "Ausgabe", "gibt das Ergebnis weiter: Bildschirm, Drucker, Lautsprecher", box(254, 56, 98, 74, "#d9e8f7", "Display"), 303, 42),
 ("s", "Speicherung", "hält Daten für später fest", box(126, 166, 108, 50, "#d9b8ec", "SSD"), 278, 192)])
def fo(x, y, t, c="#ffd98a"): return P("M%s,%sh22l6,7h40v34h-68Z" % (x, y), c, 2) + T(x + 34, y + 25, t, 13)
def fi(x, y, t): return P("M%s,%sh58l12,11v26h-70Z" % (x, y), "#fff", 2) + T(x + 35, y + 22, t, 12)
PIC["baum_de"] = ("Ein Ordnerbaum", P("M180,52V72M84,96V72H276V96M84,138V158M48,178V158H126V178M276,138V158M276,158V178", "none", 3, "#6b7a84"), [
 ("wu", "Wurzel", "ist der oberste Ordner, in dem alles andere steckt", fo(146, 10, "Schule"), 242, 30),
 ("kn", "Unterordner", "liegt in einem Ordner und enthält selbst Dateien", fo(50, 96, "Bio") + fo(242, 96, "Musik"), 166, 118),
 ("bl", "Datei", "ist ein Blatt des Baums: Darunter kommt nichts mehr", fi(12, 178, "herz.png") + fi(92, 178, "test.pdf") + fi(241, 178, "lied.mp3"), 200, 200)])
PIC["grafik_de"] = ("Ein Grafikdokument aus Objekten", R(14, 12, 332, 214, "#fff", 2.4, 4), [
 ("re", "Rechteck", "hat die Attribute Breite, Höhe und Füllfarbe", R(92, 118, 110, 84, "#ffd89a", 2.4, 0), 146, 214),
 ("dr", "Dreieck", "besteht aus drei Eckpunkten", P("M80,118L147,60L214,118Z", "#e58a6f", 2.4), 112, 66),
 ("kr", "Kreis", "hat den Attribut Radius", E(284, 60, 26, 26, "#ffe07a", 2.4), 284, 100),
 ("li", "Linie", "hat Startpunkt, Endpunkt und Linienstärke", P("M30,202H330", "none", 5, "#4f9a6d") + HIT(280, 202, 50, 10), 58, 216),
 ("te", "Textfeld", "hat den Attributwert „Mein Haus“ für den Inhalt", R(212, 122, 118, 34, "#f3f6f8", 1.6, 2) + T(271, 140, "Mein Haus", 17), 271, 168)])
PIC["grafik_de"][2][2] = ("kr", "Kreis", "hat das Attribut Radius", E(284, 60, 26, 26, "#ffe07a", 2.4), 284, 100)
PIC["strukto_de"] = ("Ein Struktogramm", R(30, 10, 300, 220, "#fff", 2.6, 0), [
 ("an", "Anweisung", "wird einmal ausgeführt", box(30, 10, 300, 36, "#d9e8f7", "summe = 0", 15, 2.2, 0), 346, 28),
 ("wi", "Wiederholung", "umschließt das, was mehrmals läuft", P("M30,46H330V82H62V190H30Z", "#ffe07a", 2.2) + T(196, 65, "wiederhole für i = 1 bis 5", 15), 14, 120),
 ("be", "Bedingung", "wird geprüft und ist wahr oder falsch", P("M62,82H330L196,128Z", "#bfe6cb", 2.2) + T(196, 97, "i gerade?", 15), 346, 100),
 ("ja", "Ja-Zweig", "läuft nur, wenn die Bedingung wahr ist", P("M62,82L196,128V190H62Z", "#fff", 2.2) + T(82, 122, "ja", 14) + T(128, 162, "summe += i", 15), 128, 178),
 ("ne", "Nein-Zweig", "läuft nur, wenn die Bedingung falsch ist", P("M330,82L196,128V190H330Z", "#fff", 2.2) + T(306, 122, "nein", 14) + T(262, 162, "nichts", 15), 262, 178),
 ("au", "Ausgabe am Ende", "kommt erst nach der Schleife", box(30, 190, 300, 40, "#d9b8ec", "gib summe aus", 15, 2.2, 0), 346, 210)])
PIC["uml_de"] = ("Eine Klassenkarte in UML", "", [
 ("na", "Klassenname", "steht oben und in der Einzahl", box(60, 12, 240, 40, "#ffd89a", "Fahrrad", 18, 2.4, 0), 320, 32),
 ("at", "Attribute", "speichern den Zustand eines Objekts", R(60, 52, 240, 70, "#d9e8f7", 2.4, 0) + M(72, 74, "- gang: int", 15) + M(72, 100, "- farbe: String", 15), 320, 88),
 ("me", "Methoden", "beschreiben, was ein Objekt tun kann", R(60, 122, 240, 104, "#bfe6cb", 2.4, 0) + M(72, 146, "+ Fahrrad(f: String)", 14) + M(72, 172, "+ schalte()", 15) + M(72, 198, "+ gibGang(): int", 15), 320, 200),
 ("pr", "Sichtbarkeit private", "erlaubt den Zugriff nur in der Klasse selbst", HIT(76, 74, 9, 11), 40, 74),
 ("ko", "Konstruktor", "erzeugt ein neues Objekt", HIT(160, 146, 90, 11), 40, 146)])
PIC["er_de"] = ("Ein ER-Diagramm", P("M106,120H136M224,120H254M52,98V66M284,98L262,62M318,98L330,62", "none", 3, "#6b7a84"), [
 ("en", "Entitätstyp", "steht im Rechteck: gleichartige Dinge", box(8, 98, 98, 44, "#ffd89a", "Spielerin", 15, 2.4, 0) + box(254, 98, 98, 44, "#ffd89a", "Verein", 15, 2.4, 0), 57, 156),
 ("be", "Beziehung", "steht in der Raute und verbindet zwei Entitätstypen", P("M180,90L226,120L180,150L134,120Z", "#bfe6cb", 2.4) + T(180, 121, "spielt in", 13), 180, 166),
 ("ka", "Kardinalität", "sagt, wie viele auf jeder Seite stehen", T(121, 106, "n", 18, "#c0392b") + T(240, 106, "1", 18, "#c0392b") + HIT(121, 104, 10, 12) + HIT(240, 104, 10, 12), 240, 86),
 ("at", "Attribut", "steht in der Ellipse", E(262, 46, 40, 18, "#d9e8f7", 2.2) + T(262, 47, "Name", 14) + E(330, 46, 24, 18, "#d9e8f7", 2.2) + T(330, 47, "Ort", 14), 296, 18),
 ("ps", "Schlüsselattribut", "ist unterstrichen und eindeutig", E(52, 48, 44, 19, "#ffe07a", 2.2) + T(52, 47, "PassNr", 14) + P("M29,57H75", "none", 1.8), 116, 34)])
PIC["tab_de"] = ("Eine Datenbanktabelle", "", [
 ("ke", "Attribute (Spalten)", "geben an, was über jeden gespeichert wird", R(20, 30, 320, 36, "#33607f", 2, 0) + "".join(T(x, 49, t, 15, "#fff") for x, t in ((62, "Nr"), (164, "Name"), (280, "Sport"))), 180, 16),
 ("ps", "Primärschlüssel", "kennzeichnet jede Zeile eindeutig", R(20, 66, 84, 132, "#ffe07a", 1.8, 0) + "".join(T(62, y, t, 15) for y, t in ((83, "17"), (116, "18"), (149, "19"), (182, "20"))), 62, 214),
 ("da", "Datensatz (Zeile)", "gehört zu genau einem Kind", R(104, 99, 236, 33, "#bfe6cb", 1.8, 0) + T(164, 116, "Mia", 15) + T(280, 116, "Judo", 15), 350, 88),
 ("we", "Attributwert", "ist der Inhalt eines einzelnen Feldes", R(224, 165, 116, 33, "#d9b8ec", 1.8, 0) + T(280, 182, "Rudern", 15), 280, 214),
 ("re", "weitere Zeilen", "sind genauso aufgebaut", R(104, 66, 236, 33, "#fff", 1.8, 0) + R(104, 132, 236, 33, "#fff", 1.8, 0) + R(104, 165, 120, 33, "#fff", 1.8, 0) + "".join(T(x, y, t, 15) for x, y, t in ((164, 83, "Jan"), (280, 83, "Tennis"), (164, 149, "Ela"), (280, 149, "Judo"), (164, 182, "Tim"))), 164, 214)])
PIC["neumann_de"] = ("Die Von-Neumann-Architektur", "", [
 ("st", "Steuerwerk", "holt und dekodiert die Befehle", box(24, 34, 104, 42, "#ffd89a", "Steuerwerk"), 76, 22),
 ("re", "Rechenwerk", "rechnet und vergleicht", box(24, 92, 104, 42, "#e58a6f", "Rechenwerk"), 142, 114),
 ("sp", "Speicherwerk", "enthält Programm und Daten gemeinsam", R(164, 26, 80, 116, "#d9b8ec", 2.4, 4) + "".join(P("M164,%dH244" % y, "none", 1.4) for y in (49, 72, 95, 118)) + "".join(M(204, y, t, 14, K, "middle") for y, t in ((38, "0101"), (61, "1100"), (84, "0011"), (107, "0111"))), 204, 14),
 ("ea", "Ein- und Ausgabewerk", "verbindet den Rechner mit der Außenwelt", box(272, 60, 78, 48, "#d9e8f7", "E/A", 17), 311, 46),
 ("bu", "Bus", "transportiert Adressen, Daten und Steuersignale", R(16, 186, 334, 24, "#f0a020", 2.4, 4) + "".join(P("M%d,%dV186" % (x, y), "none", 6, "#f0a020") for x, y in ((76, 136), (204, 143), (311, 110))) + T(180, 199, "Bus", 15), 40, 224)])
PIC["netz_de"] = ("Ein künstliches neuronales Netz", "".join(P("M62,%sL180,%s" % (a, b), "none", 1.6, "#a5aeb3") for a in (70, 170) for b in (45, 120, 195)) + "".join(P("M180,%sL300,120" % b, "none", 1.6, "#a5aeb3") for b in (45, 120, 195)), [
 ("ei", "Eingabeschicht", "nimmt die Merkmale auf, etwa Pixelwerte", E(62, 70, 21, 21, "#ffd89a", 2.4) + E(62, 170, 21, 21, "#ffd89a", 2.4) + T(62, 71, "0,8", 14) + T(62, 171, "0,1", 14), 40, 120),
 ("ve", "verborgene Schicht", "kombiniert die Eingaben", "".join(E(180, y, 21, 21, "#bfe6cb", 2.4) for y in (45, 120, 195)), 180, 226),
 ("au", "Ausgabeschicht", "liefert das Ergebnis, etwa „Katze“", E(300, 120, 23, 23, "#d9e8f7", 2.4) + T(300, 121, "0,9", 14), 300, 158),
 ("ge", "Gewicht", "wird beim Training angepasst", P("M200,50L280,108", "none", 5, "#c0392b") + HIT(240, 78, 24, 14) + T(256, 60, "0,7", 14, "#c0392b"), 262, 40)])
PIC["halb_de"] = ("Ein Halbaddierer", P("M40,60H150M40,120H88V84H150M70,60V166H150M88,120V190H150M230,72H300M230,178H300", "none", 3, "#6b7a84") + E(70, 60, 4, 4, K, 0) + E(88, 120, 4, 4, K, 0), [
 ("a", "Eingang A", "ist das erste Bit", box(10, 44, 34, 32, "#ffd89a", "A", 17), 27, 30),
 ("b", "Eingang B", "ist das zweite Bit", box(10, 104, 34, 32, "#ffd89a", "B", 17), 27, 150),
 ("x", "XOR-Gatter", "bildet die Summenstelle", box(150, 44, 80, 56, "#bfe6cb", "=1", 19), 190, 30),
 ("u", "UND-Gatter", "erkennt den Übertrag", box(150, 150, 80, 56, "#d9e8f7", "&amp;", 19), 190, 222),
 ("s", "Summe S", "ist 1, wenn genau ein Eingang 1 ist", box(300, 56, 34, 32, "#ffe07a", "S", 17), 317, 42),
 ("c", "Übertrag Ü", "ist nur bei 1 + 1 gleich 1", box(300, 162, 34, 32, "#e58a6f", "Ü", 17), 317, 148)])
PIC["liste_de"] = ("Eine einfach verkettete Liste", "", [
 ("an", "Anfang", "ist der einzige Verweis, den die Liste selbst kennt", box(8, 20, 66, 30, "#ffe07a", "erster", 14) + ar(41, 50, 41, 88), 98, 34),
 ("in", "Datenelement", "enthält den eigentlichen Inhalt", "".join(box(x, 90, 50, 44, "#bfe6cb", t, 15, 2.2, 0) for x, t in ((12, "Mia"), (126, "Ali"), (240, "Zoe"))), 151, 76),
 ("ve", "Verweis auf den Nachfolger", "zeigt auf den nächsten Knoten", "".join(R(x, 90, 24, 44, "#d9e8f7", 2.2, 0) + ar(x + 12, 112, x + 64, 112) for x in (62, 176)), 100, 150),
 ("ab", "Abschluss", "zeigt an, dass kein Knoten mehr folgt", R(290, 90, 24, 44, "#e58a6f", 2.2, 0) + P("M290,134L314,90", "none", 2.2), 330, 150)])
PIC["turing_de"] = ("Eine Turingmaschine", "", [
 ("ba", "Band", "ist nach beiden Seiten unbegrenzt", "".join(R(12 + i * 42, 40, 42, 46, "#fff", 2.2, 0) + (M(33 + i * 42, 64, t, 20, K, "middle") if t else "") for i, t in enumerate(("", "a", "a", "", "b", "b", "", ""))), 60, 104),
 ("fe", "Feld unter dem Kopf", "wird gelesen und neu beschrieben", R(138, 40, 42, 46, "#ffe07a", 3, 0) + M(159, 64, "b", 20, K, "middle"), 159, 26),
 ("ko", "Lese-Schreib-Kopf", "rückt nach jedem Schritt um ein Feld oder bleibt stehen", P("M159,90L142,120H176Z", "#e58a6f", 2.4), 194, 112),
 ("st", "Steuerung mit Zustand", "entscheidet nach Zustand und Zeichen, was passiert", box(104, 120, 110, 50, "#bfe6cb", "Zustand z1") + P("M", "none", 0) , 240, 146)])
PIC["turing_de"][2][3] = PIC["turing_de"][2][3][:3] + (box(104, 120, 110, 50, "#bfe6cb", "Zustand z1"), 240, 146)
PIC["baumk_de"] = ("Ein binärer Suchbaum", P("M180,40L100,104M180,40L260,104M100,104L56,170M100,104L144,170M260,104L304,170", "none", 3, "#6b7a84"), [
 ("wu", "Wurzel", "ist der einzige Knoten ohne Vorgänger", E(180, 40, 22, 22, "#ffd89a", 2.4) + T(180, 41, "50", 16), 224, 30),
 ("in", "innerer Knoten", "hat mindestens einen Nachfolger", E(100, 104, 22, 22, "#bfe6cb", 2.4) + E(260, 104, 22, 22, "#bfe6cb", 2.4) + T(100, 105, "20", 16) + T(260, 105, "70", 16), 180, 104),
 ("bl", "Blatt", "hat keinen Nachfolger", "".join(E(x, 172, 22, 22, "#d9e8f7", 2.4) + T(x, 173, t, 16) for x, t in ((56, "10"), (144, "30"), (304, "90"))), 100, 212),
 ("ka", "Kante", "verbindet Vorgänger und Nachfolger", P("M196,54L246,92", "none", 6, "#c0392b") + HIT(221, 73, 20, 14), 240, 62)])
def recv(n, x, y, words):
    d = {k: v for k, v in CB[n].items()}; d["x"], d["y"] = x, y; c = [list(q) for q in d["c"]]; assert len(c) == len(words), (n, len(c))
    for q, w in zip(c, words): q[0], q[3] = w
    d["c"] = c; return d
CV["such_de"] = recv("searchgrow", "Elemente in der Liste", "Vergleiche (schlimmster Fall)", [("Blau: lineare Suche. Rot: binäre Suche. Zieh die Kugel dorthin, wo beide <b>etwa gleich viele Vergleiche</b> brauchen.", "Bei sehr kurzen Listen lohnt sich das Sortieren vorher nicht. Der Abstand wächst erst mit der Länge."), ("Blau: lineare Suche. Rot: binäre Suche. Zieh die Kugel dorthin, wo die binäre Suche <b>am meisten spart</b>.", "Verdoppelt sich die Liste, verdoppelt sich der Aufwand der linearen Suche. Die binäre braucht nur einen Vergleich mehr.")])
CV["such_de"]["h"] = "Vergleiche, wie hoch die beiden Linien übereinander liegen."
CV["sort_de"] = recv("sortgrow", "Elemente in der Liste", "Schritte", [("Blau: Selectionsort. Rot: Mergesort. Zieh die Kugel dorthin, wo <b>Mergesort viel schneller</b> ist.", "Selectionsort vergleicht fast jedes Paar. Der Aufwand wächst mit dem Quadrat der Länge."), ("Blau: Selectionsort. Rot: Mergesort. Zieh die Kugel dorthin, wo <b>beide etwa gleich lange</b> brauchen.", "Bei kurzen Listen ist auch ein einfaches Verfahren schnell genug.")])
CV["sort_de"]["h"] = "Wo liegen die Linien dicht zusammen, wo weit auseinander?"
CV["wort_de"] = dict(cv("Länge des Passworts", "Zeit zum Durchprobieren", [[0, 2], [30, 3], [50, 6], [65, 14], [78, 32], [90, 66], [100, 98]], [["Zieh die Kugel dorthin, wo ein Zeichen mehr <b>kaum etwas ändert</b>.", 0, 45, "Kurze Passwörter sind alle schnell durchprobiert, egal ob vier oder fünf Zeichen."], ["Zieh die Kugel dorthin, wo jedes weitere Zeichen das Knacken <b>gewaltig verlängert</b>.", 72, 100, "Jedes Zeichen vervielfacht die Zahl der Möglichkeiten. Deshalb wird die Kurve immer steiler."]]), sm=1, h="Wo ist die Kurve flach, wo steil?")
