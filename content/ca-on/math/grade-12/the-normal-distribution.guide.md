## The bell is everywhere

Heights of Grade 12 students, the weight of apples, the time you need to get to school each day. Many small influences add up, and the histogram looks like a bell: many in the middle, few at the edges, both sides the same.

Two numbers describe the whole bell: the mean **μ** (where the middle is) and the standard deviation **σ** (how wide it is).

!fn -4 4 0 0.5 1 0.1 0.39894*2.71828^(-x^2/2) .,-1,0.242 .,1,0.242 | The standard bell. The dots are at −1 and 1. That's where the curve changes its bend.

| Within | Share |
| 1σ | about 68% |
| 2σ | about 95% |
| 3σ | about 99.7% |

::: Without a table
? Bags of chips: μ = 200 g, σ = 4 g. How many are lighter than 192 g?
192 is 2σ below. Outside of 2σ: 5%, half of it on each side.
= about 2.5%
:::

Always draw the bell, mark the number, shade the part you want. Then you see if the answer must be more or less than 50%.

## z: how many sigmas?

z = {x − μ//σ}

It makes different things comparable.

::: Which mark is better?
? Jayden: 80 in biology (μ = 70, σ = 8). Sara: 74 in physics (μ = 62, σ = 6).
z = {10/8} = 1.25 and z = {12/6} = 2
= Sara, clearly
:::

A negative z only means "below the mean." z = 0 is exactly average.

## Between the round numbers: the table

The table gives the area to the *left* of z.

| z | 0 | 0.5 | 1 | 1.28 | 1.5 | 1.645 | 2 |
| Left | 0.5000 | 0.6915 | 0.8413 | 0.8997 | 0.9332 | 0.9500 | 0.9772 |

- **left:** read it off
- **right:** 1 − table
- **between:** table − table
- **negative z:** mirror. P(Z < −1.5) = 1 − 0.9332 = 0.0668

::: Between
? Travel time: μ = 25 min, σ = 4 min. P(from 23 to 31)?
z = −0.5 and 1.5
0.9332 − 0.3085
= about 62%
:::

::: Backward
? In 95% of all cases you want to be on time. How early must you leave?
Area 0.95 → z = 1.645
25 + 1.645 × 4
= 31.6, so about 32 minutes before
:::

## When it isn't a bell

Household incomes: a few very rich people make a long tail to the right. Waiting times, too. Ages at your school: a flat block. Before you use the table, look at the histogram! Is the mean about equal to the median? Do about 68% lie within 1σ? If not, leave it.

## From coins to the bell

Throw 100 coins again and again. The number of heads makes a bell with μ = np = 50 and σ = √(np(1 − p)) = 5. So about 95% of the time you get between 40 and 60 heads. 70 heads would be 4σ away. I'd have a look at the coin!

This works if np and n(1 − p) are both bigger than 5. Because the bell is smooth and coins aren't, you take half a step more: "at least 60" begins at 59.5. That's the **continuity correction**: z = {59.5 − 50//5} = 1.9.

## Quality control

A machine fills 355 mL cans with σ = 2 mL. Only 2.5% may contain less than 355. Where must μ be? 355 has to be 2σ below: 359 mL. If you buy a better machine with σ = 1, 357 is enough: 2 mL saved in every can, millions of times. That's why companies pay for *precision*.

Weigh 30 candies of the same kind on a kitchen scale (or 30 pennies from an old jar). Calculate mean and standard deviation, draw the histogram. How many lie within 1σ and 2σ? Is it a bell?

## For the course

MDM4U: "Recognize ... the *properties* of the normal distribution," z-scores, tables or technology, and the normal approximation of the binomial. In tests, use the more exact 1.96 if you have a table, and 2 for the 68–95–99.7 rule. Say which one you're using.
