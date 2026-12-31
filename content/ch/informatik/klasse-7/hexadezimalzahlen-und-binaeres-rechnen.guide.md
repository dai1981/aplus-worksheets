## Schweizer Rot in sechs Zeichen
Das Rot der Flagge wird am Bildschirm oft als **#DA291C** oder #FF0000 angegeben. Zwei Zeichen pro Grundfarbe, zusammen 24 Bit.

::: Farbe lesen
? Was bedeutet #DA291C?
DA: 13 × 16 + 10 = 218
29: 2 × 16 + 9 = 41
1C: 1 × 16 + 12 = 28
= viel Rot (218), wenig Grün (41), wenig Blau (28)
:::

| Hex | A | B | C | D | E | F |
| dezimal | 10 | 11 | 12 | 13 | 14 | 15 |

## Vier Bits, ein Zeichen
!cells Bits: 1110 0011 / Hex: E* 3* noidx | 227 in drei Schreibweisen: 1110 0011, E3 und 227

Teile **von rechts** in Viererblöcke und fülle links mit Nullen auf. 101101 wird 0010 1101, also 2D. Von links geteilt käme 1011 01 heraus, und das ist falsch.

## Von dezimal zu hex
Teile durch 16 und merke den Rest. 500 : 16 = 31 Rest 4. 31 : 16 = 1 Rest 15. 1 : 16 = 0 Rest 1. Lies die Reste von unten nach oben: 1F4. Probe: 256 + 240 + 4 = 500.

## Schriftlich addieren mit zwei Ziffern
!cells Übertrag: 1! 1! _ _ _ / Zahl_A: 0 1 1 0 1 / Zahl_B: 0 0 1 1 0 / Summe: 1* 0* 0* 1* 1* noidx | 13 + 6 = 19. Die vorderste Eins kommt aus dem Übertrag.

Merke dir nur drei Sätze: 1 + 1 gibt 10. 1 + 1 + 1 gibt 11. Alles andere kennst du.

## Kilometerzähler
Ein alter Velocomputer springt nach 9999 auf 0000. Ein Byte springt nach 255 auf 0. Im Juni 1996 lief beim ersten Flug der Rakete Ariane 5 eine Zahl über, und sie zerstörte sich nach 37 Sekunden selbst. Der Schaden betrug mehrere Hundert Millionen Franken. Auch die Schweiz hatte Bauteile geliefert.

## Wo dir Hex begegnet
Im WLAN-Menü steht die Hardware-Adresse deines Handys: sechs Paare wie 4C:32:75:9A:1B:F0. Jedes Paar ist ein Byte, zusammen sind es 48 Bit. Schau in den Einstellungen nach. Viele Handys wechseln diese Adresse heute absichtlich. Warum ist das gut für die **Privatsphäre**?

## Hex-Memory
Schreibt 16 Kärtchen mit Bitmustern und 16 mit Hex-Zeichen. Spielt Memory. Danach die schwierige Fassung: Wer ein Paar findet, muss es innert fünf Sekunden zu einer Zahl zwischen 16 und 255 ergänzen und dezimal ansagen. Kontrolliert mit Python: int("E3", 16) gibt 227, hex(227) gibt 0xe3 und bin(227) gibt 0b11100011.
