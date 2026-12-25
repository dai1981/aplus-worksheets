## Where should the rescue helicopter stand?

Three towns: A(1, 2), B(9, 6), C(3, 10). One base that's equally far from all of them. (1 unit = 10 km.)

Everything that's equally far from A and B lies on the **perpendicular bisector** of AB. The same with A and C. Where the two cross, there's the base. That's the plan. Now you only need tools.

## The toolbox

| | |
| Gradient | (y₂ − y₁) ÷ (x₂ − x₁) |
| Midpoint | mean of the x, mean of the y |
| Distance | √((x₂ − x₁)² + (y₂ − y₁)²) |
| Line | y − y₁ = m(x − x₁) |
| Perpendicular | m₁ × m₂ = −1 |

::: The base
? AB: midpoint (5, 4), gradient {4/8} = {1/2}, perpendicular −2. y − 4 = −2(x − 5) → y = −2x + 14
AC: midpoint (2, 6), gradient {8/2} = 4, perpendicular −{1/4}. y − 6 = −{1/4}(x − 2) → y = −{1/4}x + 6.5
−2x + 14 = −0.25x + 6.5 → 1.75x = 7.5
= (4.29, 5.43)
:::

Distance to A: √(3.29² + 3.43²) = 4.75, so 47.5 km. Check it with C: √(1.29² + 4.57²) = 4.75 ✓. This is the *circumcentre*, the centre of the circle through all three points.

## Perpendicular: turn it round and change the sign

{2/3} → −{3/2}. Why? Turn a gradient triangle (3 across, 2 up) by 90°: it's 2 to the left and 3 up. 3 ÷ (−2). The numbers swap places, one changes its sign.

A horizontal line (m = 0) has a vertical perpendicular one, and that has no gradient: x = 5. No formula, simply think.

## Proving with coordinates

*The diagonals of a rhombus are perpendicular.* Put it somewhere clever: O(0, 0), A(a, 0), C(b, c), B(a + b, c), with a² = b² + c² (equal sides). Gradient OB = {c//a + b}, gradient AC = {c//b − a}. Product: {c²//b² − a²} = {c²//−c²} = −1 ∎.

*Clever* means: one corner at the origin, one side on the axis. And **letters**, no numbers! With numbers you've only shown it for one rhombus. That's the step to Excellence in *Apply co-ordinate geometry methods in solving problems*.

## Three points on one line

(1, 1), (4, 7), (6, 11): gradients 2 and 2, and they share the point (4, 7). So they're **collinear**. Say both: equal gradient *and* a common point. Equal alone could mean parallel.

## The circle is Pythagoras

Every point (x, y) that's a distance of r away from (a, b): (x − a)² + (y − b)² = r². It isn't a new formula.

::: Centre and radius
? x² + y² + 10x − 4y + 20 = 0
(x + 5)² − 25 + (y − 2)² − 4 + 20 = 0
(x + 5)² + (y − 2)² = 9
= centre (−5, 2), radius 3
:::

Watch the signs: + 5 in the bracket, −5 in the centre. And r = 3, not 9.

::: The tangent at (4, 3) to x² + y² = 25
? Radius: gradient {3/4}
Tangent: −{4/3}
y − 3 = −{4/3}(x − 4)
= 4x + 3y = 25
:::

A nice pattern: for x² + y² = r² the tangent at (p, q) is always px + qy = r².

## Is the line in reach?

A cell tower at (2, 1) reaches 5 km. A road: y = x + 6. Is there a signal? (x − 2)² + (x + 5)² = 25 → 2x² + 6x + 4 = 0 → x = −1 or −2. So between (−2, 4) and (−1, 5): 1.4 km of the road have a signal. If the discriminant had been negative: none.

Or with the *shortest distance*: perpendicular from (2, 1) to the road, foot of it (−1.5, 4.5), distance √24.5 = 4.95 < 5 ✓. Only just.

## Two circles

Compare the distance d between the centres with the radii. d > r₁ + r₂: apart. d = r₁ + r₂: they touch. d < r₁ + r₂ (and bigger than the difference): they cut in two points. For radar, tribal rohe with a common strip or two sprinklers it's always the same question.

## Try these

1. The perpendicular bisector of (2, 1) and (6, 9)
2. Centre and radius: x² + y² − 6x + 8y = 0
3. The tangent to x² + y² = 13 at (2, −3)
4. Is (1, 1), (5, 4), (2, 8) a right-angled triangle?

*Answers: y = −{1/2}x + 7. (3, −4), 5. 2x − 3y = 13. Yes, gradients {3/4} and −{4/3} at (5, 4).*

## For families

Take a road map and three places where the family lives. Where should you meet so that it's equally far for everyone? Fold the map so that A lies on B: the crease is the perpendicular bisector. A second fold, and where they cross is your picnic. (If it's in the sea, or on a mountain, you've learned something about models.)
