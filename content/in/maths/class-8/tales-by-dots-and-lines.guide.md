## Everybody earns ₹40,000. Really?

A small workshop has five people. Four earn ₹18,000, ₹20,000, ₹20,000 and ₹22,000 a month. The owner takes ₹1,20,000. The advertisement says: “Average pay ₹40,000!”

The sum is ₹2,00,000, divided by 5 that is ₹40,000. The advertisement does not lie. But **nobody** earns anything near ₹40,000. The median, the middle one in the row, is ₹20,000, and it tells you much better what a new worker may expect.

One extreme value pulls the mean along like a kite on a string. The median stays where it is. Even if the owner took ten times as much, it would still be ₹20,000.

## The mean is a balance point

Put equal weights on a ruler at 2, 3 and 10. Where do you have to support it so that it does not tip? At the mean, which is 5.

!line 0 12 1 2 3 5 10

| Value | Distance from 5 |
| 2 | 3 to the left |
| 3 | 2 to the left |
| 10 | 5 to the right |

Left 3 + 2, right 5. They are equal, and they always are. That gives a fine shortcut for ugly numbers.

::: Mean without a long sum
? 198, 203, 205, 194
Guess 200 and write down the distances: −2, +3, +5, −6
Together they make 0
= The mean is 200
:::

If the distances had made 8, you would share 8 among the four values, and the mean would be 202.

What happens if one more value comes in? If it is **above** the mean, the mean rises. If it is exactly the mean, nothing moves. That is how a batter knows what the next innings has to be.

::: The last match
? Smriti averages 42 runs in 4 innings. What does she need in the fifth for an average of 45?
4 × 42 = 168, and 5 × 45 = 225
225 − 168
= 57 runs
:::

## When values come in bundles

Thirty balls of an innings, counted by the runs that were scored:

| Runs | Balls | Runs in all |
| 0 | 10 | 0 |
| 1 | 12 | 12 |
| 2 | 3 | 6 |
| 4 | 4 | 16 |
| 6 | 1 | 6 |

There are 40 runs from 30 balls, so the mean is about 1.33. The trap is to add 0 + 1 + 2 + 4 + 6 = 13 and to divide by 5. But the 0 happened ten times and the 6 only once.

And the median? With 30 balls it lies between number 15 and number 16. The zeros go up to number 10, the ones up to number 22. Both are in the group of ones, so the median is 1.

## Lines tell what happened in between

A bar graph compares **things**: mangoes, bananas, guavas. A line graph follows **one thing through time**.

!trend 0 10 40 6_am:18 9_am:24 12:31 3_pm:34 6_pm:29 9_pm:23

- The line is steepest between 9 and 12, so that is when it warms up fastest.
- It falls after 3 o’clock, yet at 6 it is still warmer than at 9 in the morning.
- What was it at 10? About 26 degrees. The line only *suggests* it. Between the dots nobody has measured.

Could you join bananas and guavas with a line? You could, but it would say nothing. There is no value halfway between a banana and a guava.

## The spreadsheet does the adding, you do the thinking

Write your marks into the cells B2 to B7. Then:

| Formula | What it gives |
| `=SUM(B2:B7)` | the total |
| `=AVERAGE(B2:B7)` | the mean |
| `=MEDIAN(B2:B7)` | the middle, without sorting |
| `=MAX(B2:B7)-MIN(B2:B7)` | the range |

Change one number, and everything is recalculated at once. Watch out for empty cells: AVERAGE leaves them out, but a cell with 0 is counted. A test you missed is not a test with zero marks.

## How a graph can cheat

Newspapers and phones are full of infographics. Four questions protect you:

1. Does the axis begin at 0? If it begins at 95, then 96 and 98 look as if one were three times the other.
2. Are the steps equal? 2010, 2020, 2021 with equal spaces is not honest.
3. Is a picture twice as high *and* twice as wide? Then it looks four times as large.
4. Who was asked, and how many?

## Tell a tale of your own

For one week, note the time at which the sun sets where you live, or the number of cars in five minutes at your gate. Draw the graph, and write three sentences below it: one that anybody can read off, one that needs a comparison, and one that is only a guess. Mark the guess honestly as a guess.
