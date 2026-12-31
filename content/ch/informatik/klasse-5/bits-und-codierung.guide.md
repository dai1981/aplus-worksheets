## Ja oder Nein, sonst nichts
Ein Schalter kennt zwei Zustände. Zwei Schalter nebeneinander geben schon vier Muster: 00, 01, 10, 11.

| Bits | Muster | reicht für |
| 1 | 2 | Kopf oder Zahl |
| 2 | 4 | Jassfarben |
| 3 | 8 | Wochentage |
| 5 | 32 | Buchstaben A bis Z |
| 8 | 256 | ein Zeichen im Text |

::: Kantone nummerieren
? Es gibt 26 Kantone. Wie viele Bits braucht jeder, damit alle eine eigene Nummer haben?
4 Bits: 16 Muster, zu wenig
5 Bits: 32 Muster, genug
= 5 Bits, 6 Muster bleiben frei
:::

Häufiger Fehler: 26 durch 2 rechnen. Es wird aber **verdoppelt**: 2, 4, 8, 16, 32.

## Zauberkarten
!cells Karte_1: 1 3 5 7 9 11 13 15 / Karte_2: 2 3 6 7 10 11 14 15 / Karte_4: 4 5 6 7 12 13 14 15 / Karte_8: 8 9 10 11 12 13 14 15 noidx | Vier Karten, ein Trick

Jemand denkt sich eine Zahl von 1 bis 15 und sagt nur, auf welchen Karten sie steht. Zähle die ersten Zahlen dieser Karten zusammen. Steht sie auf Karte 1, 4 und 8, ist es 13. Warum klappt das? Jede Karte ist **ein Bit**.

## Bilder aus Nullen und Einsen
!pixel 0000000 0001000 0001000 0111110 0001000 0001000 0000000 | 1 heisst schwarz, 0 heisst weiss.

Lies die Zeilen laut vor, und jemand malt ohne hinzuschauen auf Häuschenpapier. Genau so reist ein Bild durchs Kabel.

## Codes rund um dich
Der **Strichcode** auf der Milch, die QR-Rechnung im Briefkasten, die Kantonskürzel auf dem Autoschild, die Morsezeichen: Alle ersetzen etwas durch etwas anderes nach einer festen Regel. Ein Code ist nicht geheim, solange die Regel bekannt ist. Beim QR-Code darf sogar ein Teil fehlen oder ein Schweizerkreuz darüber kleben. Er enthält absichtlich zu viel Information und kann sich reparieren.

## Fehler entdecken
Hängt an jede Reihe ein Bit an, sodass die Zahl der Einsen **gerade** ist. 1011 hat drei Einsen, also 1011 1. Kommt 1001 1 an, sind es drei Einsen. Aha, unterwegs ist etwas gekippt! Spielt es: Jemand legt 5 × 5 Karten hin, du ergänzt eine Spalte und eine Zeile, wegschauen, eine Karte wird umgedreht. Du findest sie sofort. Wie?
