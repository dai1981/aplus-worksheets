## Ten violins are not ten times as loud

One violin plays at 70 decibels. Nine more join in, all just as loud. The meter shows 80, not 700. Another ninety, and it shows 90. Each time the **power** of the sound is multiplied by 10, the meter **adds** 10.

A scale that turns multiplying into adding: that is what a logarithm is.

## A question, not an operation

log_2 8 asks: *2 to what power is 8?* The answer is 3. Every log is a power in disguise.

| Log form | Say to yourself | Index form |
| log_2 8 = 3 | 2 to the 3 is 8 | 2^3 = 8 |
| log_5 1 = 0 | 5 to the 0 is 1 | 5^0 = 1 |
| log_10 0.01 = −2 | 10 to the −2 is a hundredth | 10^(−2) = 0.01 |
| log_9 3 = {1/2} | 9 to the half is 3 | 9^(1/2) = 3 |

A log can be negative, but you can never take the log of a negative number or of 0. No power of 2 gives −8.

On your calculator **log** has base 10. **ln** has base e, about 2.718. Nature likes this base, because e^x is the only kind of function that is its own derivative.

## Three laws from the laws of indices

When you multiply powers you add the indices. Logs **are** indices. So:

- log a + log b = log(ab)
- log a − log b = log(a ÷ b)
- n log a = log(a^n)

There is no law for log(a + b). Writing it as log a + log b is the slip that examiners report again and again.

Before calculators, engineers multiplied by adding two lengths on a **slide rule**. Its scales were marked in logs. Bridges, ships and the first moon rockets were calculated that way.

::: Squash it into one log
? Write 2 log 6 − log 9 + log 5 as a single log in base 10, and find its value.
2 log 6 = log 36
log 36 − log 9 = log 4
log 4 + log 5 = log 20
= log 20, about 1.301
:::

## The unknown is upstairs

::: Bring it down
? Solve 3^x = 20.
Take logs of both sides: x log 3 = log 20
x = log 20 ÷ log 3
= about 2.727
:::

It must lie between 2 and 3, because 9 < 20 < 27. Note that log 20 ÷ log 3 is **not** log(20 ÷ 3). One is a quotient of logs, the other a log of a quotient.

That line is also the change of base rule: log_3 20 = {log 20//log 3}.

## A quadratic wearing a mask

::: Look for a square
? Solve 2^(2x) − 5 × 2^x + 4 = 0.
2^(2x) is (2^x)^2. Let y = 2^x.
y^2 − 5y + 4 = 0, so y = 1 or y = 4
2^x = 1 gives x = 0. 2^x = 4 gives x = 2.
= x = 0 or x = 2
:::

If y had come out negative you would throw it away: 2^x is never negative.

## Check the logs at the end

::: One answer too many
? Solve log_2 x + log_2(x − 2) = 3.
log_2(x(x − 2)) = 3, so x^2 − 2x = 8
(x − 4)(x + 2) = 0
x = −2 would need log_2(−2), which does not exist.
= x = 4
:::

Put every solution back into the **original** line. Joining two logs into one can let in values that were not allowed before.

## Mirror images

y = 2^x and y = log_2 x undo each other, so their graphs are reflections in the line y = x.

!fn -3 6 -3 6 1 1 2^x log(x)/log(2) ~x | An exponential, its logarithm and the mirror

The exponential passes through (0, 1), and so the log passes through (1, 0). The exponential never reaches the x-axis, and the log never reaches the y-axis. One shoots up; the other keeps on rising, but more and more lazily. To get from 10 to 11 on a log scale of base 2 you have to go from 1,024 to 2,048.

Logs appear at both levels of the Leaving Certificate, equations and graphs of logs mainly at Higher Level.

## Check yourself

1. Evaluate log_4 64.
2. Two identical violins instead of one: by how many decibels does the sound go up, if it is 10 × log 2?
3. Solve 5^(x + 1) = 90 to two decimal places.

*Answers: 1. 3. 2. About 3. 3. x + 1 is about 2.796, so x is about 1.80.*
