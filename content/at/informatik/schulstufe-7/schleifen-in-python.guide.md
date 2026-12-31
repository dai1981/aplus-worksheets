## range hört vorher auf
```py
print(list(range(5)))
print(list(range(3, 8)))
print(list(range(10, 0, -3)))
---
[0, 1, 2, 3, 4]
[3, 4, 5, 6, 7]
[10, 7, 4, 1]
```
Denk an Hotelnächte: vom 3. bis zum 8. schläfst du fünfmal, 8 − 3. Die Nacht **auf** den 9. gehört nicht dazu.

## Aufsummieren
```py n
summe = 0
for i in range(1, 5):
    summe = summe + i * 10
print(summe)
---
100
```
| i | dazu | summe |
| 1 | 10 | 10 |
| 2 | 20 | 30 |
| 3 | 30 | 60 |
| 4 | 40 | 100 |

Steht summe = 0 **in** der Schleife, kommt am Ende 40 heraus. Steht print eingerückt, siehst du vier Ausgaben.

## while: solange es stimmt
```py
geld = 100
jahre = 0
while geld < 150:
    geld = geld * 1.05
    jahre = jahre + 1
print(jahre, round(geld, 2))
---
9 155.13
```
Hier weißt du vorher nicht, wie oft. Genau dafür ist while da.

::: for oder while?
? Entscheide: (a) 20-mal würfeln (b) würfeln, bis ein Sechser kommt (c) alle Namen einer Liste ausgeben
Ist die Anzahl vorher klar?
= (a) for, (b) while, (c) for
:::

## Endlos
Vergisst du „jahre + 1“, merkst du es nur am Ergebnis. Vergisst du, dass sich **geld** ändert, läuft das Programm ewig. Strg + C bricht ab.

## Muster drucken
```py
for zeile in range(1, 5):
    print(" " * (4 - zeile) + "*" * (2 * zeile - 1))
---
   *
  ***
 *****
*******
```
Ein Christbaum mit nur zwei Zeilen Code. Wie kommt der Stamm dazu?

## Zählen mit Bedingung
```py
treffer = 0
for n in range(1, 101):
    if n % 7 == 0:
        treffer += 1
print(treffer)
---
14
```
Kontrolle im Kopf: 100 : 7 ist rund 14,3, das passt.

## Collatz-Rätsel
Gerade Zahl: halbieren. Ungerade: mal drei plus eins. Starte bei 7. Landest du bei 1? Bisher kam **jede** getestete Zahl dort an, aber niemand kann beweisen, dass es immer so ist. Programmier es mit while und such die Startzahl unter 100 mit den meisten Schritten.
