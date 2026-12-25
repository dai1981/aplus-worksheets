## A field without a height

A farmer has a triangular field with sides 50 m, 78 m and 112 m. The usual formula needs a height. But a height is a line that nobody has drawn: it would run through the middle of the wheat. The three sides are easy to walk along with a tape. Heron of Alexandria wrote down, almost 2,000 years ago, how the sides alone give the area.

**s = {a + b + c//2}** and **Area = √(s(s − a)(s − b)(s − c))**

## Do it in four lines, always

::: The field
? 50 m, 78 m, 112 m
s = 240 ÷ 2 = 120
s − a = 70, s − b = 42, s − c = 8
120 × 70 × 42 × 8 = 2822400
= √2822400 = 1,680 m²
:::

One free check hides in line two: the three differences must add up to s again. 70 + 42 + 8 = 120. If they do not, stop there and look for the slip.

## Do not multiply. Split.

Large products cost time and invite mistakes. Break each number into factors and collect pairs:

120 × 70 × 42 × 8 = (2^3 × 3 × 5) × (2 × 5 × 7) × (2 × 3 × 7) × 2^3 = 2^8 × 3^2 × 5^2 × 7^2

Half of each power: 2^4 × 3 × 5 × 7 = 1680. No square root key is needed, and none is allowed in the board exam anyway.

## Where does it come from?

Take a triangle with base c and height h. The height cuts the base into x and c − x.

!geo A=0,0 B=14,0 C=5,12 D=5,0 [ABC] AB:14 BC:15 CA:13 ~CD <CDB | The 13-14-15 triangle: the height cuts the base into 5 and 9.

The two right triangles give h^2 = b^2 − x^2 and h^2 = a^2 − (c − x)^2. Set them equal and you can find x from the sides, then h, then the area. In the picture: 13^2 − 5^2 = 144 and 15^2 − 9^2 = 144, so h = 12 and the area is {1/2} × 14 × 12 = 84. Heron’s formula gives √(21 × 8 × 7 × 6) = √7056 = 84. If you do this with letters and factorise the difference of squares twice, exactly the four brackets of Heron come out.

## Short cuts for special triangles

| Triangle | Area |
| right, short sides a and b | {1/2}ab |
| equilateral, side a | {√3//4}a^2 |
| isosceles, sides a, a, base b | {b/4}√(4a^2 − b^2) |

For the equilateral triangle Heron gives s = {3a/2}, and each difference is {a/2}. Then the root is √({3a/2} × {a/2} × {a/2} × {a/2}) = {√3//4}a^2. So you never have to learn it separately.

::: An umbrella
? 12 pieces of cloth, each 13 cm, 13 cm, 10 cm
s = 18, differences 5, 5 and 8
√(18 × 5 × 5 × 8) = √3600 = 60
= 12 × 60 = 720 cm²
:::

## Ratios and perimeters

"The sides are in the ratio 12 : 17 : 25 and the perimeter is 540 cm." 12 + 17 + 25 = 54 parts, so one part is 10 cm and the sides are 120, 170 and 250 cm. s is already half of 540: 270. The differences are 150, 100 and 20. The area is √(270 × 150 × 100 × 20) = 9,000 cm².

## From triangles to quadrilaterals

Four sides do not fix an area. Ask for one diagonal: it cuts the figure into two triangles, and each of them can be done with Heron. If one corner is a right angle, you can work the diagonal out yourself.

## Mistakes to look for

- s = a + b + c. Then the answer is far too large.
- No square root at the end. An area of 7,056 cm² for a triangle with sides near 14 cm? The square on such a side has only 196 cm².
- A triangle that does not exist. For sides 3, 5 and 9 one difference is negative. The two short sides cannot reach each other.

## Outside

Mark a triangle on the ground with three stones. Measure the sides with a tape or in steps, and find the area. Then measure the height too and compare. If the two answers differ by a few per cent, that is honest measuring. If they differ by half, look for a mistake together.
