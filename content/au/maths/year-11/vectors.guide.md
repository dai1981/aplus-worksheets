## Rips and rivers

You're swimming straight for the beach at 2 km/h. A current is pushing you sideways at 1.2 km/h. Where do you end up, and how fast are you really moving? You can't simply add 2 + 1.2, because the *directions* are different. For things that have both a size and a direction, we use **vectors**: arrows.

- **Vectors:** displacement, velocity, force
- **Only numbers (scalars):** distance, time, temperature, mass

## An arrow has no address

An arrow's determined by its length and direction. Where it starts doesn't matter. "3 to the right and 4 up" is the same vector wherever you draw it.

!xy4 6 A,-4,-2 - B,-1,2 C,1,-1 - D,4,3 | The arrows from A to B and from C to D are the same vector.

There are two ways of writing it: as a column [[3; 4]], or as 3**i** + 4**j**, where **i** is one step to the right and **j** one step up.

::: Length and direction
? How long is 3**i** + 4**j**, and at what angle to the x-axis?
√(9 + 16) = 5
tan^(−1)(4 ÷ 3) = 53.1…
= 5 and about 53°
:::

If the arrow points to the left, draw it! Your calculator only gives you angles between −90° and 90°.

A vector with a length of 1 is called a **unit vector**. You get it by dividing by the length: {3/5}**i** + {4/5}**j**. It's pure direction.

## Adding: one after the other

Put the second arrow at the tip of the first one. The sum goes from the first start to the last tip. In numbers, add the components separately.

::: The swimmer
? 2**j** (towards the beach) and 1.2**i** (current). What's the real speed and direction?
√(4 + 1.44) = 2.33…
tan^(−1)(1.2 ÷ 2) = 30.96…
= 2.3 km/h, 31° off course
:::

Something surprising: the beach is 40 m away. Does the current make you take longer? No! Your 2 km/h towards the beach aren't affected. You only land somewhere else. That's why in a rip you're told *not* to fight against it, but to swim **parallel to the beach** until you're out of it.

And if you're crossing a river and want to arrive *exactly* opposite? Then you have to aim upstream so that your sideways part cancels the current: sin θ = 1.2 ÷ 2, so 36.9°. But now only √(4 − 1.44) = 1.6 km/h are left for crossing.

## From A to B

If **a** is the arrow from the origin to A and **b** the one to B, then

**AB = b − a** (end minus start)

Imagine it as a walk: from A back to O (that's −**a**), and then on to B (+**b**).

::: Which one's the parallelogram?
? A(1, 2), B(6, 3), C(8, 7). Find D so that ABCD is a parallelogram.
AB = [[5; 1]]
DC has to be the same, so D = C − AB = (8 − 5, 7 − 1)
= D(3, 6)
:::

## Parallel, and on one line

Two vectors are parallel if one is a multiple of the other: [[2; −3]] and [[−8; 12]] are, with −4. (Opposite directions still count as parallel.) If AB and BC are parallel, then A, B and C lie on one line, because they've got the point B in common.

::: On a line?
? A(−1, 4), B(2, 2), C(11, −4)
AB = [[3; −2]], BC = [[9; −6]]
BC = 3 × AB
= Yes.
:::

## The dot product

Can you multiply vectors? In one way, yes: [[a; b]] · [[c; d]] = **ac + bd**. The result's a *number*, not an arrow. And the cosine rule tells you what it means:

**a · b = |a||b| cos θ**

Here's where that comes from. In the triangle with the sides **a**, **b** and **b** − **a**, the cosine rule says |**b** − **a**|² = |**a**|² + |**b**|² − 2|**a**||**b**| cos θ. If you work out the left side with coordinates, you get |**a**|² + |**b**|² − 2(ac + bd). Compare the two!

The most useful consequence: **the dot product is zero exactly when they're perpendicular.**

::: Angle between two vectors
? [[3; 4]] and [[5; −12]]
Dot product: 15 − 48 = −33
Lengths: 5 and 13
cos θ = −{33/65}
= about 120.5°
:::

A negative dot product: obtuse angle. Positive: acute. You can see that even before you calculate the angle.

## Proving without coordinates

Join the midpoints of the sides of *any* quadrilateral. You always get a parallelogram! In Year 8 you could only marvel at that. With vectors it takes three lines.

!geo A=0,0 B=7,1 C=6,5 D=1,4 P=3.5,0.5 Q=6.5,3 R=3.5,4.5 S=0.5,2 [PQRS] AB BC CD DA PQ QR RS SP | P, Q, R and S are midpoints.

- PQ = PB + BQ = {1/2}AB + {1/2}BC = {1/2}AC
- SR = SD + DR = {1/2}AD + {1/2}DC = {1/2}AC
- So PQ = SR: equally long *and* parallel. That's a parallelogram. ∎

And the angle in a semicircle: let the centre be O, the ends of the diameter **a** and −**a**, and the point on the circle **p**. The two sides are **p** − **a** and **p** + **a**. Their dot product: |**p**|² − |**a**|² = 0, because both are radii. So it's 90°. One line!

## Forces in balance

If something's hanging still, all the forces on it add up to zero. Hang a bag in the middle of a rope and pull the ends apart. The flatter the rope, the harder you have to pull, and you'll never get it completely straight. Can you explain that with arrows? (The two upward parts have to add up to the weight. In a horizontal rope, there *isn't* any upward part.)

## For parents and carers

Ask your child why a plane from Melbourne to Sydney doesn't point exactly towards Sydney when there's wind from the side. Flight-tracking apps show both the direction of the nose and the actual track. The small angle between them is vector addition live.
