## Fifty numbers, five stops

Nobody can look at a list of 50 test scores and see what is going on. A box plot walks through the sorted list and stops only five times: at the start, after a quarter, at half, after three quarters, and at the end.

!box 40 100 10 Class:45,65,75,85,100 | Each of the four parts holds about a quarter of the students.

Now the most important sentence of this page: a long part does **not** hold more people. Every part has the same number of people, about 25 percent. A long part only means that these people are spread out. A short part means that they are close together.

So in this class, a quarter of the students scored from 45 to 65, and just as many from 65 to 75.

## Find the five numbers

::: An even number of values
? 12, 5, 9, 20, 7, 15, 10, 8
Sort: 5, 7, 8, 9, 10, 12, 15, 20.
Median: between 9 and 10, so 9.5.
Lower half 5, 7, 8, 9: Q1 = 7.5. Upper half 10, 12, 15, 20: Q3 = 13.5.
= 5, 7.5, 9.5, 13.5, 20
:::

With an odd number of values, the median is one of the numbers. Leave it out of both halves. For 9 values, each half has 4.

A good habit: cross off the values in pairs, one from the left and one from the right, until one or two are left in the middle. That way you cannot miscount.

## How far away is too far?

The box is the normal area. Its length is the IQR. A value that is more than one and a half boxes away from the box is called an outlier.

::: Build the fences
? In the class above, is a score of 30 an outlier?
IQR: 85 − 65 = 20. One and a half times 20 is 30.
Lower fence: 65 − 30 = 35. Upper fence: 85 + 30 = 115.
= Yes, because 30 is below 35.
:::

Measure from the **box**, not from the median. And an outlier is not automatically a mistake. Maybe somebody was sick on the day of the test. You check it, you do not just delete it.

## One rich neighbor

Nine people in a café earn about $50,000 a year. Somebody with an income of a billion dollars walks in. Now the *mean* income in the café is about 100 million dollars. The *median* is still $50,000.

That is why news reports use the median for incomes and house prices. The mean is pulled toward extreme values, and the median hardly moves.

| Shape | Long tail | Mean and median |
| skewed right | on the right side | the mean is larger |
| skewed left | on the left side | the mean is smaller |
| symmetric | none | about equal |

Spread works the same way. The range and the standard deviation react to an outlier, the IQR does not. So the pairs are: median with IQR for skewed data, and mean with standard deviation for symmetric data.

## Standard deviation: the usual distance from the mean

::: Step by step
? Find the standard deviation of 4, 6, 7, 11.
Mean: 28 ÷ 4 = 7.
Distances from the mean: −3, −1, 0, 4. Their squares: 9, 1, 0, 16.
Mean of the squares: 26 ÷ 4 = 6.5. Root: √6.5 ≈ 2.55.
= about 2.55
:::

Why the squares? Without them, the distances always add up to 0: −3 − 1 + 0 + 4 = 0. Squaring makes them all positive, and the root at the end brings back the normal unit.

Here you divided by the number of values. If the data is only a sample from a larger group, one divides by one less. A calculator shows both, as σ and s. Look at which one your class uses.

You will rarely calculate it by hand. But you must be able to compare.

| Data | Mean | Standard deviation |
| 10, 10, 10, 10 | 10 | 0 |
| 9, 10, 10, 11 | 10 | small, about 0.7 |
| 0, 5, 15, 20 | 10 | large, about 7.9 |

All three have the same mean. Only the spread tells them apart.

## Everybody gets five extra points

The teacher adds 5 points to each score. The whole box plot moves 5 to the right. Mean, median, and quartiles go up by 5. But the distances between the students stay the same, so range, IQR, and standard deviation do **not** change.

If she doubles all scores instead, everything doubles, the distances too.

## Compare two groups

!box 0 60 10 Bus_A:5,15,20,25,35 Bus_B:0,5,20,40,55 | Minutes of waiting. The medians are equal, but the buses are not.

A complete answer has two sentences, one about the **center** and one about the **spread**, and both talk about the story. "Both buses have a median wait of 20 minutes. Bus A is more reliable, because its IQR is 10 minutes, and Bus B has an IQR of 35 minutes." Numbers without the word *minutes* or *reliable* usually lose points.
