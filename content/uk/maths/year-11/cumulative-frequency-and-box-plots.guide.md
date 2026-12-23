## Counting "so far"

A frequency table tells you how many are *in* each group. **Cumulative** means: how many up to here? Keep adding.

80 runners in a parkrun, times in minutes:

| Time t | Runners | Up to … | Cumulative |
| 15 < t ≤ 20 | 6 | 20 | 6 |
| 20 < t ≤ 25 | 18 | 25 | 24 |
| 25 < t ≤ 30 | 28 | 30 | 52 |
| 30 < t ≤ 35 | 16 | 35 | 68 |
| 35 < t ≤ 40 | 9 | 40 | 77 |
| 40 < t ≤ 45 | 3 | 45 | 80 |

The last number must be the total. If it isn’t 80, add again.

## The curve

Plot each number at the **end** of its group. Why at the end? Only at 25 minutes do you know for certain that all 24 are in. At 22.5 some of them are still running.

!draw 430 250 ; - 50,215 410,215 K 2 ; - 50,215 50,15 K 2 ; c G 3 "M50 215C90 208 95 205 110 200.4C140 192 150 180 170 157C195 128 205 108 230 90C255 72 265 60 290 51C315 41 325 36 350 30C375 25 390 23.5 410 23" ; ~ 50,119 200,119 R 1.8 ; ~ 200,119 200,215 R 1.8 ; ~ 50,167 160,167 B 1.8 ; ~ 160,167 160,215 B 1.8 ; ~ 50,71 257,71 B 1.8 ; ~ 257,71 257,215 B 1.8 ; t 32 28 "80" 14 ; t 32 76 "60" 14 B ; t 32 124 "40" 14 R ; t 32 172 "20" 14 B ; t 50 234 "15" 14 ; t 110 234 "20" 14 ; t 170 234 "25" 14 ; t 230 234 "30" 14 ; t 290 234 "35" 14 ; t 350 234 "40" 14 ; t 404 234 "45" 14 | A long, lazy S. Across to the curve, then down.

It starts on the axis at 15 (0 runners), and it can *never* go down.

::: Read off
? Find the median and the quartiles.
Median: 40 is half of 80. Across from 40, down: about 27.5
Lower quartile, 20: about 24. Upper, 60: about 32
= Median 27.5 min, IQR 32 − 24 = 8 min
:::

It’s an *estimate*. We don’t know the single times, only the groups.

::: How many were slower than 33 minutes?
? Go up from 33 and across: about 62.
80 − 62
= About 18
:::

The curve always gives you the number **up to** there. For "more than" you have to subtract.

::: Pass marks
? The fastest 15% get a prize. What was the slowest time that won one?
15% of 80 = 12. Across from 12
= About 22 min
:::

## Box plots: five numbers, one picture

Smallest, lower quartile, median, upper quartile, largest.

!draw 430 190 ; - 60,45 100,45 G 3 ; r 100 25 85 40 H+G ; - 185,45 325,45 G 3 ; - 135,25 135,65 G 3.5 ; - 60,33 60,57 G 3 ; - 325,33 325,57 G 3 ; - 120,115 195,115 O 3 ; r 195 95 50 40 F+O ; - 245,115 285,115 O 3 ; - 215,95 215,135 O 3.5 ; - 120,103 120,127 O 3 ; - 285,103 285,127 O 3 ; - 50,160 400,160 K 2 ; - 50,155 50,165 K 2 ; - 150,155 150,165 K 2 ; - 250,155 250,165 K 2 ; - 350,155 350,165 K 2 ; t 50 182 "10" 14 ; t 150 182 "20" 14 ; t 250 182 "30" 14 ; t 350 182 "40" 14 ; t 380 50 "Park A" 14 G ; t 380 120 "Park B" 14 O | How long people stay in two car parks, in minutes.

In each of the four parts there’s **a quarter** of the people. A long piece doesn’t mean "many people". It means that they’re spread out. That’s the thing which nearly everybody gets wrong at first.

## Compare them

You always need **two** sentences. One about the middle, one about the spread. And both *in the context*.

::: Two marks each
? Compare the two car parks.
Medians: A 18.5, B 26.5. IQR: A 8.5, B 5.
= 1. On average people stay longer in B (26.5 min against 18.5). 2. The times in B are more consistent, because the IQR is smaller (5 against 8.5).
:::

"B has a larger median" alone isn’t enough. What does that *mean* for the car park?

## Why not the range?

A stays from 11 to 37.5 minutes. But perhaps only *one* person stayed that long. The range is made of the two strangest values. The IQR takes the middle half and doesn’t care about them.

::: Outliers
? A value counts as an outlier if it’s more than 1.5 × IQR above the upper quartile. Is 37.5 one in car park A? (UQ = 23.5)
23.5 + 1.5 × 8.5 = 36.25
= Yes
:::

This rule comes from John Tukey, who invented the box plot around 1970. Someone asked him, "Why 1.5?" He’s supposed to have said: "Because 1 is too small and 2 is too large."

## With a short list

::: Eleven numbers
? 3, 5, 6, 8, 9, 11, 12, 15, 17, 20, 24
Median: the 6th: 11. Lower half: 3, 5, 6, 8, 9. Upper: 12, 15, 17, 20, 24.
= LQ 6, UQ 17, IQR 11
:::

For a list with n numbers, the ¼(n + 1)th is the lower quartile. For a big curve n ÷ 4 is good enough.

## What the shape says

- The S is steep in the middle: many people close together, small IQR.
- The box is on the left with a long whisker on the right: most are low, a few very high. House prices and salaries look like that. So when a newspaper reports "average pay", ask: the mean or the median? The mean is pulled up by a few very rich people.
