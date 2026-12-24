## The question about the exponent

2 to the what is 32? 5. That's a **logarithm**: log₂ 32 = 5. It's not a new kind of number. It's an *exponent* somebody is asking for.

| Exponential | Logarithmic |
| 2⁵ = 32 | log₂ 32 = 5 |
| 10³ = 1000 | log 1000 = 3 |
| 5^(−2) = {1/25} | log₅ {1/25} = −2 |
| 9^({1/2}) is 3 | log₉ 3 = {1/2} |

The small number is the *base* in both. log without a base means base 10. ln has the base e ≈ 2.718.

Four at once: log_b 1 = 0, log_b b = 1, log_b b^(n) = n, and b^(log_b x) = x. Read them aloud, "To which power ... ?" and they're obvious.

## A mirror

y = log₂ x is the inverse of y = 2^(x). Reflect it in y = x.

!fn -3 9 -3 9 1 1 2^x ~x log(x)/0.30103 .,0,1 .,1,0 .,3,8 .,8,3 | (3, 8) turns into (8, 3). The exponential never reaches the x-axis, so the logarithm never reaches the y-axis.

- Domain: x > 0. There's no log of 0 or of −5. No power of 2 is negative.
- Range: all real numbers.
- Vertical asymptote: x = 0.

It grows, but terribly slowly. To get to a height of 20, log₂ needs x = 1 048 576.

## Three laws, which are really the exponent laws

| Law | From |
| log(MN) = log M + log N | exponents are added |
| log{M/N} = log M − log N | exponents are subtracted |
| log(M^(p)) = p·log M | exponents are multiplied |

**Proof of the first:** let M = b^(x) and N = b^(y). So MN = b^(x + y). Therefore log_b(MN) = x + y. And x is log_b M, y is log_b N. Done.

::: Put together
? 2 log₃ 6 − log₃ 4
log₃ 36 − log₃ 4 = log₃ 9
= 2
:::

::: Take apart
? log₂({8x³//y})
log₂ 8 + 3 log₂ x − log₂ y
= 3 + 3 log₂ x − log₂ y
:::

**Laws that don't exist:** log(M + N) isn't log M + log N. log(10 + 10) is about 1.3, not 2. And {log 8//log 2} isn't log 4! It's 3.

## Another base

Your calculator has only log and ln. What's log₂ 10?

log_b x = {log x//log b}

{1//0.30103}, about 3.32. Estimate it first: 2³ = 8, 2⁴ = 16, so a bit more than 3. Why does it work? Let y = log_b x. So b^(y) = x. Take the log on both sides: y log b = log x. Divide.

## Why anyone invented it

Around 1614, John Napier found that logarithms turn multiplying into *adding*. For 350 years engineers calculated with log tables and slide rules, even for the Avro Arrow. Ask your grandparents if they still have a slide rule!

## Scales that think in powers

- **pH** = −log[H⁺]. Lemon juice, pH 2, is 1000 times as acidic as something with pH 5.
- **Sound**: 10 dB more is 10 times the intensity.
- **Earthquakes**: one step up is a wave 10 times as high.
- **Stars**: brightness as well.

::: Compare
? One earthquake has magnitude 7.2, the other 4.8. How many times as strong are the waves?
7.2 − 4.8 = 2.4
10^(2.4)
= about 250 times
:::

Your ears and eyes work like that, too. Twice the sound power doesn't feel twice as loud.

## Digits without counting

How many digits does 2^(100) have? 100 × log 2 = 30.103. So it lies between 10^(30) and 10^(31): 31 digits. And 7^(77)? Work it out, then let a computer check you.

## For the course

MHF4U begins with "recognize the logarithm of a number to a given base as the exponent." Say this one sentence ten times. Nearly every mistake in the unit comes from treating "log" as something you can multiply or cancel. It's a *question*, not a number.
