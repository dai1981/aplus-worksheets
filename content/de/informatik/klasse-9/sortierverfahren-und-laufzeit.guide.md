## Zwei Programme, eine Stoppuhr

Jonas und Aylin lassen ihre Sortierprogramme um die Wette laufen. Bei 100 Zahlen sind beide sofort fertig. Bei 100 000 Zahlen ist Aylins Programm nach einem Wimpernschlag durch, bei Jonas dreht sich minutenlang der Kreis. Beide Rechner sind gleich schnell. Der Unterschied steckt im **Wachstum**.

Darum misst die Informatik nicht in Sekunden. Sekunden hängen vom Gerät ab. Man zählt lieber, wie oft verglichen wird, und fragt: Was passiert, wenn die Datenmenge wächst?

## Vergleiche zählen

Selectionsort sucht jedes Mal das Minimum im unsortierten Rest. Bei 5 Karten sind es erst 4 Vergleiche, dann 3, 2 und 1. Zusammen 10. Allgemein ergibt das n · (n − 1) : 2.

| n | Vergleiche |
| 5 | 10 |
| 10 | 45 |
| 100 | 4950 |
| 1000 | 499 500 |

Zehnmal so viele Karten kosten ungefähr hundertmal so viele Vergleiche. Solches Wachstum heißt quadratisch.

::: Hochrechnen
? Ein quadratisches Verfahren sortiert 2000 Adressen in 0,5 Sekunden. Wie lange braucht es ungefähr für 10 000?
10 000 : 2000 = 5, also 5-mal so viele Daten.
5 · 5 = 25.
0,5 · 25 = 12,5.
= etwa 12,5 Sekunden
:::

## Mergesort: Teilen macht schnell

Zwei bereits sortierte Stapel lassen sich blitzschnell vereinen: Du vergleichst nur die beiden obersten Karten und nimmst die kleinere. Mergesort nutzt genau das. Er halbiert so lange, bis nur noch einzelne Karten übrig sind, denn eine einzelne Karte ist immer sortiert. Dann fügt er wieder zusammen.

!cells Start: 6 3 8 1 / Paare: 3* 6* 1! 8! / Fertig: 1* 3* 6* 8* noidx | Erst entstehen sortierte Paare, dann ein sortiertes Ganzes.

Bei 1000 Elementen halbiert man etwa 10-mal. Auf jeder Ebene werden rund 1000 Karten bewegt. Das macht etwa 10 000 Schritte statt einer halben Million.

## Welches Verfahren wofür?

- **Insertionsort** glänzt, wenn die Daten schon fast sortiert sind. Dann muss er kaum schieben.
- **Selectionsort** tauscht am wenigsten. Das zählt, wenn das Umräumen teuer ist, etwa bei schweren Kisten.
- **Bubblesort** ist leicht zu verstehen, in der Praxis aber selten die beste Wahl.
- **Mergesort** ist bei großen Mengen weit vorn, braucht aber zusätzlichen Platz.

## Der beste und der schlechteste Fall

Dieselbe Liste kann einem Verfahren leicht- oder schwerfallen. Bubblesort mit Abbruch erkennt eine fertige Liste nach einem Durchlauf, also nach n − 1 Vergleichen. Steht alles verkehrt herum, tauscht er bei jedem Vergleich. Selectionsort ist das egal, er vergleicht immer gleich oft.

## Selbst messen

```py
def vergleiche(liste):
    zahl = 0
    for i in range(len(liste)):
        for j in range(i + 1, len(liste)):
            zahl += 1
            if liste[j] < liste[i]:
                liste[i], liste[j] = liste[j], liste[i]
    return zahl

print(vergleiche([4, 2, 9, 1, 7]))
print(vergleiche(list(range(50))))
---
10
1225
```

Zähle mit einer zweiten Variablen auch die Tauschvorgänge und vergleiche sortierte, zufällige und umgekehrte Listen.

## Trugschlüsse

- „Ein schnellerer Computer löst das Problem.“ Ein zehnmal so schneller Rechner schafft in derselben Zeit bei quadratischem Wachstum nur gut dreimal so viele Daten. <!--wrong-->
- „n² ist genau die Laufzeit.“ Es beschreibt nur, wie sie wächst. <!--wrong-->
- „Bei Insertionsort steht nach dem ersten Schritt das Kleinste vorn.“ Das gilt für Selectionsort. Bei Insertionsort ist der vordere Teil nur **in sich** sortiert. <!--wrong-->
