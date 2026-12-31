## Vier Bit, ein Zeichen
| binär | hex | dezimal |
| 1001 | 9 | 9 |
| 1010 | A | 10 |
| 1100 | C | 12 |
| 1111 | F | 15 |

Schneid **von rechts** in Vierergruppen: 10 1101 0011 wird 0010 1101 0011, also 2D3. Links füllst du mit Nullen auf.

::: Hin und zurück
? 7E in dezimal, 200 in hex
7 · 16 + 14 = 126
200 : 16 ist 12 Rest 8, 12 ist C
= 126 und C8
:::

## Farben am Bildschirm
#ED2939 ist das Rot unserer Fahne: ED heißt 237 Rot, dann 41 Grün und 57 Blau. #000000 ist schwarz, #FFFFFF weiß. Sind alle drei Teile gleich, ist es **grau**. Was ist #FFA500? Viel Rot, mittel Grün, kein Blau: orange.

## Wo du Hex siehst
In der MAC-Adresse deines Handys (3C:5A:B4:…), in Fehlermeldungen (0x80070057) und am Ende langer Internetadressen (%20 ist ein Leerzeichen, denn 20 hex ist 32).

## Addieren mit Übertrag
!cells Übertrag:_ 1 1 1 _ noidx / a:_ 0 1 1 1 noidx / b:_ 0 0 1 1 noidx / Summe:_ 1* 0* 1* 0* noidx | 7 + 3 = 10, binär 1010
| Rechnung | schreib | merk |
| 0 + 1 | 1 | 0 |
| 1 + 1 | 0 | 1 |
| 1 + 1 + 1 | 1 | 1 |

::: Schriftlich
? 1011 plus 0110
rechts: 1 und 0 gibt 1
1 und 1: schreib 0, merk 1
0, 1 und 1: schreib 0, merk 1
1, 0 und 1: schreib 0, merk 1
= 10001. Probe: 11 + 6 = 17
:::
Rechne **jedes** Mal dezimal nach, das dauert fünf Sekunden.

## Überlauf
Ein Zähler mit 8 Bit geht nur bis 255. Danach springt er auf 0, wie der alte Kilometerzähler nach 99 999. In alten Spielen konnte man so vom höchsten Level ins Chaos fallen.

## Verdoppeln und Halbieren
Alles eine Stelle nach links schieben heißt **mal zwei**, nach rechts geteilt durch zwei. Der Prozessor macht das schneller als jede Multiplikation.

## Hex-Wörter
Mit A bis F kann man Wörter schreiben: CAFE, FADE, AFFE. Welche Dezimalzahl ist AFFE? Finde drei eigene Wörter, rechne sie um und lass die Klasse zurückrechnen. Welche **Farbe** hat #FACADE?
