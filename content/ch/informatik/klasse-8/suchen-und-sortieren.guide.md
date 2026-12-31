## Suchen im Klassenbuch
!cells Aebi Bieri Egli Frei! Kunz Meier Zaugg | Gesucht ist Meier. Zuerst schaut man in die Mitte.

Frei kommt vor Meier. Also fällt die linke Hälfte **samt Frei** weg. Neue Mitte: Meier. Gefunden, nach zwei Vergleichen.

::: Wie viele Schritte höchstens?
? Der Kanton Zürich hat rund 1.6 Millionen Einwohner in einer sortierten Liste. Wie oft muss man halbieren?
2¹⁰ ist rund 1’000, 2²⁰ rund 1’000’000
2²¹ ist rund 2’000’000
= höchstens 21-mal
:::

Lineares Suchen bräuchte bis zu 1.6 Millionen Vergleiche. Aber binäre Suche klappt **nur**, wenn sortiert ist. Bei einem unsortierten Haufen Socken nützt Halbieren nichts.

## Bubblesort mit vier Jasskarten
!cells Start: 9 6 8 7 / Vergleich_1: 6! 9! 8 7 / Vergleich_2: 6 8! 9! 7 / Vergleich_3: 6 8 7! 9* noidx | Nach dem ersten Durchgang sitzt die grösste Karte hinten.

Der zweite Durchgang gibt 6 7 8 9. Woran erkennt das Programm, dass es fertig ist? Wenn in einem Durchgang **nichts** getauscht wurde.

## Drei Verfahren am Tisch erkennen
| Verfahren | so geht es |
| Bubblesort | Nachbarn tauschen |
| Selectionsort | kleinste Karte suchen, nach vorne legen |
| Insertionsort | nächste Karte an der richtigen Stelle einstecken |

Wie sortierst du deine Karten beim Jassen? Die meisten machen Insertionsort, ohne es zu wissen.

```py
def einstecken(karten):
    for i in range(1, len(karten)):
        k = karten[i]
        j = i
        while j > 0 and karten[j - 1] > k:
            karten[j] = karten[j - 1]
            j = j - 1
        karten[j] = k
        print(karten)
einstecken([9, 6, 8, 7])
---
[6, 9, 8, 7]
[6, 8, 9, 7]
[6, 7, 8, 9]
```

## Vergleiche zählen
Selectionsort braucht bei n Karten n · (n − 1) : 2 Vergleiche. Bei 9 Karten 36, bei 36 Karten 630. Viermal so viele Karten, etwa siebzehnmal so viel Arbeit.

## Wonach sortieren?
Ortsnamen: Kommt Zürich vor oder nach Zug? Python vergleicht Zeichennummern, und dort steht ü hinter z. Im Telefonbuch gilt Ü als U oder UE. Und «10» steht als Text vor «9». Vergleiche die Reihenfolge der Dateien Bild9 und Bild10 auf deinem Computer.

## Wettsortieren
Zwei Teams sortieren je 16 nummerierte Zettel. Team A darf nur Nachbarn tauschen. Team B teilt in zwei Hälften, sortiert sie und fügt sie dann im **Reissverschluss** zusammen. Zählt Vergleiche statt Sekunden. Wiederholt es mit 32 Zetteln und erklärt, warum der Abstand wächst.
