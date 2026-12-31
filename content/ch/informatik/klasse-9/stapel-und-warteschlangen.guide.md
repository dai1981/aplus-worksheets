## Tellerwäscher und Skilift
!cells Stapel: A B C* / Schlange: A* B C noidx | Grün kommt als Nächstes heraus. Eingefügt wurde A, dann B, dann C.

| | Stapel | Warteschlange |
| Regel | LIFO | FIFO |
| hinein | push | enqueue |
| heraus | pop | dequeue |
| Beispiel | Rückgängig-Taste | Druckaufträge |

```py
stapel = []
for x in ["Bern", "Thun", "Spiez"]:
    stapel.append(x)
print(stapel.pop(), stapel)

from collections import deque
schlange = deque(["Bern", "Thun", "Spiez"])
print(schlange.popleft(), list(schlange))
---
Spiez ['Bern', 'Thun']
Bern ['Thun', 'Spiez']
```

::: Verfolge genau
? push 4, push 7, pop, push 1, push 9, pop, pop. Was liegt noch auf dem Stapel?
4, dann 4 7, pop nimmt 7
4 1 9, pop nimmt 9, pop nimmt 1
= nur 4
:::

Zeichne nach **jeder** Operation den Inhalt. Im Kopf verliert man den Faden.

## Klammern prüfen
```py
def passt(text):
    s = []
    paar = {")": "(", "]": "["}
    for z in text:
        if z in "([":
            s.append(z)
        elif z in ")]":
            if not s or s.pop() != paar[z]:
                return False
    return not s
print(passt("(a[b]c)"), passt("(a[b)c]"), passt("((a)"))
---
True False False
```
Zählen allein genügt nicht: In (a[b)c] stimmt die Anzahl, aber die Reihenfolge ist falsch. Warum steht am Schluss **not s**?

## Rechnen ohne Klammern
Heinz **Rutishauser** an der ETH in Zürich zeigte 1951, wie eine Maschine Formeln selbst übersetzen kann. In umgekehrter polnischer Notation schreibt man 3 4 + 5 *. Zahl: auf den Stapel. Zeichen: zwei herunter, rechnen, zurücklegen. 3 + 4 = 7, 7 × 5 = 35.

::: Du bist die Maschine
? 8 2 6 + − 3 *
2 + 6 = 8, Stapel: 8 8
8 − 8 = 0
0 × 3 = 0
= 0
:::

Bei Minus zählt die Reihenfolge: Das **untere** Element kommt zuerst.

## Wo Schlangen Leben ordnen
Auf dem Spitalnotfall gilt nicht FIFO. Wer am dringendsten Hilfe braucht, kommt zuerst: eine **Prioritätswarteschlange**. Beim Skilift gibt es oft eine Spur für Einzelpersonen, die Lücken füllt. Simuliert mit Zufallszahlen: Jede Minute kommen 0 bis 3 Gäste an, der Lift nimmt 2 mit. Wie lang wird die Schlange nach zwei Stunden, und wie stark schwankt sie zwischen zehn Versuchen?
