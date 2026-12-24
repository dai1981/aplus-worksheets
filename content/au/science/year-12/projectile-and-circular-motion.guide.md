## Two kicks, one landing

A footballer at the MCG kicks a ball flat, and at the same instant somebody drops a ball from the same height. Which one lands first? Both together. Our feeling protests, because the kicked ball "has further to go". The whole first half of this topic lives on that one fact: *down* knows nothing of *along*.

## Projectiles: a table before every calculation

| | Horizontal | Vertical |
| Acceleration | 0 | 9.8 m/s² downwards |
| Velocity | u cos θ, constant | u sin θ − 9.8t |
| Displacement | (u cos θ) t | (u sin θ) t − 4.9t² |

**The time t is the only thing the two columns share.** So most problems run like this: find t from one column, carry it over to the other.

!draw 360 196 ; - 20,170 344,170 K 3 ; c B 4 "M30 170Q180 -96 330 170" ; > 30,170 70,99 R ; > 30,170 70,170 G ; t 52 88 "u" 15 R ; t 98 162 "u cos θ" 13 G ; > 180,37 226,37 G ; > 180,37 180,84 K ; t 240 26 "only sideways" 13 G ; t 202 86 "g" 15 ; > 300,117 340,117 G ; > 300,117 300,160 K ; t 274 152 "faster" 13 ; t 180 190 "same height: the two halves mirror each other" 13 | At the top the *vertical* velocity is zero, but not the acceleration, and not the velocity as a whole.

::: Kick over the mark
? A drop punt leaves the boot at 24 m/s and 40°, 0.9 m above the grass. The player on the mark, 15 m away, reaches up to 2.8 m. Does the ball clear his hands?
Horizontal: 24 cos 40° = 18.4 m/s → t = 15 ÷ 18.4 = about 0.815 s
Vertical: 24 sin 40° = 15.4 m/s → 15.4 × 0.815 − 4.9 × 0.815² = 12.55 − 3.25 = 9.3 m
9.3 + 0.9
= About 10.2 m high: easily. Notice that the question never asked for the range
:::

::: Landing lower than the start
? A stone is thrown at 12 m/s and 30° upwards from a 35 m cliff at the Great Ocean Road. How long is it in the air? Impact speed?
Down positive: 35 = −6.0t + 4.9t² → t = (6.0 + √(36 + 686)) ÷ 9.8 = about 3.35 s
v² = 12² + 2 × 9.8 × 35 = 830
= 3.35 s; about 28.8 m/s. *The speed came from energy, in one line, without any components*
:::

> Level ground only: **R = u² sin 2θ ÷ g**. 30° and 60° give the same range. Never use it from a cliff.

**With air resistance** the path is lower, shorter and *steeper at the end*. In a cricket ball at 40 m/s the drag is about as large as half its weight. Best angle for a long throw in practice: well under 45°, also because arms can push harder at a flat angle.

A **returning boomerang** isn't a projectile in this sense. Its two wings produce lift, and because the upper one moves faster through the air, the plane of rotation tips and the path curves. In a windless hall it still comes back: it does not need wind.

## Circles: constant speed, and yet accelerated

> **a = v²/r = 4π²r/T²**, always to the centre. **F_net = mv²/r**

*"Centripetal force" is not a further force in the diagram.* It's the name for the **sum** of the real ones. First draw the forces, then ask: what is left over towards the centre?

| Situation | What supplies the force? |
| car in a flat bend | friction |
| ball on a string | horizontal part of the tension |
| train in a bend, velodrome | horizontal part of the normal force |
| Moon | gravity |
| electron in a magnetic field | qvB |

::: Wet or dry
? A road bend has r = 60 m. Coefficient of friction: 0.80 dry, 0.40 wet. Maximum speed in each case? Does the mass matter?
μmg = mv²/r → v = √(μgr)
√(0.80 × 9.8 × 60) = 21.7; √(0.40 × 9.8 × 60) = 15.3
= 78 km/h and 55 km/h; mass cancels. Half the grip, 30% less speed
:::

::: Anna Meares Velodrome, Brisbane
? The bends are banked at up to 42° with r of about 25 m. At what speed does a rider need no sideways friction?
Vertical: N cos θ = mg. Horizontal: N sin θ = mv²/r. Divide: **tan θ = v²/(rg)**
v = √(25 × 9.8 × tan 42°) = √220.6
= 14.9 m/s, about 53 km/h. Slower riders need the grip of their tyres to avoid sliding down
:::

### Vertical circles

Top: N + mg = mv²/r. Bottom: N − mg = mv²/r. (N: force on the person from the seat.)

::: The loop
? A roller-coaster loop has r = 8.0 m at the top. Minimum speed so that nobody hangs in the belt? How many g at the bottom, at 18 m/s and r = 15 m?
N = 0: v = √(gr) = √78.4 = 8.9 m/s
N/mg = 1 + 18² ÷ (15 × 9.8) = 1 + 2.2
= 8.9 m/s; 3.2 g. Real loops are drop-shaped: tight at the top, wide below. Now you know why
:::

## What about "centrifugal force"?

In the car you're "pressed" against the door. Seen from the road: you're trying to go straight on, and the door pushes you *inwards*. If the door opened, you'd fly off along the **tangent**, not outwards along the radius.

## Marker's notes

- Diameter used for the radius.
- 30 rpm put in as 30 Hz.
- "At the top of its path the acceleration is zero."
- v = u cos θ taken as impact speed. That's one component; Pythagoras is missing.
- Calculator in radians. Test: does sin 30 give 0.5?
- "Constant speed, so no force."

## Investigation: a tap and a camera

Point a garden hose at a fixed angle and let the jet draw the parabola for you. Photograph it from the side in front of a wall with a grid of chalk. Read off 8 points and plot y/x against x: for a true parabola this gives a **straight line** with the gradient −g/(2u² cos² θ) and the intercept tan θ. Calculate u and compare with "flow rate ÷ cross-section of the nozzle".
