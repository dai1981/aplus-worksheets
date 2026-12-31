## Ein Kilometerzähler rückwärts
Dreht man einen Zähler mit vier Stellen von 0000 um eins zurück, erscheint 9999. Binär: Vor 0000 kommt 1111. Also nennt man 1111 einfach **−1**.
!cells 6: 0 1 1 0 / 7: 0 1 1 1 / −8: 1* 0* 0* 0* / −7: 1* 0* 0* 1* noidx | Nach 0111 springt es auf −8 und zählt dann weiter hinauf.

::: Minus 20 mit 8 Bit
? Stelle −20 dar.
20 = 0001 0100
umkehren: 1110 1011
plus 1: 1110 1100
= 1110 1100
:::

Probe mit Stellenwerten: Die vorderste Stelle zählt **minus** 128. −128 + 64 + 32 + 8 + 4 = −20. Stimmt!

Abkürzung: Von rechts bis und mit der ersten 1 abschreiben, alles links davon umkehren.

## Positive Zahlen bleiben, wie sie sind
Viele kehren auch 20 um. Nein! Nur für **negative** Zahlen rechnet man das Komplement. Und führende Nullen gehören dazu. Wer 10100 statt 0001 0100 umkehrt, bekommt Unsinn.

| Bits | kleinste | grösste |
| 4 | −8 | 7 |
| 8 | −128 | 127 |
| 16 | −32’768 | 32’767 |

## Subtrahieren heisst addieren
30 − 12 = 30 + (−12).
!cells 30: 0 0 0 1 1 1 1 0 / −12: 1 1 1 1 0 1 0 0 / Summe: 0* 0* 0* 1* 0* 0* 1* 0* noidx | Ergebnis 18. Der Übertrag links fällt weg.

Der Prozessor braucht also kein eigenes Bauteil für Minus.

## Überlauf erkennen
::: Erlaubt oder nicht?
? 100 + 50 mit 8 Bit
0110 0100 + 0011 0010 = 1001 0110
vorne steht 1, also negativ: −106
= Überlauf, denn 150 ist grösser als 127
:::

Regel: Zwei positive Zahlen geben eine negative, oder zwei negative eine positive? **Überlauf.** Bei verschiedenen Vorzeichen kann es nie passieren.

## Kälte am Jungfraujoch
Ein Temperatursensor sendet 1111 0011 als 8-Bit-Zahl. Liest ein Programm sie ohne Vorzeichen, meldet es +243 Grad. Richtig: −128 + 64 + 32 + 16 + 2 + 1 = −13. Beim Bau von Messgeräten steht deshalb im Datenblatt, ob der Wert «signed» oder «unsigned» ist.

```py
def deute(bits):
    wert = int(bits, 2)
    if bits[0] == "1":
        wert = wert - 2 ** len(bits)
    return wert
print(deute("11110011"), deute("01110011"))
---
-13 115
```

## Das Jahr 2038
Viele Systeme zählen Sekunden seit 1970 in 32 Bit mit Vorzeichen. Die grösste Zahl ist 2’147’483’647. Am 19. Januar 2038 springt sie ins Minus, und alte Geräte glauben, es sei Dezember 1901. Rechnet nach, wie viele Jahre 2³¹ Sekunden sind. Welche Geräte in eurer Umgebung könnten dann noch laufen: Lift, Heizung, Stellwerk?
