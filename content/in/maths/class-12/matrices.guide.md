## A table that can calculate

A mela stall in two towns sells kurtas and shawls. On Saturday: Jaipur 12 and 5, Ajmer 8 and 9. On Sunday: Jaipur 15 and 7, Ajmer 10 and 6. Write the numbers without the headings and you have two **matrices**.

[[12 5; 8 9]] + [[15 7; 10 6]] = [[27 12; 18 15]]

Rows are towns, columns are goods. The order is rows × columns, 2 × 2 here. It is always **rows first**, like row and seat on a cinema ticket. a₂₁ is row 2, column 1: the kurtas of Ajmer.

You may add only tables of the same shape, for otherwise some number would find no partner. And kA multiplies **every** entry, not only one row.

## Why multiplication is “row times column”

A kurta gives a profit of ₹200, a shawl ₹300. Jaipur’s weekend profit: 27 × 200 + 12 × 300. Ajmer’s: 18 × 200 + 15 × 300. In matrix form:

[[27 12; 18 15]] [[200; 300]] = [[9000; 8100]]

So the rule is not a caprice. Each row is a shop, the column is the price list, and *quantity times price, added up* is what every bill does.

!flow (2 × 2) times (2 × 1) ; inner numbers equal: allowed ; outer numbers: order 2 × 1 | Compare the inner numbers first, then read off the outer ones

::: One product, slowly
? A = [[1 −2; 3 4]], B = [[5 0; −1 2]]
Row 1: 1 × 5 + (−2)(−1) = 7 and 1 × 0 + (−2)(2) = −4
Row 2: 3 × 5 + 4 × (−1) = 11 and 3 × 0 + 4 × 2 = 8
= AB = [[7 −4; 11 8]]
:::

## Two habits you must give up

**AB = BA** is no longer true. With the same A and B, the first entry of BA is 5 × 1 + 0 × 3 = 5, not 7. Therefore (A + B)² is A² + AB + BA + B², and you may not write 2AB.

**“If AB = O then A = O or B = O”** is false too:

[[0 −1; 0 2]] [[3 5; 0 0]] = [[0 0; 0 0]]

Neither factor is zero. So you cannot cancel A in AB = AC. The curriculum limits these two topics to 2 × 2 matrices, but the warnings hold for all.

What remains true: A(BC) = (AB)C, A(B + C) = AB + AC, and AI = IA = A.

## Transpose, symmetric, skew symmetric

A′ writes the rows as columns. The rule (AB)′ = **B′A′** reverses the order, as with socks and shoes: what goes on last comes off first.

| Kind | Condition | Diagonal |
| symmetric | A′ = A | anything |
| skew symmetric | A′ = −A | all zeros |

Why zeros? On the diagonal a = −a, and only 0 is its own negative.

::: Every square matrix splits in two
? Show that A = P + Q with P symmetric and Q skew symmetric
P = (1/2)(A + A′): P′ = (1/2)(A′ + A) = P
Q = (1/2)(A − A′): Q′ = (1/2)(A′ − A) = −Q
P + Q = (1/2)(2A) = A
= For A = [[4 1; 7 2]]: P = [[4 4; 4 2]], Q = [[0 −3; 3 0]]
:::

The check costs nothing: add P and Q and look whether A comes back.

## Powers and polynomials of a matrix

::: Show that A² − 5A + 7I = O
? A = [[3 1; −1 2]]
A² = [[8 5; −5 3]]
5A = [[15 5; −5 10]]
A² − 5A = [[−7 0; 0 −7]]
= Adding 7I gives O
:::

The number 7 must become 7I. A number cannot be added to a matrix, and leaving out the I is a mistake every examiner knows.

From this equation the inverse comes out free: 7I = 5A − A² = A(5I − A), so A⁻¹ = (1/7)(5I − A).

## The inverse is unique: the required proof

A square matrix A is invertible if there is a B with AB = BA = I.

::: Suppose there were two
? B and C are both inverses of A
AB = BA = I and AC = CA = I
B = BI = B(AC)
= (BA)C = IC
= B = C
:::

One line of brackets shifted, and the proof is finished. Learn also (AB)⁻¹ = B⁻¹A⁻¹: again the socks and the shoes.

*How* to find an inverse is the business of the next chapter.

## A matrix that turns the plane

Write c for cos θ and s for sin θ. Then A = [[c −s; s c]] turns every point by θ about the origin. Multiply two such matrices for α and β, and the entries are cos(α + β) and sin(α + β). The addition formulas of Class 11 are hidden in one product. Every figure that turns in a video game on your phone is moved by this multiplication.

**An activity for the record book.** Make a price matrix for four items in two shops near you, and a quantity matrix for your family’s month. Multiply them. Which order gives a sensible answer, and what does the number in row 2, column 1 tell your parents?
