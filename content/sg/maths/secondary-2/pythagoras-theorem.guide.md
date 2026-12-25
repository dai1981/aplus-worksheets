## A square on each side

Draw a square on each side of a right-angled triangle. The two smaller squares together have exactly the area of the big one. People in Babylon used this fact more than a thousand years before Pythagoras, but the Greeks wanted to know **why**. So do we.

## Proof with four triangles

!draw 350 190 ; r 16 20 150 150 #f7e2ad 0 ; p #ffffff+ 66,20 166,70 116,170 16,120 ; t 91 102 "c²" 22 ; t 40 14 "a" 15 ; t 114 14 "b" 15 ; r 190 20 150 150 #f7e2ad 0 ; r 190 20 50 50 #ffffff 0 ; r 240 70 100 100 #ffffff 0 ; - 240,20 340,70 K 2 ; - 190,70 240,170 K 2 ; t 215 52 "a²" 18 ; t 290 126 "b²" 22 ; t 214 14 "a" 15 ; t 290 14 "b" 15 | Both big squares have the side a + b and contain the same four triangles.

Take four equal right-angled triangles with short sides a and b and hypotenuse c. Lay them in a square of side a + b in two ways.

- Left: a tilted hole remains. All its sides are c, and its angles are right angles, because the two acute angles of the triangle make 90° together. Area: c^2
- Right: two holes remain: a^2 and b^2

Same frame, same triangles, so the rest is the same: **a^2 + b^2 = c^2**.

With algebra: (a + b)^2 = 4 × {1/2}ab + c^2 gives a^2 + 2ab + b^2 = 2ab + c^2, and 2ab goes away.

## Hypotenuse or short side?

First mark the right angle. The side **opposite** it is the hypotenuse, always the longest.

::: Add
? The short sides are 5.6 cm and 9 cm. Find the hypotenuse.
√(5.6^2 + 9^2) = √112.36
= 10.6 cm
:::

::: Subtract
? The hypotenuse is 8.5 cm, one side is 4 cm. Find the other.
√(8.5^2 − 4^2) = √56.25
= 7.5 cm
:::

Does your answer make sense? The hypotenuse is longer than each short side but shorter than both together. This check costs nothing.

## Pythagorean triples

3-4-5, 5-12-13, 8-15-17, 7-24-25, and their multiples such as 6-8-10 or 15-36-39. If you recognise them, you save time. Look at 5-12-13 and 7-24-25: 12 + 13 = 5^2 and 24 + 25 = 7^2. Try it with 9! *(40 and 41)*

## The converse: test for a right angle

If a^2 + b^2 = c^2 holds for the longest side c, then the triangle **is** right-angled, opposite c.

::: Is the shelf square?
? A carpenter measures 45 cm and 60 cm along two boards and 76 cm between the ends.
45^2 + 60^2 = 5625 and 76^2 = 5776
= Not equal: no right angle. With 75 cm it would be exact.
:::

Calculate the two sides separately and compare them. Do not write "=" before you know it. If c^2 is greater, as here, the angle is obtuse.

## Look for the triangle

Often there is no right angle to be seen. Create one.

::: Isosceles triangle
? Sides 13, 13 and 10 cm. Find the area.
The height cuts the base in half: 5 cm
√(169 − 25) = 12
{1/2} × 10 × 12
= 60 cm²
:::

::: Two points
? How far is A(−2, 1) from B(4, 9)?
Across 6, up 8
√(36 + 64)
= 10 units
:::

::: Two triangles, one shared side
? In quadrilateral ABCD, ∠B = 90°, AB = 12, BC = 9, ∠ACD = 90°, CD = 8. Find AD.
AC^2 = 144 + 81 = 225
AD^2 = 225 + 64 = 289
= 17
:::

Keep AC^2 = 225 and do not take the root if you need the square again anyway. It is faster and more exact.

## Screens and stairs

A "27-inch" screen has a diagonal of 27 inches. With 16 : 9 you get (16k)^2 + (9k)^2 = 27^2, so 337k^2 = 729 and k = 1.47. The screen is about 23.5 inches wide and 13.2 inches high. The size in the shop tells you neither width nor height, only the hypotenuse.

::: Ladder
? A ladder of 6.5 m leans on a wall, its foot 2.5 m away. The foot slips by 1.4 m. How far does the top slide down?
Before: √(42.25 − 6.25) = 6 m
After: √(42.25 − 15.21) = 5.2 m
= 0.8 m
:::

## Common mistakes

1. √(a^2 + b^2) = a + b <!--wrong-->
2. Adding when a short side is wanted
3. Using the theorem in a triangle without a right angle

## Check yourself

1. The diagonal of a square is 10 cm. Find its area.
2. Is a triangle with sides 20, 21 and 29 right-angled?
3. A rhombus has diagonals of 16 cm and 30 cm. Find its perimeter.
4. Find the height of an equilateral triangle with side s.

*(1: 50 cm². 2: yes, 400 + 441 = 841. 3: 4 × 17 = 68 cm. 4: {√3//2}s)*
