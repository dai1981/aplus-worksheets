## A new language for old sentences

If you know Chapters 2 to 5, you know most of this one. Only the words change.

| Straight | Round | Link |
| x, v, a | θ, ω, α | v = ωr, a = αr |
| mass m | moment of inertia I | I = Σmr² |
| F = ma | τ = Iα | τ = r F sin θ |
| p = mv | L = Iω | L = r p sin θ |
| ½mv² | ½Iω² | both in joules |

The big difference: m is fixed, I *depends on the axis*.

## Centre of mass

It moves as if all the mass and all outside forces sat there. A diwali rocket bursts at the highest point: a hundred sparks, but their common centre of mass goes on along the *old parabola*, until the first spark touches the ground.

::: The person in the boat
? Aniket (60 kg) walks from one end of a 4 m long boat (140 kg) to the other. There is no friction in the water. How far does the boat move?
The centre of mass stays where it is.
60 × (4 − x) = 140 × x
240 = 200x
= 1.2 m, in the opposite direction. He himself has moved only 2.8 m over the ground.
:::

For two particles: closer to the heavier. For a triangle: at the centroid. For a ring: where there is nothing.

## Torque and balance

Equilibrium needs *two* conditions: ΣF = 0 *and* Στ = 0. Choose the pivot cleverly: put it where an unknown force acts, and that force disappears from the equation.

::: The shelf and its rope
? A uniform beam, 40 N and 2 m long, is hinged to the wall. At its end hangs a bag of 30 N. A rope from the end pulls upwards at 30° to the beam. Find the tension.
Pivot at the hinge.
Down: 40 × 1 + 30 × 2 = 100 N m
Up: T × sin 30° × 2 = T
= 100 N. The force in the hinge we have not needed at all.
:::

## Moment of inertia: values, not derivations

Honest note on the syllabus: CBSE wants the *values* of I for simple bodies, **not their derivation**. The theorems of parallel and perpendicular axes are no longer a separate topic in the list. The values:

| Body, axis through centre | I | Rolling: rotational share |
| ring | MR² | 1/2 |
| disc, solid cylinder | ½MR² | 1/3 |
| solid sphere | ⅖MR² | 2/7 |
| rod (across) | ML²/12 | does not roll |

The farther out the mass, the larger the number. **Radius of gyration** k: put all mass at this distance and I stays the same, I = Mk².

## Spinning without a motor

L = Iω stays constant if no outside torque acts. This is shown by the dancer who draws in her arms, the diver, and the cat.

::: The kathak dancer
? With arms spread she has I = 4 kg m² and turns once in 2 s. She draws the arms in: I = 2.5 kg m². How fast does she turn? What happens to the kinetic energy?
4 × 0.5 = 2.5 × f, so f = 0.8 turns per second
ω is 1.6 times as large, I is 0.625 times
0.625 × 1.6² = 1.6
= 0.8 turns a second; the energy is 1.6 times as large. Where from? Her *muscles* did work by pulling the arms in.
:::

Kepler’s second law is the same statement: the pull of the Sun has no lever arm, so L remains.

## Rolling

Condition: v = ωR. The lowest point is *at rest* for an instant, the top moves at 2v. So the friction is static and does no work, and energy can be used.

::: The race down the ramp
? A ring, a disc and a solid sphere start together from h = 0.7 m. Who wins? With what speed does the sphere arrive? (g = 10)
v² = 2gh ÷ (1 + k²/R²)
Sphere: 14 ÷ 1.4 = 10
Disc: 14 ÷ 1.5 is about 9.3
Ring: 14 ÷ 2 = 7
= The sphere, at about 3.2 m/s, then the disc, then the ring. *Neither mass nor radius matter*, only the shape. A marble beats a bowling ball never, and loses never.
:::

A raw egg and a boiled one: the boiled one rolls and spins faster, since in the raw one the liquid does not keep up.

## Two derivations you need

1. τ = dL/dt: differentiate **L** = **r** × **p**. The first term **v** × **p** is zero.
2. L = Iω: sum up m r² ω over all particles.

This unit (V) shares 17 marks with work and gravitation.

**Write it yourself:** the principle of moments with a metre rule on a thread, from the CBSE list: find the mass of a stone without a balance, using a known 50 g mass. Do it with *three* different distances. Then roll a full and an empty tin of the same size down a tray. Predict first, and write down why.
