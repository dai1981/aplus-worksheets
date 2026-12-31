## Telefonbuch oder Zettelhaufen
Im Haufen musst du jeden Zettel anschauen: **lineare** Suche. Im Wörterbuch schlägst du in der Mitte auf und wirfst die Hälfte weg: **binäre** Suche.

!cells 3 8 12* 19 27 31 44 / 3 8 12 19! 27 31 44 | Gesucht: 12. Erster Blick in die Mitte: 19, zu groß, also links weiter.

::: Wie oft höchstens?
? 1000 sortierte Namen
1000, 500, 250, 125, 62, 31, 15, 7, 3, 1
= 10 Blicke. Linear wären es bis zu 1000.
:::
Bei einer Million Namen sind es nur 20. Aber: Ohne **Sortierung** funktioniert es nicht.

## Bubblesort von Hand
!cells Start: 5 2 9 1 noidx / 1.: 2 5 9! 1! noidx / Ende_1.: 2 5 1 9* noidx / 2.: 2 1 5* 9* noidx / 3.: 1* 2* 5* 9* noidx | Nach jedem Durchlauf steht das nächste große Element fest.

```py
z = [5, 2, 9, 1]
for ende in range(len(z) - 1, 0, -1):
    for i in range(ende):
        if z[i] > z[i + 1]:
            z[i], z[i + 1] = z[i + 1], z[i]
    print(z)
---
[2, 5, 1, 9]
[2, 1, 5, 9]
[1, 2, 5, 9]
```

## Drei Verfahren, drei Bilder
| Verfahren | wie im Alltag |
| Bubblesort | Turnsaal: Nachbarn tauschen nach Größe |
| Selectionsort | jedes Mal den Kleinsten holen |
| Insertionsort | Schnapskarten in die Hand stecken |

Ist die Liste fast sortiert, ist Insertionsort **unschlagbar** schnell.

::: Vergleiche zählen
? Selectionsort mit 6 Zahlen
5 + 4 + 3 + 2 + 1 = 15
= 15 Vergleiche, egal wie die Zahlen liegen
:::

## Stabil sortieren
Du sortierst eine Klassenliste erst nach Vornamen, dann nach Klasse. Bleiben die Vornamen innerhalb der 4b in Ordnung, war das Verfahren **stabil**. Bubblesort und Insertionsort sind es.

## Tückische Reihenfolge
```py
print(sorted(["10", "9", "2"]))
print(sorted([10, 9, 2]))
print(sorted(["Zell", "Ötztal", "Arlberg"]))
---
['10', '2', '9']
[2, 9, 10]
['Arlberg', 'Zell', 'Ötztal']
```
Texte werden Zeichen für Zeichen verglichen, und das Ö steht hinter dem Z.

## Tanzende Klasse
Acht Kinder bekommen Zahlen und führen ein Verfahren **stumm** vor. Ein Kind stoppt die Vergleiche. Die anderen erraten, welches Verfahren es war. Woran habt ihr es erkannt?
