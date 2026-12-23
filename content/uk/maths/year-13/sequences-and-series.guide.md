## Two families

| | Arithmetic | Geometric |
| from one to the next | + d | × r |
| nth term | a + (n − 1)d | arⁿ⁻¹ |
| sum of n terms | {n/2}[2a + (n − 1)d] | {a(1 − rⁿ)//1 − r} |
| for ever | never settles | {a//1 − r}, if \|r\| < 1 |

A **sequence** is the list. A **series** is what you get when you add it up. Read the question again: do they want the 20th *term* or the *sum* of 20 terms?

## You have to be able to prove both sums

::: Arithmetic
? Let L be the last term. Write the sum forwards, and under it backwards.
S = a + (a + d) + … + (L − d) + L
S = L + (L − d) + … + (a + d) + a
In every column: a + L. There are n columns.
2S = n(a + L), and L = a + (n − 1)d
= S = {n/2}[2a + (n − 1)d] ∎
:::

::: Geometric
? Multiply the sum by r. Everything moves one place along.
S = a + ar + ar² + … + arⁿ⁻¹
rS = ar + ar² + … + arⁿ⁻¹ + arⁿ
Subtract: S − rS = a − arⁿ. All the rest is gone.
S(1 − r) = a(1 − rⁿ)
= S = {a(1 − rⁿ)//1 − r} ∎
:::

If |r| < 1, then rⁿ shrinks to nothing, and {a//1 − r} remains. This proof comes up in exams, word for word, again and again.

## Sigma

Σ says: "Put in the numbers one by one, and add." First write out **three terms and the last one**. Then you’ll see which family it is.

::: From 5 to 20
? Σ (3r + 2), from r = 5 to r = 20
17 + 20 + 23 + … + 62
How many? 20 − 5 **+ 1** = 16
{16/2}(17 + 62)
= 632
:::

The "+ 1" is what gets forgotten. From 5 to 20 there are 16 numbers, not 15. Fence posts!

## Finding a and r

::: Two solutions
? The sum to infinity is 27, and the second term is 6. Find r.
{a//1 − r} = 27, so a = 27(1 − r)
ar = 6: 27r(1 − r) = 6
9r² − 9r + 2 = 0, so (3r − 1)(3r − 2) = 0
= r = {1/3} (a = 18) or r = {2/3} (a = 9)
:::

Both work, since both lie between −1 and 1. Always say that you’ve checked it.

::: A recurring decimal
? Write 0.454545… as a fraction.
a = 0.45, r = 0.01
{0.45//0.99}
= {5/11}
:::

::: A ball
? A ball falls from 2 m. Each time it bounces back to 60% of the height. How far does it travel altogether?
Down 2. Then up and down: 2 × (1.2 + 0.72 + …)
2 × {1.2//1 − 0.6} = 6
= 8 m
:::

Infinitely many bounces, but only 8 metres. Watch out for the first fall. It has no "up".

## Saving

::: Every year
? On each 1st January you pay £200 into an account with 4%. What do you have at the end of the 10th year?
The last £200 grows for 1 year, the first for 10.
200(1.04 + 1.04² + … + 1.04¹⁰)
a = 208, r = 1.04, n = 10: {208(1.04¹⁰ − 1)//0.04}
= £2,497.27
:::

::: When will it be £5,000?
? {208(1.04ⁿ − 1)//0.04} > 5,000
1.04ⁿ > 1.9615
n > {ln 1.9615//ln 1.04} = 17.2
= At the end of the 18th year
:::

Try it with 45 years instead of 18: over £25,000, and you’ve paid in 9,000. That’s why people tell you to start a pension early.

## Term by term

A **recurrence** tells you how to get from one to the next: uₙ₊₁ = f(uₙ).

- **increasing**: each one is larger than the one before.
- **periodic**: after a while it repeats.

::: Going round
? u₁ = 3 and uₙ₊₁ = 1 − {1//uₙ}. Find u₁₀₀.
3, {2/3}, −{1/2}, 3, {2/3}, …
The period is 3. 100 = 33 × 3 + 1.
= u₁₀₀ = u₁ = 3
:::

So if somebody asks for the 100th term of a strange recurrence, don’t panic. Calculate five of them and look.

## The sum that fools everyone

1 + {1/2} + {1/3} + {1/4} + {1/5} + …

The terms shrink to nothing. So the sum must settle down, mustn’t it? A thousand terms make about 7.5, and a million only about 14.4. But in the 14th century Nicole Oresme in Paris saw through it:

{1/3} + {1/4} is more than {2/4}. {1/5} + {1/6} + {1/7} + {1/8} is more than {4/8}. The next eight together are more than {8/16}. So you can collect a new *half* as often as you like. **The sum grows beyond every limit.** It’s just incredibly slow.

You can feel it on your desk. Pile up books so that each one sticks out over the next: the top one by {1/2} of a book, the next by {1/4}, then {1/6}, {1/8} … With four books the top one lies *completely* beyond the edge of the table, because {1/2} + {1/4} + {1/6} + {1/8} is more than 1. In theory you could go as far out as you like. In practice you’ll need patience, and a lot of identical books.
