## Zwei Pfeile, eine Zahl
Beim Skalarprodukt multiplizierst du zeilenweise und addierst: [[1; 2; 2]] · [[2; 1; −2]] = 2 + 2 − 4 = 0. Heraus kommt eine **Zahl**, kein Vektor. Und diese Zahl erzählt, wie die Pfeile zueinander stehen.

| Vorzeichen | Winkel |
| positiv | spitz |
| 0 | genau 90° |
| negativ | stumpf |

## Warum funktioniert das?
Setz in den Kosinussatz die Längen als Vektoren ein. Fast alles kürzt sich, und übrig bleibt a · b = |a| · |b| · cos φ. Bei 90° ist der Kosinus 0. Damit ist das Skalarprodukt ein Geodreieck für den Raum, dem kein Schrägbild etwas vormachen kann.

::: Winkel im Dreieck
? A(1 | 1 | 0), B(3 | 1 | 0), C(1 | 3 | 2). Wie groß ist der Winkel bei A?
AB = [[2; 0; 0]], AC = [[0; 2; 2]]
2 · 0 + 0 · 2 + 0 · 2 = 0
= 90°
:::

Beide Vektoren müssen von **demselben Punkt** ausgehen. Nimmst du AB und CA, erhältst du den Nebenwinkel.

## Schnittwinkel
Zwischen zwei Geraden meint man immer den spitzen Winkel, also den **Betrag** des Skalarprodukts nehmen. Zwischen Gerade und Ebene liefert der Normalenvektor den Gegenwinkel. Dann hilft der Sinus statt des Kosinus.

## Einen senkrechten Vektor finden
In der Ebene: Zahlen tauschen, ein Vorzeichen ändern. Zu [[3; 5]] passt [[−5; 3]]. Im Raum gibt es unendlich viele Senkrechte. Zu **zwei** Vektoren gleichzeitig senkrecht ist nur noch eine Richtung, und die liefert das Vektorprodukt.

## Vektorprodukt
Schreib die ersten beiden Zeilen noch einmal darunter, streich die oberste und rechne dreimal über Kreuz. a = [[1; 2; 0]], b = [[3; 1; 2]]:
- 2 · 2 − 0 · 1 = 4
- 0 · 3 − 1 · 2 = −2
- 1 · 1 − 2 · 3 = −5

Kontrolle mit dem Skalarprodukt: 4 · 1 − 2 · 2 = 0 und 4 · 3 − 2 · 1 − 5 · 2 = 0. Stimmt.

Der **Betrag** ist der Flächeninhalt des Parallelogramms: √(16 + 4 + 25) = √45 ≈ 6,7. Das Dreieck hat die Hälfte. Und a × b = −(b × a), die Reihenfolge zählt also.

Mit (a × b) · c, dem Spatprodukt, erhältst du das Volumen eines schiefen Quaders. Ist es 0, liegen alle drei Vektoren in einer Ebene.

## Solardach prüfen
Ein Solarmodul liefert am meisten, wenn das Licht senkrecht auftrifft. Messt an einem Dach oder einem aufgestellten Karton zwei Kantenvektoren und berechnet den Normalenvektor. Bestimmt mit einem Stab und seinem Schatten die Richtung der Sonnenstrahlen. Wie groß ist der Winkel dazwischen, und welcher Anteil cos φ der Leistung kommt an? Dreht den Karton, bis das Ergebnis über 95 % liegt.
