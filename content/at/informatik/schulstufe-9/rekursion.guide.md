## Matroschka
Du öffnest eine Puppe, darin ist eine kleinere, darin noch eine. Die letzte lässt sich **nicht** öffnen: Das ist die Abbruchbedingung.

```py
def fak(n):
    if n == 0:
        return 1
    return n * fak(n - 1)
print(fak(4), fak(6))
---
24 720
```
!steps fak(4) wartet ; fak(3) wartet ; fak(2) wartet ; fak(1) wartet ; fak(0) = 1 | Erst unten gibt es einen Wert. Dann rechnet es von unten nach oben zurück.

## Zwei Fragen genügen
1. Was ist der einfachste Fall?
2. Angenommen, das **kleinere** Problem ist gelöst: Wie mache ich daraus die Lösung?

Versuch nicht, alle Ebenen im Kopf zu verfolgen. Vertrau darauf, dass der kleinere Aufruf stimmt.

::: Quersumme rekursiv
? Wie geht es für 5274?
Einfachster Fall: eine Ziffer.
Sonst: letzte Ziffer plus Quersumme vom Rest
4 + q(527) = 4 + 7 + q(52) = 11 + 2 + 5
= 18
:::
```py
def q(n):
    return n if n < 10 else n % 10 + q(n // 10)
print(q(5274))
---
18
```

## Türme von Hanoi
Von Turm A nach C, nie eine große auf eine kleine Scheibe. Für n Scheiben: n − 1 zur Seite, die große hinüber, n − 1 darauf.
| Scheiben | Züge |
| 1 | 1 |
| 2 | 3 |
| 3 | 7 |
| 10 | 1023 |
| 64 | über 18 Trillionen |

## Wenn Rekursion dumm ist
```py
zaehler = 0
def fib(n):
    global zaehler
    zaehler += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)
print(fib(20), zaehler)
---
6765 21891
```
Fast 22 000 Aufrufe für eine Zahl, die du mit einer Schleife in 20 Schritten bekommst! fib(5) wird fast **tausend** Mal neu berechnet. Merkt man sich Ergebnisse (Memoisation), sind es nur noch 39 Aufrufe.

## Wo sie glänzt
Ordner in Ordnern, Stammbäume, Labyrinthe, Mergesort: überall, wo ein Teil **aussieht** wie das Ganze. Ein Farnblatt oder der Romanesco am Markt ebenso.

## Schneeflocke
Koch-Kurve: Ersetze das mittlere Drittel jeder Strecke durch zwei Seiten eines Dreiecks. Zeichne Stufe 0, 1 und 2. Aus 1 Strecke werden 4, dann 16. Wie lang ist die Kurve nach **zehn** Stufen, wenn du mit 9 cm beginnst? Programmier sie mit turtle.
