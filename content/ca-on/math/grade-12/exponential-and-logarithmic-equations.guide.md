## When does it reach 1000?

In Grade 11 you could say: "$600 at 5% is $600 × 1.05^(t)." But when is it $1000? The t sits up there in the exponent, and you couldn't get at it. Now you can.

!flow same base? ; no: take logs ; power down ; divide | The plan for x in the exponent.

::: Same base, no calculator
? 9^(x + 1) = 27^(x)
3^(2x + 2) = 3^(3x)
2x + 2 = 3x
= x = 2
:::

Look for hidden relatives: 4, 8, 16, 32 are powers of 2. 9, 27, 81 are powers of 3. {1/25} is 5^(−2).

::: Different bases
? 600 × 1.05^(t) = 1000
1.05^(t) = {5/3} (first divide!)
t log 1.05 = log({5/3})
t = {0.22185//0.02119}
= about 10.5 years
:::

**The usual mistake:** 600 × 1.05 = 630 first. No! The exponent belongs only to the 1.05. Get the power alone *before* you take the log.

## x on both sides

::: Collect the x's
? 5^(x) = 2^(x + 3)
x log 5 = (x + 3) log 2
x log 5 − x log 2 = 3 log 2
x = {3 log 2//log 5 − log 2}
= about 2.27
:::

Brackets around x + 3! Without them the 3 gets lost.

And sometimes it's a quadratic in disguise: 4^(x) − 6 × 2^(x) + 8 = 0. Call u = 2^(x). Then u² − 6u + 8 = 0, u = 2 or 4, x = 1 or 2.

## If the log is there already

Now go the other way: turn it into a power.

::: One log
? log₃(x + 9) = 2
x + 9 = 9
= x = 0
:::

::: Two logs
? log₂ x + log₂(x − 6) = 4
log₂(x² − 6x) = 4 → x² − 6x = 16
(x − 8)(x + 2) = 0
x = −2 would need log₂(−2). Impossible!
= only x = 8
:::

Test *each* answer in the original question. Logs only take positive numbers. The answer can be negative, the thing in the brackets can't. log(5 − x) with x = −20 is perfectly fine.

If you have log A = log B, then A = B. But log A + log B = log C doesn't mean A + B = C. It means A × B = C.

## Half-life, exact

::: How old is it?
? Carbon-14 has a half-life of 5730 years. A piece of wood from an old campsite has 62% left.
0.5^({t//5730}) = 0.62
{t//5730} = {log 0.62//log 0.5}, about 0.6897
= about 3950 years
:::

That's how scientists found out how old wooden tools in northern Ontario are.

## How loud, how sour?

L = 10 log({I//I₀}). A concert has 110 dB. How many times I₀ is it? 11 = log(...), so 10^(11) times. Two of these concerts next to each other: 2 × 10^(11), log is 11.3, so 113 dB. Not 220! That's why "3 dB more" is a really big thing for your ears.

## Coffee

Newton's law: T = room + (start − room) × b^(t). Pour a cup, measure at once and after 10 minutes, and calculate b. Now predict: when is it at 40 °C? Set an alarm and check with a thermometer. How many minutes were you off? If you put milk in first, does b change?

## For the course

"Solve exponential equations in one variable by determining a common base ... and by using logarithms," and "recognize that ... extraneous roots" may appear: that's MHF4U word for word, more or less. In the test, write one line for the check. "x = −2 rejected, since log of a negative number is undefined" is worth a mark.
