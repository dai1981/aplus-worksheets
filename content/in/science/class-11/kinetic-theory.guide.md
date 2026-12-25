## Pressure is a hailstorm

Billions of billions of molecules drum on each square centimetre of your skin every second. You feel no single blow, only a steady push: **pressure**. In this chapter we *calculate* it from nothing but Newton’s laws. It is the most beautiful derivation in Class 11, and it is asked.

## The derivation, in five breaths

A box of side l, a molecule with velocity component vₓ.

1. It bounces off the wall elastically: change of momentum 2mvₓ.
2. It comes back after 2l ÷ vₓ.
3. Force on the wall from one: mvₓ² ÷ l.
4. All N together, divided by the area l²: p = (Nm ÷ V) × mean of vₓ².
5. No direction is special: mean vₓ² = ⅓ mean v².

> **p = ⅓ ρ v²ᵣₘₛ**, or pV = ⅓ N m v²ᵣₘₛ

State the assumptions beforehand (elastic, random, tiny molecules, no forces except in collisions). They carry marks of their own.

## What temperature really is

Compare with pV = NkT:

> ½ m v²ᵣₘₛ = **3/2 kT**

Temperature is the *mean kinetic energy* of a molecule, up to a constant. At the same T a light and a heavy molecule have the *same energy*, so the light one is faster.

> vᵣₘₛ = √(3kT/m) = √(3RT/M), with M in **kg/mol**

::: How fast is the air?
? Find the rms speed of oxygen (M = 0.032 kg/mol) at 300 K. (R = 8.31)
3 × 8.31 × 300 = 7479
7479 ÷ 0.032 is about 233700
√233700 is about 483
= About 483 m/s, faster than sound. With M = 32 one gets 15 m/s, the classic mistake.
:::

::: Why hydrogen has run away
? How much faster is hydrogen (M = 2) than oxygen (M = 32) at the same temperature?
√(32 ÷ 2) = 4
= Four times, about 1.9 km/s on average, and some are much faster. Over thousands of millions of years they escaped from the Earth (11.2 km/s). Jupiter could hold them.
:::

If the smell of agarbatti moves at hundreds of metres per second, why does it take a minute to reach you? Because of the collisions.

**Mean free path** λ = 1 ÷ (√2 π d² n). In air about a ten-thousandth of a millimetre, a few hundred molecular diameters. A drunkard’s walk.

::: What changes the free path?
? The volume of a gas is doubled at constant temperature. What happens to λ, to vᵣₘₛ and to p?
n is halved, so λ doubles.
T is the same, so v is the same.
p is halved.
= Double, same, half.
:::

## Degrees of freedom

How many independent ways are there to store energy? **Equipartition:** each gets ½kT on average. (CBSE wants the *statement* and its use for specific heats, no proof.)

| Gas | Degrees of freedom | γ = 1 + 2/f |
| one atom (He, Ar) | 3 | 5/3, about 1.67 |
| two atoms (O₂, N₂) | 5 | 7/5 = 1.4 |
| many atoms, rigid (NH₃) | 6 | 4/3, about 1.33 |

C_V is f/2 × R, and Cₚ one R more. Why has oxygen only 5 and not 6? Around its own long axis there is as good as no moment of inertia.

::: Mixing two gases
? 1 mol of helium is mixed with 1 mol of nitrogen. What is C_V of the mixture, and what is γ?
(1.5 + 2.5) ÷ 2 = 2, so C_V = 2R
Cₚ = 3R
3 ÷ 2 = 1.5
= C_V = 2R, γ = 1.5. It is not the average of 1.67 and 1.4. Always average the *C*, never γ.
:::

## The gas laws fall into your lap

- **Boyle:** T constant → pV constant.
- **Avogadro:** the same p, V, T → the same N.
- **Dalton:** each gas pushes for itself → pressures add.

::: A cylinder in the sun
? A gas cylinder shows 12 atm (absolute) at 27 °C. The safety valve opens at 14 atm. At what temperature does it open?
300 × 14 ÷ 12 = 350 K
350 − 273 = 77
= At 77 °C. In a closed car in a Nagpur May the dashboard gets near it. So never leave a cylinder or spray can there.
:::

Real gases deviate when the molecules are *close and slow*: high pressure, low temperature.

## Typical one-markers

- vᵣₘₛ if T is made four times: twice.
- Mean velocity (vector!) of the molecules in a closed box: *zero*. Mean speed: not.
- At absolute zero, in this theory, the motion stops.
- rms speed > mean speed > most probable speed.

**Write it yourself:** simulate a gas with ten coins: for each “molecule” throw a die for its speed (1 to 6). Calculate the mean speed and the rms speed. Repeat five times. Is the rms value *always* larger? Prove it for two numbers a and b with (a − b)² ≥ 0.
