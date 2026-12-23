## Where is the x hiding?

In x^3 = 40, x is the base. You take the cube root. In 3^x = 40, x is the **exponent**. A root does not help there, and dividing by 3 does not help either. You need the tool that brings exponents down: the logarithm.

So before you start, look where x stands.

## First try: the same base

Sometimes no logarithm is needed. If both sides can be written with the same base, just compare the exponents.

::: Both are powers of 3
? Solve 9^(x − 1) = 27^x.
9 = 3^2 and 27 = 3^3.
3^(2x − 2) = 3^(3x).
2x − 2 = 3x.
= x = −2
:::

Multiply the **whole** exponent by 2: 2(x − 1) = 2x − 2, and not 2x − 1.

| Base 2 | 2, 4, 8, 16, 32, 64, 128 |
| Base 3 | 3, 9, 27, 81, 243 |
| Base 5 | 5, 25, 125, 625 |

Fractions belong here as well: {1/8} = 2^(−3), and {1/25} = 5^(−2).

## Second way: take the log of both sides

::: Isolate, then log
? Solve 4 × 3^x − 7 = 53.
4 × 3^x = 60.
3^x = 15.
x log 3 = log 15.
x = {log 15//log 3}.
= about 2.465
:::

Estimate: 3^2 = 9 and 3^3 = 27, so x must be between 2 and 3. Good.

Three typical mistakes happen in these few lines.

- 4 × 3^x is not 12^x. The 4 is not raised to the power. So divide it away first.
- {log 15//log 3} is not log 5. Dividing two logs is not the same as the log of a quotient.
- log 15 ÷ log 3 needs parentheses on some calculators.

If the base is e, use ln, because ln e = 1 disappears.

::: With e
? Solve 200e^(0.03t) = 500.
e^(0.03t) = 2.5.
0.03t = ln 2.5 = 0.9163.
= t is about 30.5
:::

Do not round ln 2.5 before you divide by 0.03. A small error becomes 33 times as large.

## Equations with one log

Get the log alone, and write it as a power.

::: Back to a power
? Solve 2 log₅ (x + 4) = 6.
log₅ (x + 4) = 3.
x + 4 = 5^3 = 125.
= x = 121
:::

## Equations with several logs

Condense first, until there is only one log on a side.

::: One of them is false
? Solve log₂ (x + 1) + log₂ (x − 6) = 3.
log₂ ((x + 1)(x − 6)) = 3.
x^2 − 5x − 6 = 2^3 = 8.
x^2 − 5x − 14 = 0, so (x − 7)(x + 2) = 0.
Check 7: log₂ 8 + log₂ 1 = 3 + 0. Good.
Check −2: log₂ (−1) does not exist.
= x = 7
:::

Why does a false solution appear? For x = −2, both parentheses are negative, but their **product** is positive. When you condense, the condition for the single logs gets lost.

The test is not "is x positive?" but "is everything **behind the log** positive?" For log(3 − x) = 1, the solution is x = −7, and it is perfectly fine: log 10 = 1.

If there is a log on each side with the same base, you can drop both: from log₃ (2x − 1) = log₃ (x + 8) follows 2x − 1 = x + 8, so x = 9.

## How long does it take?

::: Double your money
? You put money in the bank at 5 percent per year. When has it doubled?
The amount does not matter: (1.05)^t = 2.
t = {log 2//log 1.05} = 14.2.
= after about 14.2 years, so at the end of year 15
:::

Read whether the question wants an exact time or a whole number of years. And notice that doubling takes the same time for $10 and for $10 million.

::: How old is the wood?
? Living wood contains carbon-14, and half of it decays every 5,730 years. A piece of old wood has only 30 percent left. How old is it?
(0.5)^(t ÷ 5,730) = 0.30.
t ÷ 5,730 = {log 0.30//log 0.5} = 1.737.
= about 9,950 years
:::

Both logs are negative, and the quotient is positive. Check: after one half-life there are 50 percent, after two 25 percent. 30 percent lies between them, closer to two. Yes.

## Two curves meet

You can also look at such an equation as two graphs.

!fn 0 6 0 10 1 1 2^x ~7 2.807,7 | 2^x = 7 at x = {log 7//log 2}, about 2.8.

This helps when no method works, for example with 2^x = x + 3. No logarithm can free this x, because it stands in two different places. The graph shows a solution near 2.4 and another one near −2.9. Knowing when a method does **not** work saves a lot of time.

## Which door?

1. Is x in the exponent? Isolate the power. Same base possible? If not, take logs.
2. Is x behind a log? Condense to one log, write it as a power, and check.
3. Is x in both places? Draw it.
