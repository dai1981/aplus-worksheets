## The question that log asks

2^5 = 32. There are three questions you can ask about it.

- 2^5 = **?** You calculate the power.
- **?** to the power of 5 is 32. You take the fifth root.
- 2 to the power of **?** is 32. For that you need a **logarithm**.

log_2 32 = 5. Read it as a question: "2 to the power of *what* makes 32?" A logarithm is always an *exponent*. If you remember nothing else, remember that.

::: Without a calculator
? a) log_3 81, b) log_(10) 0.001, c) log_4 8
3^4 = 81
10^(−3) = 0.001
4 = 2^2 and 8 = 2^3, so 4^(3/2) = 8
= a) 4, b) −3, c) {3/2}
:::

What about log_2 (−8)? No power of 2 is ever negative, so it doesn't exist. And log_2 1? 2^0 = 1, so it's 0, for every base.

## Three laws, three old friends

Logs are exponents, so their laws are the index laws in different clothes.

| Index law | Log law |
| a^m × a^n = a^(m+n) | log x + log y = log (xy) |
| a^m ÷ a^n = a^(m−n) | log x − log y = log {x//y} |
| (a^m)^n = a^(mn) | log x^k = k log x |

**Why the first one's true:** Let x = a^m and y = a^n. Then m = log x and n = log y. xy = a^(m + n), so log (xy) = m + n = log x + log y. That's it.

::: Put together
? Simplify 2 log_6 3 + log_6 20 − log_6 5.
log_6 9 + log_6 20 − log_6 5
log_6 {9 × 20//5} = log_6 36
= 2
:::

The most tempting mistake: log (x + y) is **not** log x + log y. Test: log_2 (8 + 8) = log_2 16 = 4, but log_2 8 + log_2 8 = 6.

## Getting x down

If the unknown's in the exponent, take logs of both sides. The third law then brings it down.

::: Solve 3^x = 50
? 3^x = 50
log 3^x = log 50
x log 3 = log 50
x = log 50 ÷ log 3
= about 3.561
:::

Estimate first: 3^3 = 27 and 3^4 = 81, so it must be between 3 and 4. Right. And log 50 ÷ log 3 is **not** log (50 ÷ 3)!

::: A hidden quadratic
? 4^x − 6 × 2^x + 8 = 0
4^x = (2^x)^2, so let u = 2^x
u^2 − 6u + 8 = 0, so u = 2 or u = 4
2^x = 2 or 2^x = 4
= x = 1 or x = 2
:::

::: Logs on both sides
? log_2 x + log_2 (x − 2) = 3
log_2 (x(x − 2)) = 3
x^2 − 2x = 8, so x = 4 or x = −2
Check! For x = −2 there'd be log_2 (−2).
= only x = 4
:::

With log equations, checking isn't optional. It's part of the answer.

## The graph

y = log_2 x is y = 2^x, mirrored in the line y = x. So everything is swapped.

!fn -3 8 -3 8 1 1 2^x@-3:3 log(x)/log(2)@0.13:8 o,0,1 o,1,0 | y = 2ˣ above, and its mirror image y = log₂ x below

| | y = 2^x | y = log_2 x |
| passes through | (0, 1) | (1, 0) |
| asymptote | y = 0 | x = 0 |
| x may be | anything | only positive |
| grows | faster and faster | ever more slowly |

How slowly? To reach a height of 20 cm, with 1 cm units, the log curve has to be more than 10 km long!

## Your ears calculate logs

On a piano, going up one octave **doubles** the frequency: A is 220, 440, 880 vibrations a second. You hear that as "always the same step". Your ear turns a multiplication into an addition, and that's precisely what a log does.

An octave has 12 semitones, all with the same ratio. So a semitone is a factor of 2^(1/12) = 1.0595…

::: Which note's that?
? A string vibrates at 660 times a second. How many semitones above A (440) is it?
2^(n/12) = 1.5
n = 12 × log 1.5 ÷ log 2 = 7.02…
= 7 semitones: it's an E.
:::

Guitar makers use the same number to work out where the frets belong. That's why they get closer and closer together. Measure it: the 12th fret is exactly halfway along the string.

## Scales for huge ranges

If numbers range from tiny to enormous, you simply write down the exponent.

- **Earthquakes.** One step up in magnitude: the ground shakes 10 times as much, and about 32 times as much energy is released. The one in Newcastle in 1989 had 5.6, and the one in Meckering, WA, in 1968 had 6.5. A difference of 0.9: 10^(0.9) is about 8. So the shaking of the ground was some 8 times as large!
- **pH.** pH 5 is ten times as acidic as pH 6. A garden soil with pH 4.5 instead of 6.5: 100 times.
- **Sound.** 10 decibels more means 10 times the power.

## How long does it take?

::: Coffee
? The amount of caffeine in your blood halves about every 5 hours. You drink a large coffee with 200 mg at 3 pm. When are there still 25 mg left?
200 × ({1/2})^(t/5) = 25
({1/2})^(t/5) = {1/8} = ({1/2})^3
t = 15
= at 6 am the next morning
:::

::: Doubling
? Prices rise by 6% a year. When will they have doubled?
1.06^n = 2
n = log 2 ÷ log 1.06 = 11.9
= in about 12 years
:::

## The number e

1 dollar at 100% interest makes 2 dollars after a year. If you add half of it twice, you get 1.5 × 1.5 = 2.25. Monthly: (1 + {1/12})^12 = 2.61. Every second? It doesn't grow without end, but goes towards **e = 2.71828…** The log to base e is called **ln**. For solving equations it does exactly the same job as log. Its real advantage will show up in calculus: e^x is its own derivative.

## For parents and carers

Until the 1970s people multiplied with a **slide rule**: two sliding rulers with log scales. Adding lengths means multiplying numbers. Perhaps there's still one in a grandparent's drawer. If not, print out two log scales and multiply 2 by 3 with them. It's a wonderful moment when it works.
