## Where two graphs meet

"Solve simultaneously" always asks the same question: *which points lie on both graphs?* For two straight lines there's usually one point. With a line and a curve, there may be two, one or none. The algebra tells you exactly the same as the picture, only more precisely.

!fn -4 5 -6 14 1 2 x^2-x-4 ~x+4 .A,4,8 ^B,-2,2 | y = x² − x − 4 and y = x + 4 meet twice.

::: Line and parabola
? Solve y = x^2 − x − 4 and y = x + 4.
x^2 − x − 4 = x + 4
x^2 − 2x − 8 = 0
(x − 4)(x + 2) = 0
Now the y-values from the *line*: 4 + 4 = 8 and −2 + 4 = 2
= (4, 8) and (−2, 2)
:::

Always put x back into the *simpler* equation. Then check with the other one: 16 − 4 − 4 = 8. Right! And keep the pairs together. "x = 4 or −2, y = 8 or 2" isn't an answer, because it doesn't say which belongs to which.

## Line and circle

Here you can't set two y's equal. You put the line *into* the circle.

::: Substitute with a bracket
? Where does y = x − 1 cut the circle x^2 + y^2 = 25?
x^2 + (x − 1)^2 = 25
2x^2 − 2x − 24 = 0, so x^2 − x − 12 = 0
(x − 4)(x + 3) = 0
= (4, 3) and (−3, −4)
:::

(x − 1)^2 is x^2 − 2x + 1, *not* x^2 + 1. This one slip ruins more of these problems than all the others together.

## Line and hyperbola

::: A fraction in it
? Solve y = {6//x} and y = x + 1.
6 = x(x + 1)
x^2 + x − 6 = 0, so (x + 3)(x − 2) = 0
= (−3, −2) and (2, 3)
:::

You may multiply by x here because x = 0 isn't possible in {6//x} anyway.

## Inequalities: be careful what you multiply by

Solve {1//x} < 2. It's very tempting to write 1 < 2x and x > {1/2}. But try x = −5: {1//−5} is −0.2, and that's certainly less than 2! So there are solutions missing.

What went wrong? You multiplied by x without knowing whether it's *positive*. If it's negative, the sign has to turn round. Three safe ways:

1. **Graph.** Where is the hyperbola below the line y = 2? For all negative x, and to the right of {1/2}.
2. **Two cases.** x > 0 gives x > {1/2}. x < 0 gives 1 > 2x, which is true for all negative x.
3. **Multiply by x^2.** That's never negative: x < 2x^2, so x(2x − 1) > 0.

All three lead to **x < 0 or x > {1/2}**.

## The sign diagram

A product changes its sign only where a factor is zero. So mark the zeros and test *one* number in every section.

::: Three factors
? Solve x(x − 2)(x + 3) > 0.
Zeros: −3, 0, 2
x = 5: + + + → positive
x = 1: + − + → negative
x = −1: − − + → positive
x = −4: − − − → negative
= −3 < x < 0 or x > 2
:::

| Section | Sign |
| x < −3 | − |
| −3 < x < 0 | **+** |
| 0 < x < 2 | − |
| x > 2 | **+** |

If every factor appears just once, the signs alternate, and you only need to test one section. But careful: with (x − 2)^2 the sign *doesn't* change at 2, because a square is never negative.

## Three equations, three unknowns

A parabola goes through (1, 4), (2, 9) and (−1, 6). Find a, b and c.

::: Reduce to two
? (1) a + b + c = 4, (2) 4a + 2b + c = 9, (3) a − b + c = 6
(1) − (3): 2b = −2, so b = −1
(2) − (1): 3a + b = 5, so a = 2
c = 4 − 2 + 1 = 3
= y = 2x^2 − x + 3
:::

The plan is always the same: get rid of one letter in *two* different ways. Then you've got two equations with two letters, and you know how to do those. Label the equations. Otherwise after four lines nobody knows any more what came from where.

## How many answers, depending on k?

::: No solution
? For which k do kx + 2y = 5 and 8x + ky = 10 have no single solution?
Lines are parallel (or the same) if the gradients are equal: −{k//2} = −{8//k}
k^2 = 16
k = 4: 4x + 2y = 5 and 8x + 4y = 10. The *same* line!
k = −4: −4x + 2y = 5 and 8x − 4y = 10, so −4x + 2y = −5. Parallel.
= k = −4: no solution. k = 4: infinitely many.
:::

Don't stop at k^2 = 16. You have to look at the two cases one by one, as here they behave quite differently.

## A question from the paddock

::: A fence along the creek
? A farmer's got 100 m of fencing for a rectangle beside a creek (no fence there). The area has to be at least 1200 m^2. How wide can it be?
Width x twice, length 100 − 2x: x(100 − 2x) ≥ 1200
2x^2 − 100x + 1200 ≤ 0, so x^2 − 50x + 600 ≤ 0
(x − 20)(x − 30) ≤ 0
= between 20 m and 30 m
:::

## For parents and carers

Graphing software (Desmos and GeoGebra are free) draws all of this in seconds. That isn't cheating if it comes *afterwards*: first solve it by hand, then draw it and see whether the crossing points are where they ought to be. Your child gets an answer key for every question they can invent.
