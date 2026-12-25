## Thermodynamics says “yes”, kinetics says “when”

A diamond should turn into graphite. Your grandmother’s ring will not, at least not for a few billion years. Whether a reaction *can* run and how *fast* it runs are two separate matters. This unit (7 marks) deals only with the second.

## Rate

For 2N₂O₅ → 4NO₂ + O₂:

> rate = −½ Δ[N₂O₅]/Δt = ¼ Δ[NO₂]/Δt = Δ[O₂]/Δt

The minus sign makes a loss positive; the fractions make all three agree.

::: One speed, three numbers
? NO₂ forms at 0.0072 M/s. At what speed does N₂O₅ vanish and O₂ appear?
0.0072 ÷ 2 = 0.0036
0.0072 ÷ 4 = 0.0018
= 0.0036 and 0.0018 M/s.
:::

## Order comes from the lab, never from the equation

| Run | [A], [B] | Rate |
| 1 | 0.1, 0.1 | 0.002 |
| 2 | 0.2, 0.1 | 0.004 |
| 3 | 0.1, 0.2 | 0.008 |

::: Read the table
? Find the rate law, the order and k.
Runs 1 and 2: A doubled, rate × 2, order 1
Runs 1 and 3: B doubled, rate × 4, order 2
k = 0.002 ÷ (0.1 × 0.01) = 2
= rate = k[A][B]², total order 3, k = 2 M⁻² s⁻¹. Always compare two runs in which only *one* thing changed.
:::

**Molecularity** counts the particles in *one step*: 1, 2 or 3, never 0 or a fraction. Order can be anything. For a complex reaction only the slowest step matters.

Units of k give the order away: zero M s⁻¹, first s⁻¹, second M⁻¹ s⁻¹.

## Two integrated laws

| Feature | Zero order | First order |
| law | [A] = [A]₀ − kt | k = (2.303/t) log([A]₀/[A]) |
| straight line | [A] against t | log[A] against t |
| half-life | [A]₀ ÷ 2k | 0.693 ÷ k |

Zero order occurs when a surface is full, as with ammonia on hot platinum. First-order half-life *does not care how much you start with*.

!fn 0 8 0 10 1 2 10*0.5^(x/2) 10-1.25*x | Curved: first order, halving every 2 units. Straight: zero order, gone at a definite moment.

::: 99% done
? How many times longer than the 90% time does it take a first-order reaction to reach 99%?
90%: log 10 = 1
99%: log 100 = 2
= Exactly twice. Every further factor of ten costs the same time.
:::

::: Medicine at bedtime
? A drug has a half-life of 6 hours (first order). 400 mg at 9 pm: how much is left at 3 pm next day?
18 ÷ 6 = 3 half-lives
400 ÷ 2 ÷ 2 ÷ 2 = 50
= 50 mg. This sum decides whether the strip says “once a day” or “three times a day”.
:::

**Pseudo first order:** sugar in much water. Water takes part, yet there is so much of it that its concentration hardly changes.

## Temperature

> k = A e^(−E_a/RT), log(k₂/k₁) = (E_a/2.303R)(1/T₁ − 1/T₂)

A plot of ln k against 1/T is a line with slope −E_a/R.

::: The rule of thumb
? k doubles from 298 K to 308 K. What is E_a? (R = 8.314)
0.3010 × 2.303 × 8.314 × 298 × 308 ÷ 10 is about 52900
= About 53 kJ/mol. Milk that keeps four hours on the counter in May keeps for days at 4 °C for this same reason.
:::

A **catalyst** opens a route with lower E_a. It speeds up both directions equally, so K and ΔG stay as they were.

**Collision theory:** rate = P Z e^(−E_a/RT). Hard enough *and* the right way round (P, the steric factor).

## Common losses of marks

- log instead of ln with 2.303 forgotten.
- °C left in the Arrhenius equation.
- E_a in kJ and R in J.
- “A catalyst increases the energy of the molecules”: no, it lowers the barrier.

**From the bench:** the school experiment is sodium thiosulphate with hydrochloric acid: the cloud of sulphur hides a cross on paper. Do it for four concentrations and take 1/time as the rate. At home, drop an effervescent tablet into water at three temperatures and time it. Plot rate against temperature. Does it double every ten degrees?
