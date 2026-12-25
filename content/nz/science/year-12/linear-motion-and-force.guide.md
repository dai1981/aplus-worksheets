## The runway at Queenstown

It is less than 2 km long, and at both ends the land drops away or a road begins. An Airbus A320 touches down at 68 m/s. How hard must it brake? Pilots do not guess; there is a formula. By the end of this page you can work it out.

## Which quantities do I know?

| | Meaning |
| u (or vᵢ) | speed at the start |
| v (or v_f) | speed at the end |
| a | acceleration |
| s (or d) | displacement |
| t | time |

The NCEA formula sheet writes v_f = vᵢ + at. Same thing, other letters.

| Missing | Take |
| s | v = u + at |
| v | s = ut + ½at² |
| t | v² = u² + 2as |
| a | s = ½(u + v)t |

**Three known, one wanted.** The fifth quantity, which nobody asks about, tells you which formula. (Only for *constant* acceleration.)

::: Queenstown
? u = 68 m/s, v = 0, s = 1400 m (with reserve). Find a.
t is not mentioned: v² = u² + 2as
0 = 68² + 2 × a × 1400
a = −4624 ÷ 2800
= About −1.7 m/s². Quite gentle! On a wet day, when touch-down is late, the reserve melts away quickly
:::

## Where do the formulas come from?

Look at a velocity–time graph. The line climbs from u to v.

- **Gradient** = a = {v − u // t}. Turn it round: v = u + at.
- **Area** = s: a rectangle ut plus a triangle ½ × t × (v − u). As v − u = at, this is ½at². So s = ut + ½at².
- From the first t = (v − u) ÷ a, put into s = ½(u + v)t: 2as = (v + u)(v − u) = v² − u².

Three lines, and you no longer need to believe them. You *know* them.

## Up and down

Take **one** direction as positive and stick to it. Up +, so g = −9.8.

::: A line-out ball
? Thrown straight up at 12 m/s. How high, and how long until it is back at the same height?
At the top v = 0, so v² = u² + 2as gives s: 144 ÷ 19.6 is about 7.3 m
v = u + at gives t: 12 ÷ 9.8 is about 1.22 s, there and back twice that
= 7.3 m; about 2.4 s
:::

At the top v = 0, but **a is still −9.8**. If it were zero, the ball would stay up there.

## Forces: draw first, then count

1. Draw *only* the object.
2. All forces *on* it, as arrows.
3. Split slanting ones into parts.
4. F_net = ma, for each direction.

!draw 460 220 ; p H 40,190 400,190 400,60 ; - 40,190 400,190 K 3 ; - 40,190 400,60 K 3 ; r 196 96 50 34 O+K ; > 222,112 222,196 R "" ; > 222,112 204,54 B "" ; > 246,102 308,80 G "" ; t 252 176 "mg" 15 R ; t 176 60 "support" 14 B ; t 292 66 "friction" 14 G ; t 88 184 "θ" 16 | A crate on a loading ramp. Down the slope acts mg sin θ, into the slope mg cos θ.

::: On the ramp
? 20 kg, slope 20°, friction 40 N, up the slope. Does it slide?
Down the slope: 20 × 9.8 × sin 20°, about 67 N
67 − 40 = 27 N
27 ÷ 20 = 1.35
= Yes, with about 1.4 m/s²
:::

## Momentum

p = mv, a **vector**. If no force acts from outside, the total stays the same.

::: Shunting at Ōtāhuhu
? A 40 t wagon at 3.0 m/s rolls into a standing 20 t wagon and couples.
Before: 40 000 × 3.0 = 120 000
After: 60 000 × v
v = 2.0
= 2.0 m/s
Energy before: ½ × 40 000 × 9.0 = 180 000 J. After: ½ × 60 000 × 4.0 = 120 000 J
:::

60 000 J have become heat, noise, dented buffers. **Momentum is kept in every collision, kinetic energy only in elastic ones.** This is asked nearly every year.

**Impulse** F × Δt = Δp. In netball you "give" with your hands: longer time, smaller force. On a trampoline the same.

::: Bounce back
? 0.40 kg, comes at 25 m/s, goes back at 15 m/s, contact 0.020 s.
Δv = 15 − (−25) = 40 (not 10!)
0.40 × 40 ÷ 0.020
= 800 N
:::

## Work and energy

- W = Fd (only the part *along* the way)
- E_K = ½mv², E_P = mgh, spring: ½kx²
- P = W ÷ t = Fv

::: Flying fox
? 55 kg, start at rest, 18 m lower at the end. Speed without friction? In fact it was 15 m/s.
v² = 2 × 9.8 × 18 → v is about 18.8 m/s
Energy lost: 55 × 9.8 × 18 = 9702 J; ½ × 55 × 225, about 6188 J
9702 − 6188 = 3514
= About 3500 J went into heat of pulley and air
:::

**Motion or energy?** If time matters, use the equations. If only height and speed matter, take energy: it does not care how the way was bent.

## Exam traps

- mixed signs
- mass and weight
- forces and *components of the same force* both counted
- "Constant speed, so constant velocity." Not in a curve.

## For families

Drop a ruler between somebody's fingers and note where it is caught. t = √(2s ÷ g). 20 cm → 0.20 s. Now the same person while answering a message. Then multiply by 27.8 m/s: that is how far a car at 100 km/h goes in that time.
