## "How many waited less than 6 minutes?"

A frequency table says how many waited between 4 and 6 minutes. The bus company wants to know something else: how many waited **up to** 6 minutes. You simply keep adding.

| Waiting time t (min) | Frequency | Up to | Cumulative |
| 0 < t ≤ 2 | 8 | 2 | 8 |
| 2 < t ≤ 4 | 22 | 4 | 30 |
| 4 < t ≤ 6 | 38 | 6 | 68 |
| 6 < t ≤ 8 | 34 | 8 | 102 |
| 8 < t ≤ 10 | 13 | 10 | 115 |
| 10 < t ≤ 12 | 5 | 12 | 120 |

Plot each point above the **upper end** of its class, because only there have all of them been counted. The curve begins at (0, 0) and never falls. Can you say why? People who have waited less than 6 minutes have also waited less than 8.

## Read the curve in both directions

!draw 340 210 ; > 50,180 324,180 ; > 50,180 50,16 ; - 50,180 90,170 G 3 ; c G 3 "M50,180 C70,176 78,174 90,170 S118,154 130,143 S158,108 170,95 S198,64 210,52.5 S238,40 250,36 S280,31 290,30" ; ~ 50,105 162,105 R 2 ; ~ 162,105 162,180 R 2 ; ~ 50,142.5 131,142.5 B 2 ; ~ 131,142.5 131,180 B 2 ; ~ 50,67.5 195,67.5 B 2 ; ~ 195,67.5 195,180 B 2 ; t 34 109 "60" 13 ; t 34 146 "30" 13 ; t 34 72 "90" 13 ; t 131 196 "4" 13 ; t 162 196 "5.6" 13 ; t 195 196 "7.3" 13 ; t 300 196 "min" 13 | Red: median. Blue: quartiles

- "How many waited at most 7 min?": from the axis **up**, then left.
- "Which time did half of them not exceed?": from the side **across**, then down.

With n = 120: median at 60, lower quartile Q₁ at 30, upper quartile Q₃ at 90. For a curve we take {n//4}, {n//2}, {3n//4}. The results are estimates.

Interquartile range = Q₃ − Q₁ = 7.3 − 4 = 3.3 min. This is the width of the **middle half**. The two longest and the two shortest waits do not influence it.

::: "More than"
? About how many waited longer than 7 minutes?
At 7: about 85
120 − 85
= about 35
:::

::: Percentile
? The slowest 10% are to get a voucher. From which waiting time on?
90% of 120 is 108. Across at 108, then down
= about 8.9 min (the 90th percentile)
:::

## Quartiles of a list

::: Odd number
? 11, 14, 15, 18, 21, 22, 27, 30, 34
Median: 5th value, 21
Lower half 11, 14, 15, 18: Q₁ = 14.5
Upper half 22, 27, 30, 34: Q₃ = 28.5
= IQR 14
:::

The median itself belongs to neither half.

## The box plot: five numbers, one picture

Minimum, Q₁, median, Q₃, maximum. The box holds the middle 50%, each whisker 25%.

!draw 340 150 ; > 30,130 324,130 ; - 60,46 100,46 K 3 ; r 100 28 66 36 #a9d3f0 0 ; - 140,28 140,64 K 4 ; - 166,46 260,46 K 3 ; - 60,36 60,56 K 3 ; - 260,36 260,56 K 3 ; - 90,96 150,96 K 3 ; r 150 78 100 36 #cfe8c9 0 ; - 180,78 180,114 K 4 ; - 250,96 280,96 K 3 ; - 90,86 90,106 K 3 ; - 280,86 280,106 K 3 ; t 26 52 "P" 16 ; t 26 102 "Q" 16 | Two bus services. Longer box, but not more people: every part holds a quarter.

## Compare two groups

You need **two** sentences, both with the context:

1. One about the average: "The median waiting time of P is shorter, so on average passengers wait less for P."
2. One about the spread: "The IQR of P is smaller, so its waiting times are more consistent."

"P is better" gets nothing. And with IQR you compare the spread, not "how good" something is.

::: Whose claim is right?
? "More people waited over 8 minutes for Q than for P, since the right part is longer." Is that a proof?
A long part means that the values are spread out, not that there are many.
= No. The number depends on how many passengers were asked.
:::

## Common mistakes

1. Points plotted above the class middle
2. Median read at {n//2} on the wrong axis
3. Answer to "more than" given without subtracting
4. Q₃ = 90, although 90 is a number of people and not a time

## Check yourself

1. 200 pupils: at which cumulative frequency do you read the upper quartile?
2. Find the IQR of 3, 5, 6, 9, 10, 14, 15, 19.
3. In a box plot, how many per cent lie above Q₁?
4. Two classes have the same median 62, but IQR 8 and 21. What does this mean?

*(1: 150. 2: 5.5 and 14.5, so 9. 3: 75%. 4: equal on average, but the second class has much more varied marks)*
