## Leave the triangle

SOH CAH TOA works for angles between 0° and 90°. But a wheel turns farther than that. What is the sine of 200°? There is no right triangle with such an angle.

So we need a new idea. Take a circle with the radius 1. Start on the right, at (1, 0), and walk counterclockwise. When you have turned through the angle θ, stop, and look at your position:

**cos θ is how far right you are. sin θ is how high you are.**

!geo O=0,0 -X=1.15,0 -B=0,-0.0001 P=0.5,0.866 Q=0.5,0 (O:1 OX> OP:1 ~PQ:sin OQ:cos <QOP:60° <OQP | At 60 degrees, the point P is 0.5 to the right and about 0.87 up.

For small angles, this is exactly the old definition, because the hypotenuse is 1. But now it also works for 200°: you are on the left side and a little below the middle. So both are negative.

## Radians: how far have you walked?

On a circle with the radius 1, you can measure the angle by the length of your path. Once around is 2π, about 6.28. Half around is π.

Think in parts of a half turn, and you need no formula.

- 180° = π
- 90° = {π/2}, a half of it
- 60° = {π/3}, a third
- 45° = {π/4}, a quarter
- 30° = {π/6}, a sixth

::: Count the pieces
? Convert 210° to radians and {7π/4} to degrees.
210 = 7 × 30, so 7 sixths of π.
A quarter of π is 45°, and 7 × 45 = 315.
= {7π/6} and 315°
:::

If you do use the formula, ask which unit must disappear. From degrees to radians: times {π/180}. From radians to degrees: times {180/π}. With the second one, π cancels.

## Only three numbers to learn

| | 0° | 30° | 45° | 60° | 90° |
| cos | 1 | {√3//2} | {√2//2} | {1/2} | 0 |
| sin | 0 | {1/2} | {√2//2} | {√3//2} | 1 |

A trick for the sine: {√0//2}, {√1//2}, {√2//2}, {√3//2}, {√4//2}. Just count from 0 to 4 under the root. For the cosine, count backward.

Everything else on the circle is a mirror image of this first quarter.

## Around the whole circle

1. **Where** am I? Find the quadrant, and with it the signs.
2. **How far** is it to the x-axis? This acute angle is the reference angle.
3. Take the value from the table, and add the sign.

::: Left and below
? Find sin 240° and cos 240°.
240° is in the third quadrant: left and below, so both are negative.
Reference angle: 240 − 180 = 60°.
= sin 240° = −{√3//2} and cos 240° = −{1/2}
:::

::: In radians
? Find tan {5π/6}.
{5π/6} is 150°, left and above. Reference angle: 30°.
sin = {1/2}, cos = −{√3//2}.
tan = sin ÷ cos = −{1//√3}.
= −{√3//3}
:::

The reference angle is always measured to the **horizontal** axis, never to the vertical one. For 150° it is 30°, not 60°.

| Quadrant | Position | cos | sin | tan |
| I | right, above | + | + | + |
| II | left, above | − | + | − |
| III | left, below | − | − | + |
| IV | right, below | + | − | − |

There is a saying for this, "All Students Take Calculus". But if you know that cosine is right-left and sine is up-down, you do not need it.

## More than once around

After 360° you are back at the same place. So 400° and 40° have the same sine. Such angles are called **coterminal**. Add or subtract 360° (or 2π) until the angle is comfortable.

A negative angle means that you walk clockwise. −60° ends at the same place as 300°.

::: A large angle
? Find cos {17π/3}.
2π is {6π/3}. {17π/3} − {12π/3} = {5π/3}.
{5π/3} = 300°, right and below. Reference angle 60°.
= {1/2}
:::

## Pythagoras again

The point (cos θ, sin θ) has the distance 1 from the center. So:

cos^2 θ + sin^2 θ = 1

With this, you can find one value from the other, without knowing the angle.

::: The quadrant decides the sign
? sin θ = −{5/13} and θ is in Quadrant III. Find cos θ and tan θ.
cos^2 θ = 1 − {25/169} = {144/169}, so cos θ = ±{12/13}.
Quadrant III is on the left: minus.
tan θ = −{5/13} ÷ (−{12/13}).
= cos θ = −{12/13} and tan θ = {5/12}
:::

Without the quadrant there would be two answers. That is why the problem always tells you.

## On a Ferris wheel

A Ferris wheel has a radius of 1 unit, and you get in on the right side, at the height of the center. The sine tells your height above the center at every moment. First you rise quickly, near the top hardly at all, then you go down. If you draw this height over the time, you get the famous wave. That is the next topic, and now you know where it comes from: a wave is a circle that somebody has unrolled.
