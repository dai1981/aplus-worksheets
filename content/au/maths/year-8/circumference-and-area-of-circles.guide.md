## Two formulas, and how never to mix them up

C = 2πr and A = πr^2 both contain a 2, a π and an r. No wonder they get confused. Think of the *units*.

- A circumference is a length, in cm. So there's only **one** r in the formula: 2πr.
- An area is in cm^2, "centimetres times centimetres". So it needs **two** lengths multiplied together: π × r × r.

If there's a small 2 at the top, there's a small 2 in the unit. That works for every formula you'll ever meet.

## Where does πr^2 come from?

Cut a circle into 16 thin slices, like a pizza. Lay them side by side, one point up, one point down. You get a wavy shape that's almost a rectangle.

!draw 420 170 ; p H+G 60,130 80,40 100,130 ; p B+G 80,40 100,130 120,40 ; p H+G 100,130 120,40 140,130 ; p B+G 120,40 140,130 160,40 ; p H+G 140,130 160,40 180,130 ; p B+G 160,40 180,130 200,40 ; p H+G 180,130 200,40 220,130 ; p B+G 200,40 220,130 240,40 ; p H+G 220,130 240,40 260,130 ; p B+G 240,40 260,130 280,40 ; t 170 158 "half the circumference = πr" 16 G ; t 315 90 "r" 18 G | The thinner the slices, the straighter the edges.

The curved edges make up the whole circumference, half of it at the top and half at the bottom. So the "rectangle" is πr long and r high. Its area is πr × r = **πr^2**.

## Always start with the radius

Read carefully: is it r or d that's given? Write "r = …" on the first line, every single time.

::: Diameter given
? A trampoline is 3.6 m across. What's its area, and how long is its edge?
r = 1.8 m
A = π × 1.8^2 = 10.178…
C = 2 × π × 1.8 = 11.309…
= 10.2 m^2 and 11.3 m
:::

On a calculator, type π × 1.8 and then the square key. Only the 1.8 gets squared. If you've got a π button, use it, and round only at the very end.

**A quick check:** π is a bit more than 3. So the area is a bit more than three squares with side r. 3 × 1.8 × 1.8 ≈ 9.7. Fits.

## Exact answers

::: In terms of π
? Find the exact area and circumference for r = 6 cm.
A = π × 36
C = 2 × π × 6
= 36π cm^2 and 12π cm
:::

That isn't an unfinished answer. It's a perfect one. You haven't rounded anything.

## Pieces of a circle

A semicircle has half the area and a quarter circle has a quarter. That's easy. The *perimeter* is where people slip.

::: All the way round
? A quarter circle has a radius of 8 cm. Find its area and its perimeter.
Area: π × 64 ÷ 4 = 50.26…
Curved part: 2 × π × 8 ÷ 4 = 12.56…
Plus two straight edges: 8 + 8
= 50.3 cm^2 and 28.6 cm
:::

Trace the shape with your finger. Do you go along a straight edge? Then it counts.

::: A running track
? A school's track has two straights of 85 m. The ends are semicircles with a diameter of 73 m. How long is one lap?
The two ends make one whole circle: π × 73 = 229.3…
Straights: 170
= about 399 m
:::

::: The ring
? A circular fountain with a radius of 3 m has a path 2 m wide around it. What's the area of the path?
Big circle: r = 5, area 25π
Small circle: 9π
25π − 9π = 16π = 50.26…
= about 50.3 m^2
:::

It's *not* π × 2^2. Subtract the areas, not the radii.

## Backwards

::: From circumference to radius
? The trunk of a mountain ash measures 7.5 m around. How thick is it?
d = 7.5 ÷ π
= about 2.4 m
:::

::: From area to radius
? A sprinkler should water 80 m^2. How far does it have to reach?
r^2 = 80 ÷ π = 25.46…
Take the square root.
= about 5.0 m
:::

The square root comes last, because the square was done first.

## Which pizza?

A small pizza with a diameter of 23 cm costs $12. A large one with 33 cm costs $18. It's only 10 cm more across, for half as much money again. Is it worth it?

| Pizza | Area | Cents per cm^2 |
| 23 cm | 415 cm^2 | 2.9 |
| 33 cm | 855 cm^2 | 2.1 |

The large one is more than *twice* as big. When the diameter grows, the area grows with its square. Twice as wide means four times the pizza.

Two medium pizzas or one large one? Now you know what to compare: not the diameters, but their squares.

## A goat on a rope

A goat is tied to the corner of a shed that's 4 m by 4 m, on a rope 4 m long. It can't go inside. What area can it graze? Draw it before you calculate! What happens if the rope is 6 m long? (Then it bends around two corners, and you get one big piece and two small ones.)

## For parents and carers

Take a round plate, a cup and a pot lid. Ask your child to *estimate* first: which is longer, the height of the glass or the way around its rim? For almost every glass it's the rim, by far, and nearly everybody guesses wrong. Then measure it with a piece of string.
