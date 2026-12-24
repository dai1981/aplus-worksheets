## Who says 360?

Why does a full turn have 360 degrees? Because the Babylonians liked 60, and because a year's got about 360 days. That was a *human* decision, about 4000 years ago. If people from another planet do mathematics, they'll certainly not use 360. But they'll very probably use this:

Take a circle. Lay the radius *along the edge*, like a piece of string. The angle that belongs to it is **1 radian**.

!geo O=0,0 A=5,0 B=2.7,4.21 (O:5 [OAB] OA:r OB:r <AOB:1 | The arc from A to B is exactly as long as the radius: 1 radian, about 57.3°.

Radians simply count how many radii fit along the arc:

**θ = {arc//radius}**

It's a length divided by a length, so it's a plain number without a unit. That's why nobody writes "rad" unless it's really necessary.

## How many are in a full turn?

The circumference is 2πr. So the radius fits along it 2π times, about 6.28 times. That means

**2π = 360°, and π = 180°**

| Degrees | Radians |
| 30° | {π//6} |
| 45° | {π//4} |
| 60° | {π//3} |
| 90° | {π//2} |
| 180° | π |

Think of it as parts of a *half turn*: 60° is a third of 180°, so {π//3}. That's quicker than any formula. For ugly numbers: ÷ 180 × π, or × 180 ÷ π.

::: Both ways
? a) 150° in radians, b) {7π//12} in degrees
150 ÷ 180 = {5/6}
7 × 180 ÷ 12 = 105
= a) {5π//6}, b) 105°
:::

Don't mix up π and "π radians": π is still 3.14… A 3.14-radian turn just happens to be a half turn.

## Two beautiful formulas

**Arc: s = rθ.** That's only the definition, rearranged.

**Sector: A = {1/2}r^2θ.** The sector is the fraction {θ//2π} of the whole circle: {θ//2π} × πr^2 = {1/2}r^2θ. The π cancels!

In degrees they'd be {θ//360} × 2πr and {θ//360} × πr^2. You can see why mathematicians prefer radians. But the angle *must* be in radians for this.

::: A slice of pizza
? A pizza with a radius of 15 cm is cut into slices with an angle of 0.8. How long's the crust, how large is the slice, and how far is it round the edge?
Arc: 15 × 0.8 = 12
Area: {1/2} × 225 × 0.8 = 90
Perimeter: 12 + 15 + 15
= 12 cm, 90 cm^2, 42 cm
:::

Don't forget the two radii in the perimeter.

::: Backwards
? A sector has an area of 50 cm^2 and an angle of 1 radian. Find its radius.
{1/2} × r^2 × 1 = 50
r^2 = 100
= 10 cm
:::

## Segments

A **segment** is what's left if you cut the triangle off a sector. The triangle has an area of {1/2}r^2 sin θ. So

**Segment = {1/2}r^2(θ − sin θ)**

::: Water in a pipe
? A pipe has a radius of 6 cm. The water's surface makes an angle of 2 radians at the centre. How large is the cross-section of the water?
{1/2} × 36 × (2 − sin 2)
sin 2 = 0.909… (calculator on **radians**)
= about 19.6 cm^2
:::

With the calculator on degrees, sin 2 would be 0.035, and the answer would be 35.4. Nobody warns you! Test your calculator before you start: sin(π ÷ 2) must be 1.

Now multiply by the speed of the water, and you know how much is flowing through. That's how you find out whether a stormwater drain's large enough.

## The world is a circle

The Earth has a radius of about 6371 km. One **minute** is {1/60} of a degree. What's the arc that belongs to it?

6371 × {1/60} × {π//180} = 1.853… km. That's a **nautical mile**! Sailors and pilots use it because then distances and angles on the map fit together directly: 1 degree further south is 60 nautical miles.

::: Straight down the map
? Cairns is at about 17° S and Melbourne at about 38° S, on nearly the same line of longitude. How far apart are they?
21° = {7π//60}
6371 × {7π//60} = 2335.1…
= about 2300 km
:::

## Wheels

A wheel that turns by θ rolls along by rθ. If it turns at ω radians per second, then its speed is **v = rω**.

::: Bike
? A wheel has a radius of 0.35 m and turns twice a second. How fast is the bike?
ω = 2 × 2π = 4π
0.35 × 4π = 4.39… m/s
= about 15.8 km/h
:::

Count how many times your valve goes round in 10 seconds, and you've got a speedometer.

## The graph of sin x

From now on the x-axis is labelled in π. y = sin x has a period of 2π, and y = sin(nx) has a period of {2π//n}.

!fn 0 2*pi -1 1 pi/2 1 sin(x) ~sin(2*x) | y = sin x and y = sin 2x (dashed) between 0 and 2π

Zoom in very close to zero, and sin x looks like the straight line y = x. In numbers: sin 0.1 is 0.09983. For small angles in radians, **sin θ is almost θ**. It only works in radians, and it's the reason why calculus is done in radians next year.

Try it with your hand: stretch out your arm. Your thumb's about 2 cm wide and about 60 cm away from your eye. So it covers an angle of 2 ÷ 60, about 0.033 radians, which is nearly 2°. The full moon needs only half a degree. Your thumb covers it easily!

## For parents and carers

The most common reason for lost marks in this topic isn't mathematics. It's a small D or R at the top of the calculator's display. Ask your child to show you how to switch it over. If they can explain in one sentence *when* to use which, they're ready for the exam.
