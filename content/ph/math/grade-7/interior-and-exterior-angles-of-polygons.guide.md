## Discover it with triangles
You know that the angles of a triangle add up to 180°. Pick one vertex of a polygon and draw all diagonals from it. The polygon falls apart into triangles.

!geo A=0,1.6 B=1.4,0 C=3.4,0.2 D=4.2,2 E=2,3.6 [ABCDE] ~AC ~AD | From A, a pentagon splits into 3 triangles.

| Sides | Triangles | Sum of interior angles |
| 4 | 2 | 360° |
| 5 | 3 | 540° |
| 6 | 4 | 720° |
| 8 | 6 | 1,080° |
| 10 | 8 | 1,440° |

The number of triangles is always 2 less than the number of sides, because the two sides at your vertex make no triangle of their own with it. So the sum is **(n − 2) × 180°**.

The curriculum wants you to find this formula yourself, from the table. If you forget it in a test, draw the diagonals again. It takes a few seconds.

## One angle of a regular polygon
Divide the sum equally: 1,080° ÷ 8 = 135° for a regular octagon. This works **only** if the polygon is regular. For an irregular pentagon you know the sum, 540°, but not the single angles.

::: A missing angle
? Four angles of a pentagon are 100°, 115°, 120° and 95°. Find the fifth.
Sum of all five: 3 × 180 = 540
100 + 115 + 120 + 95 = 430
540 − 430 = 110
= 110°
:::

## Walk around the outside
Now extend each side a little. The angle between the extension and the next side is the **exterior angle**. It is the amount you *turn* at the corner.

Imagine you walk once around a convex polygon and come back, facing the way you started. You have made one full turn. So the exterior angles add up to **360°**, for a triangle, for an octagon, for a 100-gon. No n in that rule at all.

At each corner the interior and the exterior angle form a linear pair: together 180°. The exterior angle is *not* the large angle around the outside.

## The exterior angle is the shortcut
To find how many sides a regular polygon has, go through the outside.

::: How many sides?
? Each interior angle of a regular polygon is 156°. How many sides?
Exterior angle: 180 − 156 = 24
360 ÷ 24 = 15
= 15 sides
:::

With the interior formula you would have to solve (n − 2) × 180 = 156n. It gives the same answer with much more work.

This also shows what is impossible. Can a regular polygon have interior angles of 130°? The exterior angle would be 50°, and 360 ÷ 50 = 7.2. No polygon has 7.2 sides.

## Which rule do I need?

| The question gives | Start with |
| the number of sides, asks for the sum | (n − 2) × 180° |
| all angles but one | sum minus the known ones |
| one interior angle, regular | 180° minus it, then 360° ÷ |
| one exterior angle, regular | 360° ÷ it |

## Mistakes worth avoiding
- Multiplying n × 180 and forgetting the − 2.
- Dividing the sum by n for an irregular polygon.
- Taking 360° for the sum of *interior* angles. That is true only for quadrilaterals.

## Tiles without gaps
Around one point the angles of the tiles must add up to 360°. Test regular polygons: an equilateral triangle has 60°, and 360 ÷ 60 = 6, so six fit. Check squares, pentagons, hexagons and octagons in the same way and list which can cover a floor alone. Then look at old floor tiles in a church, a school or your home. Many use an octagon with a small square. Show with angles why two octagons and one square close the point exactly, and draw the pattern on graphing paper.
