## Same trip, different numbers

You walk 3 km east to a friend, then 1 km back west to the store. How far did you go? Two right answers:

- **distance:** 4 km. A **scalar**, only a number.
- **displacement:** 2 km [E]. A **vector**, number *and* direction.

In Ontario physics, you write the direction in square brackets: 2.0 km [E], 15 m/s [down], 40 m [N 30° E].

::: Speed and velocity
? The walk took 50 minutes. Find the average speed and the average velocity.
50 min = 0.833 h
speed: 4 ÷ 0.833 is about 4.8 km/h
velocity: 2 ÷ 0.833 is about 2.4 km/h [E]
= 4.8 km/h; 2.4 km/h [E]. Go home again and your average velocity is zero!
:::

km/h ÷ 3.6 = m/s. So the 100 km/h on Highway 401 is 27.8 m/s: in one second, you pass more than two buses.

## Two graphs, two questions

| | **Slope** means | **Area** means |
| position–time (d–t) | velocity | nothing |
| velocity–time (v–t) | acceleration | displacement |

Before reading any graph, look at the **vertical axis**. A flat line on d–t means *standing still*. A flat line on v–t means *steady speed*. Mixing these two up is the number-one error in the unit.

!draw 360 170 ; > 40,140 40,12 K ; > 40,140 350,140 K ; - 40,140 120,40 G 4 ; - 120,40 240,40 G 4 ; - 240,40 320,140 G 4 ; ~ 120,40 120,140 S 2 ; ~ 240,40 240,140 S 2 ; t 72 14 "v (m/s)" 12 K ; t 26 45 "16" 13 K ; t 120 158 "8" 13 K ; t 240 158 "20" 13 K ; t 320 158 "28" 13 K ; t 40 158 "0" 13 K ; t 344 128 "t (s)" 12 K ; t 95 120 "64 m" 13 K ; t 180 95 "192 m" 13 K ; t 265 120 "64 m" 13 K | A streetcar between two stops on Spadina Avenue.

::: Read the streetcar
? Find the acceleration in the first 8 s, and the distance between the stops.
slope: 16 ÷ 8 = 2.0 m/s²
areas: {1/2} × 8 × 16 = 64; 12 × 16 = 192; 64 again
64 + 192 + 64
= 2.0 m/s² and 320 m
:::

## What does “acceleration” feel like?

Acceleration is change of velocity ÷ time. 3 m/s² means: every second, 3 m/s more.

::: Negative doesn’t mean slower
? A car goes west at 20 m/s and speeds up to 26 m/s in 3 s. East is positive. Find a.
v₁ = −20, v₂ = −26
(−26 − (−20)) ÷ 3 = −6 ÷ 3
= −2 m/s², so 2 m/s² [W]. It’s negative *and* the car gets faster. Speeding up means a and v have the **same** sign.
:::

## Five equations: pick by what’s missing

| Equation | Doesn’t need |
| v₂ = v₁ + aΔt | Δd |
| Δd = ½(v₁ + v₂)Δt | a |
| Δd = v₁Δt + ½aΔt² | v₂ |
| Δd = v₂Δt − ½aΔt² | v₁ |
| v₂² = v₁² + 2aΔd | Δt |

List the five letters, put in what you know (three of them), mark what you want. The one left over tells you the equation.

::: Moose on Highway 17
? You drive at 25 m/s. At t = 0 you see a moose 90 m ahead. You react after 0.8 s, then brake with 5.0 m/s². Do you stop in time?
reaction: 25 × 0.8 = 20 m
braking: v₂ = 0, so 0 = 25² − 2 × 5.0 × Δd
Δd = 625 ÷ 10 = 62.5 m
20 + 62.5
= 82.5 m. Yes, with 7.5 m to spare. At 30 m/s: 24 + 90 = 114 m. No.
:::

Look at the braking distance: it grows with the **square** of the speed. On ice (a about 1 m/s²) those 62.5 m become over 300 m.

## Free fall

Near the ground, everything falls with **9.8 m/s² [down]** if air doesn’t matter. Up is positive? Then a = −9.8 m/s², *the whole time*: going up, at the top, and coming down.

::: At the top
? You throw a ball straight up at 14.7 m/s. How long until the top, how high, and what’s the acceleration there?
0 = 14.7 − 9.8 × t, so t = 1.5 s
Δd = ½ × 14.7 × 1.5
= 1.5 s, about 11.0 m, and still 9.8 m/s² [down]. The *velocity* is zero for an instant; the acceleration isn’t.
:::

::: The CN Tower’s glass floor
? It’s 342 m up. How long would a wrench fall, without air? And how fast would it hit the ground?
t² = 2 × 342 ÷ 9.8, about 69.8; t is about 8.4 s
v = 9.8 × 8.4
= About 8.4 s and 82 m/s, nearly 300 km/h. (Air would slow it.) That’s why tools up there are tied on.
:::

## Two dimensions: split, add, join

A canoe crosses the Ottawa River. You paddle [N], the current pushes [E]. Neither knows about the other!

::: Canoe and current
? You paddle at 1.5 m/s [N]; the river flows 0.80 m/s [E] and is 300 m wide. How long does it take, where do you land, and what’s your real velocity?
time: only the northward part counts: 300 ÷ 1.5 = 200 s
drift: 0.80 × 200 = 160 m [E]
speed: √(1.5² + 0.80²) = √2.89 = 1.7 m/s
angle: tan θ = 0.80 ÷ 1.5, so θ is about 28°
= 200 s, 160 m downstream, 1.7 m/s [N 28° E]
:::

[N 28° E] means: *look north, turn 28° towards the east.*

::: Add two walks
? 5.0 km [E], then 4.0 km [N 30° E]. How far, and in what direction?
second walk: 4.0 × sin 30° = 2.0 [E]; 4.0 × cos 30° is about 3.46 [N]
sum: 7.0 [E] and 3.46 [N]
√(49 + 12.0) is about 7.8; tan θ = 3.46 ÷ 7.0
= About 7.8 km [E 26° N]
:::

## Projectiles

Same idea: **horizontal** steady, **vertical** free fall, and the same time for both.

::: Off the dock
? You run off a dock 3.0 m high at Lake Muskoka at 4.0 m/s, horizontally. Where do you hit the water?
vertical: 3.0 = ½ × 9.8 × t²; t is about 0.78 s
horizontal: 4.0 × 0.78
= About 3.1 m out. If you just step off, you hit the water at the *same time*. (Check the depth first, always.)
:::

## Technology to talk about

Average-speed cameras measure the time between two points. If you cover 5 km in 2.5 minutes, you averaged 120 km/h, whatever you did in front of the camera. In sport, GPS vests send coaches v–t graphs of every player. Who should be allowed to see such data?

## For the course

**GRASS**: *Given, Required, Analysis, Solution, Statement.* It’s how SPH3U solutions are marked. In *Given*, write the positive direction and give every number a sign. If your final answer has the wrong sign, that’s nearly always where it started.
