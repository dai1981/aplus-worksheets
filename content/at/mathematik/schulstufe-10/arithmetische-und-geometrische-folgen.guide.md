## Eine Folge ist eine nummerierte Liste
a₁ ist das erste Glied, a₂ das zweite. Bei 7, 11, 15, 19 kommt immer 4 dazu: **arithmetisch**. Bei 3, 6, 12, 24 wird immer verdoppelt: **geometrisch**. Teste zuerst die Differenzen, dann die Quotienten.
!graph 5 25 a1:3 a2:6 a3:12 a4:24 | Eine geometrische Folge wächst immer schneller.

| | arithmetisch | geometrisch |
| gleich | Differenz | Quotient |
| Formel | a₁ + (n − 1) · d | a₁ · q^(n−1) |
| verwandt mit | linearer Funktion | Exponentialfunktion |

## Warum n − 1?
Vom ersten zum fünften Pfosten eines Zauns sind es nur **vier** Felder. Genauso oft wird d addiert. Wer mit n rechnet, ist um ein Glied zu weit.

::: Sitzreihen
? In der ersten Reihe eines Kinos sind 18 Plätze, in jeder weiteren 2 mehr. Wie viele hat Reihe 15?
18 + 14 · 2
18 + 28
= 46
:::

## Rekursiv oder explizit
„Startwert 5, jeweils mal 3 minus 4“ ist eine **rekursive** Angabe: Du brauchst den Vorgänger. Die Glieder sind 5, 11, 29, 83. Eine explizite Formel springt gleich zum hundertsten Glied. In der Tabellenkalkulation ist rekursiv ganz leicht: In A2 steht =A1*3-4, dann nach unten ziehen.

## Zwei Glieder gegeben
a₃ = 14 und a₇ = 30, arithmetisch: Vier Schritte bringen 16, also d = 4 und a₁ = 14 − 8 = 6. Geometrisch wäre es a₇ : a₃ = q⁴, und bei gerader Hochzahl gibt es zwei mögliche q.

## Weder noch
1, 1, 2, 3, 5, 8 ist die Fibonacci-Folge: Jedes Glied ist die Summe der beiden vorigen. Zähl die Spiralen auf einem Föhrenzapfen, einmal links-, einmal rechtsherum. Oft findest du 8 und 13. Bilde außerdem die Quotienten benachbarter Glieder. Welcher Zahl nähern sie sich? Es ist der Goldene Schnitt, rund 1,618. Er steckt also in einer Folge, die nur aus Pluszeichen entsteht. Probier andere Startwerte, etwa 4 und 7. Ändert sich der Wert, dem sich die Quotienten nähern?
