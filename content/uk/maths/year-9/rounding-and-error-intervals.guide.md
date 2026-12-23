## Behind each number hides an interval

"I live 3 miles from school." Is it exactly 3? No. It could be 2.7 or 3.3. When a number has been **rounded**, many numbers could be behind it. All of them together are the *error interval*.

::: To the nearest whole number
? A pumpkin weighs 7 kg, to the nearest kg. What could it weigh?
Half a kg down: 6.5. Half a kg up: 7.5.
= 6.5 ≤ w < 7.5
:::

!ineq 5 9 >= 6.5 < 7.5 | 6.5 belongs to it. 7.5 does not, because it would be rounded up to 8.

**The rule: go half a step down and half a step up.**

| Rounded to | Step | Half a step |
| nearest 100 | 100 | 50 |
| nearest 10 | 10 | 5 |
| nearest whole | 1 | 0.5 |
| 1 decimal place | 0.1 | 0.05 |
| 2 decimal places | 0.01 | 0.005 |

## Why ≤ on the left and < on the right?

Because 6.5 is rounded *up* to 7. So it belongs. 7.5 is rounded up to 8. So it doesn’t.

"Shouldn’t I write 7.49, then?" No. 7.495 also rounds to 7. And 7.4999. There is no largest number. So we write **< 7.5** and say that 7.5 is the *upper bound*, although it’s never quite reached.

## Significant figures

Begin to count at the first digit that isn’t zero.

::: Three numbers, 2 significant figures
? Round 48,372 and 0.006951 and 3.04.
48|372 → 48,000. Fill up with zeros!
0.0069|51 → 0.0070. Keep the last zero: it’s the second figure.
3.0|4 → 3.0
= 48,000, 0.0070 and 3.0
:::

Many people write 48 instead of 48,000. Imagine that with your pay!

::: Error interval with significant figures
? 0.36 has been rounded to 2 significant figures.
The last figure stands for hundredths. Step 0.01, half a step 0.005.
= 0.355 ≤ x < 0.365
:::

::: Careful with large numbers
? A town has 80,000 people, to 1 significant figure.
Step: 10,000. Half a step: 5,000.
= 75,000 ≤ p < 85,000
:::

"80,000 to 2 significant figures" would be 79,500 to 80,500. The number is the same, but the *accuracy* is not. So you must say how it was rounded.

## Truncating: simply cutting off

Your age is truncated! With 14 years and 11 months you say "14". Nobody rounds up.

::: 14 years old
? What can the real age a of someone be, who says "I’m 14"?
= 14 ≤ a < 15
:::

When something is truncated, the number itself is the smallest, and you go up a **whole** step. Compare: 5.8 *rounded* to 1 d.p. is 5.75 ≤ x < 5.85. But 5.8 *truncated* is 5.8 ≤ x < 5.9.

## Counting is different

"About 200 people came, to the nearest 10." That’s 195 ≤ n < 205. But there are no half people. So the largest number is **204**. With things that you *count*, there is a largest one.

## When errors grow

::: A carpet
? A room measures 4 m by 3 m, to the nearest metre. What is the smallest and the largest area it could have?
Smallest: 3.5 × 2.5 = 8.75
Largest: 4.5 × 3.5 = 15.75
= From 8.75 m² up to 15.75 m². Not just "12"!
:::

The largest is nearly twice the smallest. So measure to the cm before you order a carpet.

::: Four fence panels
? A panel is 1.8 m, to 1 decimal place. What’s the upper bound for 40 panels?
40 × 1.85
= 74 m
:::

"40 × 1.8 is 72, plus 0.05" would be wrong. The error is made forty times.

::: Subtract with care
? A plank of 2.40 m, to the nearest cm. You saw off 1.10 m, to the nearest cm. What is the *longest* that can be left?
Longest plank, shortest piece: 2.405 − 1.095
= 1.31 m
:::

For the largest **difference** you need large − *small*. For the largest **quotient**, large ÷ *small*.

## How many figures are sensible?

A pupil measures a table with a ruler, 1.2 m by 0.7 m, and writes down the length of its diagonal: 1.389244399 m. That’s a billionth of a metre, thinner than any hair! Your answer can’t be better than your measurements. Usually 3 significant figures are fine, and angles get 1 decimal place.

## Rounded too early

::: The same sum twice
? A circle has an area of 50 cm². Find its circumference.
With r rounded to 4: 2 × π × 4 = 25.1
With the full number: r = √(50 ÷ π) = 3.989...
= 25.07 cm. For 1 decimal place it’s the same here, but for larger numbers it won’t be.
:::

Use the ANS key, or the memory. Round once, at the very end.

## The expensive half penny

In the 1980s the stock exchange in Vancouver started an index at 1,000 points. Again and again the computer cut off the last decimals instead of rounding. After 22 months it showed about 520. The right number was over 1,000! Nearly half of the value had disappeared, thousands of tiny pieces at a time.
