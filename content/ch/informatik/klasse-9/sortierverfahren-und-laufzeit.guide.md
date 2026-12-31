## Verdopple die Daten
| Daten | n | n · log₂ n | n² |
| 1’000 | 1’000 | 10’000 | 1’000’000 |
| 2’000 | 2’000 | 22’000 | 4’000’000 |

::: Vom Schulhaus zur Schweiz
? Bubblesort braucht für 1’000 Namen 0.05 s. Wie lange für 1 Million?
1’000-mal mehr Daten
1’000² = 1’000’000-mal mehr Zeit
0.05 × 1’000’000 = 50’000 s
= fast 14 Stunden
:::

Ein doppelt so schneller Computer bräuchte immer noch sieben. Ein besseres **Verfahren** schafft es in einer Sekunde.

## Mergesort
!cells Start: 6 3 8 1 7 2 5 4 / Paare: 3* 6* 1! 8! 2* 7* 4! 5! / Vierer: 1* 3* 6* 8* 2! 4! 5! 7! / Fertig: 1* 2* 3* 4* 5* 6* 7* 8* noidx | Drei Runden für acht Zahlen, denn 2 hoch 3 ist 8.

```py
def zusammen(a, b):
    c = []
    while a and b:
        c.append(a.pop(0) if a[0] <= b[0] else b.pop(0))
    return c + a + b
print(zusammen([1, 3, 6, 8], [2, 4, 5, 7]))
---
[1, 2, 3, 4, 5, 6, 7, 8]
```
Man vergleicht immer nur die **vordersten** beiden. Das ist der ganze Trick.

## Guter und schlechter Tag
Insertionsort ist bei fast sortierten Daten sehr schnell: Bei n Elementen nur n − 1 Vergleiche. Liegt alles verkehrt herum, sind es n · (n − 1) : 2. Selectionsort braucht **immer** gleich viele. Man nennt es besten, mittleren und schlechtesten Fall.

## Stabil sortieren
Eine Rangliste vom Dorflauf ist nach Startnummer geordnet. Jetzt sortierst du nach Kategorie. Bleiben Läuferinnen derselben Kategorie in der alten Reihenfolge, ist das Verfahren **stabil**. Insertionsort und Mergesort sind es, Selectionsort in der üblichen Form nicht.

## Zählen statt vergleichen
Bei 24 Noten zwischen 1 und 6 genügt eine Strichliste mit elf Fächern (1, 1.5, 2 … 6). Danach schreibst du sie hintereinander auf. Das braucht nur rund n Schritte! Es klappt, weil es wenige mögliche Werte gibt. Wann wäre diese Idee unbrauchbar?

## Selbst messen
```py norun
import random, time
for n in [500, 1000, 2000, 4000]:
    daten = [random.random() for _ in range(n)]
    start = time.time()
    sortiere(daten)
    print(n, round(time.time() - start, 3))
```
Setzt euer Verfahren ein und wiederholt jede Messung dreimal. Teilt die Zeiten durch n² und durch n. Welche der beiden Spalten bleibt ungefähr **konstant**? Sie verrät die Laufzeitklasse. Vergleicht danach mit dem eingebauten sorted().
