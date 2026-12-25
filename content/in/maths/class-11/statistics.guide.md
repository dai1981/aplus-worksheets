## Two batters with the same average

Ten innings each, in a school league:

| Player | Scores | Mean |
| Aditi | 53, 46, 48, 50, 53, 53, 58, 60, 57, 52 | 53 |
| Bhavna | 30, 91, 0, 64, 42, 80, 30, 5, 117, 71 | 53 |

The mean says they are equal. The captain laughs. She would send Aditi in when a steady 50 is needed, and Bhavna when only a miracle helps. What the mean hides is the **spread**, and this chapter measures it.

!box 0 120 20 Aditi:46,50,53,57,60 Bhavna:0,30,53,80,117 | Each bar runs from the lowest to the highest score; the box holds the middle half of the innings

The range is quick: 60 − 46 = 14 against 117 − 0 = 117. But it looks at two innings only and forgets the other eight.

## Why not just add the deviations?

Take Aditi’s first four: 53 − 53 = 0, 46 − 53 = −7, 48 − 53 = −5, 50 − 53 = −3. Add all ten and you get 0. That is no accident; the mean is the balance point, so plus and minus always cancel. There are two ways out.

!flow deviations add up to 0 ; drop the signs: mean deviation ; or square them: variance ; root: standard deviation | Two ways to stop plus and minus from cancelling

## Mean deviation

::: About the mean, for Aditi
? Take |x − 53| for every score
0, 7, 5, 3, 0, 0, 5, 7, 4, 1
Sum: 32
32 ÷ 10
= 3.2 runs
:::

For Bhavna the same work gives 316 ÷ 10 = 31.6. Now the difference has a number.

The deviation may be taken from the median too; for any data the sum of |x − a| is **smallest** when a is the median. Read the question: “about the mean” or “about the median”?

With class intervals, use the class marks. For the median class find l, N/2, C, f and h first; the formula is the one from Class 10.

## Variance: the definition and the shortcut

σ² = Σ(x − x̄)²/n. If the mean is not a whole number, that is ugly. Multiply out and it becomes kinder.

::: Deriving the shortcut
? Σ(x − x̄)² = Σx² − 2x̄ Σx + n x̄²
Σx = n x̄, so the middle is −2n x̄²
Σ(x − x̄)² = Σx² − n x̄²
= σ² = Σx²/n − x̄²
:::

*Mean of the squares minus square of the mean.* The order matters; the other way round you get a negative number, and a variance is never negative.

::: 6, 8, 10, 12, 14, 16, 18, 20, 22, 24
? Mean, variance, standard deviation
Σx = 150, x̄ = 15
Σx² = 2580
σ² = 258 − 225 = 33
= σ = √33 ≈ 5.74
:::

Why the root at the end? If x is in kg, the variance is in kg². The root brings you back to kg, so that you can compare it with the data.

## Frequencies and step deviation

For a table with h = 10 and assumed mean A = 65, put y = (x − 65)/10. Small numbers, small mistakes.

| Marks (class mark x) | f | y |
| 30–40 (35) | 3 | −3 |
| 40–50 (45) | 7 | −2 |
| 50–60 (55) | 12 | −1 |
| 60–70 (65) | 15 | 0 |
| 70–80 (75) | 8 | 1 |
| 80–90 (85) | 3 | 2 |
| 90–100 (95) | 2 | 3 |

::: Calculate with y, then go back
? N = 50
Σfy = −9 − 14 − 12 + 0 + 8 + 6 + 6 = −15
Σfy² = 27 + 28 + 12 + 0 + 8 + 12 + 18 = 105
x̄ = 65 + 10 × (−15/50) = 62
Variance of y: 105/50 − (−15/50)² = 2.1 − 0.09 = 2.01
Variance of x = 100 × 2.01
= 201, and σ ≈ 14.18
:::

Going back, the mean needs both the shift 65 and the factor 10. The variance needs only the factor, and squared: 10² = 100.

## Shift and stretch

If the teacher gives everyone 5 grace marks, the whole class moves to the right. Nobody comes nearer to anybody else: x̄ rises by 5, σ stays.

If all marks are doubled, the gaps double: x̄ and σ are both multiplied by 2, the variance by 4. For y = ax + b, σ becomes |a|σ.

::: A wrong entry
? For 100 observations the mean was 40 and σ was 5.1. One value 40 had been copied as 50. Find the correct values.
Wrong Σx = 4000, correct Σx = 4000 − 50 + 40 = 3990, mean 39.9
Wrong Σx² = 100 × (5.1² + 40²) = 162601
Correct Σx² = 162601 − 2500 + 1600 = 161701
σ² = 1617.01 − 39.9² = 1617.01 − 1592.01 = 25
= Mean 39.9, σ = 5
:::

The key is Σx² = n(σ² + x̄²), the shortcut read from right to left.

## Which measure when?

- **Range**: a quick look, for example the day’s temperatures.
- **Mean deviation**: easy to explain, but |x| is awkward in further algebra.
- **Standard deviation**: the one that science, quality control and stock markets use.

A Class 11 answer should also end with a sentence in words, such as “Aditi is the more consistent player, since her σ is smaller.” The number alone does not answer the question.

**Collect your own.** Note on ten school days how many minutes you need from home to the gate. Find x̄ and σ. If you want to be late hardly ever, how many minutes before the bell should you leave: x̄, x̄ + σ or x̄ + 2σ?
