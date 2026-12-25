## One tool for ramps, elevators and roller coasters

Grade 12 dynamics looks like many separate topics. It’s one: **F_net = ma, written twice**, once for each axis. The only art is in choosing the axes well.

- on level ground: x along, y up
- on a slope: x **along the slope**, y out of it
- in a circle: x **towards the centre**

## Slopes

!draw 360 180 ; p #e6ecef+K 30,160 330,160 330,50 ; p #f3c17a+K 155,114 201,97 191,69 145,86 ; o 173 91 4 K ; > 173,91 173,166 R ; > 173,91 148,23 B ; > 173,91 236,68 O ; t 196 154 "mg" 14 R ; t 118 34 "normal" 13 B ; t 250 58 "friction" 13 O ; t 76 153 "θ" 14 K | A box at rest on a ramp of angle θ.

- along the slope: **mg sin θ**
- into the slope: **mg cos θ**, so F_N = mg cos θ

Forgot which is which? Test with θ = 0: nothing pulls along (sin 0 = 0). ✓

::: Toboggan at Christie Pits
? 45 kg, 18°, μ_k = 0.10. Find the acceleration.
along: 45 × 9.8 × sin 18° is about 136 N
F_N: 45 × 9.8 × cos 18° is about 419 N; friction about 42 N
(136 − 42) ÷ 45
= About 2.1 m/s². The mass cancels in the end, so a full toboggan is no faster (without air).
:::

::: When does it begin to slide?
? μ_s = 0.40. How steep may the ramp get?
mg sin θ = μ_s mg cos θ
tan θ = 0.40
= About 22°. That’s an elegant way to *measure* μ with a board and a protractor.
:::

## Rope problems

Same rope, same tension; same speed, same a. **System first, then one part.**

::: Over the edge
? A 3.0 kg block on a table (μ_k = 0.20) is tied over a pulley to a hanging 2.0 kg. Find a and the tension.
pull: 2.0 × 9.8 = 19.6 N; friction: 0.20 × 3.0 × 9.8 = 5.88 N
a = (19.6 − 5.88) ÷ 5.0 is about 2.74 m/s²
hanging block: 19.6 − F_T = 2.0 × 2.74
= 2.74 m/s², and about 14.1 N. It must be *less* than 19.6 N, or the block wouldn’t fall.
:::

::: A sled with a tilted rope
? A 30 kg sled is pulled with 100 N at 30° upwards, μ_k = 0.15. Find a.
up: F_N = 30 × 9.8 − 100 × sin 30° = 294 − 50 = 244 N
friction: 0.15 × 244 = 36.6 N
along: 100 × cos 30° is about 86.6 N
(86.6 − 36.6) ÷ 30
= About 1.67 m/s². F_N isn’t mg! That’s the trap.
:::

## Projectiles with an angle

Split v first: v cos θ stays, v sin θ falls under gravity.

::: Jays home run
? A ball leaves the bat 1.0 m above ground at 42 m/s and 30°. Does it clear a 3.0 m fence 120 m away? (No air.)
v_x = 42 × cos 30° is about 36.4; v_y = 21.0
time to the fence: 120 ÷ 36.4 is about 3.30 s
height: 1.0 + 21.0 × 3.30 − 4.9 × 3.30², about 1.0 + 69.3 − 53.4
= About 17 m up: gone. With real air it would lose a third of its distance or so.
:::

On level ground, 30° and 60° give the same range, and 45° the longest. If you start **higher** than you land, as a shot-putter does, the best angle is a bit less than 45°.

## Circles: always falling inwards

At steady speed in a circle, the *direction* changes, so there’s an acceleration, towards the centre:

**a_c = v² ÷ r = 4π²r ÷ T²**

**Centripetal isn’t a new force.** It’s a job, and something has to do it.

| What’s moving | Who does the job |
| car on a flat curve | static friction |
| satellite | gravity |
| ball on a string | tension |
| clothes in a dryer drum | normal force |

::: An off-ramp in the rain
? A ramp has r = 50 m. How fast can you go with μ_s = 0.80 (dry) and 0.30 (wet with worn tires)?
μ_s mg = mv² ÷ r, so v² = μ_s × g × r
dry: 0.80 × 9.8 × 50 = 392; v is about 19.8 m/s
wet: 0.30 × 9.8 × 50 = 147; about 12.1 m/s
= About 71 and 44 km/h. A truck gets no extra: the mass cancels.
:::

::: Banked, no friction needed
? At which speed does a curve with r = 80 m, banked at 12°, need no friction at all?
tan θ = v² ÷ (r × g)
v² = 80 × 9.8 × tan 12°, about 784 × 0.2126, about 167
= About 12.9 m/s, or 46 km/h
:::

## Loops: top and bottom aren’t the same

| | Towards the centre |
| **bottom** | F_N − mg = mv² ÷ r, you feel **heavy** |
| **top**, upside down inside | F_N + mg = mv² ÷ r, you feel light |

::: The slowest safe loop
? A loop has r = 9.0 m. How fast must the car be at the top so as not to need its safety wheels?
just enough: F_N = 0, so mg = mv² ÷ r
v² = 9.0 × 9.8 = 88.2
= About 9.4 m/s
:::

That’s also why real loops at Canada’s Wonderland aren’t circles but teardrops: a small r at the top, where the car is slow, and a large r at the bottom, where it’s fast. Otherwise you’d be crushed below.

## Frames of reference, and forces that aren’t there

You brake, and your coffee flies forward. From the sidewalk: no force acted on the cup, it just kept going. From inside the *accelerating* car it looks as if something pushed. We call that a **fictitious force**. “Centrifugal force” is another one.

::: On the subway
? A strap in a TTC train hangs 8.0° from the vertical while it speeds up. What’s the acceleration?
tan θ = a ÷ g
9.8 × tan 8.0°
= About 1.4 m/s². You’ve got an accelerometer in every strap.
:::

The largest of them all is turning Earth. In its rotating frame, winds seem to bend to the right in our hemisphere: the **Coriolis** effect. Pilots flying from Toronto to Moosonee allow for wind that comes from it. Your bathtub doesn’t notice.

An **ultracentrifuge** does this on purpose: at 60 000 turns a minute, proteins feel hundreds of thousands of times g and sort themselves by mass.

::: How many g?
? r = 0.080 m, 60 000 turns a minute.
f = 1000 per s
a = 4π² × 0.080 × 1000² is about 3.16 × 10⁶ m/s²
÷ 9.8
= About 320 000 g
:::

## For the course

Before any numbers, write next to your diagram: *“+x is …, +y is …”*. In circular motion, +x is **always** towards the centre, even if that means down. And at the end, let the mass go to zero or the angle to 90° in your head: does the formula still make sense? That test catches more mistakes than doing it twice.
