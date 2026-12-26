## Das Reiskorn auf dem Schachbrett

Ein Weiser wünschte sich vom König Reis: ein Korn auf das erste Feld, zwei auf das zweite, vier auf das dritte, immer doppelt so viele. Der König lachte. Auf dem 64. Feld hätten über neun Trillionen Körner liegen müssen, mehr als alle Felder der Welt in vielen Jahrhunderten hergeben.

So fühlt sich **exponentielles** Wachstum an: lange harmlos, dann plötzlich unmöglich. Die Komplexität eines Algorithmus sagt dir, ob du auf so ein Schachbrett zusteuerst.

## Dieselbe Eingabe, sehr verschiedene Kosten

| n | n² | 2ⁿ |
| 10 | 100 | 1024 |
| 20 | 400 | rund 1 Million |
| 30 | 900 | rund 1 Milliarde |
| 50 | 2500 | rund 1 Billiarde |

Ein Rechner, der eine Milliarde Schritte je Sekunde schafft, braucht für die letzte Zeile entweder 2,5 Mikrosekunden oder etwa 13 Tage.

## Die Laufzeit am Code ablesen

- Kein Durchlauf, nur ein direkter Zugriff wie `liste[7]`: **O(1)**.
- Eine Schleife über alle Elemente: **O(n)**.
- Eine Schleife, in der sich der Rest jedes Mal halbiert: **O(log n)**.
- Zwei geschachtelte Schleifen über alle Elemente: **O(n²)**.
- Zwei Schleifen **nacheinander**: weiterhin O(n), denn n + n ist nur 2n.

```py
def schritte(n):
    zaehler = 0
    while n > 1:
        n = n // 2
        zaehler += 1
    return zaehler

for n in (16, 1024, 1000000):
    print(n, schritte(n))
---
16 4
1024 10
1000000 19
```

Aus einer Million werden nur 19 Schritte. Das ist die Kraft des Halbierens.

## Warum man Vorfaktoren weglässt

Ein Verfahren mit 100n Schritten und eines mit n² Schritten: Bei n = 50 gewinnt das zweite, bei n = 100 herrscht Gleichstand, danach siegt das erste für immer. Die O-Notation fragt nur nach dem Verhalten für große n. Bei kleinen Mengen darf man also ruhig das einfache Verfahren wählen.

::: Schätzen mit dem Verhältnis
? Ein O(n²)-Verfahren braucht für 300 Datensätze 2 Sekunden. Wie lange ungefähr für 1500?
1500 : 300 = 5.
5² = 25.
2 · 25 = 50.
= etwa 50 Sekunden
:::

Bei O(n log n) wächst die Zeit nur etwas stärker als die Datenmenge. Fünfmal so viele Daten kosten dann gut fünfmal so viel Zeit.

## Korrekt, endlich, schnell

Drei Eigenschaften, drei verschiedene Prüfungen:

1. **Korrekt**: Liefert er für jede erlaubte Eingabe das Richtige? Tests zeigen Fehler, aber nie, dass es keine gibt.
2. **Terminiert**: Gibt es etwas, das bei jedem Schritt kleiner wird und nicht unter null kann?
3. **Effizient**: Wie wächst der Aufwand?

Ein schneller, aber falscher Algorithmus nützt niemandem.

## Wenn Probieren nicht reicht

Eine Paketfahrerin soll 15 Adressen besuchen. Es gibt über eine Billion Reihenfolgen. Statt alle zu prüfen, nimmt man eine **Heuristik**, etwa „fahr immer zur nächstgelegenen“. Das Ergebnis ist meist gut, aber nicht garantiert das beste. Navigationsgeräte und Lieferdienste leben von solchen Kompromissen.

## Irrwege

- „O(1) heißt: ein einziger Schritt.“ Es heißt: gleich viele Schritte, egal wie groß n ist. <!--wrong-->
- „Doppelte Daten bei 2ⁿ kosten doppelte Zeit.“ Schon **ein** Element mehr verdoppelt sie. <!--wrong-->
- „O(log n) ist fast wie O(n).“ Bei einer Milliarde Elementen steht 30 gegen eine Milliarde. <!--wrong-->
