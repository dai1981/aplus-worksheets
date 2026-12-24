## What it really says

a^2 + b^2 = c^2 isn't about letters. It's about **squares**, real ones. Build a square on each side of a right-angled triangle. The two small ones together have exactly the same area as the big one.

!geo A=0,0 B=4,0 C=0,3 -D=0,-4 -E=4,-4 -F=-3,0 -G=-3,3 -H=7,4 -I=3,7 [ABED] [ACGF] [BHIC] [ABC] AB:4 AC:3 BC:5 | 9 + 16 = 25

It only works for right angles, and the longest side must be the one that's alone. That's the **hypotenuse**. It's always opposite the right angle, so find the little square in the corner and look straight across.

## Why it's true

Take four copies of the triangle and put them into a square with side a + b. There are two ways to do it.

!geo -A=0,0 -B=7,0 -C=7,7 -D=0,7 -E=4,0 -F=7,4 -G=3,7 -H=0,3 [EFGH] AE:a EB:b BF:a FC:b CG DG HD AH EF:c FG:c GH:c HE:c | First way: a tilted square, c × c, is left in the middle.

!geo -A=0,0 -B=7,0 -C=7,7 -D=0,7 -E=4,0 -F=4,7 -G=0,4 -H=7,4 -M=4,4 [AEMG] [MHCF] AE:a EB:b BH:a HC:b CF FD DG GA EF GH ~EH ~GF | Second way: push the triangles together into two rectangles. An a × a square and a b × b square are left.

The outside is the same, and the four triangles are the same. So what's left must be the same as well: c^2 = a^2 + b^2. People in China and India knew pictures like this more than two thousand years ago, and Babylonian students used the rule more than a thousand years before Pythagoras was born.

## Finding the hypotenuse: add

::: A short cut
? A park is 120 m by 90 m. How much do you save if you walk across it diagonally?
c^2 = 120^2 + 90^2 = 14 400 + 8100 = 22 500
c = 150
Around the edge: 210 m
= 60 m
:::

## Finding a shorter side: subtract

::: Ladder
? A 4 m ladder stands with its foot 1 m from the wall. How high does it reach?
The ladder is the hypotenuse: h^2 + 1^2 = 4^2
h^2 = 16 − 1 = 15
= √15 m, about 3.87 m
:::

(One out for every four up is the usual safety rule for ladders. This one's just about right.)

**Two checks that take five seconds.** The hypotenuse must be longer than each of the others. But it must be *shorter* than the two together, because otherwise nobody would take the short cut.

## Don't square, add and forget

- √(9 + 16) is 5. But √9 + √16 is 7. You can't take the root of each part.
- 5^2 means 5 × 5, not 5 × 2.
- c^2 = 58 isn't the end. c = √58, about 7.6.

Round at the end, not in the middle.

## Is it a right angle?

The theorem works backwards too. If a^2 + b^2 = c^2, then there *must* be a right angle opposite c.

::: Square corners on site
? A builder measures 2.4 m along one wall and 3.2 m along the other. The diagonal should be …
2.4 × 2.4 = 5.76 and 3.2 × 3.2 = 10.24
5.76 + 10.24 = 16
√16
= exactly 4 m
:::

If it's 4.05 m, the corner is slightly more than 90°. If it's 3.95 m, it's slightly less.

## Triples worth knowing

| Triple | Multiples |
| 3, 4, 5 | 6, 8, 10 · 9, 12, 15 · 1.5, 2, 2.5 |
| 5, 12, 13 | 10, 24, 26 |
| 8, 15, 17 | 16, 30, 34 |
| 7, 24, 25 | 14, 48, 50 |

If you see 9 and 12 with a right angle in between, you can write down 15 straight away. But 4 and 5 don't give 3! 3, 4, 5 only helps if 5 is the hypotenuse.

You can make your own. Take an odd number, say 9. Square it: 81. Split that into two neighbouring numbers: 40 and 41. So 9, 40, 41. Does it always work? Test 11.

## Finding the hidden triangle

::: Distance between two points
? How far is it from (1, 2) to (7, 10)?
Across: 6. Up: 8.
36 + 64 = 100
= 10 units
:::

::: An isosceles triangle
? Two sides are 13 cm, the base is 10 cm. What's the area?
The height cuts the base in half: 5.
h^2 = 169 − 25 = 144, so h = 12
½ × 10 × 12
= 60 cm^2
:::

::: Will the rod fit?
? A cardboard box is 60 cm by 80 cm by 100 cm. What's the longest fishing rod you can put in it?
Diagonal of the floor: √(3600 + 6400) = 100
Now that diagonal and the height: √(10 000 + 10 000) = √20 000
= about 141 cm
:::

Two right-angled triangles, one after the other. In three dimensions you get a^2 + b^2 + c^2 = d^2.

## TV puzzle

Screens are measured along the diagonal. A "65 inch" TV has a diagonal of 165 cm, and the sides are in the ratio 16 : 9. How wide is it? Hint: a screen of 16 by 9 has a diagonal of √(256 + 81), about 18.36. How many times bigger is yours?

## For parents and carers

Pythagoras turns up in every home. Will the wardrobe fit through if you tilt it? (The trap: while it's being stood up, its *diagonal* has to fit under the ceiling.) Let your child measure and calculate before anyone starts lifting.
