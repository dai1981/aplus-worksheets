## Das Drehkreuz im Hallenbad
!draw 340 140 ; o 70 70 34 Y ; o 270 70 34 G ; > 106,58 232,58 G ; > 234,84 108,84 R ; > 10,70 34,70 K ; t 70 75 "zu" 15 ; t 270 75 "offen" 15 W ; t 170 48 "Chip" 14 G ; t 170 104 "durchgehen" 14 R | Zwei Zustände, zwei Übergänge. Bei «durchgehen» im Zustand zu passiert nichts.

Ein Automat erinnert sich **nur** an seinen Zustand. Er weiss nicht, wie viele Leute schon durch sind.

## Als Tabelle
Dieser Automat prüft, ob eine Bitfolge eine **gerade** Zahl von Einsen hat.

| Zustand | liest 0 | liest 1 |
| G (Start, Ende) | G | U |
| U | U | G |

::: Wort prüfen
? Wird 10110 angenommen?
G, liest 1: U
liest 0: U
liest 1: G
liest 1: U
liest 0: U
= Nein, er endet in U.
:::

Dass er unterwegs einmal in G war, zählt nicht. Nur der **letzte** Zustand entscheidet. Und das leere Wort? Es bleibt in G und wird angenommen.

```py
regel = {("G", "0"): "G", ("G", "1"): "U", ("U", "0"): "U", ("U", "1"): "G"}
def angenommen(wort):
    z = "G"
    for zeichen in wort:
        z = regel[z, zeichen]
    return z == "G"
print(angenommen("10110"), angenommen("1001"), angenommen(""))
---
False True True
```

## Autoschilder als Sprache
Schweizer Schilder: zwei Buchstaben für den Kanton, dann höchstens sechs Ziffern. Mit einem regulären Ausdruck:
```py
import re
muster = r"[A-Z]{2} ?[1-9][0-9]{0,5}"
for s in ["ZH 1291", "BE012", "GRX 5", "VS 445566"]:
    print(s, bool(re.fullmatch(muster, s)))
---
ZH 1291 True
BE012 False
GRX 5 False
VS 445566 True
```
XX 5 wäre auch erlaubt, obwohl es keinen Kanton XX gibt. Wie verbessert man das Muster? Mit einer Liste (AG|AI|AR|BE|…).

## Was Automaten nicht können
Gleich viele öffnende wie schliessende Klammern, beliebig tief verschachtelt: Dafür müsste er unbegrenzt zählen, hat aber nur **endlich** viele Zustände. Hier braucht es zusätzlich einen Stapel.

## Grammatik statt Automat
Satz → Subjekt Verb Objekt. Subjekt → Mia | der Hund. Verb → sucht | frisst. Objekt → Käse | den Schlüssel. Das ergibt 2 × 2 × 2 = 8 Sätze, darunter «der Hund frisst den Schlüssel». Formal richtig heisst nicht sinnvoll. Der Zürcher Niklaus Wirth zeichnete die Regeln seiner Sprachen als **Eisenbahndiagramme**: Wer den Gleisen folgt, bildet nur gültige Programme.

## Ampelprojekt
Entwerft einen Automaten für einen Fussgängerstreifen mit Knopf. Zustände: Auto grün, Auto gelb, Fuss grün, alle rot. Eingaben: Knopf, Zeit abgelaufen. Zeichnet zuerst, füllt dann die Tabelle **lückenlos**. Was geschieht, wenn jemand während «Fuss grün» drückt? Fast jede Gruppe vergisst diesen Fall.
