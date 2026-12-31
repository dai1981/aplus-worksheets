## Zwei Schlüssel für einen Tresor
!gate AND OR NOT | UND, ODER, NICHT mit Tabellen
UND: Beide Schlüssel müssen stecken. ODER: Klingel an der Haustür oder an der Gartentür. NICHT: Das Licht im Kühlschrank ist an, wenn die Tür **nicht** zu ist.

## XOR: genau eines
Am Stiegenhaus hängen zwei Schalter, oben und unten. Das Licht brennt, wenn sie verschieden stehen.
| A | B | A XOR B |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

In der Alltagssprache meint „Suppe oder Salat“ meist XOR. In der Informatik erlaubt **ODER** beides.

::: Ausdruck auswerten
? A = 0, B = 1, C = 1: (A ODER B) UND NICHT C
A ODER B = 1
NICHT C = 0
1 UND 0
= 0
:::
Reihenfolge ohne Klammern: NICHT, dann UND, dann ODER, so wie Punkt vor Strich.

## Wie viele Zeilen?
Bei drei Eingängen acht, bei vier sechzehn. Schreib sie wie Binärzahlen untereinander: 000, 001, 010 … So vergisst du **keine**.

## Regeln von De Morgan
„Es stimmt nicht, dass es regnet und schneit“ heißt: „Es regnet nicht **oder** es schneit nicht.“
```py
for a in (False, True):
    for b in (False, True):
        print(int(a), int(b), (not (a and b)) == (not a or not b))
---
0 0 True
0 1 True
1 0 True
1 1 True
```
Aus UND wird beim Verneinen ODER und umgekehrt. Damit lassen sich lange if-Bedingungen kürzen.

## Halbaddierer
Zwei Bit addieren: Die Summe ist A XOR B, der Übertrag A UND B. Mit zwei Gattern kann eine Maschine schon eins und eins zu binär 10 zusammenzählen. Acht solche Stufen addieren ein Byte. In einem Handychip stecken über **zehn Milliarden** Transistoren.

## Gödel in Wien
Der junge Kurt Gödel bewies 1930 in Wien, dass es in jedem ausreichend starken Regelsystem der Mathematik wahre Sätze gibt, die man darin **nicht** beweisen kann. Logik hat also Grenzen, und ausgerechnet Logik hat das gezeigt.

## Alarmanlage planen
Der Alarm geht los, wenn die Anlage scharf ist und entweder die Tür offen ist oder das Fenster. Mit einem Schlüsselschalter kann man ihn unterdrücken. Schreib den Ausdruck, die Tabelle mit 16 Zeilen (oder begründe, warum du dir **die Hälfte** sparen kannst) und zeichne die Schaltung.
