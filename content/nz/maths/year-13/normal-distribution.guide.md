## A 1 kg bag that isn't

On the bag of flour it says 1 kg. The machine doesn't fill exactly: standard deviation 8 g. If it's set to exactly 1000 g, *half* of the bags are too light. So the company sets it higher. How high, so that only 1 in 100 is below 1 kg?

z for the lowest 1%: −2.326. (1000 − μ) ÷ 8 = −2.326 → μ = 1018.6 g. So on average you're given **18.6 g** free. With a better machine (σ = 3) it would only be 7 g. Over a million bags that's 11.6 tonnes of flour. That's why companies pay a lot of money for a small σ.

## What it takes

*Many small, independent influences added together*: then a bell curve comes out. Lengths of pea pods, measuring mistakes, exam marks in a large year group.

- symmetrical about μ
- 68% within 1σ, 95% within 2σ, 99.7% within 3σ
- the total area is 1, and a single exact value has probability 0

Not normal: incomes, house prices, waiting times. They have a long tail to the right.

## Standardise

**z = (x − μ) ÷ σ**: how many standard deviations away from the middle? It turns kilos, minutes and marks into the same language.

::: A running race
? Times: μ = 52 min, σ = 6 min. What fraction is quicker than 45 min?
z = (45 − 52) ÷ 6 = −1.167
= P(Z < −1.167) = 0.122, about 12%
:::

**Always draw** a small bell with a line and shade it. Is the shaded part less than half? Then the answer has to be under 0.5. That catches nearly every mistake with "bigger" and "smaller".

On a graphics calculator: *Ncd* (lower, upper, σ, μ) for a probability, *InvN* backwards. Still write z and a sketch: only the calculator's display isn't a method.

## Backwards

::: The top 10% get a medal
? In a run "top" means *quick*. So the area on the left is 0.1, and z = −1.282
52 − 1.282 × 6
= under 44.3 min
:::

::: Neither μ nor σ is known
? 20% are below 30, 5% above 60.
z = −0.842 and 1.645: 30 = μ − 0.842σ, 60 = μ + 1.645σ
Subtract: 30 = 2.487σ
= σ = 12.1, μ = 40.2
:::

Two pieces of information, two equations. This one's typical for Merit and Excellence.

## Adding random things up

A ferry with 60 people, each of them μ = 78 kg, σ = 16. Total: μ = 60 × 78 = 4680 kg. And σ? **Not** 60 × 16! You add the *variances*: 60 × 256 = 15 360, σ = 124 kg. Heavy and light people balance each other out.

P(total > 5000) = P(z > 2.58) = 0.005. With 60 × 16 = 960 you'd have got 37%, and nobody would ever have been allowed to sail.

- T = X₁ + … + Xₙ: variance nσ²
- T = nX (the *same* one n times): variance n²σ²
- X − Y: variances are still **added**

## Which model?

In *Apply probability distributions in solving problems* you have to choose.

| Situation | Model |
| n tries, yes/no, the same p | binomial |
| how many in an hour, at random | Poisson |
| measured, symmetrical, a hill | normal |
| only min, max and most likely known | triangular |
| everything equally likely | uniform |

State why it fits: the conditions, one after the other, *in context*. And what's shaky: "Whether one cruise ship comes isn't independent of whether the next one does."

## Rounded values

Marks are whole numbers, the bell's smooth. "At least 60 marks" is then P(X > 59.5). This half step is called the **continuity correction**. "More than 60" would be 60.5. Draw little columns if you're unsure.

## Does it fit at all?

Draw a histogram of your data and lay the bell over it. Check: mean ≈ median? 68% within 1σ? Is anything impossible, for example a negative waiting time? With μ = 10 min and σ = 8, a normal model would have 10.6% of the people waiting *less than nothing*. Then the model's wrong, however nicely you calculate.

## Try these

μ = 100, σ = 15.

1. P(X > 120)
2. P(85 < X < 130)
3. The value that 25% are below
4. The total of 9 of them: μ and σ?

*Answers: 0.091. 0.819. 89.9. 900 and 45.*

## For families

Weigh ten bags of chips or ten mandarins with kitchen scales, note them, work out the mean and the standard deviation. Is the mean above what it says on the packet? Nearly always. Now you know why, and roughly how good the machine is.
