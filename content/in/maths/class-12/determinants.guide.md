## One number that decides everything

At the school canteen, 2 samosas and 1 lassi cost ₹40, and 4 samosas and 2 lassis cost ₹80. What does a samosa cost? You cannot say; the second line only repeats the first. The square matrix [[2 1; 4 2]] has the **determinant** 2 × 2 − 1 × 4 = 0, and this 0 is the signal: *these equations do not fix one answer.*

| Matrix | Determinant |
| a table of numbers | one number |
| any order | square only |
| [[2 1; 4 2]] | 0 |

Square brackets for the table, straight bars for the number. The bars do not mean modulus: a determinant may be negative.

## Expanding a 3 × 3

Choose a row or a column, best the one with the most zeros. For each entry, cover its row and its column; the 2 × 2 determinant that remains is the **minor**. Put the sign from the chessboard and you have the **cofactor**.

[[+ − +; − + −; + − +]]

::: Along row 1
? [[|3 −4 5; 1 1 −2; 2 3 1|]]
Row 1: 3(1 × 1 + 2 × 3) + 4(1 × 1 + 2 × 2) + 5(1 × 3 − 1 × 2)
3 × 7 + 4 × 5 + 5 × 1
= 21 + 20 + 5 = 46
:::

There was no zero to help, so row 1 is as good as any. Notice the +4: the sign of the chessboard and the sign of −4 met.

A beautiful fact for checking: multiply a row by the cofactors of **another** row and add. You always get 0.

## Area of a triangle

::: Corners (1, 1), (5, 2), (2, 6)
? Area = (1/2) |[[|1 1 1; 5 2 1; 2 6 1|]]|
1(2 − 6) − 1(5 − 2) + 1(30 − 4)
−4 − 3 + 26 = 19
= 19/2 square units
:::

!geo A=1,1 B=5,2 C=2,6 [ABC] | The determinant counts the area without any height

If the determinant is negative, you went round the corners clockwise; take the positive value. If the area is **given** as 4, then the determinant is +8 *or* −8, and there are two answers. If it is 0, the points lie on one line. That also gives the equation of the line through two points: put (x, y) as the third.

## The adjoint and why it works

adj A is the matrix of cofactors, **transposed**. For a 2 × 2 matrix it is quick: exchange the diagonal entries, change the signs of the other two.

::: A(adj A) = |A| I
? Look at the entries of the product
On the diagonal: a row times its own cofactors, which is |A|
Off the diagonal: a row times the cofactors of another row, which is 0
So A(adj A) = |A| I; divide by |A| if it is not 0
= A⁻¹ = (1/|A|) adj A
:::

A matrix with |A| = 0 is *singular* and has no inverse, just as the number 0 has none.

Useful for the one-mark questions: |AB| = |A||B|, |A′| = |A|, |A⁻¹| = 1/|A|. And for order n: |kA| = kⁿ|A| and |adj A| = |A|ⁿ⁻¹. For a 3 × 3 matrix with |A| = 4 we have |2A| = 8 × 4 = 32 and |adj A| = 16.

## The long question: three prices

::: Samosa, lassi, laddoo
? 2 samosas, 1 lassi, 1 laddoo: ₹65. 1, 2, 1: ₹75. 1, 1, 3: ₹70.
A = [[2 1 1; 1 2 1; 1 1 3]], B = [[65; 75; 70]]
|A| = 2(6 − 1) − 1(3 − 1) + 1(1 − 2) = 7
adj A = [[5 −2 −1; −2 5 −1; −1 −1 3]]
(adj A)B = [[105; 175; 70]], and dividing by 7:
= Samosa ₹15, lassi ₹25, laddoo ₹10
:::

Write the steps in this order: equations, AX = B, |A| ≠ 0, cofactors, adjoint, X = A⁻¹B, answer in words. Each one has its marks, so a slip in one cofactor does not cost all. And test the answer in the equation you like least: 15 + 25 + 30 = 70.

!flow write A, X and B ; is det A zero? ; nine cofactors, transpose ; X from the inverse | The order of work in the examination

(Keep B on the **right** of A⁻¹. BA⁻¹ is not even defined here.)

## If |A| = 0

| (adj A)B | System |
| not O | inconsistent: no solution |
| O | infinitely many solutions, or none |

Consistent means “has at least one solution”. In the canteen story at the top there are infinitely many. If the second bill had been ₹90, there would be none, and you should ask to see the menu.

The curriculum for 2026–27 keeps to determinants up to 3 × 3, and to systems in two or three variables that have a unique solution when you solve with the inverse. The old exercises on “properties of determinants” are no longer in the list.

**Use the family bill.** Take two old bills with the same two vegetables and different weights. Set up the 2 × 2 system and calculate the prices per kilogram. If your determinant is 0, what was wrong with your choice of bills?
