## Wachstum fühlen
!fn 0 10 0 100 1 20 x^2 10*x 30*sqrt(x) | Quadratisch überholt linear bei n = 10, egal wie langsam es anfängt.

| Klasse | n = 10 | n = 1000 |
| O(1) | 1 | 1 |
| O(log n) | 3 | 10 |
| O(n) | 10 | 1000 |
| O(n log n) | 33 | 10 000 |
| O(n²) | 100 | 1 000 000 |
| O(2ⁿ) | 1024 | 301-stellige Zahl |

## Aus Code ablesen
```py
def a(l):
    return l[0]
def b(l):
    return sum(l)
def c(l):
    n = 0
    for x in l:
        for y in l:
            n += 1
    return n
print(a([5, 6]), b([5, 6]), c([1] * 30))
---
5 11 900
```
Keine Schleife: O(1). Eine: O(n). Verschachtelt: O(n²). **Hintereinander** addiert man, und nur das Größte bleibt übrig: O(n) + O(n²) wird O(n²).

::: Schneller Rechner oder besserer Algorithmus?
? Der neue PC ist 100-mal so schnell. Wie viel mehr Daten schafft ein O(n²)-Verfahren in gleicher Zeit?
Wurzel aus 100
= nur 10-mal so viele. Bei O(2ⁿ) wären es bloß 7 Elemente mehr.
:::

## Das Problem der Handlungsreisenden
Eine Vertreterin will alle neun Landeshauptstädte besuchen und möglichst wenig fahren. Feste Startstadt: 8! : 2 = 20 160 Rundreisen, kein Problem. Bei 25 Orten sind es mehr als 10²³. Niemand kennt ein schnelles exaktes Verfahren.

| Weg | Eigenschaft |
| alles probieren | sicher, aber unmöglich lang |
| immer zum nächsten | schnell, oft 20 % zu lang |
| verbessern in Runden | gut genug für die Post |

„Gut genug“ nennt man eine **Heuristik**.

## P und NP
Ein gelöstes Sudoku prüfst du in einer Minute. Finden dauert länger. Ist alles, was sich schnell prüfen lässt, auch schnell **lösbar**? Dafür gibt es eine Million Dollar.

## Was gar nicht geht
Ob ein beliebiges Programm irgendwann anhält, kann kein Programm der Welt immer entscheiden. Alan Turing bewies das 1936, aufbauend auf Ideen von Kurt Gödel aus Wien.

## Speicher zählt auch
Mit einer Tabelle vorberechneter Werte wird man schneller und braucht mehr Platz. Die Entscheidung heißt Zeit-Platz-**Tausch**.

## Doppelte finden
Eine Liste mit 100 000 Kundennummern: Gibt es eine zweimal? Schreib drei Verfahren (alle Paare, erst sortieren, mit einem set) und gib zu jedem die Klasse an. Schätz, **bevor** du misst.
