## Der Parkautomat
!net S0=50,70,!0_€ S1=180,70,1_€ S2=310,70,2_€ S0>S1:1€ S1>S2:1€ 360x130 | Vereinfacht: nur 1-€-Münzen. Bei 2 € kommt der Schein, 2 € ist der Endzustand.
Er merkt sich nicht, **welche** Münzen kamen, nur wie viel fehlt. Das ist der Zustand.

## Tabelle statt Bild
Akzeptiert Wörter mit einer geraden Anzahl von Einsen:
| Zustand | bei 0 | bei 1 |
| → G (Ende) | G | U |
| U | U | G |

::: Wort 10110
? Start in G
1: U, 0: U, 1: G, 1: U, 0: U
= Endet in U, also abgelehnt. Drei Einsen sind ungerade.
:::
Dieser Automat ist ein **Paritätsprüfer**. Er kommt mit zwei Zuständen aus, auch wenn das Wort eine Million Zeichen hat.

```py
def lauf(tab, start, ende, wort):
    z = start
    for c in wort:
        z = tab[z][c]
    return z in ende
gerade = {"G": {"0": "G", "1": "U"}, "U": {"0": "U", "1": "G"}}
for w in ("", "10110", "1001"):
    print(repr(w), lauf(gerade, "G", {"G"}, w))
---
'' True
'10110' False
'1001' True
```

## Vollständig und eindeutig
Aus **jedem** Zustand muss für **jedes** Zeichen genau ein Pfeil führen. Führt nichts Sinnvolles weiter, zeichnet man einen Fangzustand, aus dem man nicht mehr herauskommt.

## Reguläre Ausdrücke
Ein vereinfachtes Wiener Kennzeichen: W, dann Ziffern, dann Buchstaben.
```py
import re
muster = r"W-\d{1,5}[A-Z]{1,3}"
for k in ("W-1234AB", "W-AB1234", "W-7X"):
    print(k, bool(re.fullmatch(muster, k)))
---
W-1234AB True
W-AB1234 False
W-7X True
```
Jeder reguläre Ausdruck lässt sich in einen Automaten übersetzen und umgekehrt.

## Was er nicht kann
„Gleich viele a wie b“ geht nicht, denn dafür müsste er **unbegrenzt** zählen. Dazu braucht es einen Kellerautomaten, also einen Automaten mit Stapel. Genau so prüft ein Compiler Klammern.

## Grammatik
S → a S b, S → ab erzeugt ab, aabb, aaabbb. Programmiersprachen beschreibt man mit solchen Regeln. Das „Vienna Definition Language“-Team um Heinz Zemanek arbeitete in den 1960ern bei IBM in Wien an einer der ersten vollständigen Beschreibungen einer Sprache.

## Entwirf
Zeichne einen Automaten für Handycodes, die mindestens einmal „12“ **direkt** hintereinander enthalten. Wie viele Zustände brauchst du? Was tut er bei 1 1 2?
