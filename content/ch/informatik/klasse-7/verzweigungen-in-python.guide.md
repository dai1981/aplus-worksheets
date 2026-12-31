## Lawinengefahr in fünf Stufen
```py
stufe = 3
if stufe >= 4:
    print("Touren absagen")
elif stufe == 3:
    print("Nur mit viel Erfahrung")
else:
    print("Vorsichtig planen")
---
Nur mit viel Erfahrung
```
Python liest von oben. Beim **ersten** wahren Fall ist Schluss, der Rest wird übersprungen.

::: Reihenfolge zählt
? Jemand schreibt zuerst if punkte >= 50 und danach elif punkte >= 90. Was passiert bei 95 Punkten?
95 >= 50 ist schon wahr.
Der zweite Fall wird nie geprüft.
= Der bessere Fall kommt nie dran. Das Strengste gehört nach oben.
:::

## Ein Zeichen oder zwei?
= speichert, == vergleicht. «if x = 5» gibt einen Fehler. Weitere Vergleiche: !=, <, >, <=, >=.

Einrücken ist in Python Pflicht. Vier Leerschläge zeigen, was zum Block gehört. Der Doppelpunkt davor wird am häufigsten vergessen.

## Bedingungen verknüpfen
| Ausdruck | wahr, wenn |
| <b>a and b</b> | beide wahr sind |
| <b>a or b</b> | mindestens eines wahr ist |
| <b>not a</b> | a falsch ist |

```py
alter = 14
halbtax = False
kind_mit_eltern = alter < 16
if halbtax or kind_mit_eltern:
    print("halber Preis oder weniger")
print(6 <= alter < 16)
---
halber Preis oder weniger
True
```
Sag nie «if alter == 14 <b>or</b> 15». Python versteht 15 als eigene Bedingung, und die ist immer wahr. Richtig: alter == 14 <b>or</b> alter == 15.

## Schweizer Noten
```py
def urteil(note):
    if note >= 5.5:
        return "sehr gut"
    elif note >= 4:
        return "genügend"
    return "ungenügend"
print(urteil(4), urteil(3.9), urteil(6))
---
genügend ungenügend sehr gut
```
Hier ist 6 das Beste und 4 gerade noch genügend. In Deutschland wäre es umgekehrt. Ein Programm aus dem Internet passt also nicht einfach so. Testet mit **Grenzwerten**: 3.9, 4, 5.4, 5.5, 6.

## Schaltjahr
Durch 4 teilbar, aber nicht durch 100, ausser durch 400. Schreibt die Bedingung in einer Zeile und testet 2024, 2100 und 2000. Zwei davon sind Schaltjahre. Welche?

## Chatbot für das Klassenlager
Fragt nach Temperatur und Regen und gebt einen Packtipp. Mindestens vier Fälle, mindestens ein <b>and</b>. Zeichnet zuerst den Entscheidungsbaum. Lasst dann eine Kollegin versuchen, euren Bot mit Eingaben wie −40 oder «warm» zum Absturz zu bringen. Was fangt ihr ab, was nicht?
