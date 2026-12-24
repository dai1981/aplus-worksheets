## Everything component by component

u = [3, −2] and v = [−1, 5].

- u + v = [2, 3]
- u − v = [4, −7]
- 3u = [9, −6]
- 2u − 3v = [6, −4] − [−3, 15] = [9, −19]

In space there's simply a third number: [2, −1, 4]. |[2, −1, 4]| = √(4 + 1 + 16) = √21. The rules stay the same.

A number in front stretches the arrow. A negative one turns it around. If v = k·u, they're **parallel** (collinear): [4, −6] and [−6, 9]? −6 = −1.5 × 4, and 9 = −1.5 × (−6). Yes.

::: Length 1
? The unit vector in the direction of [5, −12]
Magnitude 13. Divide by it.
= [{5/13}, −{12/13}]
:::

If you want one of length 26 in this direction, multiply by 26: [10, −24]. i and j are the unit vectors along the axes: [3, −2] = 3i − 2j.

## The dot product: a number, not a vector

[a, b] · [c, d] = ac + bd

And at the same time **u · v = |u||v| cos θ**. Why are these the same? Draw the triangle with the sides u, v and u − v. Cosine law: |u − v|² = |u|² + |v|² − 2|u||v| cos θ. Now write the left side in components: (a − c)² + (b − d)² = |u|² + |v|² − 2(ac + bd). Compare. ac + bd = |u||v| cos θ. That's it.

| u · v | Angle |
| positive | acute |
| **0** | **90°** |
| negative | obtuse |

You only need the sign to know that!

::: The angle
? u = [7, 1], v = [3, 4]
u · v = 21 + 4 = 25
|u| = √50, |v| = 5
cos θ = {25//5√50} = {1//√2}
= 45°
:::

::: Make it perpendicular
? [k, 6] and [3, −4]
3k − 24 = 0
= k = 8
:::

A quick one in the plane: [a, b] is perpendicular to [−b, a]. Swap them, change one sign.

## What's it for? Work

W = F · d. Only the part of the force *in the direction of the path* counts.

::: The toboggan
? You pull with 60 N, the rope at 30° to the ground, for 200 m.
60 × 200 × cos 30°
= about 10 392 J
:::

Carry a heavy bag along level ground: the force is up, the path horizontal, 90°. Work = 0, says physics. Your arm sees it differently.

**Projection:** how long is the shadow of u on v? {u · v//|v|}. For [7, 1] on [3, 4]: {25/5} = 5.

## Mistakes with a warning sign

- u · v is a *number*. If you've written [21, 4], you haven't added up yet.
- |u + v| isn't |u| + |v|. That's only true if they point the same way.
- u · u = |u|². A handy check.
- u · v · w makes no sense: u · v is a number already.

## In space there's one more: the cross product

u × v gives a *vector* that's perpendicular to both. Its length is |u||v| sin θ, the area of the parallelogram. Point the fingers of your right hand along u, bend them toward v: your thumb shows the direction. It only exists in three dimensions. MCV4U needs it for planes. The questions on this page stay with the dot product.

## Two tugboats

::: Forces at an angle
? 15 N and 20 N act on one point, with 60° between them.
R² = 225 + 400 + 2 × 15 × 20 × cos 60° = 925
= about 30.4 N
:::

Plus, not minus? Yes: tip to tail, the angle *inside* the triangle is 120°, and cos 120° is negative. Try it with two spring scales and a third one that holds against them. Pull at 90°, 60°, 120°. At 120° with equal forces, something nice happens: the third one shows exactly the same. Check it with the formula.

## Recommended for you

Streaming services write your taste as a vector with many numbers: comedy 0.9, horror 0.1... and each movie, too. The smaller the angle between them, the better it fits. cos θ = {u · v//|u||v|}: that's the formula you've just used. Make vectors with 4 numbers for your friends (music, sports, books, games, 0 to 5). Who has the smallest angle to you?

## For the course

MCV4U: "Perform the operations of addition, subtraction and scalar multiplication ..., and the *dot product*, geometrically and algebraically, in two-space and three-space." If a question says "perpendicular," write "dot product = 0" on your paper before you do anything else. That's nearly always the key.
