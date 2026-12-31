## Zelle finden
!cells _ A B C noidx / 1 A1 B1 C1 noidx / 2 A2 B2 C2 noidx / 3 A3 B3* C3 noidx | Zuerst die Spalte (Buchstabe), dann die Zeile (Zahl): B3, nicht 3B

## Unser Buffet am Schulfest
Zeile für Zeile rechnet Excel oder Calc mit, was verkauft wurde.
| | A | B | C | D |
| 1 | Ware | Zahl | Preis | |
| 2 | Kuchen | 40 | 1,50 | =B2*C2 |
| 3 | Saft | 60 | 1,00 | =B3*C3 |
| 4 | Toast | 25 | 2,00 | =B4*C4 |

In D5 steht =SUMME(D2:D4).

::: Was steht in D5?
? Rechne nach.
40 · 1,5 = 60
60 · 1 = 60
25 · 2 = 50
= 170 €
:::
Ändere den Kuchenpreis auf 2 €, und D2 **und** D5 rechnen sich von selbst neu. Tippst du die 60 selber ein, bleibt sie für immer stehen.

## Drei Zeichen, die oft schiefgehen
| falsch | richtig |
| B2*C2 | =B2*C2 |
| =B2xC2 | =B2*C2 |
| =SUMME(D2-D4) | =SUMME(D2:D4) |

Der Doppelpunkt heißt „**bis**“, der Strichpunkt heißt „und“.

## Funktionen
=SUMME(…), =MITTELWERT(…), =MAX(…), =MIN(…), =ANZAHL(…). Leere Zellen zählt MITTELWERT nicht mit, eine eingetippte **0** schon. Hat ein Kind bei einer Übung gefehlt, macht das einen großen Unterschied.

## Nach unten ziehen
Zieh D2 am kleinen Quadrat hinunter, und aus B2 wird B3, B4 … Soll sich etwas nicht ändern, etwa der Steuersatz in F1, schreib **$F$1**.

## Welches Diagramm?
| Frage | Diagramm |
| Was ist am meisten? | Säulen |
| Wie ändert es sich? | Linie |
| Welcher Teil vom Ganzen? | Kreis |

Achte auf den Anfang der Achse. Beginnt sie nicht bei null, sehen kleine Unterschiede riesig aus.

## Sortieren und filtern
Vor dem Sortieren **alle** Spalten markieren. Sonst bekommt der Kuchen den Preis vom Saft, und niemand merkt es.

## Projekt Taschengeld
Leg eine Liste für vier Wochen an: Datum, wofür, Einnahme, Ausgabe. Lass den Kontostand mitrechnen. Filtere nach „Süßes“. Wie viel wäre das im **Jahr**? Schreib die Formel dafür auf.
