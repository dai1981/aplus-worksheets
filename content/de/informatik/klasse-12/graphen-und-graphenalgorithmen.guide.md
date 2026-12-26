## Euler, sieben Brücken und ein Spaziergang

Königsberg, 1736: Kann man über alle sieben Brücken der Stadt gehen, jede genau einmal? Leonhard Euler ließ Häuser, Straßen und Entfernungen weg und behielt nur Landstücke und Verbindungen. Aus der Landkarte wurde ein Graph, und die Antwort war plötzlich leicht. Ein solcher Rundweg verlangt, dass an jedem Knoten eine gerade Anzahl Kanten hängt, denn wer hineinkommt, muss auch wieder hinaus. In Königsberg war das nirgends der Fall.

Dieses Weglassen heißt **Abstraktion** und ist der eigentliche Zaubertrick: Straßennetz, Freundeskreis und Stundenplan werden zum selben mathematischen Gebilde.

## Zwei Arten zu speichern

!net A=60,40 B=182,40 C=60,140 D=182,140 E=304,90 A-B:2 A-C:5 B-C:1 B-D:7 C-D:3 D-E:2 B-E:9 364x180 | Unser Beispielgraph mit Gewichten.

- **Adjazenzmatrix**: Eine Tabelle mit n Zeilen und n Spalten. „Gibt es eine Kante von B nach D?“ beantwortet ein einziger Blick. Bei 10 000 Knoten sind es allerdings 100 Millionen Felder.
- **Adjazenzliste**: Zu jedem Knoten nur seine Nachbarn. Sparsam, wenn es wenige Kanten gibt, wie bei Straßen.

Im ungerichteten Graphen ist die Matrix an der Diagonale gespiegelt.

## Breite gegen Tiefe

Der Code beider Suchen unterscheidet sich nur darin, **wo** man den nächsten Knoten entnimmt:

```py
from collections import deque
g = {"A": "BC", "B": "ACDE", "C": "ABD", "D": "BCE", "E": "BD"}

def breite(start):
    gesehen, schlange, weg = {start}, deque([start]), []
    while schlange:
        k = schlange.popleft()
        weg.append(k)
        for n in g[k]:
            if n not in gesehen:
                gesehen.add(n)
                schlange.append(n)
    return weg

print(breite("A"))
---
['A', 'B', 'C', 'D', 'E']
```

Knoten werden schon beim Einreihen als gesehen markiert, nicht erst beim Entnehmen. Sonst stünden manche doppelt in der Schlange. Die Breitensuche findet Wege mit den wenigsten **Kanten**. Gewichte ignoriert sie.

## Dijkstra als Tabelle

::: Kürzeste Wege ab A
? Fülle Zeile für Zeile. Eingeklammerte Knoten sind endgültig.
(A) 0: B wird 2, C wird 5.
(B) 2: C verbessert sich auf 2 + 1 = 3, D wird 9, E wird 11.
(C) 3: D verbessert sich auf 3 + 3 = 6.
(D) 6: E verbessert sich auf 6 + 2 = 8.
= A–B–C–D–E mit Länge 8
:::

Notiere zu jeder Verbesserung auch den **Vorgänger**. Am Ende liest du den Weg vom Ziel aus rückwärts: E von D, D von C, C von B, B von A.

Der Weg mit den wenigsten Kanten wäre A–B–E gewesen. Er kostet 11.

## Warum negative Gewichte alles verderben

Dijkstra erklärt einen Knoten für endgültig, weil jeder andere Weg dorthin nur länger werden kann. Eine Kante mit −4 macht dieses Argument kaputt. Für solche Fälle gibt es andere Verfahren, etwa Bellman-Ford.

## Wo Graphen stecken

| Situation | Knoten und Kanten |
| Navigation | Kreuzungen, Straßen mit Fahrzeit |
| Soziales Netz | Personen, Freundschaften |
| Projektplan | Aufgaben, „muss vorher fertig sein“ |
| Webseiten | Seiten, Links (gerichtet) |

## Punktverluste vermeiden

- Gleichstände ohne Regel auflösen. Gib an: alphabetisch oder wie in der Aufgabe verlangt. <!--wrong-->
- Abstände bereits abgeschlossener Knoten noch einmal ändern. <!--wrong-->
- „Tiefensuche findet den kürzesten Weg.“ Sie findet irgendeinen. <!--wrong-->
