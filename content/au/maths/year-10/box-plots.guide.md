## Darwin and Hobart

How much does it rain in Darwin, and how much in Hobart? Here's roughly what falls in each month, in millimetres, on average over many years.

| | Darwin | Hobart |
| Jan | 428 | 47 |
| Feb | 375 | 40 |
| Mar | 316 | 45 |
| Apr | 104 | 51 |
| May | 21 | 46 |
| Jun | 2 | 54 |
| Jul | 1 | 53 |
| Aug | 5 | 52 |
| Sep | 16 | 53 |
| Oct | 71 | 61 |
| Nov | 142 | 54 |
| Dec | 251 | 56 |

You could compare the averages: about 144 mm and 51 mm a month. But that hides the best part of the story. In Darwin there are months without any rain at all. A box plot shows it at a glance.

!box 0 450 50 Darwin:1,10.5,87.5,283.5,428 Hobart:40,46.5,52.5,54,61 | Average monthly rainfall in mm

## Five numbers

First sort the numbers. Then you need the smallest, the **lower quartile** Q1, the **median**, the **upper quartile** Q3 and the largest. These cut the data into four quarters.

::: Darwin
? 1, 2, 5, 16, 21, 71, 104, 142, 251, 316, 375, 428
Median: between 71 and 104 → 87.5
Lower half 1, 2, 5, 16, 21, 71: middle 10.5
Upper half 104, 142, 251, 316, 375, 428: middle 283.5
= 1, 10.5, 87.5, 283.5, 428
:::

With an odd number of values the median is one of them. Leave it out of both halves. (Some calculators do it differently, so a quartile can be a little different there. That isn't a mistake.)

## Read the box

The most important sentence: **each of the four parts contains the same number of values: a quarter.**

A long part doesn't mean "there are lots of them". It means that they're *spread out*. In a short part they're crowded together. Darwin's left whisker is very short: three months between 1 and 10.5 mm.

- The **box** holds the middle half.
- Its length is the **interquartile range**: IQR = Q3 − Q1. Darwin: 273. Hobart: 7.5!
- What's right of Q3 is the top 25%.

Why use the IQR when there's the range? Because a single crazy value can stretch the range as much as it likes. The IQR ignores the outer quarters.

## Outliers: where's the limit?

"That value's far away" is a matter of taste. So there's an agreed rule: a value is an outlier if it's more than **1.5 × IQR** outside the box.

::: Is it an outlier?
? Times for a school run (min): 12, 14, 15, 15, 16, 17, 18, 18, 20, 31
Q1 = 15, Q3 = 18, IQR = 3
1.5 × 3 = 4.5
Limits: 15 − 4.5 = 10.5 and 18 + 4.5 = 22.5
= 31 is an outlier.
:::

In the drawing, the outlier becomes a separate cross, and the whisker ends at the last normal value (20). Don't just throw it away! Perhaps someone mistyped 21. Perhaps someone had a cramp. Find out first.

## Comparing: centre, spread, shape

A complete answer says something about each of these, in the words of the question:

> **Centre:** In a typical month Darwin gets more rain, with a median of 87.5 mm against 52.5 mm. **Spread:** In Darwin it varies enormously from month to month (IQR 273 mm), but in Hobart hardly at all (IQR 7.5 mm). **Shape:** Darwin is positively skewed: the right part of the box and the right whisker are longer than the left ones.

If two boxes don't overlap at all, there's a clear difference. If they overlap almost entirely, be careful with big claims.

What you can't see in a box plot: *how many* values there are, the mean, and whether there are two peaks. A histogram shows those better. And you can't see *when* it rains either.

## Large data: the cumulative curve

With 200 results nobody wants to sort them by hand. You have a table with groups, and you add up as you go along: "How many up to here?"

| Mark | Number | Up to here |
| 0–20 | 8 | 8 |
| 20–40 | 30 | 38 |
| 40–60 | 74 | 112 |
| 60–80 | 62 | 174 |
| 80–100 | 26 | 200 |

Plot the totals at the **upper** end of each group: (20, 8), (40, 38) and so on. You get an S-shaped curve.

!trend 0 50 200 0:0 20:8 40:38 60:112 80:174 100:200 | Students with *up to* this mark

Now go across from 100 for the median (about 57), from 50 for Q1 (about 43) and from 150 for Q3 (about 72). These are estimates, because we don't know the exact marks inside a group.

::: The other way round
? How many scored more than 70?
At 70, the curve's at about 143.
200 − 143
= about 57 students
:::

In general, a **percentile** tells you what percentage is below. The baby at the health centre who's on the 75th percentile for length is longer than 75% of babies of the same age. That's simply Q3.

## A human box plot

Everyone in the class lines up by height. The two outside stand at the ends. The one in the middle is the median, and the middles of the two halves are the quartiles. A long rope around the middle group is the box. Now the tallest one stands on a chair. Which of the five numbers change? What happens to the box?

## For parents and carers

You may know box plots from NAPLAN reports: your child's result is shown against a bar for the middle 60% of students in the country. (So not quite 50%, as here.) Take out an old report and let your child explain it to you: where's the national average? What does the length of the bar mean?
