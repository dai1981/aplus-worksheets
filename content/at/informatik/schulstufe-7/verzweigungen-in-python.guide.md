## Rodeltag oder nicht?
```py
schnee = 25
wind = 70
if wind > 60:
    print("Lift steht")
elif schnee >= 20:
    print("Rodeln!")
else:
    print("Eislaufen in der Halle")
---
Lift steht
```
Es liegt genug Schnee, trotzdem steht „Lift steht“ da. Python nimmt den **ersten** wahren Fall und überspringt den Rest. Das Wichtigste gehört also nach oben.

## Noten in Österreich
```py
def note(prozent):
    if prozent >= 88:
        return 1
    elif prozent >= 75:
        return 2
    elif prozent >= 63:
        return 3
    elif prozent >= 50:
        return 4
    return 5
print(note(100), note(75), note(74.9), note(49))
---
1 2 3 5
```
Die Grenzen legt jede Schule anders fest. Teste **genau** an der Grenze und knapp darunter, dort sitzen die Fehler.

::: Was, wenn man die Reihenfolge umdreht?
? Jemand prüft zuerst prozent >= 50. Was bekommt ein Kind mit 95 %?
95 >= 50 ist wahr, also 4.
= Alle, die bestehen, hätten Genügend.
:::

## Lauter if statt elif
```py
x = 90
if x > 50: print("A")
if x > 80: print("B")
if x > 95: print("C")
---
A
B
```
Drei einzelne if sind drei **unabhängige** Fragen. Mit elif käme nur A.

## Bedingungen kombinieren
| a | b | a <b>and</b> b | a <b>or</b> b |
| True | True | True | True |
| True | False | False | True |
| False | False | False | False |

```py
alter = 14
begleitet = False
if alter >= 16 or (alter >= 12 and begleitet):
    print("Einlass")
else:
    print("leider nein")
---
leider nein
```
Schreib nie „if tag == ’Sa’ <b>or</b> ’So’“. Der zweite Teil ist ein nicht leerer Text und gilt immer als wahr.

## Drei typische Fehlermeldungen
| Meldung | Ursache |
| SyntaxError | Doppelpunkt fehlt oder = statt == |
| IndentationError | falsch eingerückt |
| TypeError | Text mit Zahl verglichen |

Lies die **letzte** Zeile der Meldung zuerst, dann die Zeilennummer.

## Schere, Stein, Papier
Schreib ein Programm für zwei Spieler. Es gibt neun Kombinationen. Mit welcher Frage erledigst du gleich **drei** davon auf einmal? Wie viele elif brauchst du mindestens?
