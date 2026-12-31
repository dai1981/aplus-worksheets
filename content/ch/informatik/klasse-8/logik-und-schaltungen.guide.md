## Der Bankomat
Geld kommt nur, wenn Karte gültig **UND** Code richtig **UND** Konto gedeckt. Fehlt eines, passiert nichts. Eine Haustüre geht auf, wenn du einen Schlüssel **ODER** jemand drinnen den Knopf hat.

!gate AND OR NOT | UND, ODER, NICHT mit ihren Tabellen

| A | B | XOR |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

XOR ist das «Entweder-oder». Im Treppenhaus mit zwei Schaltern brennt das Licht genau nach dieser Tabelle.

::: Werte einsetzen
? A = 1, B = 0, C = 1. Was gibt (A ODER B) UND NICHT C?
A ODER B = 1
NICHT C = 0
1 UND 0
= 0
:::

Reihenfolge ohne Klammern: NICHT, dann UND, dann ODER. Setz lieber Klammern.

## Tabelle systematisch füllen
Mit drei Eingängen gibt es 2 × 2 × 2 = 8 Zeilen. Zähle binär von 000 bis 111, dann vergisst du keine.

## Verneinen ohne Fehler
«Nicht (warm und trocken)» heisst: kalt **oder** nass. Aus UND wird ODER, wenn das NICHT in die Klammer wandert. Das sind die Regeln von De Morgan.
```py
gleich = True
for a in [False, True]:
    for b in [False, True]:
        if (not (a and b)) != ((not a) or (not b)):
            gleich = False
print(gleich)
---
True
```
Vier Fälle geprüft: Damit ist es bewiesen.

## Rechnen mit Gattern
Ein Halbaddierer zählt zwei Bits zusammen: Die Summe liefert **XOR**, den Übertrag liefert **UND**. Hängst du 64 solcher Stufen aneinander, kann der Prozessor grosse Zahlen addieren. In einem Handychip stecken über zehn Milliarden Transistoren.

## Lilith, ein Schweizer Computer
Um 1980 bauten Niklaus Wirth und sein Team an der ETH den Arbeitsplatzrechner **Lilith** mit Maus, Fenstern und Grafikbildschirm, Jahre bevor so etwas in Büros üblich war. Verkauft wurden nur wenige Geräte. Heute stehen sie im Museum. Warum setzt sich eine gute Idee manchmal nicht durch?

## Alarmanlage für die Berghütte
Drei Sensoren: Türe offen (T), Bewegung (B), Hüttenwart da (H). Alarm soll es geben, wenn der Hüttenwart weg ist und mindestens ein Sensor auslöst. Stellt die Tabelle mit acht Zeilen auf. Schreibt den Ausdruck und zeichnet die Schaltung. In drei Zeilen steht eine 1. Findet danach einen Fall aus dem echten Leben, in dem diese Regel **falschen** Alarm gibt.
