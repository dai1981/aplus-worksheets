## Zwei Züge, ein Baum
Bei zwei Zufallsversuchen nacheinander zeichnest du ein **Baumdiagramm**. An jeden Ast schreibst du die Wahrscheinlichkeit. Alle Äste, die von einem Punkt ausgehen, ergeben zusammen 1.

!ptree r:2/5 b:3/5 ; r:2/5 b:3/5 ; r:2/5 b:3/5 | 2 rote und 3 blaue Kugeln, die erste wird zurückgelegt.

**Entlang** eines Pfades multiplizierst du, denn du nimmst einen Anteil von einem Anteil. Passen **mehrere** Pfade zum Ereignis, addierst du ihre Ergebnisse.

::: Gleiche Farbe
? Wie wahrscheinlich sind im Baum oben zwei gleiche Farben?
rot, rot: {2/5} · {2/5} = {4/25}
blau, blau: {3/5} · {3/5} = {9/25}
{4/25} + {9/25} = {13/25}
= {13/25} = 52 %
:::

## Ohne Zurücklegen
Bleibt die erste Kugel draußen, ist der Beutel beim zweiten Zug ein anderer. Zähler **und** Nenner ändern sich.

!ptree r:2/5 b:3/5 ; r:1/4 b:3/4 ; r:2/4 b:2/4 | Dieselben Kugeln, aber die erste bleibt draußen.

Zwei Rote kommen jetzt nur noch mit {2/5} · {1/4} = {1/10} vor. Bonbons essen, Lose ziehen, Karten austeilen: immer ohne Zurücklegen. Würfel und Münzen: immer mit.

## Das Gegenereignis
„Mindestens eine Sechs bei zwei Würfen“ hat viele Pfade. Das Gegenteil „keine Sechs“ hat nur einen: {5/6} · {5/6} = {25/36}. Also 1 − {25/36} = {11/36}. Das Wort **mindestens** ist fast immer ein Hinweis auf diesen Weg.

## Zwei Würfel genau betrachtet
| Augensumme | Möglichkeiten | Wahrscheinlichkeit |
| 2 | 1 | {1/36} |
| 6 | 5 | {5/36} |
| 7 | 6 | {1/6} |
| 11 | 2 | {1/18} |

(5 | 6) und (6 | 5) sind zwei verschiedene Ergebnisse. Stell dir einen roten und einen grünen Würfel vor, dann ist es klar. Darum ist die 7 beim Siedlerspiel so häufig.

## Was der Zufall nicht hat
Er hat kein Gedächtnis. Nach fünfmal Rot ist beim Glücksrad Rot genauso wahrscheinlich wie vorher. Auf lange Sicht pendelt sich der Anteil ein, aber nicht, weil etwas ausgeglichen wird, sondern weil die ersten Würfe immer weniger ins Gewicht fallen.

## Ist das Spiel fair?
Entwerft ein Spiel mit zwei Münzen: 1 € Einsatz, bei zweimal Zahl gibt es 3 €. In 100 Spielen gewinnt man ungefähr 25-mal, das macht 75 € Auszahlung gegen 100 € Einsatz. Wie hoch müsste der Gewinn sein, damit es fair wird? Spielt es mit Spielgeld 40-mal nach und vergleicht. Warum lohnt sich jedes Glücksspiel für den Veranstalter?
