## Schau zuerst auf den Aufbau
Bevor du ableitest, frag: Was wird **zuletzt** gerechnet, wenn ich eine Zahl einsetze?

| Letzter Schritt | Regel |
| Summe | jeden Teil einzeln |
| Produkt zweier Terme mit x | Produktregel |
| Quotient | Quotientenregel |
| äußere Funktion von etwas | Kettenregel |

Bei x² · eˣ ist es ein Produkt, bei e^(x²) eine Verkettung. Zwei Terme, die fast gleich aussehen, brauchen verschiedene Regeln.

## Potenzregel mit Umschreiben
{5//x³} = 5x^−3 wird zu −15x^−4 = −{15//x⁴}. √x = x^({1/2}) wird zu {1/2}x^(−{1/2}) = {1//2√x}. Schreib Wurzeln und Brüche **erst** als Potenz, dann ist nur eine einzige Regel nötig.

Und eine Zahl mal Funktion braucht keine Produktregel: (7x³)′ = 21x².

## Produktregel: warum nicht einfach mal?
Teste es mit x · x: Einzeln abgeleitet und multipliziert ergäbe 1. Richtig ist 2x. Denk an ein Rechteck mit den wachsenden Seiten u und v. Kommt ein Streifen dazu, dann einer an der einen Seite (u′v) **und** einer an der anderen (uv′).

::: Ausklammern nicht vergessen
? f(x) = (x² − 3) · eˣ
u = x² − 3, u′ = 2x, v = v′ = eˣ
f′(x) = 2x · eˣ + (x² − 3) · eˣ
= f′(x) = (x² + 2x − 3) · eˣ
:::

Die Produktform brauchst du später zum Nullsetzen: eˣ wird nie 0, also zählt nur die Klammer.

## Kettenregel
Äußere Ableitung an der **unveränderten** inneren Stelle, mal innere Ableitung.
- (3x + 1)⁵ wird zu 5(3x + 1)⁴ · 3 = 15(3x + 1)⁴
- sin(2x) wird zu 2 · cos(2x)
- e^(−0,5x) wird zu −0,5 · e^(−0,5x)
- ln(x² + 1) wird zu {2x//x² + 1}

Fast alle Punktverluste entstehen, weil das Nachdifferenzieren fehlt.

## Quotientenregel
„Nenner mal Ableitung Zähler minus Zähler mal Ableitung Nenner, durch Nenner im Quadrat.“ Bei {x//x² + 1} also {1 · (x² + 1) − x · 2x//(x² + 1)²} = {1 − x²//(x² + 1)²}. Beim Abziehen gehört eine **Klammer** um den zweiten Teil. Das Quadrat im Nenner lässt du stehen.

## Warum gerade e?
2ˣ hat bei 0 die Steigung 0,69, 3ˣ die Steigung 1,10. Dazwischen liegt eine Basis mit genau 1: e ≈ 2,718. Deshalb stimmt eˣ mit seiner eigenen Ableitung überein, und alle anderen Exponentialfunktionen schreibt man auf e um: 2ˣ = e^(x · ln 2).

## Regel-Bingo
Schreibt 25 Ableitungen auf ein Bingofeld. Eine Person liest Funktionen vor, die anderen leiten ab und streichen. Baut bewusst Fallen ein: sin x² gegen (sin x)², {1//x} gegen ln x, e² gegen eˣ. Bei jedem Bingo muss der Gewinner zwei seiner Felder an der Tafel vorrechnen. Welche Falle hat am häufigsten zugeschnappt?
