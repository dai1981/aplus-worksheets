## Kiosk am Sporttag
| | A | B | C | D |
| 1 | Ware | Preis | Stück | Total |
| 2 | Weggli | 1.20 | 45 | =B2*C2 |
| 3 | Sirup | 0.80 | 60 | =B3*C3 |
| 4 | | | | =SUMME(D2:D3) |

D2 zeigt 54, D3 zeigt 48, D4 zeigt 102. Kosten die Weggli doch 1.50, änderst du **eine** Zelle. D2 wird 67.50 und D4 wird 115.50, ganz von selbst.

Schreib nie die Zahl 54 von Hand hinein. Sonst stimmt nach der Änderung nichts mehr, und niemand merkt es.

## Zellname lesen
Zuerst die Spalte (Buchstabe), dann die Zeile (Zahl): C5. Wie beim Schiffliversenken oder bei den Feldern auf dem Schachbrett.

::: Bereich zählen
? Wie viele Zellen hat B2:D6?
Spalten B, C, D: 3
Zeilen 2 bis 6: 5
3 × 5 = 15
= 15 Zellen
:::

B2**:**D6 heisst «von bis», B2**;**D6 heisst «diese beiden einzeln».

## Beim Kopieren wandert es mit
Ziehst du =B2*C2 eine Zeile hinunter, wird daraus =B3*C3. Praktisch! Soll eine Zelle fest bleiben, etwa der Eurokurs in F1, setz Dollarzeichen: =B2*$F$1.

## Funktionen
| Formel | Ergebnis für 4, 9, 5 |
| =SUMME(A1:A3) | 18 |
| =MITTELWERT(A1:A3) | 6 |
| =MAX(A1:A3) | 9 |
| =ANZAHL(A1:A3) | 3 |

Punkt oder Komma? In Schweizer Einstellungen schreibt man 1.5 mit **Punkt**. Tippst du ein Komma, behandelt das Programm die Zelle als Text. Du erkennst es daran, dass sie links klebt statt rechts.

## Das passende Diagramm
| Frage | Diagramm |
| Wie hat es sich verändert? | Linie |
| Wer hat am meisten? | Säulen |
| Welcher Anteil? | Kreis |

## Projekt: Wetterstation
Messt zwei Wochen lang um 10 Uhr die Temperatur auf dem Pausenplatz. Tragt Datum und Wert ein. Berechnet Mittelwert, Höchst- und Tiefstwert mit Formeln. Zeichnet eine Linie. Vergleicht mit den Werten von MeteoSchweiz für die nächste Station. Sind eure immer höher? Vielleicht hängt das Thermometer an der Sonne oder an einer warmen Mauer. Schreibt dazu einen Satz mit «weil».
