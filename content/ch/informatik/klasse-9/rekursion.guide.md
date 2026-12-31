## Zwei Teile, nie nur einer
```py
def countdown(n):
    if n == 0:
        print("Start!")
        return
    print(n, end=" ")
    countdown(n - 1)
countdown(3)
---
3 2 1 Start!
```
1. **Abbruch**: Wann ist es so einfach, dass man direkt antwortet?
2. **Schritt**: Wie macht man das Problem kleiner und ruft sich selbst auf?

Fehlt eines, meldet Python nach rund tausend Aufrufen RecursionError.

::: Von Hand verfolgen
? def s(n): return 0 if n == 0 else n + s(n − 1). Was ist s(4)?
s(4) = 4 + s(3), s(3) = 3 + s(2)
s(2) = 2 + s(1), s(1) = 1 + s(0)
s(0) = 0, dann zurück: 1, 3, 6, 10
= 10
:::

Der Computer steigt zuerst ganz **hinunter** und rechnet erst beim Hinaufsteigen. Die offenen Aufrufe liegen auf einem Stapel.

## Ziffernsumme
```py
def quer(n):
    if n < 10:
        return n
    return n % 10 + quer(n // 10)
print(quer(8848), quer(4634))
---
28 17
```
Übersetze: «Letzte Ziffer plus Quersumme vom Rest.» Glaube dabei, dass der Rest schon richtig gelöst wird. Genau dieses Vertrauen macht Rekursion einfach.

## Schneeflocke
!draw 340 70 ; - 20,45 100,45 G 3 ; - 130,45 157,45 G 3 ; - 157,45 170,22 G 3 ; - 170,22 183,45 G 3 ; - 183,45 210,45 G 3 ; c B 3 "M236 45L245 45L249 37L254 45L263 45L267 37L263 30L272 30L276 22L281 30L290 30L286 37L290 45L299 45L303 37L308 45L317 45" ; t 60 64 "Stufe 0" 12 ; t 170 64 "Stufe 1" 12 ; t 276 64 "Stufe 2" 12 | Jede Strecke wird durch vier Strecken von einem Drittel ersetzt.

Auf Stufe n sind es 4ⁿ Strecken, jede (1 : 3)ⁿ so lang. Die Gesamtlänge wächst mit jeder Stufe um ein Drittel, die Fläche dagegen bleibt begrenzt. Zeichnet sie mit der Schildkröte: vorwärts, links 60, vorwärts, rechts 120, vorwärts, links 60, vorwärts.

## Wenn es sich lohnt und wenn nicht
```py
def treppe(n):
    if n <= 1:
        return 1
    return treppe(n - 1) + treppe(n - 2)
print([treppe(n) for n in range(1, 9)])
---
[1, 2, 3, 5, 8, 13, 21, 34]
```
Auf wie viele Arten kommst du n Stufen hinauf, wenn du eine oder zwei nimmst? Es sind Fibonacci-Zahlen. Doch bei n = 40 dauert es lange, weil dieselben Werte **millionenfach** neu berechnet werden. Merke dir Zwischenergebnisse in einer Liste, und es geht sofort.

| Schleife | Rekursion |
| zählen, summieren | Bäume, Ordner, Fraktale |
| wenig Speicher | jeder Aufruf braucht Platz |

## Türme von Hanoi
Drei Stangen, n Scheiben, nie gross auf klein. Regel: n − 1 Scheiben auf die Hilfsstange, die grösste hinüber, n − 1 darauf. Es braucht 2ⁿ − 1 Züge. Bei 5 Scheiben sind das 31. Spielt es mit Münzen (5 Fr., 2 Fr., 1 Fr., 20 Rp., 5 Rp. nach Grösse geordnet) und schreibt danach die Funktion mit nur vier Zeilen.
