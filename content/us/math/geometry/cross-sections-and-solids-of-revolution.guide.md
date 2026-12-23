## Slice it like bread

Take a loaf of bread, a cucumber, and an orange. Cut them, and look at the fresh surface. This flat surface is the cross section. Its shape depends on two things: the solid and the direction of the knife.

Cut a cucumber straight across: a circle. Cut it lengthwise: a long rectangle. Hold the knife at an angle: an oval, called an **ellipse**. One solid, three shapes.

## A table of cuts

| Solid | Parallel to the base | Straight down through the middle |
| cylinder | a circle, always the same size | rectangle |
| cone | a circle, smaller toward the tip | triangle |
| square pyramid | a square, smaller toward the tip | triangle |
| triangular prism | a triangle, always the same size | rectangle |
| sphere | a circle | the largest circle |

You can almost read the solid from its slices. The slices stay the same: prism or cylinder. They shrink to a point: pyramid or cone. They grow and then shrink: sphere.

A cube has more surprises. You can cut it into a triangle (near a corner), a rectangle, a pentagon, and even a regular hexagon. But never into an octagon. Every side of the cross section lies on one face, and a cube has only six faces.

## How large is the slice?

**In a cone or pyramid**, use similar triangles. Measure from the **tip**.

!geo A=0,0 B=8,0 C=4,6 D=2,3 E=6,3 -M=4,0 -N=4,3 [ABC] AB AC BC DE ~CM MB:4 NE:2 | Halfway down from the tip, the radius is half as large.

::: Not halfway
? A cone has a radius of 12 cm and a height of 18 cm. It is cut parallel to the base, 6 cm below the tip. Find the area of the slice.
From the tip, 6 out of 18 is {1/3}.
Radius of the slice: 12 ÷ 3 = 4.
= 16π square centimeters
:::

If the problem says "6 cm above the base", then you are 12 cm from the tip, and the factor is {2/3}. Read this twice.

And the areas follow the square: with half the radius, the slice has a quarter of the area.

**In a sphere**, use the Pythagorean theorem. The radius of the ball is the hypotenuse.

!geo O=0,0 P=0,3 Q=4,3 -R=-4,3 (O:5 ~OP:3 PQ:4 PR OQ:5 <OPQ | A ball with a radius of 5, cut 3 units above the center. The slice has a radius of 4.

::: How far from the center?
? A ball with a radius of 17 cm is cut, and the slice has a radius of 8 cm. How far is the cut from the center?
17^2 − 8^2 = 289 − 64 = 225.
= 15 cm
:::

The closer the cut is to the center, the larger the circle. A cut through the center gives the largest one. On the globe, that is the equator.

## Spin it

Glue a paper rectangle to a pencil and twirl it between your hands. You see a cylinder in the air. A right triangle becomes a cone, and a half circle becomes a ball.

| Flat shape | Turns around | Solid |
| rectangle | one side | cylinder |
| right triangle | one leg | cone |
| right triangle | the hypotenuse | two cones, base to base |
| half circle | its diameter | sphere |
| circle | a line outside of it | a ring, like a donut |

The side on the pencil does not move. It becomes the **height**. The side that sticks out sweeps around. It becomes the **radius**.

::: Two ways to turn
? A rectangle is 4 cm by 9 cm. Compare the solids for both sides.
Around the 9: radius 4, height 9. V = π × 16 × 9 = 144π.
Around the 4: radius 9, height 4. V = π × 81 × 4 = 324π.
= The second one is more than twice as large.
:::

The same sheet of paper, and very different volumes. The radius counts twice, because it is squared.

::: A triangle
? A right triangle has the legs 5 and 6. It turns around the leg of 6. Find the volume.
Height 6, radius 5.
V = {1/3} × π × 25 × 6.
= 50π
:::

If you now cut this cone straight down through its axis, the slice is a triangle with a base of **10**, not 5. The radius sticks out on both sides. The area is 10 × 6 ÷ 2 = 30, twice the area of the triangle you started with.

## A hole in the middle

Turn a rectangle around a line that does not touch it, and the solid gets a hole. Suppose it lies between 2 cm and 5 cm from the line and is 7 cm high. Then take the outer cylinder minus the inner one: π × 25 × 7 − π × 4 × 7 = 147π.

A potter's wheel does this all day. The potter only shapes one edge, and the turning does the rest. A lathe in a workshop makes chair legs in the same way. And a CT scanner in a hospital works in the other direction: it makes hundreds of cross sections of a body, and the computer builds the solid from them.
