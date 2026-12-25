## The shape of "roughly average"

Heights of JC students, masses of eggs, errors of a measurement: where many small, independent influences add up, the same bell appears. X ~ N(μ, σ^2) is described by just two numbers: where the top is (μ), and how wide it is (σ).

Read the notation carefully: N(170, 36) has σ = **6**. The second number is the **variance**.

!bell 170 6 176:- | Heights in cm: X ~ N(170, 36). The shaded tail is P(X > 176).

## Area is probability

- The whole area is 1.
- P(X = 172) is 0! A single point has no area. So P(X < 172) = P(X ≤ 172).
- The curve is symmetrical about μ.
- Within 1σ about 68%, within 2σ about 95%, within 3σ about 99.7%

You find values with the GC: normalcdf(lower, upper, μ, σ). Enter σ, not σ^2. For "no lower limit" use −E99.

::: Three questions
? X ~ N(170, 6^2). Find P(X > 176), P(165 < X < 175), and the number of 400 students taller than 180 cm.
0.159
0.595
P(X > 180) = 0.0478, × 400
= about 19 students
:::

A quick sketch with the shaded area takes five seconds and shows whether 0.159 or 0.841 can be right.

## Backwards: invNorm

::: The top 5%
? The tallest 5% get a new uniform. From which height on?
P(X < h) = 0.95
invNorm(0.95, 170, 6)
= 180 cm (179.9)
:::

invNorm always takes the area to the **left**.

## Standardise when μ or σ is missing

Z = {X − μ//σ} ~ N(0, 1). The z-value says how many standard deviations a value lies from the mean.

::: Two unknowns
? 10% of the bags of rice weigh less than 4.9 kg, 20% more than 5.1 kg. Find μ and σ.
{4.9 − μ//σ} = −1.2816, {5.1 − μ//σ} = 0.8416
Subtract: 0.2 = 2.1232σ
= σ = 0.0942 kg, μ = 5.02 kg
:::

The GC needs μ and σ to calculate directly. If one of them is unknown, there is no way round Z.

## Combining variables

This is where most H2 marks are. If X and Y are **independent** and normal, then

aX + bY ~ N(aμ₁ + bμ₂, a^2σ₁^2 + b^2σ₂^2)

Variances always **add**, even for X − Y. Uncertainty grows, whether you add or subtract.

::: 2X is not X₁ + X₂
? Mass of an apple A ~ N(150, 100). Compare the total mass of two apples with twice the mass of one apple.
A₁ + A₂ ~ N(300, 200)
2A ~ N(300, 400)
= The same mean, but a different variance
:::

With two different apples, a heavy one and a light one balance out. With the double of one apple they cannot.

::: Compare
? Oranges O ~ N(180, 15^2), apples A ~ N(150, 10^2). P(6 apples weigh more than 5 oranges)?
D = (A₁ + … + A₆) − (O₁ + … + O₅)
Mean 900 − 900 = 0. By symmetry
= 0.5
:::

::: With a price
? Apples cost $4 per kg. P(3 apples cost more than $1.90)?
T = A₁ + A₂ + A₃ ~ N(450, 300), cost 0.004T ~ N(1.8, 0.004^2 × 300)
Mean 1.8, variance 0.0048, σ = 0.0693
= P(cost > 1.9) = 0.0745
:::

## Define your variables

Write: "Let A be the mass of a randomly chosen apple in grams." Then the distribution of the combination, then the probability. These two lines carry marks, a naked number from the GC does not.

"**State an assumption**": The masses of the fruits are independent of each other.

## Is it normal at all?

Waiting times, incomes, house prices are skewed. A test for "possible or not": suppose μ = 4, σ = 3 for a waiting time. Then P(X < 0) = 0.091, but negative waiting times do not exist. So a normal model would not be suitable.

## Common mistakes

1. N(170, 6) written for σ = 6
2. Variances subtracted for X − Y
3. Var(3A) = 3Var(A). It is 9 times.

## Check yourself

1. X ~ N(50, 16). Find P(46 < X < 58).
2. P(X > 20) = 0.5 and σ = 3. Find P(X < 17).
3. X ~ N(10, 4), Y ~ N(7, 5), independent. Find P(X > Y).
4. An IQ test has mean 100 and σ = 15. Which score do only 2% exceed?

*(1: 0.819. 2: 0.159. 3: X − Y ~ N(3, 9), 0.841. 4: 131)*
