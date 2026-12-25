## Two planes on the radar

Plane 1 is at (0, 0, 9) km and flies [[8; 6; 0]] km per minute. Plane 2 is at (40, 0, 9.3) and flies [[4; 6; 0]]. On the flat map their lines cross. Is there danger?

After t minutes the arrow from 1 to 2 is [[40 − 4t; 0; 0.3]]. At t = 10 it's [[0; 0; 0.3]]: 300 m exactly above each other. Air traffic control needs **1000 feet** (305 m). Just too close! One of them has to go up or down.

Without the third number you'd have thought they'd crashed. Without the time you wouldn't have known *when*. In three dimensions you need both.

## Nothing new, only one more

| | 2D | 3D |
| length | √(a² + b²) | √(a² + b² + c²) |
| from A to B | b − a | b − a |
| parallel | multiple of each other | multiple of each other |

Why's there no cube root? Pythagoras twice: first the diagonal on the floor, d² = a² + b². Then up: d² + c². Squares, both times.

::: The longest tramping pole in the box
? A box of 90 × 40 × 30 cm
√(8100 + 1600 + 900) = √10 600
= 103 cm
:::

A pole that's a metre long fits in, although the longest side is only 90.

## Triangles in space

::: A(1, 0, 2), B(3, 4, 6), C(7, 3, 0). A right angle somewhere?
? AB = [[2; 4; 4]], length 6
AC = [[6; 3; −2]], length 7
AB · AC = 12 + 12 − 8 = 16: no
BC = [[4; −1; −6]], length √53
BA · BC = −8 + 4 + 24 = 20: no
= no right angle. Angle at A: cos⁻¹(16 ÷ 42) = 67.6°
:::

For an angle at A both arrows have to **start** at A. AB and *BC* gives you the outside angle.

Its area: {1/2} × 6 × 7 × sin 67.6° = **19.4**. {1/2}ab sin C works in space as well, because three points always lie in one flat surface.

## A line in space

r = a + t d. *Start plus t times the direction.* For A and B from above: r = [[1; 0; 2]] + t[[1; 2; 2]]. I've divided the direction by 2. That's allowed: only the direction counts, not the length.

*Does (4, 6, 8) lie on it?* 1 + t = 4 → t = 3. 2t = 6 ✓. 2 + 2t = 8 ✓. All three have to give the **same** t.

::: Do two lines meet?
? r₁ = [[1; 0; 2]] + s[[1; 2; 2]] and r₂ = [[4; 4; 3]] + t[[2; 2; −1]]
x: 1 + s = 4 + 2t. y: 2s = 4 + 2t
Subtract: s − 1 = 0, s = 1, so t = −1
z: 2 + 2 = 4, and 3 + 1 = 4 ✓
= yes, at (2, 2, 4)
:::

If z hadn't fitted, they'd be *skew*: not parallel, and still they'd never meet. Like a road and the railway line on a bridge above it. That doesn't exist in 2D.

## The point nearest to you

::: From the line r = [[1; 0; 2]] + t[[1; 2; 2]] to P(6, 4, 3)
? Arrow from the line to P: [[5 − t; 4 − 2t; 1 − 2t]]
It's shortest if it's at right angles to [[1; 2; 2]]:
(5 − t) + 2(4 − 2t) + 2(1 − 2t) = 0 → 15 = 9t → t = {5/3}
[[3.33; 0.67; −2.33]]
= 4.12 away
:::

A drone looking for a power line, or a surveyor with a tunnel: always this calculation.

## Unit vectors

Divide by its length: {1/3}[[1; 2; 2]]. Then multiply by what you need. *A cable pulls with 600 N from (0, 0, 8) to (4, 7, 4)*: arrow [[4; 7; −4]], length 9. Force: {600/9}[[4; 7; −4]] = [[267; 467; −267]] N. So 267 N pull downwards. On the other side you need a second cable that cancels out the sideways part. That's how a mast stays up.

## Coordinates of a real tramp

Topo50 gives you east and north in metres, plus the height. Car park (1 720 400, 5 440 100, 240), hut (1 722 900, 5 442 300, 980): arrow [[2500; 2200; 740]]. As the kererū flies: √(2500² + 2200² + 740²) = 3411 m. On the flat it's 3330 m. Only 81 m difference in *distance*, but 740 m that your legs will notice. The gradient's 22%.

## Computer games

Every surface of a figure is a triangle in space. If the dot product of the direction of the light and the direction the triangle faces is big, it's bright. If it's 0 or negative, it's dark. A graphics card works out many billions of these per second. It's exactly the same sum as you did above.

## Try these

1. |[[2; −3; 6]]|
2. A unit vector in the direction of [[6; 0; −8]]
3. For which k is [[3; k; 6]] parallel to [[1; −4; 2]]?
4. For which k is [[k; 2; 1]] perpendicular to [[3; −4; 5]]?

*Answers: 7. (0.6, 0, −0.8), written as a column. −12. 3k − 3 = 0, k = 1.*

## For families

Stretch two strings across a room so that they aren't parallel and still don't touch. Those are skew lines. Now find the shortest third string between the two. Everyone finds out by trying that it's at right angles to **both**. And you've got the proof hanging in the living room.
