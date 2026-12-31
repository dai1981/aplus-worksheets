## Drei Bedingungen
Jeder Versuch hat nur zwei Ausgänge. Die Wahrscheinlichkeit p bleibt **gleich**. Die Versuche beeinflussen einander nicht. Dann ist die Anzahl der Treffer binomialverteilt. Ziehen ohne Zurücklegen erfüllt das streng genommen nicht. Bei 10 Befragten aus 9 Millionen darfst du es aber getrost so rechnen.

## Die Formel in drei Teilen
| Teil | Bedeutung |
| n über k | wie viele Pfade |
| pᵏ | k Treffer |
| (1 − p)^(n − k) | der Rest daneben |

::: Genau zwei
? Fünf Freiwürfe mit p = 0,7. P(X = 2)?
5 über 2 ergibt 10
0,7² = 0,49, 0,3³ = 0,027
10 · 0,49 · 0,027
= 0,1323, also rund 13 %
:::
!graph 10 40 0:0.2 1:2.8 2:13.2 3:30.9 4:36 5:16.8 | Prozentwerte für 0 bis 5 Treffer. Am häufigsten sind vier.

## Wörter genau lesen
„Mindestens 3“ heißt 3, 4, 5 … „Höchstens 3“ heißt 0 bis 3. „Mehr als 3“ beginnt bei **4**. Der Rechner liefert meist P(X ≤ k). Also ist P(X ≥ 3) = 1 − P(X ≤ 2).

## Wie oft muss ich probieren?
Mindestens ein Sechser mit 90 % Sicherheit: 1 − ({5/6})ⁿ ≥ 0,9. n = ln 0,1 : ln({5/6}) ≈ 12,6, also 13 Würfe. Aufrunden, denn 12 reichen nicht.

## Mitte und Breite
μ = n · p und σ = √(n · p · (1 − p)). Bei 100 Münzwürfen μ = 50 und σ = 5. Zwischen 40 und 60 liegen rund 95 % aller Serien. Bei großem n nähert sich das Bild der **Normalverteilung**, die ebenfalls zum Stoff der 8. Klasse gehört. Damit berechnet man auch die Schwankungsbreiten bei Wahlprognosen.

## Überbuchen
Ein Bus hat 50 Plätze, erfahrungsgemäß erscheinen 94 % der Gebuchten. Verkauft werden 52 Karten. Es wird eng, wenn 51 oder 52 kommen. Berechne diese Wahrscheinlichkeit mit Technologie. Ist das Risiko vertretbar, und wie ändert sich deine Antwort, wenn ein Taxi für Übriggebliebene 80 € kostet?
