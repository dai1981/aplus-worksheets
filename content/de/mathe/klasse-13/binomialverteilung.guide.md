## Treffer oder Niete
Viele Situationen haben nur zwei Ausgänge: Freiwurf drin oder nicht, Bauteil heil oder defekt. Wiederholst du so einen Versuch n-mal, **unabhängig** und mit **gleicher** Trefferwahrscheinlichkeit p, ist es eine Bernoulli-Kette.

Prüfe beide Bedingungen, bevor du die Formel anwendest. Ziehen ohne Zurücklegen erfüllt sie streng genommen nicht. Bei 10 aus 100 000 Schrauben ist der Unterschied aber belanglos.

## Die Formel zusammenbauen
P(X = k) besteht aus drei Teilen: k Treffer (pᵏ), der Rest Nieten ((1 − p) hoch n − k), und die Zahl der Pfade („n über k“).

::: Genau drei von fünf
? Eine Spielerin trifft mit 80 %. Wie wahrscheinlich sind genau 3 Treffer bei 5 Würfen?
„5 über 3“ = 10 Pfade
0,8³ · 0,2² = 0,512 · 0,04 = 0,02048
10 · 0,02048 = 0,2048
= etwa 20,5 %
:::

Wer die 10 vergisst, berechnet nur **eine** bestimmte Reihenfolge.

!graph 5 45 0:0.03 1:0.6 2:5.1 3:20.5 4:41 5:32.8 | Verteilung für n = 5 und p = 0,8 in Prozent. Der Erwartungswert ist 4.

## Wörter übersetzen
| Text | Rechnung |
| höchstens 3 | P(X ≤ 3) |
| weniger als 3 | P(X ≤ 2) |
| mindestens 3 | 1 − P(X ≤ 2) |
| mehr als 3 | 1 − P(X ≤ 3) |
| 3 bis 7 | P(X ≤ 7) − P(X ≤ 2) |

Der Taschenrechner kennt nur „bis einschließlich“. Zeichne dir einen Zahlenstrahl und markiere, was dazugehört. Dann triffst du die richtige Grenze.

## Mitte und Breite
E(X) = n · p, Standardabweichung σ = √(n · p · (1 − p)). Bei 100 Münzwürfen: 50 und 5. Ungefähr zwei Drittel aller Ergebnisse liegen zwischen 45 und 55, etwa 95 % zwischen 40 und 60. Diese **Sigma-Regeln** sind brauchbar, wenn σ größer als 3 ist.

Vervierfachst du n, verdoppelt sich σ nur. Der **relative** Spielraum wird also kleiner. Das ist das Gesetz der großen Zahlen in einer Formel.

## Drei-Mindestens-Aufgabe
Wie oft **mindestens** drehen, damit mit **mindestens** 95 % **mindestens** ein Treffer (p = 0,1) dabei ist? 1 − 0,9ⁿ ≥ 0,95, also 0,9ⁿ ≤ 0,05 und n ≥ lg 0,05 : lg 0,9 ≈ 28,4. Also 29-mal. Aufgepasst: lg 0,9 ist negativ, beim Teilen dreht sich das Zeichen um.

## Hypothesen testen
Jemand behauptet, Cola-Sorten blind zu erkennen, und liegt in 12 von 16 Fällen richtig. Wer nur rät, schafft 12 oder mehr mit etwa 3,8 %. Ist das überzeugend? Beim **Signifikanztest** legt man die Grenze (oft 5 %) **vor** dem Versuch fest.

Führt den Test selbst durch, mit Getränken, Schokolade oder Stiften. Legt n und Annahmebereich vorher schriftlich fest. Was könnt ihr behaupten, wenn die Testperson knapp unter der Grenze bleibt? „Sie kann es nicht“ ist jedenfalls nicht bewiesen.
