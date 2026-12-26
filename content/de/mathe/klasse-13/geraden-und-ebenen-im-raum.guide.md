## Startpunkt und Richtung
Eine Gerade im Raum kann man nicht mit y = mx + b beschreiben. Stattdessen gibst du an, wo du startest und wohin du läufst: x = A + t · v. Stell dir t als **Zeit** vor. Bei t = 0 bist du in A, bei t = 2 zwei Schritte weiter, bei t = −1 einen zurück.

Dieselbe Gerade hat viele Gleichungen: jeder Punkt darauf als Start, jedes Vielfache von v als Richtung.

## Lage zweier Geraden
| Richtungen | gemeinsamer Punkt | Lage |
| parallel | ja | identisch |
| parallel | nein | echt parallel |
| nicht parallel | ja | schneiden sich |
| nicht parallel | nein | windschief |

Prüfe **zuerst** die Richtungen. Beim Gleichsetzen brauchst du zwei verschiedene Parameter, s und t. Du hast drei Gleichungen für zwei Unbekannte. Löse zwei, setz in die dritte ein. Geht sie nicht auf, sind die Geraden windschief, wie eine Brücke und die Straße darunter.

## Ebenen
Eine Ebene beschreibt man mit einem Punkt und zwei Richtungen oder kürzer mit einem **Normalenvektor**, der senkrecht auf ihr steht.

::: Von drei Punkten zur Koordinatengleichung
? A(1 | 0 | 0), B(0 | 2 | 0), C(0 | 0 | 3)
AB = [[−1; 2; 0]], AC = [[−1; 0; 3]]
Vektorprodukt: n = [[6; 3; 2]]
6 · 1 = 6
= 6x + 3y + 2z = 6
:::

Die Punkte A, B, C sind hier die **Spurpunkte** auf den Achsen. Damit lässt sich jede Ebene als Dreieck skizzieren. Den Normalenvektor liest du direkt an den Vorfaktoren ab. Fehlt eine Variable, ist die Ebene parallel zu dieser Achse.

## Gerade trifft Ebene
Setz die Geradengleichung in die Koordinatengleichung ein. Du erhältst eine einzige Gleichung für t. Eine Lösung: Schnittpunkt. Widerspruch: parallel. Immer wahr: Die Gerade liegt in der Ebene.

## Abstände
Der kürzeste Weg ist immer der **senkrechte**. Punkt zu Ebene: Fäll ein Lot, also eine Gerade durch P in Richtung n, und schneide es mit der Ebene. Oder nimm die Hessesche Formel |n · P − d| : |n|. Für den Ursprung und die Ebene oben: 6 : √(36 + 9 + 4) = {6/7}.

Punkt zu Gerade: Such den Punkt F auf der Geraden, für den der Vektor PF senkrecht auf v steht. Bedingung: Skalarprodukt gleich 0. Bei windschiefen Geraden legst du eine Hilfsebene durch die eine, parallel zur anderen.

## Schnitt zweier Ebenen
Zwei nicht parallele Ebenen schneiden sich in einer Geraden. Ihre Richtung ist senkrecht zu **beiden** Normalenvektoren, also n₁ × n₂. Der Winkel zwischen den Ebenen ist der spitze Winkel zwischen den Normalen.

## Flugsicherung
Zwei Flugzeuge starten gleichzeitig: g mit dem Parameter t in Minuten, h ebenso. Denkt euch zwei Geraden aus, die sich **schneiden**. Stoßen die Flugzeuge zusammen? Nur, wenn beide zur selben Zeit am Schnittpunkt sind. Berechnet den kleinsten Abstand der beiden Flugzeuge als Extremwertaufgabe in t. Vergleicht ihn mit dem Abstand der Flug**bahnen**. Warum ist das nicht dasselbe?
