## Why 360?

A circle has 360° because the Babylonians liked the number 60. There is nothing round about 360. Is there an angle measure that comes from the circle itself? Yes: take a piece of string as long as the radius and lay it along the edge. The angle you get is **1 radian**.

!draw 340 180 ; o 120 96 70 #f7e2ad ; - 120,96 190,96 K 3 ; - 120,96 157.8,37.1 K 3 ; c R 4 "M190,96 A70,70 0 0 0 157.8,37.1" ; t 156 114 "r" 16 ; t 126 62 "r" 16 ; t 196 58 "r" 16 R ; t 146 88 "1" 14 ; t 262 100 "about 57.3°" 15 | The red arc is as long as the radius.

The full circumference is 2πr, so the string fits 2π times: 360° = 2π radians, and **180° = π**.

| Degrees | 30 | 45 | 60 | 90 | 120 | 180 | 360 |
| Radians | {π/6} | {π/4} | {π/3} | {π/2} | {2π/3} | π | 2π |

Convert with the fraction {π/180} or {180/π}. If the degrees should disappear, they must be below the line.

## Two very short formulas

By definition an angle of θ radians cuts an arc of θ radii:

**s = rθ**

And the sector is the fraction {θ//2π} of the circle: {θ//2π} × πr^2 =

**A = {1/2}r^2θ**

Compare: with degrees you need {θ/360} × 2πr. Radians make the constant vanish. That is the reason why you will only use radians at JC.

A nice picture: A = {1/2} × r × (rθ) = {1/2} × r × s. A sector has the area of a triangle with base s and height r!

::: Perimeter, too
? A sector has r = 8 cm and θ = 1.25. Find its perimeter and area.
s = 8 × 1.25 = 10
Perimeter: 10 + 8 + 8 = 26 cm
{1/2} × 64 × 1.25
= 26 cm and 40 cm²
:::

The two radii belong to the perimeter of the sector.

## Find r or θ

::: Two equations
? A sector has a perimeter of 20 cm and an area of 24 cm². Find r.
2r + s = 20 and {1/2}rs = 24
{1/2}r(20 − 2r) = 24
r^2 − 10r + 24 = 0
= r = 4 (θ = 3) or r = 6 (θ = {4/3})
:::

Both are possible, since both angles are less than 2π.

## Segments

A segment is what the chord cuts off: sector minus triangle.

Area = {1/2}r^2θ − {1/2}r^2 sin θ = {1/2}r^2(θ − sin θ)

::: Segment
? r = 10 cm, θ = 1.4
{1/2} × 100 × (1.4 − sin 1.4)
50 × (1.4 − 0.98545)
= 20.7 cm² (3 s.f.)
:::

Now the calculator must be in **radian mode**. sin 1.4 is 0.985 in radians but 0.0244 in degrees. Look at the display before each question. A test: sin(π ÷ 2) must be 1.

::: Water in a pipe
? A pipe with r = 30 cm lies flat. The water surface is 48 cm wide, less than half full. Find the area of the water’s cross-section.
Half: sin {θ//2} = {24/30} = 0.8, {θ//2} = 0.9273, θ = 1.8546
{1/2} × 900 × (1.8546 − sin 1.8546)
450 × (1.8546 − 0.96)
= 403 cm² (3 s.f.)
:::

sin θ was exactly 0.96. Do you see why? Two 3-4-5 triangles are hidden here.

## Combined figures

::: Between two circles
? Two circles of radius 6 cm pass through each other’s centres. Find the area they share.
The centres and a crossing point form an equilateral triangle, so the chord is seen under 120° = {2π/3} from each centre.
Two segments: 2 × {1/2} × 36 × ({2π/3} − sin {2π/3})
36 × (2.0944 − 0.8660)
= 44.2 cm² (3 s.f.)
:::

Look for equal lengths from centre to centre. They nearly always give you an angle.

## Common mistakes

1. s = rθ with θ in degrees
2. Triangle area in the segment taken as {1/2}r^2, without sin θ
3. For a major arc: use 2π − θ

## Check yourself

1. Change 75° to radians and 2.4 rad to degrees.
2. The minute hand of a clock is 12 cm long. How far does its tip travel in 25 min?
3. A sector with θ = 0.8 has an area of 90 cm². Find r.
4. For which θ is the arc of a sector as long as its two radii together?

*(1: {5π/12}, 137.5°. 2: 10π = 31.4 cm. 3: 15 cm. 4: 2 radians)*
