## Book-keeping for heat

Thermodynamics is honest accounting. Heat comes in, work goes out, the rest stays in the account, and the account is called **internal energy** U. It works for a pressure cooker, a truck, a refrigerator, a cell and a star, without knowing a single molecule.

## Signs first

> **ΔQ = ΔU + ΔW** (Physics: ΔW is work done *by* the gas)

Attention, trap between subjects: in *chemistry* they write ΔU = q + w with w done *on* the system. The same law, the opposite sign. Write your convention on top of the page.

::: Two ways, one goal
? A gas goes from A to B. On way 1 it takes in 500 J and does 200 J of work. On way 2 it does 80 J of work. How much heat does it take in on way 2?
ΔU = 500 − 200 = 300 J, the same on every way
300 + 80 = 380
= 380 J. U depends only on the *state*. Q and W depend on the path.
:::

## Four famous paths

| Process | Constant | What follows |
| isothermal | T | ΔU = 0, Q = W |
| adiabatic | no heat | W = −ΔU, gas cools on expanding |
| isochoric | V | W = 0, Q = ΔU |
| isobaric | p | W = pΔV |

!fn 0.5 5 0 7 1 1 6/x 6/x^1.6 | p against V: the adiabatic curve (steeper) and the isothermal through the same point (1, 6)

*Why is the adiabatic curve steeper?* On expanding the gas also gets colder, so the pressure drops for two reasons.

**Two derivations** for work, W = ∫p dV:

> isothermal: p = nRT/V → W = nRT ln(V₂/V₁)
>
> adiabatic: pVᵞ = K → W = nR(T₁ − T₂) ÷ (γ − 1)

::: The bicycle pump
? Air (γ = 1.4) at 300 K is pushed together quickly to one quarter of its volume. How hot does it get? (4 to the power 0.4 = 1.74)
TVᵞ⁻¹ = constant
300 × 1.74 = 522
= 522 K, about 249 °C! In a diesel engine it is pressed even more, so that the fuel lights by itself. The pump gets warm at the bottom for the same reason.
:::

And: Cₚ − C_V = R. At constant pressure the gas also has to pay for the work of expansion.

## The second law: a direction

The first law would allow tea to heat itself up by cooling the room. It never happens.

- *Kelvin–Planck:* no engine turns *all* heat into work.
- *Clausius:* heat does not flow by itself from cold to hot.

They are two faces of one statement. **Reversible** means: could run backwards without leaving a trace. Real processes with friction, bangs, or mixing are irreversible.

## The best possible engine

Carnot (1824): two isothermals, two adiabatics.

> η = 1 − T₂/T₁, in *kelvin*

Any reversible engine between the same temperatures has this efficiency, whatever the gas, and none has more.

::: The coal power station
? Steam enters at 540 °C, the cooling tower is at 40 °C. What is the highest possible efficiency? A real station reaches 38%. What part of the possible is that?
813 K and 313 K
1 − 313 ÷ 813 is about 0.615
38 ÷ 61.5 is about 0.62
= 61.5% at most; the real one gets about 62% of this. The rest warms river and air. Raise T₁ or lower T₂, and it gets better: hence the *supercritical* stations.
:::

::: An inventor writes to you
? “My engine takes 1000 J at 500 K, gives 300 J to a bath at 300 K, and does 700 J of work.” Do you buy?
First law: 300 + 700 = 1000, all right
Carnot: 1 − 300 ÷ 500 = 0.4
= No! At most 400 J of work are possible. The account balances, but the *second* law forbids it.
:::

A **refrigerator** is an engine running backwards. For the present CBSE course a numerical on it is rarely set, but the idea belongs to your general knowledge: with the door open the room gets *warmer*, because the work of the compressor is added.

## A cycle

In a closed cycle ΔU = 0, and W is the *area enclosed*. Clockwise: an engine. Anticlockwise: a refrigerator.

::: The rectangle
? A gas goes round a rectangle on the p–V diagram: p from 1 to 3 × 10⁵ Pa, V from 2 to 5 L. How much work in one clockwise round?
(3 − 1) × 10⁵ × (5 − 2) × 10⁻³
2 × 3 × 100 = 600
= 600 J.
:::

**Write it yourself:** a rubber band against your lip: stretch it quickly (warm!), wait, let it shorten (cool!). Which quantities have which sign: Q, W, ΔU? Then a spray can: why does it get cold? Write for both the first law with signs, once in the physics way and once in the chemistry way.
