## Too good to be believed

In the 1850s, surveyors in India worked out the height of a far-off mountain that we now call Everest. The story goes that the answer came out at exactly **29,000 feet**. They were unhappy. Everyone would think it was only a rough guess! So they published 29,002.

It is a good story because it shows a real problem. When you read a number, you want to know: *how exactly did they measure?*

## Which figures count?

**Significant figures** begin at the first digit that is not 0.

| Number | How many? | To 2 s.f. |
| 0.00507 | 3 | 0.0051 |
| 6,349 | 4 | 6,300 |
| 2.996 | 4 | 3.0 |
| 500.203 | 6 | 500 |

Zeros in the middle count. Zeros in front do not. A zero at the end of a decimal, as in 3.0, does count: it says "I really measured this".

## What can the real number be?

A plank is 240 cm long, "to the nearest 10 cm". The real length is not known. But it cannot be just anything.

!draw 440 110 ; > 30,60 420,60 K ; - 130,60 310,60 G 6 ; o 130 60 8 G ; o 310 60 8 white+G ; - 220,50 220,70 K 2 ; t 130 92 "235" 16 ; t 220 92 "240" 16 ; t 310 92 "245" 16 ; t 220 34 "all these round to 240" 14 G | Half of a step down, half of a step up.

::: The error interval
? Rounded to 10, so half of that is 5
= 235 ≤ L < 245
:::

Why ≤ on the left and < on the right? 235 itself is rounded up to 240, so it belongs. 245 is rounded to 250, so it does not. But 244.99999 does! That is why you must not write "up to 244".

::: The same for decimals
? x = 29.7 to 1 decimal place
One step is 0.1. Half is 0.05
= 29.65 ≤ x < 29.75
? m = 1,700 to the nearest 100
= 1,650 ≤ m < 1,750
? n = 6,000 to 1 significant figure
The step is 1,000
= 5,500 ≤ n < 6,500
:::

Always ask first: *how big is one step?* 1,700 to the nearest **10** would be a very different interval.

## Cutting off is not rounding

When you are 13 years and 364 days old, you say "13". Nobody rounds up their age! Here the end is simply cut off. That is called **truncation**.

::: Age and calculators
? "She is 13."
= 13 ≤ age < 14
? A display shows 2.6, and the rest was cut off.
= 2.6 ≤ x < 2.7
:::

## Mistakes grow when you calculate

A rectangle is measured as 8 cm by 5 cm, both to the nearest cm.

::: The smallest and the biggest it can be
? Lower bound: 7.5 × 4.5
= 33.75 cm²
? Upper bound: 8.5 × 5.5
= 46.75 cm²
:::

You would have said 40. But it could be 34 or nearly 47! So it would be silly to give such an area with two decimal places.

::: With division, cross over
? 100 m (to the nearest metre) in 12.5 s (to the nearest 0.1 s). What is the highest speed possible?
Most distance ÷ *least* time: 100.5 ÷ 12.45
= 8.07 m/s
? And the lowest?
99.5 ÷ 12.55
= 7.93 m/s
:::

| You want the biggest | Take |
| a + b, a × b | biggest and biggest |
| a − b, a ÷ b | biggest and *smallest* |

## Does it matter?

::: A bridge
? A sign says: maximum 3 tonnes. A van weighs 2.9 t to the nearest 0.1 t.
At most just under 2.95
= Safe
? 40 boxes of 25 kg, to the nearest kg, and the lift takes 1,000 kg
40 × 25 = 1,000. But it might be up to 40 × 25.5 = 1,020
= Not safe!
:::

## Error in per cent

If the real length is 80 cm and you measured 82, then the error is 2 cm. The **percentage error** is {2/80} × 100 = 2.5%. An error of 2 cm in the length of a table is annoying. In a pencil it is absurd. In the distance to Cork it is fantastic.

## Round only at the end

::: Early rounding
? {2/3} of 5,000, worked out with 0.67
= 3,350
? Without rounding
= 3,333.33…, a difference of nearly 17
:::

Keep the full number in the calculator. Round once, in the last line, and say how.

## Check yourself

1. 0.0608 to 2 significant figures *0.061*
2. The error interval of 7.30, to 2 decimal places *7.295 ≤ x < 7.305*
3. The interval for a crowd of 82,000, to the nearest thousand *81,500 ≤ n < 82,500*
4. A square has sides of 6 cm, to the nearest cm. The least area? *30.25 cm²*
5. Why is 4.0 not the same as 4 for a scientist? *4.0 means between 3.95 and 4.05. 4 means between 3.5 and 4.5.*
