## Euklid war schneller

Rund 300 v. Chr. beschrieb Euklid, wie man den größten gemeinsamen Teiler zweier Zahlen findet. Sein Verfahren ist eines der ältesten, das heute noch auf jedem Computer läuft, und in moderner Schreibweise passt es in drei Zeilen:

> ggT(a, 0) = a
> ggT(a, b) = ggT(b, a mod b)

::: ggT(84, 30)
? Verfolge die Aufrufe.
84 mod 30 = 24, also ggT(30, 24).
30 mod 24 = 6, also ggT(24, 6).
24 mod 6 = 0, also ggT(6, 0).
= 6
:::

Warum endet das immer? Der Rest ist stets kleiner als der Teiler. Das zweite Argument wird also bei jedem Aufruf kleiner, bleibt aber nie unter 0. Mit genau diesem Argument begründest du in Klausuren die **Terminierung**.

## Die Türme von Hanoi

Drei Stäbe, n Scheiben, immer nur eine bewegen, nie eine größere auf eine kleinere legen. Wer sich die Züge einzeln merken will, scheitert. Rekursiv gedacht sind es drei Sätze:

1. Bringe die oberen n − 1 Scheiben auf den Hilfsstab.
2. Lege die größte ans Ziel.
3. Bringe die n − 1 Scheiben vom Hilfsstab darauf.

```py
def hanoi(n, von, hilf, ziel):
    if n == 0:
        return 0
    zuege = hanoi(n - 1, von, ziel, hilf)
    zuege += 1
    zuege += hanoi(n - 1, hilf, von, ziel)
    return zuege

print([hanoi(n, "A", "B", "C") for n in range(1, 7)])
---
[1, 3, 7, 15, 31, 63]
```

Aus Z(n) = 2 · Z(n − 1) + 1 folgt 2ⁿ − 1. Für 64 Scheiben bräuchte man bei einem Zug pro Sekunde länger, als das Universum alt ist.

## Aufrufbäume zählen

Bei Fibonacci ruft jeder Aufruf zwei weitere auf. Zeichne den Baum für fib(5), und du findest fib(3) zweimal und fib(2) dreimal. Bei fib(40) wiederholt sich dasselbe Ergebnis millionenfach.

Abhilfe schafft ein Merkzettel, die **Memoisation**:

```py
merk = {1: 1, 2: 1}
def fib(n):
    if n not in merk:
        merk[n] = fib(n - 1) + fib(n - 2)
    return merk[n]

print(fib(80))
---
23416728348467685
```

Jeder Wert wird nur noch einmal berechnet. Aus exponentiell wird linear.

## Lineare und verzweigte Rekursion

| Form | Beispiel | Aufrufe |
| linear | Fakultät, Euklid | eine Kette |
| verzweigt | Hanoi, naives Fibonacci | ein Baum |

Eine Kette lässt sich leicht in eine Schleife verwandeln. Bei einem Baum brauchst du dafür meist einen selbst verwalteten Stapel.

## Backtracking: Sackgassen gehören dazu

Beim Labyrinth probierst du einen Weg, markierst ihn, und wenn es nicht weitergeht, kehrst du um und nimmst die Markierung zurück. Dasselbe Schema löst Sudoku und das Damenproblem: **wählen, rekursiv weiter, notfalls zurücknehmen**. Am häufigsten vergessen wird der dritte Teil.

## Korrektheit begründen

Rekursion und vollständige Induktion sind Zwillinge. Du zeigst, dass der Abbruchfall stimmt. Dann nimmst du an, der kleinere Aufruf liefere das Richtige, und zeigst, dass daraus das richtige Ergebnis für n entsteht. Mehr ist nicht nötig.

## Fehlerquellen

- Der Abbruch steht **nach** dem rekursiven Aufruf und wird nie erreicht. <!--wrong-->
- `n - 2` als Schritt, aber nur n == 0 als Abbruch. Ungerade Zahlen springen darüber hinweg. <!--wrong-->
- Iteration für grundsätzlich überlegen halten. Einen Baum zu durchlaufen ist rekursiv kürzer und leichter zu prüfen. <!--wrong-->
