## The question behind the word

log₂ 8 asks: *2 to the power of what is 8?* Answer 3. A log **is** an exponent.

y = log_b(x) ⇔ bʸ = x, for b > 0, b ≠ 1 and **x > 0**.

| Exponential form | Log form |
| 3² = 9 | log₃ 9 = 2 |
| 2⁻³ = {1/8} | log₂ {1/8} = −3 |
| 10⁰ = 1 | log 1 = 0 |

"log" without a base means base 10. Rewriting one form into the other solves half of all questions.

## How far does the syllabus go?

In CAPS the log is there for the *inverse of the exponential function*, for its graph, and for finding n in finance. Long exercises with log laws are not the aim. Useful are:

- log x + log y = log xy
- log x − log y = log({x//y})
- log xⁿ = n log x
- change of base: log₂ 5 = {log 5//log 2}

log(x + y) has no law. And {log 8//log 2} is 3, not log 4.

## The graph

!fn -4 6 -4 6 1 1 2^x log(x)/log(2) x | y = 2ˣ and its mirror image y = log₂ x.

| | y = 2ˣ | y = log₂ x |
| intercept | (0; 1) | (1; 0) |
| asymptote | y = 0 | x = 0 |
| domain | ℝ | x > 0 |

For 0 < b < 1 the log curve falls. Note how slowly it climbs: to reach the height 10 you must go to x = 1 024.

## Inequalities from the graph

*log₂ x ≤ 3.* x = 8 at the height 3, so 0 < x ≤ 8. Forgetting the **0 <** is the standard mistake, as the log does not exist on the left of 0.

## In finance

::: Money doubles at 3% a year. How long?
? n stands in the exponent.
2 = 1,03ⁿ
n = {log 2//log 1,03}
= about 23,4 years
:::

Do not cancel "log". Type it exactly like this and round at the end. For full years go up to the next one.

## Hear the logarithm

Our ears count in powers. Each octave on a keyboard *doubles* the frequency: A is 110, 220, 440, 880 Hz. The number of octaves above 110 is log₂({f//110}). Play or sing notes with a tuning app on your phone and note their frequency. Calculate the octaves above 110, and multiply by 12: this is the number of keys on the piano between them. Check it on a keyboard or an online piano. How many keys lie between 440 and 660 Hz (about 7)? Look up two more scales with logs: pH in Physical Sciences and earthquake magnitude. How many times stronger is the swing at magnitude 7 than at 5?
