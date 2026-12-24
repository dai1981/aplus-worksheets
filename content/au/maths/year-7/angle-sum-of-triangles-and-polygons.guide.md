## Tearing shows it. But is it true?

You probably did it in primary school: tear the three corners off a paper triangle, put them next to each other, and they make a straight line. Nice! But perhaps it's 179.5°? Paper isn't exact. And perhaps there's some strange triangle where it doesn't work?

To be sure, you need a **proof**. You have everything for it now: alternate angles.

!geo A=0,0 B=6,0 C=2,3.2 -D=-1.5,3.2 -E=7,3.2 [ABC] ~DE <BAC:a <CBA:b <ACB:c <DCA:a <BCE:b | A line through the top corner, parallel to the base.

1. Draw a line through C parallel to AB.
2. The angle on the left at C is also *a*. (Alternate angles, parallel lines.)
3. The angle on the right at C is also *b*. (The same reason.)
4. a, c and b together make a straight line at C. So a + b + c = 180°.

Nowhere did it matter what the triangle looks like. So it's true for all of them, for ever. That's the difference between trying something out and proving it.

## The third angle

::: Simply subtract
? Two angles are 37° and 64°. What's the third one?
37 + 64 = 101
180 − 101 = 79
= 79°
:::

Add first and then subtract once. That's safer than subtracting twice.

What follows from this?

- A triangle can't have two right angles, let alone two obtuse ones. There'd be nothing left for the third.
- In a right-angled triangle the two other angles add up to 90°.
- If all three are equal, each is 60°.

## Isosceles triangles

Two sides are the same length (look for the little marks). The two **base angles** are equal, and they lie *opposite* the equal sides.

::: Two possibilities!
? One angle of an isosceles triangle is 40°. How big are the others?
If 40° is at the top: 180 − 40 = 140, so 70° each.
If 40° is a base angle: the other one is also 40°, and 100° remain.
= 70° and 70°, or 40° and 100°
:::

With 100° in place of 40°, there's just one solution. Why?

## Outside angles

Extend one side. The **exterior angle** is the turn between the side and the extension.

!geo A=0,0 B=5,0 C=1.8,3 -D=7.5,0 [ABC] BD> <BAC:59° <ACB:78° <DBC:? | The exterior angle at B

::: Two ways
? Find the exterior angle at B.
Long: 180 − 59 − 78 = 43 inside, 180 − 43 = 137 outside
Short: 59 + 78 = 137
= 137°
:::

**The exterior angle is as big as the two interior angles that are far away from it, added together.** That has to be so, because both of them fill up the same 43° to make 180°.

## Four corners and more

Draw a line from one corner of a quadrilateral to the opposite one. Now it's two triangles, so 2 × 180 = 360°.

With a pentagon you can draw two lines from one corner, and that makes three triangles.

!geo A=0,1.9 B=1,0 C=3,0 D=4,1.9 E=2,3.4 [ABCDE] ~BE ~BD | A pentagon: 3 triangles, 540°

| Sides | Triangles | Sum | If regular |
| 3 | 1 | 180° | 60° |
| 4 | 2 | 360° | 90° |
| 5 | 3 | 540° | 108° |
| 6 | 4 | 720° | 120° |
| 8 | 6 | 1080° | 135° |

So for n sides: **(n − 2) × 180°**. Why minus 2? From one corner you can't draw a line to itself, and to its two neighbours there's already a side. The triangles are counted by the sides that *don't* touch your corner, and there are n − 2 of them.

::: A missing angle
? A pentagon has the angles 95°, 120°, 88° and 130°. What's the fifth one?
Sum: 540
95 + 120 + 88 + 130 = 433
540 − 433
= 107°
:::

“If regular” means that all sides and all angles are equal. Then you can share the sum out.

## Walk around it

Imagine walking around a polygon. At each corner you turn, and the turn is the exterior angle. When you're back and looking in the same direction again, you've turned once all the way: 360°. **The exterior angles always add up to 360°**, no matter how many corners there are.

::: Which polygon?
? In a regular polygon, each interior angle is 156°. How many sides has it got?
Exterior: 180 − 156 = 24
360 ÷ 24 = 15
= 15 sides
:::

With (n − 2) × 180 that would be much more work. Whenever it's regular, think of the outside.

## Quadrilaterals with extra rules

- **Parallelogram:** opposite angles are equal, neighbours add up to 180° (co-interior!).
- **Kite:** the two angles between unequal sides are equal.
- **Trapezium:** two pairs which each add up to 180°.

::: Kite
? A kite has 110° at the top and 60° at the bottom. How big are the two at the sides?
360 − 110 − 60 = 190
190 ÷ 2
= 95° each
:::

## On a globe

Start at the North Pole, walk straight down to the equator, turn 90° and walk a quarter of the way along the equator, turn 90° again and walk back to the pole. There you arrive at 90° to your starting direction. A triangle with three right angles! 270° altogether. That's possible because the Earth is curved. That's why the exact version of the rule says: the angle sum is 180° for a triangle *in a plane*. And where in your proof did you need the plane? (At the parallel line. On a sphere there isn't one.)

## For parents and carers

Ask your child to show you the proof with the line through the top. It has only four steps. If that works, they've done something that many adults have never done: they've not only *believed* something in maths, but shown that it can't be otherwise.
