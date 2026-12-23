## Two eggs, one height

Drop an egg from 1 m onto a tile: broken. Drop another one from the same height onto a thick pillow: whole. Both hit with the same speed, 4.4 m/s. Both end at 0. Their change of momentum is exactly the same. So what saved the second egg? **Time.** On the tile it stopped in about 1 ms, on the pillow in about 50 ms.

## The key equation

F × Δt = m × Δv, or **F = mΔv ÷ Δt**

The left side is called *impulse*. In a crash mΔv is given: you were moving, now you stop. The designer cannot change that. But if Δt gets longer, F gets smaller.

!draw 360 200 ; - 34,14 34,150 K 2.5 ; - 34,150 346,150 K 2.5 ; f #f3b9b4 "M46 150L58 26L70 150Z" ; c R 3.5 "M46 150L58 26L70 150" ; f #9ccbe8 "M96 150Q180 118 214 120T334 150Z" ; c B 3.5 "M96 150Q180 118 214 120T334 150" ; t 20 24 "F" 15 ; t 340 170 "t" 15 ; t 158 46 "hard: short, large force" 13 R ; t 226 100 "soft: long, small force" 13 B ; t 190 190 "both areas are equal: the same impulse" 14 | The area under the curve is the change of momentum.

::: The two eggs
? m = 0.060 kg, v = 4.4 m/s. Find the average force for 0.001 s and 0.050 s. An egg stands about 25 N.
0.060 × 4.4 = 0.264. ÷ 0.001 = 264. ÷ 0.050 = 5.28
= 264 N (broken) and about 5 N (safe)
:::

## Stopping distance is just as good

Longer time means longer path, and a path is easier to design. While braking evenly the average speed is v ÷ 2, so Δt = 2d ÷ v.

::: Belt or dashboard
? A 70 kg person at 15 m/s (34 mph). With the belt she stops over 0.50 m (belt + crumple zone). Without the belt she hits the dashboard and stops within 0.03 m. Compare the forces. (F = mv² ÷ 2d)
70 × 225 ÷ 1.0 = 15,750. 70 × 225 ÷ 0.06 = 262,500
= About 16,000 N and 260,000 N: 17 times as much
:::

## Every safety device is a time machine

| Device | How it makes Δt longer | A second trick |
| crumple zone | metal folds | the cabin stays stiff |
| airbag | collapses with holes | spreads the force over a large area |
| seat belt | stretches a little | holds strong bones, not the belly |
| helmet | foam is crushed | spreads the force |
| climbing rope | stretches by a third | |
| bending your knees | longer path | muscles do the braking |

**The second trick:** pressure = force ÷ area. The same force on 10 times the area hurts far less.

::: Why throw the helmet away?
? After a crash a bicycle helmet must be replaced, even if it looks fine. Why?
= The foam has been crushed. It cannot be crushed a second time, so Δt would be short.
:::

## Bouncing is worse than stopping

::: Compare Δv
? A 0.40 kg ball hits a wall at 10 m/s. (a) It sticks. (b) It bounces back at 8 m/s. Find the change of momentum.
(a) 0.40 × 10 = 4. (b) from +10 to −8 is a change of 18: 0.40 × 18 = 7.2
= 4 and 7.2 kg·m/s. Mats and airbags therefore must not act like a trampoline.
:::

## The design cycle for an egg protector

**Problem:** An egg falls from 5 m and must survive. **Constraints:** at most 60 g of material, 15 × 15 × 15 cm, 5 dollars, 40 minutes.

::: Set the goal in numbers
? How fast is it at the bottom? How long must the stop at least take, if the force must stay under 25 N (egg 0.060 kg)?
v = √(2 × 9.8 × 5) ≈ 9.9. Δt = 0.060 × 9.9 ÷ 25 ≈ 0.024
= 9.9 m/s, at least 0.024 s. That is a path of 9.9 ÷ 2 × 0.024 ≈ 0.12 m.
:::

Now you know something important: with 15 cm in total and 12 cm of path needed, there is almost no space. So a second idea is needed: **reduce the speed** before impact (parachute).

| Design | Mass (g) | Speed at impact (m/s) | Stopping time (s) | Survived |
| A: bubble wrap | 35 | 9.6 | 0.018 | 1 of 5 |
| B: straw frame | 28 | 9.5 | 0.022 | 2 of 5 |
| C: parachute + wrap | 48 | 4.1 | 0.016 | 5 of 5 |

::: Evaluate
? Calculate the force for each (0.060 kg egg). Does it match the results?
A: 0.060 × 9.6 ÷ 0.018 = 32. B: 0.060 × 9.5 ÷ 0.022 ≈ 25.9. C: 0.060 × 4.1 ÷ 0.016 ≈ 15.4
= 32 N, 26 N, 15 N. Yes: the smaller the force, the more eggs survived. C was best although its stopping time is the shortest.
:::

::: Refine
? B is just at the limit. Suggest one change, predict its effect with the equation, and name a trade-off.
= Example: longer legs at the bottom, so the path grows from 10 to 13 cm. Δt grows by about 30%, F falls to about 20 N. But it needs more space and gets heavier.
:::

**Test fairly:** the same height, the same egg size, at least 5 drops. One success proves little.

## Trade-offs in real cars

A front that is too soft folds up all the way to the cabin. One that is too stiff does not lengthen the time. That is why engineers use *different* steels: soft in front, then stiffer, and the cabin the hardest of all. Before 1960 cars were stiff everywhere. They looked better after a crash, and the people inside looked worse.

::: Judge an argument
? "My grandfather's truck is solid steel. In a crash it hardly gets a dent. So it is safer." Answer him.
= If the truck does not give way, it stops in a very short time (or bounces), and so does the driver. The missing dent means a larger force on the people.
:::

## Remember

- The device does **not** reduce the change of momentum. It reduces the force.
- Three knobs: longer time, larger area, less speed beforehand.
- Small forces for a long time can also be used the other way: a golfer follows through to give the ball *more* momentum.
