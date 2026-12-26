## Hundertmal schreiben? Niemals.

Früher mussten Kinder zur Strafe einen Satz hundertmal abschreiben. Python macht das in zwei Zeilen, und zwar ohne zu murren. Schleifen sind der Grund, warum sich Programmieren überhaupt lohnt: Ob etwas 3-mal oder 3 Millionen Mal passiert, der Code bleibt gleich lang.

## for: Die Anzahl steht fest

```py
for i in range(4):
    print("Runde", i)
---
Runde 0
Runde 1
Runde 2
Runde 3
```

Es sind vier Runden, aber die letzte heißt 3. Das wirkt zunächst schräg. Denk an ein Lineal: Es beginnt auch bei 0.

`range` kennt drei Formen:

| Aufruf | Zahlen |
| range(4) | 0, 1, 2, 3 |
| range(2, 6) | 2, 3, 4, 5 |
| range(10, 0, -3) | 10, 7, 4, 1 |

Der Endwert ist wie der Rand eines Sprungbretts. Man geht bis davor, nicht darauf.

## Das Sammelmuster

Willst du etwas zusammenzählen, brauchst du eine Sammelvariable. Sie bekommt **vor** der Schleife einen Startwert und wächst **in** der Schleife.

```py
summe = 0
for tag in range(1, 8):
    summe = summe + tag
print("Gespart:", summe, "Euro")
---
Gespart: 28 Euro
```

Am ersten Tag 1 €, am zweiten 2 €, nach einer Woche 28 €. Verschiebst du `summe = 0` in die Schleife, bleibt am Ende nur die 7 übrig.

## while: Nur das Ziel steht fest

```py
geld = 100
jahre = 0
while geld < 200:
    geld = geld + 15
    jahre = jahre + 1
print(jahre, geld)
---
7 205
```

Eine while-Schleife prüft **vor** jedem Durchgang. Ist die Bedingung schon am Anfang falsch, läuft sie kein einziges Mal.

::: Wie oft läuft das?
? n = 20. while n > 5: n = n - 4. Wie viele Durchgänge gibt es, und welchen Wert hat n am Ende?
Werte: 20, 16, 12, 8, 4.
Bei 8 läuft sie noch, denn 8 ist größer als 5. Bei 4 ist Schluss.
= 4 Durchgänge, am Ende ist n = 4
:::

## Hilfe, es hört nicht auf!

Eine Endlosschleife entsteht, wenn sich in ihr nichts ändert, was die Bedingung betrifft. Klick auf den roten Stopp-Knopf oder drück Strg und C. Dann frag dich:

1. Welche Variable steht in der Bedingung?
2. In welcher Zeile ändert sie sich?
3. Bewegt sie sich in die richtige Richtung?

## Schleife in der Schleife

```py
for zeile in range(1, 4):
    print("*" * zeile)
---
*
**
***
```

Hier wächst der Text mit der Laufvariablen. Steckt eine zweite Schleife darin, läuft diese bei jedem äußeren Schritt komplett durch. Bei 3 äußeren und 5 inneren Durchgängen sind es 15.

## Verwechslungsgefahr

- „range(1, 10) enthält die 10.“ Die letzte Zahl ist 9. <!--wrong-->
- „for ist besser als while.“ Beide haben ihren Platz: bekannte Anzahl oder bekanntes Ziel. <!--wrong-->
- `print` ist eingerückt, obwohl es nur einmal am Ende erscheinen soll. Dann siehst du jeden Zwischenstand. <!--wrong-->

## Probier es aus

- Gib die Siebenerreihe bis 70 aus.
- Zähle einen Raketenstart von 10 bis 0 und schreibe danach „Start!“.
- Male mit `turtle` ein Sechseck: sechsmal vorwärts und um 60 Grad drehen.
