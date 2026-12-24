## More than triangles

In Broome, on the north-west coast, the sea sometimes rises and falls by more than nine metres in a day. If you want to launch a boat, you need to know the height of the water at any time. The curve that describes it is a **sine curve**. So in Year 11 sin and cos get a second job: they describe everything that goes round or comes back again.

## The unit circle

Draw a circle with a radius of 1 around the origin. Start on the right at (1, 0) and turn anticlockwise by θ. The point you reach has the coordinates

**(cos θ, sin θ)**

That's the new definition, and it works for *every* angle: 150°, 270°, even −40° or 800°. For acute angles it's the same as before, because the hypotenuse is 1.

!geo O=0,0 X=5,0 P=-4.33,2.5 -F=-4.33,0 -Y=0,5 (O:5 OX OP ~OY ~PF:sin -G=-2.2,0 OF:cos <XOP:150° | θ = 150°: P is to the left, so cos is negative, and it's above, so sin is positive.

tan θ = {sin θ//cos θ} is the gradient of the radius OP.

## Reflecting

You only need to know the angles between 0° and 90°. The rest are mirror images.

| Quadrant | Angle | Positive |
| 1 | α | all |
| 2 | 180° − α | sin |
| 3 | 180° + α | tan |
| 4 | 360° − α | cos |

Starting with the fourth quadrant, the first letters make C, A, S, T. But you don't need the word if you can see the circle: sin is the *height*, so it's positive in the upper half. cos is *left–right*, so it's positive on the right.

::: Exact values
? Find a) sin 150°, b) cos 225°.
150 = 180 − 30: at the same height as 30°
225 = 180 + 45: on the left, so negative
= a) {1/2}, b) −{1//√2}
:::

The exact values come from two triangles: half a square (1, 1, √2) and half an equilateral triangle (1, √3, 2).

## The identity

On the unit circle, Pythagoras says straight away: **sin^2 θ + cos^2 θ = 1**.

::: One from the other
? sin θ = {3/5}, and θ is obtuse. Find cos θ.
cos^2 θ = 1 − {9/25} = {16/25}
cos θ = ±{4/5}
Obtuse means the second quadrant, so negative
= −{4/5}
:::

Without "obtuse", you couldn't know the sign. Look for that word in the question.

## Two solutions, not one

::: Solve
? 2 sin x + 1 = 0 for 0° ≤ x < 360°
sin x = −{1/2}
Without the minus: α = 30°
Negative height: lower half, quadrants 3 and 4
180 + 30 and 360 − 30
= 210° and 330°
:::

1. Get sin x (or cos x) on its own.
2. Find α from the *positive* number.
3. Which quadrants fit the sign?
4. Reflect.

If your calculator says −30°, that isn't wrong, only outside the range. Add 360°.

::: Don't divide!
? sin x cos x = sin x for 0° ≤ x < 360°
sin x cos x − sin x = 0
sin x (cos x − 1) = 0
sin x = 0: 0°, 180°; cos x = 1: 0°
= 0° and 180°
:::

If you'd divided by sin x, 180° would have been lost.

## The tide

y = a sin(nt) + c has three knobs.

| Knob | Name | Does |
| a | amplitude | how far up and down from the middle |
| c | mean position | height of the middle line |
| n | | **period** = {360°//n} |

::: When can the boat go out?
? The depth in a harbour is d = 5 + 4 cos(30t)°, with t in hours after high tide. a) Highest and lowest? b) How long does one cycle last? c) The boat needs 7 m. When's the first time that it's too shallow?
5 + 4 = 9 and 5 − 4 = 1
360 ÷ 30 = 12
4 cos(30t) = 2, so cos(30t) = 0.5, 30t = 60
= a) 9 m and 1 m, b) 12 h, c) 2 hours after high tide
:::

!fn 0 24 0 10 3 1 5+4*cos(pi*x/6) ~7+0*x o,2,7 o,10,7 o,14,7 o,22,7 | Depth in metres over 24 hours. Above the dashed line the boat can go out.

And when can it go out again? By symmetry 2 hours *before* the next high tide, so at t = 10. (Real tides take about 12 hours and 25 minutes from high to high. That's why high tide's a little later each day.)

Look up the tide times for a beach near you. Draw the curve with amplitude and mean position, and compare a time in between with the official table.

## In any triangle

You know the sine and cosine rules and Area = {1/2}ab sin C from Year 10. Now you can see why they work for obtuse angles as well: sin(180° − C) = sin C, because both points on the unit circle are at the same height. And cos(180° − C) = −cos C, because they're on opposite sides.

::: The largest angle
? Sides 7, 9 and 13. Is the triangle obtuse?
Opposite 13: cos C = {49 + 81 − 169//126} = −{39/126}
= Negative, so yes (about 108°).
:::

## Is it true for everybody?

An **identity** is true for all angles. Show that tan θ + {1//tan θ} = {1//sin θ cos θ}.

Start on *one* side and change it until it looks like the other one. {sin θ//cos θ} + {cos θ//sin θ} = {sin^2 θ + cos^2 θ//sin θ cos θ} = {1//sin θ cos θ}. Finished. A good habit: if you don't know how to begin, write everything in terms of sin and cos.

## For parents and carers

A Ferris wheel, a swing, the length of the day over the year: which things in your surroundings go up and down in the same rhythm? Pick one, and ask, "Where's the middle? How far does it go from there? How long does one round take?" Those are the three numbers your child needs for the equation.
