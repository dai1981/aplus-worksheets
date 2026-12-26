## Ein Pfeil mit Anweisung
Ein Vektor sagt: „Geh 3 nach vorn, 4 nach rechts, 1 nach oben.“ **Von wo** du startest, sagt er nicht. Alle Pfeile mit gleicher Länge und Richtung sind derselbe Vektor. Ein Punkt dagegen ist ein fester Ort. Punkte schreibt man (3 | 4 | 1), Vektoren als Spalte [[3; 4; 1]].

## Von A nach B
**Spitze minus Fuß:** von A(1 | 2 | 3) nach B(4 | 6 | 3) ist es [[3; 4; 0]]. Probe: A plus Vektor muss B ergeben. Drehst du die Reihenfolge um, zeigt der Pfeil zurück, und alle Vorzeichen kippen.

| Gesucht | Rechnung |
| Vektor von A nach B | B − A |
| Länge | √(v₁² + v₂² + v₃²) |
| Mittelpunkt | {1/2}(A + B) |
| Schwerpunkt im Dreieck | {1/3}(A + B + C) |

Die Länge ist nichts anderes als zweimal Pythagoras, genau wie bei der Raumdiagonale.

## Rechnen mit Pfeilen
Addieren heißt: hintereinander gehen. Mit einer Zahl multiplizieren heißt: strecken, bei negativen umkehren. Ein **Einheitsvektor** hat die Länge 1. Man teilt den Vektor durch seinen Betrag: [[2; 1; 2]] hat die Länge 3, also {1/3}[[2; 1; 2]].

::: Ist das Viereck ein Parallelogramm?
? A(1 | 0 | 2), B(4 | 1 | 2), C(5 | 4 | 3), D(2 | 3 | 3)
AB = [[3; 1; 0]]
DC = [[3; 1; 0]]
= Ja: AB und DC sind gleich lang und parallel.
:::

Vergleiche AB mit **DC**, nicht mit CD. Die Pfeile müssen in dieselbe Richtung laufen.

## Parallel oder nicht?
[[4; −6; 2]] und [[−6; 9; −3]]: Gibt es **eine** Zahl k, die in allen Zeilen passt? 4 · (−1,5) = −6, −6 · (−1,5) = 9, 2 · (−1,5) = −3. Ja. Die Vektoren sind kollinear. Passt k nur in zwei Zeilen, sind sie es nicht.

## Teilen einer Strecke
Der Punkt, der AB im Verhältnis 2 : 1 teilt, liegt bei A + {2/3} · AB. Zwei von insgesamt **drei** Teilen, nicht zwei Halbe.

## Koordinaten im Schrägbild
Die x₁-Achse zeigt schräg nach vorn, x₂ nach rechts, x₃ nach oben. Aus der Zeichnung allein kann man einen Punkt **nicht** eindeutig ablesen, viele Punkte liegen auf demselben Fleck. Zeichne deshalb immer den Weg dorthin ein.

## Drohnenflug im Klassenzimmer
Legt eine Zimmerecke als Ursprung fest, 1 Einheit gleich 1 m. Bestimmt die Koordinaten von Lampe, Türklinke, Beamer und Papierkorb. Schreibt einen Flugplan aus vier Vektoren, der alle Orte besucht und zum Start zurückkehrt. Was ist die Summe der vier? Berechnet die Gesamtlänge und sucht die kürzeste Reihenfolge.
