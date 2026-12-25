## Where exactly is the ceiling fan?

You sit in a room and want to tell a friend on the phone where the fan hangs. Two numbers fix its shadow on the floor: 2 m from this wall, 3 m from that one. But a carpet lying there has the same two numbers. Only a third one, 2.5 m above the floor, separates the fan from the carpet.

So the corner of the room becomes the origin, the three edges meeting there become the axes, and the fan is at (2, 3, 2.5).

!draw 340 220 ; > 120,130 300,130 K "" ; > 120,130 120,18 K "" ; > 120,130 40,200 K "" ; - 80,165 230,165 S 1.5 ; - 230,165 270,130 S 1.5 ; - 230,165 230,75 O 3 ; - 80,165 120,130 G 4 ; - 120,130 270,130 G 4 ; o 230 75 6 O ; t 255 66 "(2, 3, 2.5)" 13 K ; t 96 172 "2" 14 G ; t 312 134 "y" 15 K ; t 134 24 "z" 15 K ; t 30 206 "x" 15 K ; t 195 122 "3" 14 G ; t 250 112 "2.5" 14 O ; t 108 124 "O" 13 K | First along x, then parallel to y, then straight up

In an exercise the axes run on in both directions, through the walls and through the floor. Then coordinates may be negative.

## Zeros tell you where you are

| Point | Where it lies | Remember |
| (a, 0, 0) | on the x-axis | two zeros: an axis |
| (a, b, 0) | in the XY-plane | one zero: a plane |
| (0, b, c) | in the YZ-plane | the missing letter is 0 |
| (a, b, c) | in an octant | no zero at all |

The XY-plane, the floor, has the equation z = 0. Students like to write z-plane or “x = y = 0” for it; but x = y = 0 is the z-axis.

The **foot of the perpendicular** from (3, 4, 5) to the XY-plane is (3, 4, 0): the floor takes away the height. To the x-axis it is (3, 0, 0). And the mirror image in the XY-plane is (3, 4, −5).

## Eight rooms

Three planes cut space into eight octants, just as two lines cut a page into four quadrants. The first four stand above the floor and are numbered like the quadrants. V to VIII lie directly below I to IV.

| Octant | Signs (x, y, z) | Below it |
| I | + + + | V: + + − |
| II | − + + | VI: − + − |
| III | − − + | VII: − − − |
| IV | + − + | VIII: + − − |

A method without learning: cover z, find the quadrant from x and y, and add 4 if z is negative. For (−3, 1, −2): the second quadrant, z negative, so 2 + 4 = 6, octant VI.

## The distance formula: Pythagoras twice

::: From P(x₁, y₁, z₁) to Q(x₂, y₂, z₂)
? Build the box that has P and Q at opposite corners. Its edges are x₂ − x₁, y₂ − y₁ and z₂ − z₁.
On the floor of the box: diagonal² = (x₂ − x₁)² + (y₂ − y₁)²
This diagonal is at right angles to the upright edge
PQ² = diagonal² + (z₂ − z₁)²
= PQ = √((x₂ − x₁)² + (y₂ − y₁)² + (z₂ − z₁)²)
:::

The first right triangle lies flat; the second one stands on its longest side. A straw in a juice box shows both.

::: Does the umbrella fit?
? A suitcase is 60 cm × 40 cm × 24 cm inside. The umbrella is 75 cm long.
60² + 40² + 24² = 3600 + 1600 + 576 = 5776
√5776 = 76
= Yes, along the space diagonal, with 1 cm to spare
:::

In the plane of the bottom alone it would not fit: √(3600 + 1600) ≈ 72 cm.

## Three points: triangle or straight line?

Calculate the three distances and look at them. (Work with the squares as long as possible; roots cost time.)

::: P(−2, 3, 5), Q(1, 2, 3), R(7, 0, −1)
? What do they form?
PQ² = 9 + 1 + 4 = 14
QR² = 36 + 4 + 16 = 56, so QR = 2√14
PR² = 81 + 9 + 36 = 126, so PR = 3√14
√14 + 2√14 = 3√14
= PQ + QR = PR: they are collinear
:::

| What you find | Conclusion |
| the two smaller add up to the greatest | collinear |
| two equal | isosceles |
| all equal | equilateral |
| sum of two **squares** = third square | right-angled |

Do not mix the first row and the last one. On a straight line the *lengths* add; in a right triangle the *squares* add.

For four points, equal opposite sides show a parallelogram. To make it a rectangle, compare the diagonals as well. If you want to say “but not a rectangle”, unequal diagonals are the proof.

## A set of points with one property

::: Equidistant from A(1, 2, 3) and B(3, 2, −1)
? Find the condition for P(x, y, z) with PA = PB
(x − 1)² + (y − 2)² + (z − 3)² = (x − 3)² + (y − 2)² + (z + 1)²
The squares x², y², z² and all of (y − 2)² cancel
−2x + 1 − 6z + 9 = −6x + 9 + 2z + 1
4x − 8z = 0
= x − 2z = 0
:::

In the plane such points form a line, the perpendicular bisector. In space one equation of the first degree is a whole **plane**. The midpoint (2, 2, 1) must lie on it: 2 − 2 = 0. It does.

## What this small chapter prepares

It is the shortest chapter of the book: axes, planes, coordinates, distance. The section formula in space is formative in the curriculum for 2026–27. Direction cosines, lines in space and shortest distances wait in Class 12, together with vectors, and there Unit IV carries 14 marks.

GPS receivers do daily what you did here. They know their distances from several satellites, write one distance equation for each, and solve for x, y and z.

**A room survey.** Choose a corner of your room as O. With a tape, find the coordinates of the switch, the lamp and the door handle in centimetres. Calculate the distance from the switch to the lamp. Then stretch a thread between them and measure it. How many centimetres are you off?
