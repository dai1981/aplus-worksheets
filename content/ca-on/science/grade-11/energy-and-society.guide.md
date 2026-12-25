## Holding a heavy bag is no work

You carry a 15 kg bag down a long hall at Union Station. Your arm hurts. How much **work** did you do on the bag? In physics: none. Your force points up, the bag moves sideways.

**W = F Δd cos θ**

| Angle between force and motion | cos θ | Work |
| 0° (same way) | 1 | F × d |
| 60° | 0.5 | half |
| 90° | 0 | none |
| 180° (against) | −1 | negative: takes energy away |

::: Pulling a sleigh
? You pull with 80 N on a rope at 35° to the snow, over 50 m. Friction is 60 N. What work do you do, and what does friction do?
you: 80 × 50 × cos 35°, about 80 × 50 × 0.819
friction: 60 × 50 × (−1)
= About 3280 J and −3000 J. The 280 J left over become motion.
:::

## Two bank accounts

- **Kinetic:** E_k = ½mv². Double the speed, **four** times the energy.
- **Gravitational potential:** E_g = mgΔh. You choose where h = 0.

::: Crash as a fall
? A car hits a wall at 50 km/h (13.9 m/s). From what height would it have to fall to be as fast?
mgh = ½mv², the mass cancels
h = 13.9² ÷ (2 × 9.8) = 193 ÷ 19.6
= About 9.9 m, a three-storey building. At 100 km/h it’s 39 m: four times, not twice.
:::

## Money moves, nothing is lost

**Total energy stays the same.** Without friction: E_g + E_k at the top = E_g + E_k at the bottom.

::: Roller coaster
? A car starts from rest at 38 m and passes a second hill of 20 m. How fast is it there, without friction?
drop: 18 m
v² = 2 × 9.8 × 18 = 352.8
= About 18.8 m/s, or 68 km/h. The shape of the track doesn’t matter, and neither does the mass.
:::

With friction, a part ends as **thermal energy**. It isn’t gone; you just can’t use it well.

::: Find what friction took
? On a zip line, a 70 kg person drops 15 m and arrives at 12 m/s.
E_g lost: 70 × 9.8 × 15 = 10 290 J
E_k: ½ × 70 × 144 = 5040 J
10 290 − 5040
= 5250 J became heat. More than half!
:::

## Power: how fast

**P = E ÷ t**, 1 W = 1 J/s

::: CN Tower climb
? In the yearly stair climb, a 65 kg runner goes up 342 m in 15 minutes. What’s her power?
65 × 9.8 × 342 is about 218 000 J
15 × 60 = 900 s
218 000 ÷ 900
= About 242 W. It’s enough to run a TV. Muscles are only about 25% efficient, so her body spends nearly 1000 W, and she’s hot.
:::

## Efficiency: compare fairly

**efficiency = E_out ÷ E_in × 100%**

!graph 25 100 gas_car:25 gas_plant:55 electric_car:80 LED:40 furnace:95 | Typical efficiency in percent. For an LED, “useful” means light.

::: A chain is weaker than its links
? A gas plant (55%) makes electricity, the lines lose 7%, an electric car uses 80%. How efficient is the whole way? Compare with 25% for a gas car.
0.55 × 0.93 × 0.80
= About 41%. It’s better than the gas car, even with electricity from gas. With Ontario’s mostly nuclear and hydro power, there’s hardly any CO₂ either.
:::

And a **heat pump** gives 3 J of heat for 1 J of electricity. That isn’t 300% efficiency by magic. It *moves* heat from outside instead of making it.

## Heat has a price list

**Q = mcΔT** warms, **Q = mL** melts or boils.

| | c in J/(kg·°C) |
| water | 4180 |
| ice | 2100 |
| aluminum | 900 |
| iron | 450 |

::: Snow to tea
? How much energy do you need to turn 0.50 kg of snow at 0 °C into water at 90 °C? (L of melting: 3.33 × 10⁵ J/kg)
melt: 0.50 × 333 000 = 166 500 J
warm: 0.50 × 4180 × 90 = 188 100 J
= 354 600 J. Nearly half goes into melting alone, while the thermometer doesn’t move at all.
:::

::: Mix hot and cold
? 0.20 kg of iron at 200 °C goes into 0.50 kg of water at 15 °C. What’s the final temperature?
lost = gained: 0.20 × 450 × (200 − T) = 0.50 × 4180 × (T − 15)
90 × (200 − T) = 2090 × (T − 15)
2180 T = 49 350
= About 22.6 °C. Water hardly notices.
:::

This is why the Great Lakes keep Toronto’s shore cooler in May and warmer in November. Downtown even uses it: **Deep Lake Water Cooling** pipes water of about 4 °C from 83 m down in Lake Ontario to cool over 100 buildings. It saves about 90% of the electricity that air conditioners would need.

## Inside the nucleus

| Decay | What leaves | A | Z |
| **alpha** | ⁴₂He | −4 | −2 |
| **beta minus** | electron | 0 | +1 |
| **gamma** | energy | 0 | 0 |

::: Uranium-238 gives off an alpha
? What’s left? (U is Z = 92.)
A: 238 − 4; Z: 92 − 2
= ²³⁴₉₀Th, thorium-234
:::

**Half-life:** the time until half is left. After n half-lives: {1/2} multiplied n times.

::: Medicine on a clock
? Technetium-99m has a half-life of 6.0 h. A patient gets 800 MBq at 8 a.m. How much is there at 8 a.m. the next day?
24 ÷ 6.0 = 4 half-lives
800 → 400 → 200 → 100 → 50
= 50 MBq. It has to be delivered fast.
:::

**Fission** splits a large nucleus; **fusion** joins small ones. Both turn a little mass into much energy: **E = mc²**.

::: One gram
? How much energy is in 1.0 g of mass?
0.0010 × (3.00 × 10⁸)²
= 9.0 × 10¹³ J, or 25 million kWh. It would supply about 2800 Ontario homes for a year.
:::

## CANDU: a Canadian design

The **CANDU** reactor was developed at **Chalk River** on the Ottawa River.

| Feature | Why |
| **natural** uranium | no enrichment plant needed |
| **heavy water** slows the neutrons | it takes up few of them |
| refuelled **while running** | no long stops |

!flow fission heats heavy water ; it boils ordinary water ; steam turns a turbine ; a generator makes electricity | From nucleus to outlet.

The open question is the used fuel. It has to be kept away from people for hundreds of thousands of years. And there’s the history of the mines: at Elliot Lake and near the Serpent River First Nation, waste got into the water. A full comparison of energy sources includes the *beginning* and the *end*, not just the plant.

## For the course

In every energy problem, draw **two pictures: before and after**. Under each, list E_g, E_k and “heat”. Then write *total before = total after*. It works for ramps, pendulums, bungee jumps and arrows, and you never need the path in between. But if a question asks about **time**, energy won’t help; go back to kinematics or power.
