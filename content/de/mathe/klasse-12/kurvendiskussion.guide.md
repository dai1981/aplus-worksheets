## Den Graphen befragen
Eine Kurvendiskussion ist kein Formular, sondern eine Reihe von Fragen: Wo steigt der Graph? Wo dreht er um? Wo wechselt er die Krümmung? f sagt, **wie hoch**, f′ sagt, **wie steil**, f″ sagt, **wie gekrümmt**.

!fn -1 5 -3 7 1 1 x^3-6*x^2+9*x H,1,4 T,3,0 W,2,2 | f(x) = x³ − 6x² + 9x mit Hochpunkt, Tiefpunkt und Wendepunkt.

## Notwendig ist nicht hinreichend
An einem Extrempunkt **muss** f′(x) = 0 sein (bei Funktionen ohne Knick und innerhalb des Bereichs). Umgekehrt reicht f′(x) = 0 nicht: x³ hat bei 0 eine waagrechte Tangente und steigt trotzdem weiter. Das ist ein **Terrassenpunkt**.

Erst ein zweiter Beleg macht aus dem Verdacht einen Beweis:

| Beleg | Ergebnis |
| f′ wechselt von + nach − | Hochpunkt |
| f′ wechselt von − nach + | Tiefpunkt |
| f″ kleiner 0 | Hochpunkt |
| f″ größer 0 | Tiefpunkt |
| f″ gleich 0 | keine Aussage, Vorzeichen prüfen |

::: Komplett aufgeschrieben
? Extrempunkte von f(x) = x³ − 6x² + 9x
f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3)
f″(x) = 6x − 12
f″(1) = −6, f″(3) = 6
f(1) = 4, f(3) = 0
= H(1 | 4) und T(3 | 0)
:::

Die y-Koordinate berechnest du mit **f**, nicht mit f′. Dort käme ja 0 heraus.

## Krümmung und Wendepunkt
f″ > 0: Linkskurve, f″ < 0: Rechtskurve. Stell dir vor, du fährst auf dem Graphen Fahrrad und schaust auf den Lenker. Im **Wendepunkt** steht er kurz gerade. Dort ist die Steigung selbst am größten oder kleinsten. Bei Sachaufgaben heißt das: „Zunahme am stärksten“.

Hier: 6x − 12 = 0, x = 2, W(2 | 2). Er liegt genau in der Mitte zwischen H und T, wie bei jeder Funktion dritten Grades.

## Ränder nicht vergessen
Auf einem abgeschlossenen Intervall kann der größte Wert am **Rand** liegen. Für f auf [0; 5] ist f(5) = 20 größer als der Hochpunkt. Vergleiche alle Kandidaten.

## Lesen statt rechnen
Oft ist nur der Graph von f′ gegeben. Dann gilt: Nullstelle von f′ mit Vorzeichenwechsel ist eine Extremstelle von f, Extremstelle von f′ eine Wendestelle von f. Über die Höhe von f verrät f′ nichts.

## Steckbrief rückwärts
Beschreibt eine Funktion nur mit Eigenschaften: Grad 3, Punktsymmetrie zum Ursprung, Hochpunkt (−1 | 2). Die Partnergruppe stellt das Gleichungssystem auf und findet f(x) = x³ − 3x. Entwerft danach einen Steckbrief, der **zu viel** verlangt, und einen, der zu wenig festlegt. Woran erkennt man das schon beim Zählen der Bedingungen?
