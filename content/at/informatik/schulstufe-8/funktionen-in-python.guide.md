## Einmal schreiben, oft verwenden
```py
def brutto(netto, satz=20):
    return round(netto * (1 + satz / 100), 2)
print(brutto(50))
print(brutto(12.5, 10))
---
60.0
13.75
```
In Österreich sind 20 % Umsatzsteuer üblich, auf Bücher und Lebensmittel 10 %. Der Wert nach dem = ist die **Vorgabe**, wenn du nichts angibst.

## Drei Wörter, die man verwechselt
| Wort | im Beispiel |
| Parameter | netto, satz |
| Argument | 50 |
| Rückgabewert | 60.0 |

Der Parameter ist das leere Feld im Formular, das Argument das, was du einträgst.

## return oder print?
```py
def a(x):
    print(x * 2)
def b(x):
    return x * 2
y = b(4) + 1
z = a(4)
print(y, z)
---
8
9 None
```
Mit print siehst du das Ergebnis nur, mit return kannst du damit **weiterrechnen**. Nach return ist die Funktion sofort zu Ende.

## Innen und außen
```py
punkte = 10
def spiel():
    punkte = 99
    return punkte
print(spiel(), punkte)
---
99 10
```
Die Variable in der Funktion ist eine andere mit gleichem Namen. Sie verschwindet nach dem Aufruf.

::: Verschachtelt
? def f(x): return x − 3 und def g(x): return 2 * x. Was ist g(f(10)) und f(g(10))?
g(f(10)): f(10) ist 7, mal 2
f(g(10)): g(10) ist 20, minus 3
= 14 und 17. Die innere rechnet zuerst.
:::

## Ein Problem zerlegen
Ostersonntag, Schulautonomer Tag, Zeugnisnoten: Große Programme bestehen aus kleinen Funktionen, die **eine** Sache tun. Passt der Name nur mit einem „und“ dazwischen, teil sie auf.

## Testen mit assert
```py
def schaltjahr(j):
    return j % 4 == 0 and (j % 100 != 0 or j % 400 == 0)
assert schaltjahr(2028)
assert not schaltjahr(1900)
assert schaltjahr(2000)
print("alles gut")
---
alles gut
```
Stimmt ein assert nicht, bricht das Programm ab. Schreib die Tests, **bevor** du die Funktion fertig hast.

## Vier gewinnt
Welche Funktionen bräuchtest du für das Spiel? Schreib nur Namen, Parameter und einen Satz dazu, noch keinen Code. Vergleicht in Gruppen: Wer hat mehr als acht, und lässt sich etwas **zusammenlegen**?
