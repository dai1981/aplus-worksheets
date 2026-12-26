## Zwei Philosophien

Mergesort und Quicksort folgen beide dem Prinzip „teile und herrsche“. Trotzdem arbeiten sie genau entgegengesetzt:

| | Mergesort | Quicksort |
| Teilen | trivial, einfach halbieren | hier steckt die Arbeit |
| Zusammensetzen | hier steckt die Arbeit | trivial, nichts zu tun |

Wer das verstanden hat, kann beide jederzeit aus dem Kopf rekonstruieren.

## Mergesort in Python

```py n
def merge(a, b):
    erg = []
    while a and b:
        if a[0] <= b[0]:
            erg.append(a.pop(0))
        else:
            erg.append(b.pop(0))
    return erg + a + b

def mergesort(x):
    if len(x) <= 1:
        return x
    m = len(x) // 2
    return merge(mergesort(x[:m]), mergesort(x[m:]))

print(mergesort([38, 27, 43, 3, 9, 82, 10]))
---
[3, 9, 10, 27, 38, 43, 82]
```

Das `<=` in Zeile 4 ist kein Zufall. Bei gleichen Werten kommt das Element aus der linken Hälfte zuerst. Ein Verfahren, das die Reihenfolge gleicher Elemente bewahrt, heißt **stabil**. Sortierst du eine Klassenliste erst nach Vornamen und dann stabil nach Nachnamen, stehen die Kinder mit gleichem Nachnamen richtig.

(Das `pop(0)` ist zum Verstehen gut, für große Listen nimmt man Indizes, weil jedes Entfernen vorn alle anderen verschiebt.)

## Quicksort mit Stift und Papier

::: Ein Teilungsschritt
? Pivot sei das erste Element. Teile [31, 12, 45, 8, 60, 27].
Kleiner als 31: 12, 8, 27.
Größer als 31: 45, 60.
Die 31 steht zwischen beiden Teilen und damit schon endgültig richtig.
= [12, 8, 27] 31 [45, 60]
:::

Danach geht es mit beiden Teilen genauso weiter. Achtung in Klausuren: Je nach Fassung bleibt die Reihenfolge innerhalb der Teile erhalten oder nicht. Halte dich an das angegebene Verfahren.

## Warum n · log n?

Zeichne den Teilungsbaum für 8 Elemente: eine Ebene mit 8, eine mit 4 und 4, eine mit 2, 2, 2, 2. Auf **jeder** Ebene werden beim Zusammenfügen höchstens 8 Vergleiche fällig. Es gibt 3 Ebenen, denn 2³ = 8. Also höchstens 24 Schritte. Bei einer Million Elementen sind es etwa 20 Ebenen, also 20 Millionen statt einer Billion bei n².

Mergesort halbiert immer gleichmäßig, darum gilt das in jedem Fall. Bei Quicksort hängt es vom Pivot ab.

## Wenn Quicksort langsam wird

Nimmt man stets das erste Element und ist die Liste **schon sortiert**, entsteht jedes Mal ein leerer Teil und einer mit n − 1 Elementen. Aus log n Ebenen werden n, und die Laufzeit ist quadratisch. Ausgerechnet die einfachste Eingabe ist hier die schlimmste. Gegenmittel sind ein zufälliges Pivot oder der mittlere Wert aus erstem, mittlerem und letztem Element.

## Was in der Praxis zählt

- **Speicher**: Mergesort braucht Platz für eine zweite Liste, Quicksort kann fast ohne auskommen.
- **Kleine Reste**: Unter etwa 10 bis 20 Elementen ist Insertionsort schneller, darum schalten viele Bibliotheken um.
- **Vorsortierung**: Pythons `sorted` erkennt bereits geordnete Abschnitte und verschmilzt sie. Es ist stabil.

## Eine Grenze, die niemand unterbietet

Verfahren, die nur vergleichen, können im schlechtesten Fall nicht mit weniger als ungefähr n · log n Vergleichen auskommen. Der Grund: Es gibt n! mögliche Reihenfolgen, und jeder Vergleich halbiert die Möglichkeiten bestenfalls.

## Nicht hereinfallen

- „Quicksort heißt so, also ist er immer der schnellste.“ Im ungünstigsten Fall ist er so langsam wie Bubblesort. <!--wrong-->
- „Merge funktioniert mit beliebigen Listen.“ Nur wenn beide schon sortiert sind. <!--wrong-->
- „Die Abbruchbedingung ist Länge 0.“ Dann läuft Mergesort bei einem Element endlos, denn 1 Element lässt sich in 0 und 1 teilen. <!--wrong-->
