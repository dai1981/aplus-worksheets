## How strong was that one?

*GeoNet*: magnitude 5.2 near Seddon. Two days later 7.2. "Two more"? No. Each step of 1 in magnitude means that the ground moves **10 times** as much, and that about **32 times** as much energy is released. So two steps: 100 times and about 1000 times.

The magnitude is an *exponent*. And a tool that finds exponents is called a **logarithm**.

## One question, two ways of writing

10³ = 1000 and log₁₀ 1000 = 3 say the same. Read log₂ 32 as: "2 to the power of *what* is 32?" Five.

| Power | Log |
| 5² = 25 | log₅ 25 = 2 |
| 2^(−3) = {1/8} | log₂ {1/8} = −3 |
| 9^(1/2) = 3 | log₉ 3 = {1/2} |
| a⁰ is 1 | logₐ 1 is 0 |

You can't take the log of 0 or of a negative number. No power of 10 gives you −5.

## Three laws

They're the index laws, only seen from the other side.

- log A + log B = log **AB** (powers multiplied → exponents added)
- log A − log B = log {A/B}
- log Aⁿ = **n** log A

::: Write as a single log: 2 log 6 − log 4 + log 5
? log 36 − log 4 + log 5
log (36 ÷ 4 × 5)
= log 45
:::

There's no law for log(A + B). log(10 + 90) = 2, but log 10 + log 90 = 2.95.

## The unknown is up there

::: 5 × 1.08^n = 20
? First on its own: 1.08^n = 4. (Not 5.4^n!)
n log 1.08 = log 4
n = log 4 ÷ log 1.08
= 18.01
:::

*Isolate the power first*, then take the logs of both sides. log 4 ÷ log 1.08 isn't log(4 ÷ 1.08). Do the test on the calculator once, and you'll never do it wrong again.

And with inequalities: 0.9^n < 0.5 → n log 0.9 < log 0.5. Now divide by log 0.9, and that's **negative**: the sign turns round. n > 6.58, so 7.

## Two different bases

3^(x+1) = 7^x → (x + 1) log 3 = x log 7 → log 3 = x(log 7 − log 3) → x = **1.297**. Brackets, sort, factorise: ordinary algebra.

## Equations with logs

::: log₂ x + log₂ (x − 6) = 4
? log₂ (x(x − 6)) = 4
x² − 6x = 2⁴ = 16
(x − 8)(x + 2) = 0
x = −2: log of a negative number, doesn't exist.
= x = 8
:::

Write the reason for throwing it out. It's part of the answer.

## Carbon in charcoal

Radiocarbon: N = N₀ × 0.5^(t/5730). In the charcoal from an old earth oven there's still 91.5% left. 0.5^(t/5730) = 0.915 → t = 5730 × log 0.915 ÷ log 0.5 = **734 years**. So about the 13th century. Archaeologists use this to date the early settlement of Aotearoa. (Labs then correct it with tree rings, because there wasn't always the same amount of carbon-14 in the air.)

## From two measurements to the model

A culture has 300 bacteria after 2 h and 2400 after 5 h. y = A × b^t. Divide: b³ = 8 → b = 2. A = 300 ÷ 4 = 75. **y = 75 × 2^t.** Dividing instead of subtracting, because it's about factors.

## Curves become lines

If y = A × b^t, then log y = log A + t log b. Plot log y against t, and you get a **straight line** with the gradient log b. That's how people find out whether something really grows exponentially. Newspapers did it in 2020 with their "logarithmic scale".

## Try these

1. log₃ 81 and log₁₆ 4
2. 2 log 3 + log 2 as one log
3. 6 × 2^x = 90
4. log₅ (x + 3) = 2

*Answers: 4 and {1/2}. log 18. x = 3.907. x = 22.*

## For families

Look up two earthquakes on GeoNet and compare them: the difference in magnitude is d, so the ground moved 10^d times as much. A 6.3 and a 4.3: a hundredfold. It's the best everyday example of a log, and in this country everybody has a feeling for the numbers.
