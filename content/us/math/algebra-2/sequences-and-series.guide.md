## A boy adds up to 100

A teacher wanted some quiet and told his class to add all numbers from 1 to 100. One boy had the answer in a minute. His name was Carl Friedrich Gauss, and he became one of the greatest mathematicians of all time.

He did not add from left to right. He took the first and the last: 1 + 100 = 101. Then the second and the second last: 2 + 99 = 101. Again and again 101, fifty times. 50 × 101 = 5,050.

That is the entire formula for an arithmetic series: **how many pairs, times the sum of one pair**.

S = {n/2} × (first + last)

## The last term first

::: How large is the last one?
? Add the first 25 terms of 7 + 11 + 15 + …
From the first to the 25th term there are **24** steps of 4.
Last term: 7 + 24 × 4 = 103.
S = {25/2} × (7 + 103) = 12.5 × 110.
= 1,375
:::

::: How many terms?
? Add 8 + 13 + 18 + … + 93.
Steps: (93 − 8) ÷ 5 = 17. So there are **18** terms.
S = 9 × 101.
= 909
:::

The number of terms is always one more than the number of steps, just as a fence with 17 gaps has 18 posts. If you use 17, you are one term short.

It does not matter that 25 is an odd number. 12.5 pairs simply means that one number in the middle stays alone, and it is half a pair.

## Reading the big Σ

The Greek letter Σ is a short way to say "add up". Below it stands where k starts, above it where k ends, and behind it what to calculate each time.

::: Write it out
? Evaluate the sum of 3k − 1 for k = 2 to 6.
k = 2: 5. k = 3: 8. k = 4: 11. k = 5: 14. k = 6: 17.
= 55
:::

How many terms are there from 2 to 6? Five: 6 − 2 **+ 1**.

If the expression has the form (number) × k + (number), it is arithmetic, and Gauss's trick works. If k is in the exponent, it is geometric.

## Geometric: shift and subtract

With 3 + 6 + 12 + 24 + 48, pairs do not help. But there is another trick. Double everything, and write it below.

S = 3 + 6 + 12 + 24 + 48

2S = 6 + 12 + 24 + 48 + 96

Subtract: almost everything disappears. 2S − S = 96 − 3 = 93.

Now the same with letters, for n terms that start with a.

S = a + ar + ar^2 + … + ar^(n−1)

rS = ar + ar^2 + … + ar^(n−1) + ar^n

Subtract the second line from the first. Every term in the middle appears in both lines, so only two are left: S − rS = a − ar^n.

Take out S on the left and a on the right: S(1 − r) = a(1 − r^n). The last step is to divide by 1 − r. This is not allowed if r = 1, but then you do not need a formula: all terms are equal, and S = n × a.

In general, with the factor r: S = a × {1 − r^n//1 − r}, where a is the first term.

::: A finite one
? Add the first 8 terms of 5 + 15 + 45 + …
a = 5, r = 3, n = 8. 3^8 = 6,561.
S = 5 × {1 − 6,561//1 − 3} = 5 × {−6,560//−2} = 5 × 3,280.
= 16,400
:::

If r is greater than 1, turn both signs around: {r^n − 1//r − 1}. It is the same number, but without the minus signs.

## Can infinitely many numbers have a sum?

Walk toward a wall. First half of the way, then half of the rest, then half of the rest again.

!strip 1/2:8 1/4:4 1/8:2 -:2 | Each piece is half of the rest. The strip never overflows.

{1/2} + {1/4} + {1/8} + … comes as close to 1 as you like, and never passes it. So we say that the sum **is** 1.

This only works when the terms shrink toward zero, so when r is between −1 and 1. Then r^n vanishes, and the formula becomes very short:

S = {a//1 − r}

::: It exists
? Find 20 + 12 + 7.2 + …
r = 12 ÷ 20 = 0.6. This is less than 1.
S = 20 ÷ 0.4.
= 50
:::

::: It does not exist
? Find 4 + 6 + 9 + …
r = 1.5. The terms get larger and larger.
= There is no sum.
:::

The formula would give 4 ÷ (−0.5) = −8, a negative number from nothing but positive ones. It does not warn you. So check r **before** you use it.

## Repeating decimals

::: A fraction from a series
? Write 0.272727… as a fraction.
0.27 + 0.0027 + 0.000027 + …
a = 0.27 and r = 0.01.
S = {0.27/0.99} = {27/99}.
= {3/11}
:::

And 0.999…? a = 0.9 and r = 0.1, so S = 0.9 ÷ 0.9 = 1. Exactly 1, not "almost".

## Which kind is it?

| Look at the terms | Kind | Tool |
| always the same difference | arithmetic | {n/2}(first + last) |
| always the same quotient, a last term | geometric | a × {1 − r^n//1 − r} |
| always the same quotient, no end | infinite geometric | {a//1 − r}, only if \|r\| < 1 |

And read the question twice. "How much does he save **in** week 20?" asks for one term. "How much has he saved **after** 20 weeks?" asks for the sum.

## A bouncing ball

A ball falls from 2 m, and each time it bounces back to 70 percent of the height. How far does it travel in all? Down: 2 + 1.4 + 0.98 + … = 2 ÷ 0.3 = 6.67 m. Up: the same without the first 2 m, so 4.67 m. Together about 11.3 m. Infinitely many bounces, and still a way that you could walk in ten seconds.
