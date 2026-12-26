## Die Schachtel in der Schachtel

Ein Geschenk: große Schachtel, darin eine kleinere, darin noch eine. Wie findest du heraus, wie viele es sind? Du öffnest eine und fragst: „Wie viele sind in dem, was jetzt vor mir liegt?“ Das ist dieselbe Frage, nur kleiner. Irgendwann liegt statt einer Schachtel ein Ring vor dir. Da ist Schluss, und du kannst zurückzählen.

Rekursion heißt: Ich löse einen kleinen Teil selbst und gebe den Rest an **eine Kopie von mir** weiter.

## Zwei Zutaten, ohne die nichts geht

```py n
def countdown(n):
    if n == 0:
        print("Los!")
        return
    print(n)
    countdown(n - 1)

countdown(3)
---
3
2
1
Los!
```

- Zeile 2 bis 4 sind der **Abbruch**. Er kommt ohne weiteren Aufruf aus.
- Zeile 6 ist der **Schritt**. Er macht das Problem kleiner, hier um eins.

Fehlt der Abbruch oder wird n nicht kleiner, stapeln sich die Aufrufe, bis Python nach etwa tausend Stufen mit einem RecursionError aufgibt.

## Hin und zurück

Beim Countdown passiert alles auf dem Hinweg. Vertausche die Zeilen 5 und 6, und es wird spannend:

```py
def hoch(n):
    if n == 0:
        return
    hoch(n - 1)
    print(n)

hoch(3)
---
1
2
3
```

Jetzt geht es zuerst ganz hinunter. Erst auf dem Rückweg wird gedruckt. Jeder Aufruf wartet geduldig, bis der nächste fertig ist.

## Eine Berechnung aufschreiben

Schreib jeden Aufruf in eine eigene Zeile und rücke dabei ein. Unten angekommen, trägst du die Ergebnisse von unten nach oben ein.

::: Potenzen rekursiv
? def p(n): bei n == 0 return 1, sonst return 3 · p(n − 1). Was liefert p(4)?
Hinweg: p(4) braucht p(3), das braucht p(2), p(1), p(0).
Rückweg: p(0) = 1, p(1) = 3, p(2) = 9, p(3) = 27.
p(4) ist 3 · 27.
= 81
:::

## Denken im Vertrauen

Du musst nicht alle Ebenen im Kopf verfolgen. Nimm einfach an, dass der kleinere Aufruf schon richtig funktioniert, und frage nur: Was muss **ich** mit seinem Ergebnis noch tun?

Beispiel Quersumme: Angenommen, `quer(47)` liefert richtig 11. Wie bekomme ich `quer(473)`? Einfach die letzte Ziffer dazuzählen.

```py
def quer(n):
    if n < 10:
        return n
    return n % 10 + quer(n // 10)

print(quer(473))
---
14
```

## Schleife oder Rekursion?

Alles, was rekursiv geht, geht auch mit einer Schleife. Bei Countdown und Fakultät ist die Schleife sogar sparsamer. Rekursion spielt ihre Stärke aus, wo die Sache selbst verschachtelt ist: Ordner in Ordnern, Stammbäume, Labyrinthe, das Zerlegen beim Mergesort oder Muster wie Farnblätter und Schneeflocken.

## Vorsicht vor Lawinen

Die Fibonacci-Zahlen lassen sich hübsch kurz schreiben: `return fib(n-1) + fib(n-2)`. Aber jeder Aufruf erzeugt zwei neue, und vieles wird immer wieder berechnet. Schon fib(35) braucht Millionen Aufrufe. Kurz heißt also nicht schnell.

## Drei klassische Ausrutscher

- `if n == 1` als Abbruch und dann der Aufruf mit n = 0. Die Eins wird nie getroffen. <!--wrong-->
- Der Aufruf steht da, aber das `return` davor fehlt. Dann geht das Ergebnis verloren. <!--wrong-->
- `return f(n)` statt `return f(n - 1)`. Das Problem bleibt gleich groß. <!--wrong-->
