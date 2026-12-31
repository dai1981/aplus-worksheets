## Lokal wild, von weitem einfach
Zoomst du bei f(x) = x³ − 4x weit hinaus, sieht der Graph aus wie x³. Für x = 100 ist 4x nur 400 von einer Million. Darum entscheidet der **Leitterm**, wohin die Enden laufen.
!fn -3 3 -6 6 1 2 x^3-4*x A,-2,0 B,0,0 C,2,0 | Nullstellen −2, 0 und 2

| Leitterm | links | rechts |
| x³ | unten | oben |
| −x³ | oben | unten |
| x⁴ | oben | oben |
| −x⁴ | unten | unten |

## Nullstellen und Faktoren
Ist x₁ eine Nullstelle, lässt sich (x − x₁) abspalten. Ein Polynom vom Grad n hat deshalb höchstens n Nullstellen, sonst hätte das Produkt einen zu hohen Grad.

Wie oft ein Faktor vorkommt, siehst du am Graphen: einfach heisst **schneiden**, doppelt heisst **berühren**, dreifach heisst durchgehen mit Sattel.

::: Skizze ohne Taschenrechner
? f(x) = −0.5 · (x + 1) · (x − 2)². Beschreibe den Graphen.
Nullstellen: −1 (schneidet), 2 (berührt)
Leitterm −0.5x³: links oben, rechts unten
f(0) = −0.5 · 1 · 4 = −2
= von oben durch −1, Tal, y-Achse bei −2, berührt bei 2, dann nach unten
:::

## Polynomdivision
Kennst du bei x³ − 6x² + 11x − 6 die Nullstelle 1 (Koeffizienten zusammenzählen: Summe 0!), teilst du durch x − 1 und bekommst x² − 5x + 6 = (x − 2)(x − 3). Ganzzahlige Nullstellen müssen immer Teiler des konstanten Gliedes sein. Das folgt sofort, wenn du die Zahl einsetzt und x ausklammerst.

## Substitution
x⁴ − 13x² + 36 = 0. Setz u = x²: u² − 13u + 36 = 0, u = 4 oder 9. Zurück: x = ±2, ±3. Vier Lösungen. Eine negative u-Lösung liefert keine reellen x.

## Warum Rechner Polynome lieben
Ein Prozessor kann eigentlich nur addieren und multiplizieren. Also nähert er sin, e hoch x und viele andere Funktionen durch Polynome an. Für kleine x ist x − {x³//6} fast genau sin x. Bei x = 0.5 (Bogenmass) erhältst du 0.47917 statt 0.47943.

Der Basler Leonhard Euler benutzte solche unendlich langen Polynome meisterhaft, lange bevor es Rechner gab.

## Hornerschema
2x³ − 5x² + 3x + 7 lässt sich schreiben als ((2x − 5) · x + 3) · x + 7. Für x = 4: 2 · 4 − 5 = 3, dann 3 · 4 + 3 = 15, dann 15 · 4 + 7 = 67. Nur drei Multiplikationen. Probier es mit x = −2.
