## Assumed, but not optional

Most of this unit is from G3 Additional Mathematics. The H2 syllabus calls it assumed knowledge, and then uses it in nearly every calculus question. Whoever did not take A-Maths, or forgot it over the holidays, should close the gap in the first weeks of JC 1.

## Three new names for old things

sec θ = {1//cos θ}, cosec θ = {1//sin θ}, cot θ = {cos θ//sin θ}

Memory hook: look at the **third** letter. se**c** goes with **c**os, co**s**ec with **s**in, co**t** with **t**an.

Divide sin^2 θ + cos^2 θ = 1 by cos^2 θ and by sin^2 θ:

tan^2 θ + 1 = sec^2 θ and 1 + cot^2 θ = cosec^2 θ

You never have to learn these two. You make them in one line.

## Addition formulae, with a picture

!draw 340 220 ; - 40,190 250,190 K 3 ; - 40,190 164.4,120.4 B 3 ; - 40,190 125,50 K 3 ; - 125,50 164.4,120.4 G 3 ; ~ 125,50 125,190 R 2.5 ; - 164.4,120.4 164.4,190 K 2 ; ~ 125,120.4 164.4,120.4 R 2 ; t 76 184 "A" 14 ; t 76 160 "B" 14 ; t 80 104 "1" 16 ; t 116 40 "P" 15 ; t 178 118 "Q" 15 ; t 28 202 "O" 15 ; t 174 84 "sin B" 14 G ; t 224 156 "OQ = cos B" 14 B | OP = 1. The height of P has two parts.

::: Proof of sin(A + B), acute angles
? PQ is perpendicular to OQ, OP = 1. Find the height of P above the base line.
In △OPQ: PQ = sin B, OQ = cos B
The height of Q is OQ sin A = cos B sin A.
PQ makes the angle A with the vertical, so P is higher than Q by PQ cos A = sin B cos A.
= sin(A + B) = sin A cos B + cos A sin B
:::

Replace B by −B: sin(A − B) = sin A cos B − cos A sin B. In the same figure the horizontal parts give cos(A + B) = cos A cos B − sin A sin B. And if you divide one by the other, you get tan(A + B) = {tan A + tan B//1 − tan A tan B}.

::: Exact value
? Find cos 15° exactly.
cos(45° − 30°) = cos 45° cos 30° + sin 45° sin 30°
= {√6 + √2//4}
:::

## Double angles

Put B = A:

- sin 2A = 2 sin A cos A
- cos 2A = cos^2 A − sin^2 A = 2cos^2 A − 1 = 1 − 2sin^2 A
- tan 2A = {2 tan A//1 − tan^2 A}

The second line, turned around, is the most used formula in integration:

sin^2 x = {1 − cos 2x//2} and cos^2 x = {1 + cos 2x//2}

Without it you cannot integrate sin^2 x. Mark this line.

::: Values without the angle
? sin A = {3/5}, A obtuse. Find sin 2A and cos 2A.
cos A = −{4/5}
sin 2A = 2 × {3/5} × (−{4/5}) = −{24/25}
= cos 2A = 1 − 2 × {9/25} = {7/25}
:::

2A lies in the fourth quadrant. The signs agree.

## One wave from two

::: R-formula
? Write 3 sin x + 4 cos x as R sin(x + α).
R cos α = 3, R sin α = 4
R = √(9 + 16) = 5, tan α = {4/3}
= 5 sin(x + 0.927)
:::

So the greatest value is 5, and it is reached for x + 0.927 = {π/2}. Nobody needs calculus for that. Physics uses it for alternating currents and overlapping waves.

## Inverse functions

sin is not one-one. To have an inverse, its domain is cut down to the **principal range**.

| Function | Domain | Range |
| sin⁻¹ x | [−1, 1] | [−{π/2}, {π/2}] |
| cos⁻¹ x | [−1, 1] | [0, π] |
| tan⁻¹ x | ℝ | (−{π/2}, {π/2}) |

Therefore sin⁻¹(sin {5π/6}) is not {5π/6}, but {π/6}. This is the theory of functions at work.

::: A triangle for help
? Simplify cos(sin⁻¹ x).
Right-angled triangle with hypotenuse 1 and opposite side x: the adjacent side is √(1 − x^2).
= √(1 − x^2)
:::

## Prove identities

Start with the more complicated side, change it step by step, and arrive at the other. Do not work on both sides at once.

::: Identity
? Prove that {sin 2x//1 + cos 2x} = tan x.
{2 sin x cos x//1 + 2cos^2 x − 1} = {2 sin x cos x//2cos^2 x}
= {sin x//cos x} = tan x
:::

I chose 2cos^2 x − 1 because it removes the 1. With three versions of cos 2x you always have a choice.

## Common mistakes

1. sin(A + B) = sin A + sin B. Test it with 30° and 60°.
2. GC in degree mode. All of H2 calculus is in **radians**.
3. sin⁻¹ x and cosec x mixed up

## Check yourself

1. Find sin 75° exactly.
2. tan A = 2, tan B = 3, both acute. Find A + B.
3. Find the greatest value of 5 cos x − 12 sin x.
4. Simplify {1 − cos 2x//sin 2x}.

*(1: {√6 + √2//4}. 2: tan is −1, so {3π/4}. 3: 13. 4: tan x)*
