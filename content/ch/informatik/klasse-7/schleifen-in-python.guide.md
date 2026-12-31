## Neun Kehren
```py
for kehre in range(1, 10):
    print(kehre, end=" ")
---
1 2 3 4 5 6 7 8 9 
```
range(1, 10) hört **vor** der 10 auf. Merksatz: Anfang ja, Ende nein. range(10) beginnt bei 0 und hat trotzdem zehn Werte.

| Aufruf | Werte |
| range(4) | 0, 1, 2, 3 |
| range(2, 6) | 2, 3, 4, 5 |
| range(10, 0, -3) | 10, 7, 4, 1 |

## Aufsummieren
```py
summe = 0
for tag in range(1, 8):
    summe = summe + tag * 100
print(summe)
---
2800
```
Drei Teile: vorher auf 0 setzen, in der Schleife dazuzählen, **nach** der Schleife ausgeben. Steht summe = 0 in der Schleife, bleibt am Schluss nur 700 übrig. Probier es aus!

::: Wie oft?
? for i in range(3): for j in range(5): print("*"). Wie viele Sterne?
innen 5, aussen 3
3 × 5 = 15
= 15
:::

## while: solange noch Schnee liegt
```py
schnee = 80
tage = 0
while schnee > 10:
    schnee = schnee // 2
    tage = tage + 1
print(tage, schnee)
---
3 10
```
Prüfe drei Dinge: Startwert, Bedingung, **Änderung** im Block. Fehlt die Änderung, läuft es ewig. Notbremse: Strg + C.

for nimmst du, wenn die Zahl der Runden feststeht. while nimmst du, wenn sie vom Verlauf abhängt.

## Zeichnen mit der Schildkröte
In TigerJython und WebTigerPython, beide aus der Schweiz, zeichnet eine Schildkröte. Ein n-Eck braucht n-mal vorwärts und eine Drehung um 360 : n. Für einen fünfzackigen Stern dreht man um **144 Grad**, denn sie läuft zweimal rundherum: 720 : 5 = 144. Welche Drehung braucht ein Neunzacker?

## Reiskörner auf dem Jassteppich
Auf Feld 1 ein Korn, auf jedem weiteren doppelt so viele. Schreib ein Programm, das zählt, ab welchem der 36 Felder es mehr als eine Million insgesamt sind.
```py
koerner, total, feld = 1, 0, 0
while total <= 1000000:
    total = total + koerner
    koerner = koerner * 2
    feld = feld + 1
print(feld, total)
---
20 1048575
```

## Fehler zum Finden
Das Programm soll 5 + 4 + 3 + 2 + 1 rechnen: s = 0, dann for i in range(5, 1, -1): s = s + i. Es gibt 14 statt 15. Welche Zahl fehlt, und was änderst du? Überlege auch, warum range(5, 0) ohne Schrittweite **gar nichts** tut.
