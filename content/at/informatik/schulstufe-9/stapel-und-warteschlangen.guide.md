## Zurück-Knopf und Druckerwarteschlange
!cells Stapel:_ 4 8 5* noidx / Schlange:_ 4* 8 5 noidx | Grün kommt als Nächstes heraus: beim Stapel rechts, bei der Schlange links.

| | Stapel | Warteschlange |
| hinein | push | enqueue |
| heraus | pop | dequeue |
| Regel | LIFO | FIFO |
| Alltag | Tellerstapel in der Mensa | Kassa im Schwimmbad |

```py
from collections import deque
stapel = []
for x in (4, 8, 5):
    stapel.append(x)
print(stapel.pop(), stapel.pop(), stapel)
schlange = deque([4, 8, 5])
print(schlange.popleft(), list(schlange))
---
5 8 [4]
4 [8, 5]
```
::: Verfolge
? push(2), push(6), pop(), push(9), push(1), pop(), pop()
2 | 2 6 | 2 | 2 9 | 2 9 1 | 2 9 | 2
= Heraus kamen 6, 1, 9. Übrig ist die 2.
:::

## Klammern prüfen
```py
def ok(text):
    s = []
    paar = {")": "(", "]": "["}
    for c in text:
        if c in "([":
            s.append(c)
        elif c in paar:
            if not s or s.pop() != paar[c]:
                return False
    return not s
print(ok("(a+[b*c])"), ok("(a+[b)]"), ok("((a)"))
---
True False False
```
Drei Fehlerarten: falsche Klammer, zu viele zu, zu viele offen. Der letzte Test „not s“ wird gern **vergessen**.

## Rechnen ohne Klammern
In umgekehrter polnischer Notation schreibt man 3 4 + 2 * für (3 + 4) · 2. Zahlen kommen auf den Stapel, ein Rechenzeichen holt die obersten zwei.

::: 10 2 3 * −
? Was kommt heraus?
Stapel 10 2 3, dann 2 · 3 = 6, Stapel 10 6
10 − 6 = 4
= 4. Beim Minus zählt: Das **untere** Element steht links.
:::

## Fehlermeldungen
Unterlauf: pop auf einen leeren Stapel. Überlauf: kein Platz mehr. „RecursionError“ heißt, dass der Aufrufstapel zu hoch wurde.

## Warum nicht list.pop(0)?
Es funktioniert, aber alle anderen müssen nachrücken. Bei 100 000 Elementen wird das spürbar **langsam**. deque nimmt vorne in einem Schritt weg.

## Prioritätswarteschlange
In der Notaufnahme kommt nicht dran, wer zuerst da war, sondern wer es am dringendsten braucht. In Österreichs Spitälern gibt es dafür das Manchester-System mit fünf **Farben**. Skizziere, wie du so eine Schlange mit einer sortierten Liste bauen würdest, und was passiert, wenn zwei gleich dringend sind.

## Zwei Stapel, eine Schlange
Du hast nur zwei Stapel. Kannst du damit eine Warteschlange bauen? Tipp: Was geschieht, wenn du alles vom ersten auf den zweiten **umschichtest**?
