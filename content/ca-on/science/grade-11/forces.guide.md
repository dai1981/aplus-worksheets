## Does a moving thing need a push?

Slide a curling stone. It keeps going, long after your hand has let go. What force pushes it forward down the sheet?

None. If you said “the force of the throw”, you’re in good company: Aristotle thought so, and most people do. **Motion needs no force. A *change* of motion does.** That’s Newton’s first law, and once you really believe it, the rest of the unit falls into place.

## Free-body diagrams: the ten-second habit

One dot or box. Only the forces **on** it, each with a name for who does it.

| Force | Symbol | Direction |
| gravity | F_g | down, always |
| normal | F_N | at 90° out of the surface |
| tension | F_T | along the rope, away from the object |
| friction | F_f | along the surface, against the sliding |
| applied | F_a | as given |

!draw 360 160 ; r 0 124 360 36 #e6ecef ; r 140 80 80 44 #f3c17a+K 4 ; > 180,80 180,18 B ; > 180,102 180,154 R ; > 220,102 300,102 G ; > 140,112 86,112 O ; t 214 26 "normal" 14 B ; t 216 150 "gravity" 14 R ; t 306 92 "applied 50 N" 13 G ; t 66 102 "friction 30 N" 13 O | A 10 kg toboggan is pulled along flat snow.

::: The toboggan
? Find the net force and the acceleration.
up and down: F_N and F_g cancel
along: 50 − 30 = 20 N forward
a = 20 ÷ 10
= 20 N [forward], 2.0 m/s² [forward]
:::

Don’t draw “ma” as a force. And don’t draw a “force of motion”.

## Second law: F_net = m × a

It’s the **net** force. One newton is about the weight of an apple.

::: Two dogs, one sled
? A 60 kg sled is pulled by two dogs with 75 N each, against 30 N of friction. How fast is it after 4.0 s from rest?
F_net = 150 − 30 = 120 N
a = 120 ÷ 60 = 2.0 m/s²
v = 2.0 × 4.0
= 8.0 m/s, nearly 29 km/h
:::

If things **move at steady velocity**, F_net is zero. A car at 100 km/h on cruise control: the engine’s push equals drag plus friction. No more, no less.

## Third law: the pair test

“Force of A on B = force of B on A, in the opposite direction.” To find the partner, **swap the names** and keep the kind of force.

::: Are these a pair?
? A book lies on a desk. Is the normal force the partner of gravity?
gravity: *Earth* pulls the *book*. Partner: the *book* pulls *Earth*.
normal: the *desk* pushes the *book*. Partner: the *book* pushes the *desk*.
= No! Both act on the same book, so they can’t be a pair. They’re equal only because the book is at rest.
:::

::: Hockey check
? A 100 kg player hits an 80 kg player with 1200 N. What force does he feel, and what are the accelerations?
force: also 1200 N
1200 ÷ 100 = 12 m/s²; 1200 ÷ 80 = 15 m/s²
= Same force, different acceleration, because of the mass
:::

## Mass isn’t weight

- **mass:** how much stuff, in kg, the same everywhere
- **weight:** the pull on it, in N: F_g = m × g

| Place | g in N/kg | A 60 kg student |
| Earth | 9.8 | 588 N |
| Mars | 3.7 | 222 N |
| Moon | 1.6 | 96 N |

On the space station, g is still about 8.7! Astronauts float because they and the station **fall together**. On *Artemis II* in 2026, Jeremy Hansen, who grew up on a farm near Ailsa Craig, Ontario, became the first Canadian to fly around the Moon.

::: Elevator scale
? You stand on a scale in an elevator (60 kg). It starts upwards with 1.5 m/s². What does the scale show?
The scale shows F_N.
F_N − 588 = 60 × 1.5 = 90
= 678 N, about 69 kg on the display. Going up at *steady* speed: 588 N again.
:::

## Friction: two kinds

| | **Static** | **Kinetic** |
| when | not sliding (yet) | sliding |
| size | only as much as needed, up to μ_s F_N | μ_k F_N |

| Surfaces | μ_s | μ_k |
| rubber on dry road | 0.9 | 0.7 |
| rubber on wet road | 0.6 | 0.4 |
| rubber on ice | 0.1 | 0.05 |

::: The heavy dresser
? A 50 kg dresser, μ_s = 0.45, μ_k = 0.30. You push with 180 N. What happens? And with 230 N?
F_N = 50 × 9.8 = 490 N
maximum static: 0.45 × 490 is about 221 N
180 N: static friction is just 180 N. Nothing moves.
230 N: it starts. Then kinetic: 0.30 × 490 = 147 N
(230 − 147) ÷ 50
= At rest; then 1.66 m/s². That’s why furniture *jerks* when it finally goes.
:::

A rolling tire grips with **static** friction, a locked one slides with **kinetic**. ABS lets go and brakes again many times a second, so the tire keeps rolling and you can still steer.

::: Does a heavier car stop sooner?
? Compare 1000 kg and 2000 kg, both sliding with μ = 0.4.
friction doubles, but so does the mass
a = μ × g = 0.4 × 9.8 = 3.92 m/s² for both
= The same. The mass cancels out. Winter tires help because they change **μ**, not the weight.
:::

## Connected things

::: Two railcars
? A small engine pulls car A (400 kg) and, behind it, car B (200 kg) with 900 N, no friction. What’s the pull in the coupling between A and B?
together: 900 ÷ 600 = 1.5 m/s²
B alone: 200 × 1.5
= 300 N. First the whole train for a, then **one part** for the force inside.
:::

## Built to be gentle

F = m × Δv ÷ Δt. The change in speed in a crash is fixed. What an engineer can change is the **time**.

::: Belt or dashboard?
? A 60 kg person goes from 14 m/s to 0. With a belt it takes 0.10 s, without it 0.010 s on the dashboard.
60 × 14 = 840
840 ÷ 0.10 = 8400 N; 840 ÷ 0.010 = 84 000 N
= Ten times less with the belt
:::

Crumple zones, airbags, helmets, and bent knees after a jump: all of them buy time.

Ontario was among the first places in North America to make seat belts law, on January 1, 1976. Deaths in cars dropped at once. People argued about freedom then, too. How would you have voted?

## For the course

When a problem looks hard, there’s only one recipe: **diagram → choose + direction → F_net in x → F_net in y → solve.** Do the vertical one even if it seems useless: it gives you F_N, and without it there’s no friction. And on a slope or with a tilted rope, F_N is *not* mg.
