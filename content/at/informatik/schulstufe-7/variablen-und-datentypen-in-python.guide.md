## Nachverfolgen wie ein Buchhalter
```py n
a = 7
b = a + 5
a = b - a
b = b * 2
print(a, b)
---
5 24
```
| nach Zeile | a | b |
| 1 | 7 | – |
| 2 | 7 | 12 |
| 3 | 5 | 12 |
| 4 | 5 | 24 |

Das = ist **kein** Gleichheitszeichen, sondern ein Pfeil nach links: rechts ausrechnen, links ablegen. „a = b − a“ wäre in Mathematik eine Gleichung, hier ist es ein Befehl.

## Vier Sorten von Daten
```py
ort = "Eisenstadt"
einwohner = 15000
hoehe = 182.5
hauptstadt = True
print(type(ort).__name__, type(hoehe).__name__)
print("Hallo " + ort, einwohner + 1)
---
str float
Hallo Eisenstadt 15001
```
In Python steht der **Punkt**, wo du im Heft einen Beistrich machst. 182,5 ergäbe zwei Zahlen.

## Die Falle mit input
```py
# input: 13
alter = input()
print(alter * 2)
print(int(alter) * 2)
---
1313
26
```
input liefert immer Text. Ohne int wird der Text verdoppelt, nicht die Zahl.

## Teilen auf drei Arten
```py
print(50 / 8, 50 // 8, 50 % 8)
minuten = 135
print(minuten // 60, "h", minuten % 60, "min")
---
6.25 6 2
2 h 15 min
```
::: Gondeln
? 50 Kinder, 8 passen in eine Gondel. Wie viele Gondeln?
50 // 8 ist 6, Rest 2
= 7 Gondeln, denn die zwei wollen auch hinauf
:::
Mit % 2 erkennst du gerade Zahlen, mit % 10 die letzte Ziffer.

## Überraschung bei Kommazahlen
```py
print(0.1 + 0.2)
print(round(0.1 + 0.2, 2))
---
0.30000000000000004
0.3
```
0,1 ist binär unendlich lang, der Computer schneidet ab. Geld rechnet man darum in ganzen **Cent**.

## Gute Namen
x1 sagt nichts, preis_pro_kg alles. Erlaubt: Buchstaben, Ziffern, Unterstrich, nicht mit Ziffer beginnen. Klein- und Großschreibung zählt: Preis ist nicht preis.

## Tauschen
Zwei Gläser, eines mit Saft, eines mit Milch. Du brauchst ein **drittes**. In Python geht es auch so: a, b = b, a. Schreib beide Lösungen auf und erklär, was bei „a = b; b = a“ schiefgeht.
