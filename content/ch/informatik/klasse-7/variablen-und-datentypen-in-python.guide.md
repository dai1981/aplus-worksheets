## Etiketten auf Schachteln
Rechts wird gerechnet, links wird gespeichert. Das Gleichheitszeichen ist kein «ist gleich», sondern ein Pfeil nach links.

```py
sparsau = 40
sparsau = sparsau + 15
lohn = sparsau
sparsau = 0
print(sparsau, lohn)
---
0 55
```
lohn bekommt eine **Kopie** des Werts. Was später mit sparsau passiert, ist lohn egal.

## Vier Typen
| Typ | Beispiel | wofür |
| int | 26 | Kantone |
| float | 3.5 | Franken |
| str | "8001" | Postleitzahl |
| bool | True | angemeldet? |

Eine Postleitzahl ist Text. Du willst nie zwei davon zusammenzählen. Frag dich also nicht «Sind es Ziffern?», sondern «**Rechne ich damit?**».

::: Text oder Zahl?
? Was gibt "4" + "2" aus, was 4 + 2, was "4" * 3?
Texte werden aneinandergehängt: 42
Zahlen werden addiert: 6
Text wird wiederholt: 444
= 42, 6 und 444
:::

input() liefert **immer** Text. Darum braucht es int(input()) oder float(input()).

## Fahrplan rechnen
```py
minuten = 197
print(minuten // 60, "h", minuten % 60, "min")
rappen = 1285
print(rappen // 100, "Franken", rappen % 100, "Rappen")
---
3 h 17 min
12 Franken 85 Rappen
```
// zählt, wie oft es ganz hineinpasst, % sagt, was übrig bleibt. Mit zahl % 2 == 0 prüfst du auf gerade.

## Warum 0.1 + 0.2 nicht 0.3 ist
```py
print(0.1 + 0.2)
print(round(0.1 + 0.2, 2))
---
0.30000000000000004
0.3
```
0.1 lässt sich binär nicht genau schreiben. Es ist wie ein Drittel im Zehnersystem. Banken rechnen deshalb in ganzen **Rappen**. Runde auf fünf Rappen so: round(betrag * 20) / 20.

## Gute Namen
anzahl_lektionen sagt alles, a gar nichts. Kein Leerschlag, keine Zahl am Anfang, Gross und Klein zählt: Preis und preis sind zwei verschiedene Schachteln.

## Ein Winterthurer prägt die Welt
Niklaus **Wirth** aus Winterthur erfand um 1970 an der ETH die Sprache Pascal. Millionen lernten damit programmieren. Er verlangte, dass man den Typ jeder Variablen angibt, damit Fehler früh auffallen. Python lässt das offen. Diskutiert: Was ist für Anfänger besser?

## Übung ohne Computer
a = 3, b = a * 2, a = b − 1, b = a + b. Führ eine Tabelle mit zwei Spalten. Am Ende steht a = 5 und b = 11. Erfinde eine eigene Kette mit fünf Zeilen und gib sie weiter.
