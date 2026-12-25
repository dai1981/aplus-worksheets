## Two bowlers, one mean

Ahmad scores 118, 120, 122. Ben scores 80, 120, 160. Both have the mean 120. Whom would you send to a competition in which one bad game means the end? The mean hides the most important thing. We need a number for "how far from the mean, typically".

## Build it yourself

Add up the distances from the mean: −40 + 0 + 40 = 0. Always zero, for any data. (The mean is the balance point.) So get rid of the signs by **squaring**:

1. Deviation from the mean: x − x̄
2. Square it
3. Take the mean of the squares (this is the variance)
4. Take the root, so that the unit is points again and not "square points"

SD = √({Σ(x − x̄)^2//n})

::: Ben and Ahmad
? Find both standard deviations.
Ben: 3200 ÷ 3 ≈ 1066.7, then the root
Ahmad: 8 ÷ 3 ≈ 2.667, then the root
= Ben 32.7, Ahmad 1.63 (3 s.f.)
:::

## The shorter formula, derived

Σ(x − x̄)^2 = Σx^2 − 2x̄Σx + n x̄^2. Since Σx = n x̄, this is Σx^2 − n x̄^2. Divide by n:

SD = √({Σx^2//n} − x̄^2)

In words: "mean of the squares minus square of the mean". It is useful if Σx and Σx^2 are given.

::: From sums
? n = 25, Σx = 450, Σx^2 = 8500
x̄ = 18. {8500/25} = 340
√(340 − 324)
= 4
:::

If you get a negative number under the root, you have mixed up Σx^2 and (Σx)^2.

## Grouped data

With frequencies: SD = √({Σfx^2//Σf} − x̄^2), where x is the **mid-value** of the class.

::: Screen time
? Hours: 0 < h ≤ 2: 6, 2 < h ≤ 4: 15, 4 < h ≤ 6: 14, 6 < h ≤ 8: 5
Mid-values 1, 3, 5, 7. Σf = 40
Σfx = 6 + 45 + 70 + 35 = 156, mean 3.9
Σfx^2 = 6 + 135 + 350 + 245 = 736
√({736/40} − 3.9^2) = √3.19
= 1.79 h (3 s.f.)
:::

Σfx^2 is f × x^2, not (fx)^2. Every year this error costs hundreds of marks. The result is an estimate, as the exact values are unknown.

## Use the calculator

In STAT mode enter the values, and the frequencies in a second column. Read x̄ and **σx**. The key sx (or σₙ₋₁) is for a different purpose; do not use it at O-Level. In the exam, still write down Σfx and Σfx^2, so that you get method marks if a digit slips.

## What happens if the data change?

| Change | Mean | SD |
| 5 added to every value | + 5 | unchanged |
| every value doubled | doubled | doubled |
| every value × 1.8, then + 32 (°C to °F) | × 1.8, + 32 | × 1.8 |

Adding shifts the whole group. Nobody comes closer to anybody else. So the spread stays.

::: Adjusted marks
? A test has mean 48 and SD 12. The teacher multiplies each mark by 1.1 and adds 4.
Mean: 48 × 1.1 + 4 = 56.8
SD: 12 × 1.1
= 56.8 and 13.2
:::

::: A new value
? Ten values have mean 20 and SD 3. An eleventh value of exactly 20 comes in. What happens to the SD?
Σ(x − x̄)^2 stays 90, but is divided by 11.
√8.18
= It falls to 2.86.
:::

## Compare in words

- The **mean** says who has more on average.
- The **SD** says who is more consistent. A smaller SD means values closer to the mean.

::: Two machines
? Machine A fills packets of rice with mean 1002 g, SD 1.5 g, machine B with mean 1002 g, SD 6 g. Which one is better?
The same mean, but A varies less.
= A. Its packets are more consistent, fewer of them are too light.
:::

Compare with the IQR: the IQR ignores the extreme quarter at each end, the SD uses every value. So one extreme value makes the SD jump.

## Common mistakes

1. Root forgotten
2. "Bigger SD, so better results"
3. Class ends taken instead of mid-values

## Check yourself

1. Find the SD of 4, 4, 4, 4.
2. Find the SD of 2, 4, 6, 8, 10.
3. n = 50, Σx = 600, Σx^2 = 7650. Find the SD.
4. Lengths have an SD of 2.5 cm. What is it in mm?

*(1: 0. 2: √8 = 2.83. 3: √(153 − 144) = 3. 4: 25 mm)*
