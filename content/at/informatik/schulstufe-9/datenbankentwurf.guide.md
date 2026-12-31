## Eine Riesentabelle macht Ärger
| Kind | Klasse | Klassenvorstand | Kurs |
| Ida | 5a | Mag. Huber | Theater |
| Ida | 5a | Mag. Huber | Chor |
| Ben | 5a | Mag. Hubner | Chor |

Dreimal derselbe Name, einmal falsch getippt. Wechselt der Klassenvorstand, muss man viele Zeilen ändern (**Änderungsanomalie**). Meldet sich Ben ab, ist vielleicht auch die Information über den Kurs weg (Löschanomalie).

## Aufteilen
!net K=60,40,Klasse S=200,40,!Schüler T=200,140,!belegt R=60,140,Kurs K-S:1:n S-T:1:n R-T:1:n 300x180 | n:m zwischen Schüler und Kurs wird mit einer Zwischentabelle gelöst.

| Beziehung | Umsetzung |
| 1:1 | Fremdschlüssel auf einer Seite |
| 1:n | Fremdschlüssel bei **n** |
| n:m | eigene Tabelle mit zwei Fremdschlüsseln |

::: Kardinalität finden
? Ärztin und Patient, Land und Hauptstadt, Autorin und Buch
Frag in **beide** Richtungen: Wie viele höchstens?
= n:m, 1:1, n:m (Bücher können mehrere Autoren haben)
:::

## Normalformen in Alltagssprache
1. Pro Feld **ein** Wert, keine Listen wie „Theater, Chor“
2. Alles hängt vom **ganzen** Schlüssel ab
3. Nichts hängt von einem Nicht-Schlüssel ab: Der Klassenvorstand gehört zur Klasse, nicht zum Kind

## Wieder verbinden
```py
import sqlite3
d = sqlite3.connect(":memory:")
d.executescript("""
CREATE TABLE klasse (id TEXT PRIMARY KEY, kv TEXT);
CREATE TABLE kind (id INTEGER PRIMARY KEY, name TEXT, klasse TEXT);
INSERT INTO klasse VALUES ('5a','Huber'),('5b','Gruber'),('5c','Moser');
INSERT INTO kind VALUES (1,'Ida','5a'),(2,'Ben','5a'),(3,'Can','5b');
""")
for z in d.execute("SELECT klasse.kv, COUNT(*) FROM klasse JOIN kind ON kind.klasse = klasse.id GROUP BY klasse.id"):
    print(*z)
---
Huber 2
Gruber 1
```
Moser fehlt, denn JOIN zeigt nur Zeilen mit **Partner**. Mit LEFT JOIN käme sie mit 0 dazu, wenn man COUNT(kind.id) zählt. Vergisst du das ON, wird jede Zeile mit jeder verbunden: 9 statt 3.

## Referenzielle Integrität
Das System kann verbieten, dass ein Kind in Klasse 5z sitzt, die es nicht gibt. Diesen Schutz muss man **einschalten**, er kommt nicht von selbst.

## Schlüssel wählen
Sozialversicherungsnummer? Eindeutig, aber heikel: Darin steckt das Geburtsdatum. Besser eine künstliche laufende Nummer ohne Bedeutung.

## Entwurf Musikschule
Kinder lernen Instrumente bei Lehrkräften, Instrumente werden verliehen, es gibt Konzerte mit mehreren Kindern. Zeichne das ER-Diagramm und leite die Tabellen ab. Wie viele **Zwischentabellen** brauchst du, und welches Attribut gehört nur dorthin?
