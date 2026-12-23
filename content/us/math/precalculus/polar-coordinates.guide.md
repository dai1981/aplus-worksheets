## Like a radar

On a radar screen there are no x and y. There is a beam that turns, and a dot: "40 miles away, in this direction." That is a polar coordinate, (r, θ). First the distance from the center, then the angle.

You also use it when you point: "Over there, about 200 meters."

!geo O=0,0 -X=4.6,0 -P=2,3.464 (O:2 (O:4 OX> OP:4 <XOP:60° | The point (4, 60°): turn by 60°, and walk 4 steps.

It helps to do it in the opposite order from the way it is written. First **turn**, then **walk**.

## One place, many names

In the normal system every point has exactly one pair of numbers. Here, a point has infinitely many names.

- Turn once more around: (4, 60°) = (4, 420°) = (4, −300°).
- Turn to the opposite side and walk **backward**: (−4, 240°).

::: What does a negative r mean?
? Give three other names for (5, 130°).
One turn less: 130° − 360° = −230°.
Backward: 130° + 180° = 310°, with −5.
Or 130° − 180° = −50°, with −5.
= (5, −230°), (−5, 310°), (−5, −50°)
:::

A negative r is not a negative distance. You look in one direction and walk backward, like a crab. If you change the sign of r, you must add or subtract **half** a turn. If you keep the sign, a full turn.

And the center itself is (0, whatever you like).

## From polar to x and y

x = r cos θ and y = r sin θ. This is the triangle that you know.

::: With a negative r
? Convert (−6, 30°) to rectangular coordinates.
x = −6 × {√3//2} and y = −6 × {1/2}.
= (−3√3, −3)
:::

Does it make sense? You look to the upper right and walk backward, so you land on the lower left. Yes.

## From x and y to polar

::: The quadrant again
? Convert (−2, −2√3) to polar coordinates.
r = √(4 + 12) = 4.
Reference angle: tan^(−1)(√3) = {π/3}.
Left and below: π + {π/3}.
= (4, {4π/3})
:::

If you trust the calculator without a sketch, you get {π/3}, and this is exactly the opposite point.

## Translate whole equations

Some curves are ugly in one system and simple in the other one. A circle around the center is x^2 + y^2 = 49. In polar form, it is just r = 7. "Keep a distance of 7, and take any angle." And θ = {π/4} is a line through the center.

Four building blocks are enough for translating: r^2 = x^2 + y^2, r cos θ = x, r sin θ = y, and tan θ = {y/x}.

::: Multiply by r
? Which curve is r = 8 sin θ?
There is no r in front of the sine. So multiply both sides by r: r^2 = 8r sin θ.
x^2 + y^2 = 8y.
Complete the square: x^2 + (y − 4)^2 = 16.
= a circle with the center (0, 4) and the radius 4
:::

::: The other direction
? Write y = 2x + 3 in polar form.
r sin θ = 2r cos θ + 3.
r(sin θ − 2 cos θ) = 3.
= r = {3//sin θ − 2 cos θ}
:::

You see that a line is better off with x and y. Choose the system that fits the shape.

## Curves like flowers

Now let r change while you turn. For r = 4 sin 3θ, the distance goes from 0 to 4 and back to 0, again and again. Each time, a petal is made.

!fn -5.5 5.5 -5 5 1 1 r:4*sin(3*t)@0:pi | r = 4 sin 3θ has three petals.

!fn -5.5 5.5 -5 5 1 1 r:4*sin(2*t)@0:2*pi | r = 4 sin 2θ has four petals.

3 gives three petals, but 2 gives **four**. Why? In one full turn, sin 3θ makes three hills and three valleys. In the valleys r is negative, and you walk backward, exactly onto petals that are already there. With an even number, the backward petals fall into the gaps. So: an odd n gives n petals, an even n gives 2n.

The length of a petal is the number in front.

## The heart

::: Make a table
? Draw r = 3 + 3 cos θ.
θ = 0°: 6. θ = 90°: 3. θ = 180°: 0. θ = 270°: 3.
= a heart lying on its side
:::

!fn -4.4 8.8 -6 6 2 2 r:3+3*cos(t)@0:2*pi | A cardioid. The Greek word means "like a heart".

With the cosine it lies on the x-axis, and with the sine it stands upright, along the y-axis. You can remember this for all polar curves: cosine is right-left, and sine is up-down.

Many microphones have exactly this shape. It shows how well they hear in each direction: very well at the front, half as well at the sides, and nothing at all at the back, where the loudspeakers stand. That is why a singer can be heard over a loud band without a terrible whistling sound. The data sheet of every microphone contains such a polar graph, and now you can read it.

## Two habits

- When you see a point, turn first and then walk. When you have the result, ask whether it is in the right quarter.
- When you see an equation, look for r cos θ and r sin θ. If a plain cos θ stands alone, multiply by r.
