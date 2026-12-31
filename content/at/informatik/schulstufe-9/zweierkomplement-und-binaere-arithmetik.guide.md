## Der Kilometerstand, der rückwärts läuft
Ein Zähler mit drei Ziffern steht auf 000. Drehst du eins zurück, steht 999. Man könnte also sagen: 999 bedeutet −1. Genau das macht das Zweierkomplement mit **Bits**.
!line -8 7 1 -8 -5 0 7 | Bereich bei 4 Bit: 16 Muster, eines mehr im Minus

::: −20 mit 8 Bit
? In drei Zeilen
20 ist 00010100
umkehren: 11101011
eins dazu: 11101100
= 11101100
:::
Schnelltrick: Von rechts bis zur ersten 1 **abschreiben** (auch die 1), alles links davon umdrehen.

## Zurück lesen
Das linke Bit zählt −128, alle anderen wie gewohnt.
!cells -128* 64* 32* 16 8* 4* 2 1 noidx / 1 1 1 0 1 1 0 0 noidx | −128 + 64 + 32 + 8 + 4 = −20

## Ein Addierer für alles
::: 50 − 20
? 00110010 + 11101100
Es entsteht 1 00011110.
Der Übertrag links fällt aus den 8 Bit heraus.
= 00011110, also 30
:::
Der Prozessor braucht kein eigenes Minuswerk. Und es gibt nur **eine** Null.

## Überlauf erkennen
| Rechnung | Ergebnis | richtig? |
| 100 + 27 | 127 | ja |
| 100 + 28 | −128 | nein |
| −100 − 29 | 127 | nein |

Regel: Zwei positive ergeben etwas Negatives oder umgekehrt? Überlauf. Bei verschiedenen Vorzeichen kann es **nie** passieren.

## Wenn Zahlen teuer werden
1996 explodierte die Ariane 5 nach 37 Sekunden: Eine Geschwindigkeit passte nicht in 16 Bit. Und am 19. Jänner 2038 läuft die Uhr vieler alter Systeme über, weil sie Sekunden seit 1970 in 32 Bit zählt. Neue zählen mit 64.

## Ausprobieren
```py
def zk(x, bits=8):
    return format(x & (2 ** bits - 1), "0%db" % bits)
print(zk(-20), zk(5), zk(-1))
---
11101100 00000101 11111111
```
Python selbst rechnet mit beliebig großen Zahlen und kennt keinen Überlauf. In Java und C++ gibt es ihn **ohne** Warnung.

## Kommazahlen
Gleitkomma funktioniert wie 1,25 · 2³: Vorzeichen, Exponent, Mantisse. 32 Bit reichen für etwa sieben gültige Stellen.

## Kopfprobe
Schreib −1, −2, −64 und −128 auf, ohne zu rechnen. Welches Muster siehst du bei −1? Was passiert, wenn du von −128 das Zweierkomplement **bildest**, und warum ist das kein Zufall?
