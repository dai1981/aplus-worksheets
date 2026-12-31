## Der Trick mit dem Umkehren
Schreib 1 + 2 + … + 100 und darunter dieselbe Summe rückwärts. Jede Spalte ergibt 101, es sind 100 Spalten, und alles ist doppelt: 100 · 101 : 2 = 5’050. Mit a₁ und aₙ statt 1 und 100 ist das der allgemeine **Beweis** der Formel.

## Geometrisch: verschieben und abziehen
s = a + aq + aq² + … + aqⁿ⁻¹. Multipliziere mit q: Alles rutscht um eine Stelle. Zieh ab: s − q · s = a − a · qⁿ, die ganze Mitte verschwindet. Also s = a · (1 − qⁿ) : (1 − q).

Ist |q| kleiner als 1, wird qⁿ beliebig klein. Es bleibt s = a : (1 − q).

::: Periode als Bruch
? Schreib 0.272727… als Bruch.
0.27 + 0.0027 + … mit q = 0.01
s = 0.27 : 0.99
= {27/99} = {3/11}
:::

Damit ist auch 0.999… = 0.9 : 0.1 = 1. Nicht «fast». Genau.

## Unendlich viele Summanden, endliche Summe
Ein Quadrat mit Fläche 1: Färbe die Hälfte, dann die Hälfte des Rests, immer weiter. {1/2} + {1/4} + {1/8} + … füllt das Quadrat und läuft nie darüber.

| Reihe | Verhalten |
| 1 + {1/2} + {1/4} + … | gegen 2 |
| 1 + {1/2} + {1/3} + {1/4} + … | wächst unbegrenzt |
| 1 + {1/4} + {1/9} + {1/16} + … | gegen π² : 6 |

Die dritte war das berühmte **Basler Problem**. Niemand konnte den Wert finden, auch nicht die Brüder Bernoulli. 1735 löste es der junge Leonhard Euler. Dass bei Quadratzahlen plötzlich ein Kreis auftaucht, verblüfft bis heute.

## Grenzwerte ohne Taschenrechner
{3n² + 5n//2n² − 1}: Teile oben und unten durch n². Es bleibt (3 + {5/n}) durch (2 − {1//n²}), also {3/2}. Merksatz: Bei gleichem Grad zählen nur die Leitkoeffizienten. Ist der Nenner höher, geht es gegen 0.

## Genau gesagt
«aₙ geht gegen g» bedeutet: Egal wie eng jemand eine Umgebung um g wählt, ab einer gewissen Nummer liegen **alle** weiteren Glieder darin. Bei aₙ = 2 + {1/n} und einer Toleranz von 0.01: ab n = 101. Die Folge 1, −1, 1, −1 erfüllt das für kein g.

## Dritte Säule
Zahlt jemand 40 Jahre lang jeden Januar 3’000 Fr. ein, zu 2 %? Das ist eine geometrische Reihe: 3’000 · 1.02 · (1.02⁴⁰ − 1) : 0.02 ≈ 184’830 Fr. Eingezahlt wurden 120’000. Rechne es für 1 % und 4 % und vergleiche.
