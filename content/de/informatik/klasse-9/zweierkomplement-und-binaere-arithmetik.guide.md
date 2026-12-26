## Ein Kilometerzähler, der rückwärts läuft

Dreh einen mechanischen Zähler mit drei Stellen von 000 um eins zurück. Es erscheint 999. In gewissem Sinn ist 999 hier also „minus eins“, denn eins weiter ergibt wieder 000. Computer machen es im Zweiersystem genauso. Bei 4 Bit kommt vor 0000 die 1111, und diese steht darum für −1.

!cells 0000 1111! 1110! 1101! noidx | Von 0 rückwärts gezählt: −1, −2, −3.

## Der kluge Stellenwert

Es gibt eine Lesart, die ganz ohne Umkehren auskommt. Das vorderste Bit zählt **negativ**, alle anderen wie gewohnt. Bei 8 Bit heißen die Stellenwerte also −128, 64, 32, 16, 8, 4, 2, 1.

::: Was bedeutet 11010011?
? Lies die 8-Bit-Zahl im Zweierkomplement.
Vorn steht eine 1: −128.
Dazu kommen 64 + 16 + 2 + 1 = 83.
−128 + 83 = −45.
= −45
:::

Ohne Vorzeichen gelesen wäre dieselbe Bitfolge 211. Die Bits allein verraten also nicht, was gemeint ist. Der **Datentyp** entscheidet.

## Von rechts abschreiben

Zum Bilden der Gegenzahl gibt es neben „umkehren und 1 addieren“ einen schnellen Trick: Geh von rechts nach links und schreib alles unverändert ab, **bis einschließlich der ersten 1**. Danach drehst du jedes Bit um.

> 00101000 wird zu 11011000

Rechts bleibt 1000 stehen, links davon wird 0010 zu 1101. Aus 40 ist −40 geworden. Zur Probe addierst du beide. Es muss 0 herauskommen, wenn man den letzten Übertrag weglässt.

## Subtrahieren ohne Subtrahieren

Ein Prozessor braucht kein eigenes Minuswerk. Statt 9 − 5 rechnet er 9 + (−5).

!cells 9: 0 0 0 0 1 0 0 1 / −5: 1 1 1 1 1 0 1 1 / Summe: 0* 0* 0* 0* 0* 1* 0* 0* noidx | Das Ergebnis ist 4. Der Übertrag aus der vordersten Stelle fällt weg.

Dass ein Übertrag vorn herausfällt, ist hier völlig in Ordnung und noch kein Fehler.

## Wann ist es wirklich ein Überlauf?

Mit 8 Bit und Vorzeichen endet der Bereich bei 127. Rechnest du 100 + 50, entsteht 10010110. Vorn steht eine 1, das Ergebnis erscheint als −106.

Eine sichere Regel lautet: Haben beide Summanden **dasselbe** Vorzeichen und das Ergebnis ein anderes, ist es übergelaufen. Bei verschiedenen Vorzeichen kann das nie passieren.

| Bits | kleinste Zahl | größte Zahl |
| 4 | −8 | 7 |
| 8 | −128 | 127 |
| 16 | −32 768 | 32 767 |

Es gibt immer eine negative Zahl mehr, weil die Null auf der Seite der positiven sitzt.

## Folgen im echten Leben

1996 sprengte sich die erste Ariane-5-Rakete kurz nach dem Start selbst. Ein Messwert passte beim Umwandeln nicht in eine 16-Bit-Zahl mit Vorzeichen. Python kennt dieses Problem bei ganzen Zahlen nicht, es nimmt automatisch mehr Platz. In Java oder C musst du daran denken.

## Verwechslungen

- „Das vordere Bit ist nur ein Minuszeichen.“ Dann wäre 10000001 gleich −1. Tatsächlich ist es −127. <!--wrong-->
- „−1 ist 10000001.“ Es ist 11111111. <!--wrong-->
- „Führende Nullen darf ich immer weglassen.“ Beim Zweierkomplement gehört die Bitzahl dazu. Verlängerst du eine negative Zahl, füllst du vorn mit Einsen auf. <!--wrong-->

## Übungsblock

1. Schreib −1, −2, −16 und −100 mit 8 Bit.
2. Lies 10000000 und 11111110.
3. Rechne 6 + (−10) schriftlich mit 5 Bit.

Lösungen: 11111111, 11111110, 11110000, 10011100. Dann −128 und −2. Dann 00110 + 10110 = 11100, das ist −4.
