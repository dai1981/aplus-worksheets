## Asking backward

A ladder is 5 m long and reaches 4 m high. How steep does it stand? You know the sine, {4/5}, and you want the **angle**. That is what sin^(−1) is for: "The sine is 0.8. Which angle was it?"

sin^(−1)(0.8) = 53.1°

A number goes in, an angle comes out. If you keep this direction in mind, half of the mistakes are gone. sin^(−1)(90°) makes no sense, since an angle is no sine.

Many people write arcsin instead, and it is the better name. It means "the arc that belongs to this sine", and nobody confuses it with {1//sin x}.

## Why only one answer?

Sin 30° = 0.5. But sin 150° = 0.5, too. And sin 390° as well. If you ask the calculator for sin^(−1)(0.5), it must choose one. A function may only give **one** answer.

So people agreed on a piece of the wave in which every value appears exactly once.

!fn -pi pi -1.5 1.5 pi/2 0.5 ~sin(x) sin(x)@-pi/2:pi/2 -pi/2,-1 pi/2,1 | From −90° to 90°, the sine takes each value from −1 to 1 exactly once.

| Function | Allowed answers | On the circle |
| sin^(−1) | −90° to 90° | the right half |
| tan^(−1) | between −90° and 90° | the right half |
| cos^(−1) | 0° to 180° | the upper half |

Why is the cosine different? On the right half, the cosine is always positive. An angle with the cosine −{1/2} could not be found there. In the upper half, both signs appear.

## Exact values

Read the question aloud, and then look for the angle in the right half or in the upper half.

::: Minus with sine and with cosine
? Find sin^(−1)(−{√3//2}) and cos^(−1)(−{√3//2}).
Sine: the right half, below. Reference angle 60°, so −60°.
Cosine: the upper half, on the left. Reference angle 30°, so 180° − 30°.
= −{π/3} and {5π/6}
:::

With sine and tangent, a minus simply goes through: sin^(−1)(−x) = −sin^(−1)(x). With cosine it does not. There you subtract from 180°.

The answer 300° for the sine would point in the same direction as −60°, but it is not in the allowed range. So it counts as wrong.

## Forward and back

If you put on your shoes and take them off again, everything is as before. Is sin^(−1)(sin x) always x?

::: Outside of the range
? Find sin^(−1)(sin 140°) and cos^(−1)(cos 140°).
sin 140° = sin 40°, and 40° lies in the right half.
140° itself lies in the upper half. Nothing happens.
= 40° and 140°
:::

You only get your angle back if it was in the allowed range in the first place.

The other direction, sin(sin^(−1) x), is harmless. It always gives x, as long as x is between −1 and 1.

## Build a triangle

cos(tan^(−1)({5/12})) looks awful, but it is a small drawing exercise. The inner part is an angle. Call it θ. Its tangent is {5/12}.

!geo A=0,0 -B=4.8,0 -C=4.8,2 AB:12 BC:5 AC:13 <BAC:θ <ABC:90° | An angle whose tangent is {5/12}. The third side comes from Pythagoras.

::: No calculator needed
? Find cos(tan^(−1)({5/12})) and sin(cos^(−1)(−{3/5})).
From the triangle: {12/13}.
The second angle is on the left, above. There the sine is positive: √(25 − 9) = 4.
= {12/13} and {4/5}
:::

It also works with letters. For sin(cos^(−1) x), the adjacent side is x and the hypotenuse is 1. The opposite side is √(1 − x^2), and that is the answer.

## What is not possible

- cos^(−1)(1.2) does not exist. No cosine is larger than 1. The calculator shows an error.
- tan^(−1)(1,000) is fine. It is 89.94°. Whatever you type, you always stay below 90°.

If you get an error in a triangle problem, you have probably divided the wrong way around: hypotenuse ÷ opposite instead of opposite ÷ hypotenuse.

## Which one do I need?

::: A wheelchair ramp
? A ramp is 6.5 m long and rises 0.5 m. Is it allowed, if at most 4.8° are permitted?
The rise is opposite, 6.5 m is the hypotenuse: sine.
sin^(−1)(0.5 ÷ 6.5) = 4.4°.
= Yes
:::

As always: name the two sides that you know, and choose the function that connects them. The only new thing is the small −1 on the key.

And use the exact numbers for as long as you can. If you round 0.5 ÷ 6.5 to 0.08, you get 4.6°. That is not dramatic here, but near the limit it could decide.

## When the calculator is not enough

A calculator only knows the allowed range. Suppose a point lies at (−3, 4). tan^(−1)({4//−3}) gives −53.1°, but the point is on the upper left! You must add 180° yourself and get 126.9°. The tangent cannot distinguish between opposite directions, because a line has the same slope at both ends. So with every direction, make a sketch first, and only then trust the machine.
