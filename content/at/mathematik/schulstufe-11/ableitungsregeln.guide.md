## Erst schauen, dann rechnen
Vor dem Ableiten beantworte eine Frage: Was ist die **letzte** Rechenart, die du beim Einsetzen einer Zahl ausführen würdest? Sie bestimmt die Regel.

| letzte Rechenart | Regel |
| plus oder minus | gliedweise |
| mal (zwei Terme mit x) | Produktregel |
| dividieren | Quotientenregel |
| Funktion von etwas | Kettenregel |

## Produktregel mit einem Rechteck
Wächst ein Rechteck u mal v an beiden Seiten ein wenig, kommen zwei Streifen dazu: u′ · v und u · v′. Das winzige Eck fällt nicht ins Gewicht. Darum ist (u · v)′ = u′v + uv′ und **nicht** u′ · v′. Test: (x · x)′ wäre sonst 1 statt 2x.

::: Kettenregel
? f(x) = (3x² + 1)⁵
Außen: 5 · (…)⁴
Innen: 6x
= f′(x) = 30x · (3x² + 1)⁴
:::
Die innere Ableitung wird am öftesten vergessen. Bei e^(−2x) ist sie −2, bei sin(4x) ist sie 4.

## Kleine Sammlung
| f(x) | f′(x) |
| xⁿ | n · x^(n−1) |
| √x | {1//2√x} |
| sin x | cos x |
| cos x | −sin x |
| eˣ | eˣ |
| ln x | {1/x} |

eˣ ist die einzige Funktion (mit ihren Vielfachen), deren Steigung überall gleich ihrem Wert ist. Bei sin x gilt das nur im Bogenmaß.

## Umformen spart Regeln
{x³ + 2x//x} ist x² + 2, Ableitung 2x. Mit der Quotientenregel kommst du dorthin, aber über Umwege. {5//x²} schreib als 5x^−2 und erhalte −10x^−3. Konstante Faktoren bleiben stehen, konstante Summanden verschwinden.

## Kontrolle am Rechner
Berechne f(2,001) − f(2) und dividier durch 0,001. Der Wert muss fast genau f′(2) sein. Diese Probe klappt bei jeder Funktion und dauert zwanzig Sekunden. Nimm drei Aufgaben aus deinem Buch und lös sie so: zuerst Regel nennen, dann ableiten, dann mit 0,001 prüfen.
