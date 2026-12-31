## Wachstum schlägt Hardware
!fn 0 16 0 64 2 8 x*log(x)/log(2)@1:16 x^2@0:8 2^x@0:6 ~x | Gestrichelt: n. Grün: n · log n. Danach n² und 2 hoch n, das am steilsten steigt.

| Klasse | n = 20 | n = 40 | Beispiel |
| log n | 4 | 5 | binäre Suche |
| n | 20 | 40 | Maximum suchen |
| n² | 400 | 1’600 | alle Paare |
| 2ⁿ | 1 Mio. | 1 Billion | alle Teilmengen |

::: Laufzeit bestimmen
? Aussen for i in range(n), innen for j in range(i). Wie viele Durchläufe?
0 + 1 + 2 + … + (n − 1) = n · (n − 1) : 2
höchste Potenz zählt, Faktor weglassen
= O(n²)
:::

Zwei Schleifen **hintereinander** sind O(n), nur verschachtelte multiplizieren sich. Halbiert sich der Rest jedes Mal, ist es O(log n).

## Handelsreisende mit GA
Eine Reise durch alle 26 Kantonshauptorte, jeder genau einmal, möglichst kurz. Es gibt 25! : 2 ≈ 7.8 · 10²⁴ Rundreisen. Bei einer Milliarde pro Sekunde wären das rund 250 Millionen Jahre. Für dieses Problem kennt man kein schnelles exaktes Verfahren. Es ist **NP-schwer**.

Greedy geht so: immer zum nächsten unbesuchten Ort. Schnell, oft gut, nie garantiert optimal. Der Rückweg wird meistens teuer.

```py
orte = {"Bern": (0, 0), "Fribourg": (-3, -1), "Solothurn": (1, 3), "Luzern": (6, 1), "Aarau": (5, 4)}
def d(a, b):
    (x, y), (u, v) = orte[a], orte[b]
    return ((x - u) ** 2 + (y - v) ** 2) ** 0.5
tour, rest = ["Bern"], set(orte) - {"Bern"}
while rest:
    n = min(sorted(rest), key=lambda o: d(tour[-1], o))
    tour.append(n)
    rest.remove(n)
print(tour)
---
['Bern', 'Fribourg', 'Solothurn', 'Aarau', 'Luzern']
```
Mit fünf Orten kannst du alle 12 Rundreisen von Hand prüfen. Ist die Greedy-Tour hier die kürzeste?

## Rucksack für die Hochtour
Platz für 10 kg. Seil 4 kg/Nutzen 8, Zelt 5/9, Kocher 3/5, Biwaksack 2/4.
!cells kg: 0 1 2 3 4 5 6 7 8 9 10 / bester_Nutzen: 0 0 4 5 8 9 12 13 14 17 18 noidx | Tabelle füllen statt alles probieren: dynamische Programmierung

Mit 10 kg erreicht man 18: Zelt, Kocher und Biwaksack. Nach Nutzen pro Kilo gierig zu packen, ergibt Seil, Biwaksack, Kocher mit 9 kg und 17. **Gierig ist nicht immer am besten.**

## P gleich NP?
Bei manchen Problemen ist eine Lösung schnell **geprüft**, aber schwer gefunden, wie beim Sudoku. Ob schnelles Prüfen immer auch schnelles Finden bedeutet, weiss niemand. Eine Million Dollar warten. Der ETH-Informatiker Juraj Hromkovič vermittelt solche Fragen seit Jahrzehnten an Schulen.

## Korrektheit
Testen zeigt Fehler, aber nie deren Abwesenheit. Eine **Invariante** ist eine Aussage, die vor und nach jeder Runde stimmt. Beim Maximum: «hoch ist das Grösste aller bisher gesehenen.» Formuliert die Invariante für Selectionsort und begründet damit, warum er am Ende sortiert hat. Beweist auch, dass er anhält.
