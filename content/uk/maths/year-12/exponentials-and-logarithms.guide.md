## A question with a name

2 to the power of what is 32? That question is called **log₂ 32**, and the answer is 5.

A logarithm is an **exponent**. If you remember this one sentence, you can work out everything else.

| Power | Logarithm |
| 10³ = 1000 | log₁₀ 1000 = 3 |
| 2⁻³ = {1/8} | log₂ {1/8} = −3 |
| 9^(1/2) = 3 | log₉ 3 = {1/2} |
| 7⁰ = 1 | log₇ 1 = 0 |

And log of a negative number? 10 to the power of what is −5? Nothing. So you can only take the log of **positive** numbers.

## Why the laws are true

::: The proof of the first one
? Why is log xy = log x + log y?
Let x = aᵖ and y = a^q. So p = log x and q = log y.
xy = aᵖ × a^q = a^(p + q)
= So log xy = p + q = log x + log y ∎
:::

It’s the oldest rule about indices, "multiply → add", seen from the other side. In the same way dividing becomes subtracting, and a power comes to the front: **log xᵏ = k log x**.

::: Make one out of three
? Write 2 log 6 + log 5 − log 18 as a single log.
log 36 + log 5 − log 18 = log {36 × 5//18}
= log 10 = 1 (in base 10)
:::

There is **no** law for log(x + y). It stays as it is. And {log 8//log 2} is 3, but log {8/2} is log 4. Those are two different things.

## x upstairs? Take logs

::: The standard type
? 5ˣ = 80
x log 5 = log 80
x = {log 80//log 5}
= 2.72
:::

::: x on both sides
? 3^(x + 1) = 7ˣ
(x + 1) log 3 = x log 7
x log 7 − x log 3 = log 3
x = {log 3//log 7 − log 3}
= 1.30
:::

::: A hidden quadratic
? 4ˣ − 10 × 2ˣ + 16 = 0
4ˣ = (2ˣ)². Let y = 2ˣ.
y² − 10y + 16 = (y − 2)(y − 8) = 0
2ˣ = 2 or 2ˣ = 8
= x = 1 or x = 3
:::

If one of the ys comes out *negative*, it drops out: 2ˣ is always positive.

::: x inside the log
? log₂ x + log₂(x − 6) = 4
x(x − 6) = 2⁴
x² − 6x − 16 = 0, so x = 8 or x = −2
Test: log₂(−2) doesn’t exist.
= x = 8
:::

Test every time. In this kind of question one of the two is nearly always false.

## e: the natural one

You put £1 into a bank that pays 100% interest. After a year: £2. If it pays 50% every half year: £2.25. Every month: £2.61. Every day: £2.71. Every second? It doesn’t grow for ever. It settles down at **2.71828 …** That number is e.

Its special property: **the gradient of eˣ is eˣ.** At each point the curve is exactly as steep as it’s high. No other base can do this. And for e^(kx) the gradient is k e^(kx).

!fn -3 3 -1 9 1 1 2.71828^x ~x+1 .P,0,1 | At (0, 1) the height is 1, and the gradient is 1.

**ln x** is the log to the base e. So ln e⁵ = 5, and e^(ln 7) = 7. They undo each other.

::: A model
? The number of bacteria is N = 300e^(0.4t), t in hours. When are there 5,000? How fast are they growing then?
e^(0.4t) = 16.67, so 0.4t = ln 16.67 = 2.813
t = 7.03 hours
Rate: 0.4 × 5,000
= After 7 hours, at 2,000 per hour
:::

"The rate is proportional to the amount": that’s the sentence behind every exponential.

## Make it straight

You’ve measured points, and you suspect a law like y = axⁿ or y = abˣ. A curve is hard to judge. A straight line isn’t.

- y = axⁿ → log y = n log x + log a. Plot **log y against log x**. The gradient is n.
- y = abˣ → log y = x log b + log a. Plot **log y against x**. The gradient is log b.

::: Read the line
? log₁₀ y against x gives a line with gradient 0.3 and intercept 2. What’s the law?
b = 10^0.3, about 2. a = 10² = 100
= y = 100 × 2ˣ
:::

In 1619 Johannes Kepler was looking for a rule for the planets. If you plot log(time) against log(distance), all of them lie on *one* line with a gradient of 1.5. So T² is proportional to R³. It took him many years without logs. He got to know them just at that time, and was thrilled.

## The man who saved the astronomers

John Napier, a Scottish laird, published the first table of logarithms in 1614, after twenty years of work. Instead of multiplying two seven-digit numbers, you looked up two logs, added them, and looked back. An hour’s work became a few minutes. People said that he’d doubled the lives of the astronomers. Until about 1975 every pupil in Britain had such a table in their school bag.

Logs are still all around you: the pH of a shampoo, the decibels of a concert, the strength of an earthquake. Each step there means "ten times as much" (with decibels, ten steps do). That’s why 7 on the Richter scale isn’t "a bit more" than 5. It’s 100 times the shaking.
