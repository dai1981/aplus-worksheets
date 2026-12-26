## Weniger Gatter, weniger Geld

Jedes Gatter auf einem Chip kostet Fläche, Strom und Zeit. Kann man eine Schaltung mit sieben Gattern durch eine mit zwei ersetzen, die **genau dasselbe** tut, spart das bei Milliarden Bausteinen gewaltig. Dafür braucht man Regeln, mit denen man rechnen kann wie mit Termen in Mathe.

## Der Werkzeugkasten

| Gesetz | Form |
| Distributiv | A ∧ (B ∨ C) = (A ∧ B) ∨ (A ∧ C) |
| Komplement | A ∨ ¬A = 1 und A ∧ ¬A = 0 |
| Neutral | A ∧ 1 = A und A ∨ 0 = A |
| Absorption | A ∨ (A ∧ B) = A |
| De Morgan | ¬(A ∨ B) = ¬A ∧ ¬B |

Überraschend ist das zweite Distributivgesetz: A ∨ (B ∧ C) = (A ∨ B) ∧ (A ∨ C). In der Zahlenwelt gibt es dafür keine Entsprechung. Tauscht man in einer gültigen Regel überall ∧ mit ∨ und 0 mit 1, erhält man wieder eine gültige. Das heißt **Dualität** und halbiert, was du lernen musst.

## Umformen mit Begründung

::: Schritt für Schritt
? Vereinfache (A ∧ B) ∨ (A ∧ ¬B) ∨ (¬A ∧ B).
Ausklammern in den ersten beiden Teilen: A ∧ (B ∨ ¬B) = A ∧ 1 = A.
Es bleibt A ∨ (¬A ∧ B).
Zweites Distributivgesetz: (A ∨ ¬A) ∧ (A ∨ B) = 1 ∧ (A ∨ B).
= A ∨ B
:::

Schreib in der Klausur neben jeden Schritt den Namen des Gesetzes. Ein Ergebnis ohne Begründung bringt oft nur einen Teil der Punkte.

## Von der Tabelle zum Term

Aus einer Wahrheitstabelle entsteht ganz mechanisch ein Term, die **disjunktive Normalform**:

1. Nimm nur die Zeilen mit Ergebnis 1.
2. Verknüpfe in jeder Zeile alle Variablen mit ∧. Steht dort eine 0, setze ¬ davor.
3. Verbinde diese Zeilen mit ∨.

Beispiel „Mehrheit von drei Stimmen“: Ergebnis 1 bei 011, 101, 110 und 111. Das ergibt vier Teile, die sich zu (A ∧ B) ∨ (A ∧ C) ∨ (B ∧ C) vereinfachen lassen.

## Python als Prüfer

```py
from itertools import product

def f(a, b, c):
    return (a and b) or (a and c) or (b and c)

def g(a, b, c):
    return a + b + c >= 2

print(all(bool(f(*x)) == g(*x) for x in product((0, 1), repeat=3)))
---
True
```

Bei drei Variablen genügen 8 Tests für einen vollständigen Beweis. Das ist der angenehme Unterschied zu Zahlentermen, bei denen man nie alle Werte ausprobieren kann.

## Vom Halb- zum Volladdierer

Der Halbaddierer verarbeitet zwei Bits. Beim schriftlichen Addieren kommt ab der zweiten Stelle aber der Übertrag als drittes hinzu. Ein **Volladdierer** besteht aus zwei Halbaddierern und einem ODER:

- S = A ⊕ B ⊕ C
- Ü = (A ∧ B) ∨ (C ∧ (A ⊕ B))

Acht davon hintereinander addieren zwei Bytes. Weil jeder auf den Übertrag seines Vorgängers warten muss, bauen echte Prozessoren zusätzliche Schaltungen, die Überträge im Voraus berechnen.

## NAND kann alles

Aus NAND-Gattern allein lässt sich jede Schaltung bauen:

- ¬A = A NAND A
- A ∧ B = (A NAND B) NAND (A NAND B)
- A ∨ B = (A NAND A) NAND (B NAND B)

Die letzte Zeile ist nichts anderes als De Morgan. Für die Fertigung ist es günstig, nur eine Sorte zu brauchen.

## Rechenfehler, die man sieht

- ¬(A ∧ B) = ¬A ∧ ¬B. Setz A = 1, B = 0 ein: links 1, rechts 0. <!--wrong-->
- A ∨ (B ∧ C) ohne Klammern lesen, als stünde (A ∨ B) ∧ C da. <!--wrong-->
- „Schaltnetz und Schaltwerk sind dasselbe.“ Ein Schaltwerk hat Speicher und erinnert sich an frühere Eingaben, ein Schaltnetz nicht. <!--wrong-->
