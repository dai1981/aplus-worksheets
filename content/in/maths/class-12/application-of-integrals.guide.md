## How big is a field with a curved edge?

A village field lies between a straight road and a bending river. The patwari cannot use length × breadth. He can cut the land into narrow strips from the road to the river, measure each and add. The narrower the strips, the better the answer, and the integral is what you get when the strips have no width left.

Every question in this chapter is the same strip: **height × width**, added by ∫.

| Strip | Area of one | Limits |
| upright | y dx | from the x-axis values |
| lying | x dy | from the y-axis values |

## Sketch first, integrate second

A rough sketch is not decoration. It shows the limits, the symmetry, and which parts lie below the axis. In the examination it has marks of its own.

::: Circle x² + y² = a²
? Find the area by integration
Four equal quarters. In the first: y = √(a² − x²), x from 0 to a
Area = 4 ∫ √(a² − x²) dx from 0 to a
4 [ (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a) ]
At a: (a²/2)(π/2). At 0: 0
= πa²
:::

You have known this formula since Class 7. Now you have proved it.

## The ellipse is a pressed circle

::: x²/25 + y²/9 = 1
? a = 5, b = 3, first quadrant: y = (3/5)√(25 − x²)
Area = 4 × (3/5) × ∫ √(25 − x²) dx from 0 to 5
The integral is a quarter circle of radius 5: 25π/4
4 × (3/5) × 25π/4
= 15π square units
:::

The factor b/a presses every upright strip of the circle to 3/5 of its height, so the area shrinks to 3/5 as well: 3/5 of 25π. That gives πab for every ellipse.

!fn -6 6 -6 6 1 1 ~c:5*cos(t);5*sin(t)@0:2*pi c:5*cos(t);3*sin(t)@0:2*pi | Each height of the dashed circle is multiplied by 3/5

## When lying strips are wiser

::: Between the parabola x² = 4y and the line y = 4
? Solve for x: on the right branch x = 2√y
Lying strips from y = 0 to 4, both halves equal
Area = 2 ∫ 2√y dy = 4 × (2/3) y^(3/2)
At 4: y^(3/2) = 8
= 64/3 square units
:::

!fn -5 5 -1 6 1 1 x^2/4 4@-4:4 -4,4 4,4 | The strips lie flat from the left branch to the right one

With upright strips you would have to find line minus parabola, 4 − x²/4, from −4 to 4. Try it: the answer must be the same.

## Cutting off a piece

::: The smaller part of x² + y² = 4 cut off by x = 1
? Upper half: y = √(4 − x²), x from 1 to 2
Area = 2 [ (x/2)√(4 − x²) + 2 sin⁻¹(x/2) ] from 1 to 2
At 2: 2 × π/2 = π
At 1: √3/2 + 2 × π/6 = √3/2 + π/3
2(π − √3/2 − π/3)
= 4π/3 − √3 ≈ 2.46 square units
:::

Test with an estimate: the piece is 1 wide and 2√3 ≈ 3.5 high, so its box holds 3.5. An answer of 2.46 is believable; 8 would not be.

## Below the axis

The integral counts area below the x-axis as negative. That is right for a bank balance, but wrong for a field.

::: The line y = x − 2, from x = 0 to 5
? Integral and area
It crosses the axis at x = 2
From 0 to 2: a triangle of area 2, below
From 2 to 5: a triangle of area 4.5, above
Integral: 4.5 − 2 = 2.5
= Area: 4.5 + 2 = 6.5 square units
:::

!draw 340 200 ; f #F6D9B8 "M40 120L40 180L140 120Z" ; f #CDE5D6 "M140 120L290 30L290 120Z" ; - 30,120 320,120 K 2 ; - 40,20 40,195 K 2 ; - 40,180 300,24 G 3 ; o 140 120 4 K ; t 140 138 "2" 13 K ; t 290 138 "5" 13 K ; t 26 180 "−2" 13 K ; t 305 72 "3" 13 K ; t 72 136 "2" 15 O ; t 238 96 "4.5" 15 G | The part below the axis must be made positive

So find the zeros first, integrate piece by piece, and add the sizes. ∫cos x dx from 0 to 2π is 0, but the area is 1 + 2 + 1 = 4.

!flow sketch ; choose the strip ; limits, zeros, symmetry ; integrate and estimate | The same four steps for each region

## What the paper asks

The curriculum of 2026–27 restricts this chapter to lines and to circles, parabolas and ellipses in **standard form only**. Regions between two curved lines, such as two circles, are no longer in it. This makes the standard integral of √(a² − x²) the most valuable single line of the chapter. Write “square units” at the end.

**Paper balance.** Draw an ellipse with a = 5 cm, b = 3 cm on graph paper (two pins and a thread loop help). Count the full squares, then the halves. Compare with 15π ≈ 47.1. Many are surprised how close mere counting comes.
