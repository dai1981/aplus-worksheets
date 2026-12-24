## Two points tell you three things

Mark two points on a grid: A(1, 2) and B(7, 10). Now you can ask: how *steep* is the line between them? Where's the *middle*? How *long* is it? All three answers start with the same small sketch: a right-angled triangle.

!geo A=1,2 B=7,10 -C=7,2 [ACB] AB:? AC:6 CB:8 <ACB: | From A to B: 6 across and 8 up.

- Gradient: 8 ÷ 6 = {4/3}
- Midpoint: halfway across and halfway up, (4, 6)
- Distance: √(36 + 64) = 10

If you remember the triangle, you don't need to learn the formulas by heart. The formulas only say the same thing with letters.

## Gradient: rise over run

**m = {y_2 − y_1//x_2 − x_1}**

::: With negatives
? Find the gradient through P(−3, 5) and Q(1, −7).
Rise: −7 − 5 = −12
Run: 1 − (−3) = 4
−12 ÷ 4
= −3
:::

It doesn't matter which point comes first. But you must keep to the *same* order at the top and at the bottom. Swap both and you get 12 ÷ (−4) = −3. Swap only one, and the sign's wrong.

Then look at your sketch: Q is further right and lower, so the line falls. −3 fits.

Two special cases. If the two y-values are equal, then the rise is 0 and so is the gradient: a flat line. If the two x-values are equal, you'd have to divide by 0. A vertical line has **no** gradient.

## How steep is steep?

A street sign that says 12% means 12 m up for every 100 m across, a gradient of 0.12. Baldwin Street in Dunedin, New Zealand, one of the steepest streets in the world, reaches about 35%. For a wheelchair ramp in Australia, the standard limit is 1 in 14, which is about 0.07.

::: A ramp
? A doorway is 35 cm above the path. How long does the ramp have to be, horizontally, at 1 in 14?
35 × 14
= 490 cm, almost 5 m
:::

## Midpoint: the average

The middle between 1 and 7 is their average, 4. Do that for x and for y separately.

**M = ({x_1 + x_2//2}, {y_1 + y_2//2})**

::: The other end
? M(2, −1) is the midpoint of AB, and A is (−4, 3). Where's B?
From A to M: 6 across, 4 down.
Do the same step again: 2 + 6 = 8 and −1 − 4 = −5
= B(8, −5)
:::

You *add* for the midpoint and *subtract* for the gradient and the distance. If you mix that up, you get a point that isn't between the other two. You'd see it at once in a sketch.

## Distance: Pythagoras again

**d = √((x_2 − x_1)^2 + (y_2 − y_1)^2)**

::: Exact, please
? How far is it from (−2, 1) to (4, −2)?
Across 6, down 3
36 + 9 = 45
√45 = 3√5
= 3√5 units, about 6.71
:::

Whether a difference is −3 or 3 makes no difference here, because you square it.

## Lines

You can turn any two points into the rule of the line.

::: The equation of a line
? Which line goes through (2, 3) and (6, 11)?
m = 8 ÷ 4 = 2
3 = 2 × 2 + c, so c = −1
Check with (6, 11): 12 − 1 = 11
= y = 2x − 1
:::

**Parallel lines** have the same gradient. **Perpendicular lines** are more surprising. Take a line that goes 3 across and 2 up, gradient {2/3}. Turn the triangle by 90°: now it's 2 across and 3 *down*. So the gradient is −{3/2}. Turned upside down, with the other sign. Multiply the two and you always get −1.

To read the gradient from 3y = 6x − 12, first divide by 3: y = 2x − 4. The gradient is 2, not 6.

## Proving things with coordinates

::: Is it a right angle?
? A(1, 1), B(5, 3), C(3, 7). Show that there's a right angle at B.
Gradient AB: 2 ÷ 4 = {1/2}
Gradient BC: 4 ÷ (−2) = −2
{1/2} × (−2) = −1
= Yes. (Also AB = BC = √20, so it's half a square!)
:::

::: Three points in a row
? Are (−1, −4), (2, 2) and (5, 8) on one line?
6 ÷ 3 = 2, and again 6 ÷ 3 = 2
= Yes, the same gradient twice and a point in common
:::

Which fourth point D would make a square out of A, B and C? The diagonals of a square have the same midpoint. Use that.

## Treasure hunt

Hide a treasure on a grid from −10 to 10. Give your partner three clues, for example:

1. It's on the line y = −x + 3.
2. It's exactly 5 units from the point (−1, 3).
3. It's closer to (6, 0) than to (0, 6).

Test your clues before you hand them over. Is there exactly one place left? Here two places fit the first two clues, and the third one decides between them. (Draw the grid and check: (−4, 7) and (3, 0). Which one is it?)

## For parents and carers

Ask for the sketch before the formula. "Show me the two points. Which way does it go? About how far?" With a rough estimate in mind, your child will notice straight away if the calculator says 45 instead of √45.
