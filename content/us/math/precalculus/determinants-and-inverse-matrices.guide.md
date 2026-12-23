## One number that says a lot

The determinant of [[a b; c d]] is ad − bc. A cross, and a minus in the middle. But what is it?

Take the two columns as arrows. They form a parallelogram. The determinant is its **area**.

!geo O=0,0 -A=4,1 -B=2,3 -C=6,4 [OACB] OA>>:⟨4,1⟩ OB>>:⟨2,3⟩ | The columns of [[4 2; 1 3]] are the arrows ⟨4, 1⟩ and ⟨2, 3⟩. The area is 4 × 3 − 2 × 1 = 10.

If the determinant is negative, the arrows are only in the other order, and the area is the positive number. If it is **0**, both arrows lie on the same line. The parallelogram is squashed flat, and this is why a determinant of 0 always means trouble.

::: Watch the signs
? Find the determinant of [[−3 5; 2 −4]].
(−3)(−4) − 5 × 2 = 12 − 10.
= 2
:::

## Three by three

Go along the first row. For each number, cross out its row and its column. A small 2 × 2 determinant is left. The signs are plus, minus, plus.

::: Along the top row
? Find the determinant of [[2 1 −3; 0 4 5; 1 −2 6]].
2 × (24 + 10) = 68.
**Minus** 1 × (0 − 5) = +5.
−3 × (0 − 4) = +12.
= 85
:::

The minus in the middle is forgotten most often. Write the pattern + − + above the row before you start.

Do you see a row or a column with many zeros? Then expand along that one instead. The signs form a checkerboard: + − + in the first row, − + − in the second.

## Undoing a matrix

For numbers, 5 × {1/5} = 1. For matrices, A × A^(−1) = I. The inverse undoes what the matrix did: if A turns a picture, A^(−1) turns it back.

For 2 × 2 there is a recipe.

1. Calculate the determinant. Is it 0? Then stop.
2. **Swap** the two numbers on the main diagonal.
3. **Change the signs** of the other two.
4. Divide everything by the determinant.

::: Follow the recipe
? Find the inverse of [[4 7; 1 2]].
det = 8 − 7 = 1.
Swap 4 and 2, change the signs of 7 and 1.
= [[2 −7; −1 4]]
:::

Check it, since it takes only half a minute: [[4 7; 1 2]][[2 −7; −1 4]] = [[8−7 −28+28; 2−2 −7+8]] = [[1 0; 0 1]].

Do not mix up steps 2 and 3. The diagonal changes places but keeps its signs. The others keep their places but change their signs.

Why is there no inverse when the determinant is 0? Because the matrix has flattened everything onto a line. From a shadow on the ground, you cannot rebuild the tree.

## Solving a system

The system 4x + 7y = 1 and x + 2y = 1 can be written as one short equation: AX = B. If these were numbers, you would divide by A. You cannot divide by a matrix, but you can multiply by its inverse.

::: Multiply from the left
? Solve 4x + 7y = 1 and x + 2y = 1.
X = A^(−1)B = [[2 −7; −1 4]][[1; 1]].
x = 2 − 7 = −5, and y = −1 + 4 = 3.
= (−5, 3)
:::

Check: −20 + 21 = 1, and −5 + 6 = 1. The inverse must stand on the left. BA^(−1) does not even fit.

Is that faster than elimination? For one system, no. But suppose a factory has to solve the same system every day with other numbers on the right side. Then it calculates the inverse **once**, and afterward each day needs only one multiplication.

Before you start, sort the equations: x below x, y below y. If a letter is missing, write a 0.

## What the determinant reveals

| det | The system | The two lines |
| not 0 | exactly one solution | cross |
| 0 | none or infinitely many | parallel or the same |

::: For which k does it go wrong?
? When does 3x + ky = 5 and 6x + 8y = 1 not have exactly one solution?
det = 24 − 6k = 0.
= k = 4
:::

For k = 4, the first equation is 3x + 4y = 5, so 6x + 8y = 10. But the second one says 6x + 8y = 1. Two parallel lines, and no solution.

## The area of a triangle

You only have three corners and no height? Move one corner to the origin, and take half of the parallelogram.

::: Three corners
? Find the area of the triangle (1, 2), (6, 4), (3, 9).
From (1, 2) to the others: ⟨5, 2⟩ and ⟨2, 7⟩.
det = 35 − 4 = 31.
= 15.5 square units
:::

If the result is 0, then the three points lie on one line. This is a very quick test. Surveyors use the same calculation to find the area of a piece of land from GPS points, no matter how crooked it is.

## A secret message

Turn letters into numbers, A = 1, B = 2, and so on. "HI" is 8 and 9. Multiply by a matrix that only you and your friend know: [[4 7; 1 2]][[8; 9]] = [[95; 26]]. You send 95 and 26. Your friend multiplies by the inverse: 190 − 182 = 8 and −95 + 104 = 9. HI! Of course, the matrix needs an inverse. If its determinant were 0, not even your friend could read the message.
