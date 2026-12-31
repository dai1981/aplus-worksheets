## Warum n²?
Selectionsort sucht im ersten Durchgang unter n Elementen, dann unter n − 1, und so weiter. Die Summe ist n · (n − 1) : 2, grob gesagt ein halbes **Quadrat**.

::: Hochrechnen
? 1000 Schülerdaten brauchen mit Bubblesort 0,1 s. Wie lange für 100 000?
100-mal so viele Daten
100 · 100 = 10 000-mal so lange
0,1 · 10 000 = 1000
= rund 17 Minuten. Mergesort schafft es in weniger als einer Sekunde.
:::

## Mergesort: teilen und zusammenführen
!tree 7_3_9_1(7_3(7,3),9_1(9,1)) | Hinunter teilen, hinauf sortiert verschmelzen: 3 7 und 1 9 werden 1 3 7 9.
```py
def merge(a, b):
    r = []
    while a and b:
        r.append(a.pop(0) if a[0] <= b[0] else b.pop(0))
    return r + a + b
def sortiere(x):
    if len(x) < 2:
        return x
    m = len(x) // 2
    return merge(sortiere(x[:m]), sortiere(x[m:]))
print(sortiere([7, 3, 9, 1, 8]))
---
[1, 3, 7, 8, 9]
```
Zwei sortierte Kartenstapel verbindest du, indem du immer nur die **obersten** vergleichst.

## Selbst messen statt glauben
```py
def vergleiche(z):
    n = 0
    for ende in range(len(z) - 1, 0, -1):
        for i in range(ende):
            n += 1
            if z[i] > z[i + 1]:
                z[i], z[i + 1] = z[i + 1], z[i]
    return n
for n in (10, 20, 40, 80):
    print(n, vergleiche(list(range(n, 0, -1))))
---
10 45
20 190
40 780
80 3160
```
Doppelt so viele Daten, ungefähr **viermal** so viele Vergleiche. Zeitmessung mit der Uhr schwankt, Zählen nicht.

## Bester und schlechtester Fall
| Verfahren | günstig | ungünstig |
| Insertionsort | n | n² |
| Selectionsort | n² | n² |
| Mergesort | n log n | n log n |
| Quicksort | n log n | n² |

Quicksort trifft es schlecht, wenn das Pivotelement immer das kleinste ist. Darum wählt man es zufällig.

## Was Python wirklich tut
sorted() benützt Timsort, eine Mischung aus Merge- und Insertionsort. Es erkennt schon sortierte Stücke. Schreib Sortieren zum **Lernen** selbst, im echten Programm nimm die eingebaute Funktion.

## Sortieren ohne Vergleichen
Briefe im Verteilzentrum sortiert man nach Postleitzahl: erst nach der ersten Ziffer (1 Wien, 4 Oberösterreich, 6 Tirol und Vorarlberg), dann nach der zweiten. Das ist Radixsort und kann **linear** sein. Warum widerspricht das nicht der Regel, dass Vergleichen mindestens n log n braucht?
