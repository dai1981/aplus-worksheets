## “You finished in the top quarter”

Two hundred people run a charity 10 km. Your time is 52 minutes. Is that good? The time alone does not say. What you want to know is how many people were slower than you.

A **cumulative** table answers that at a glance. Keep a running total as you go down.

| Time (minutes) | Runners | Running total |
| 35 up to 45 | 24 | 24 |
| 45 up to 55 | 62 | 86 |
| 55 up to 65 | 70 | 156 |
| 65 up to 75 | 32 | 188 |
| 75 up to 85 | 12 | 200 |

By 55 minutes, 86 of the 200 had finished. The last total must equal the number of people. If it does not, look for the slip before going on.

## Where to put the points

By the **end** of each class everybody in it has been counted, so plot each total at the upper end: (45, 24), (55, 86), (65, 156), (75, 188), (85, 200). Begin at (35, 0).

!draw 380 250 ; - 40,215 360,215 K 2 ; - 40,215 40,15 K 2 ; - 60,215 120,192 180,132 240,65 300,34.5 360,23 G 3 ; ~ 40,119 192,119 O 2 ; ~ 192,119 192,215 O 2 ; o 60 215 3 K ; o 120 192 4 K ; o 180 132 4 K ; o 240 65 4 K ; o 300 34.5 4 K ; o 360 23 4 K ; t 60 232 "35" 12 ; t 120 232 "45" 12 ; t 180 232 "55" 12 ; t 240 232 "65" 12 ; t 300 232 "75" 12 ; t 358 232 "85" 12 ; t 24 28 "200" 12 ; t 24 123 "100" 12 ; t 206 246 "minutes" 12 | Go across from 100 and down: the median is about 57 minutes

Plotting at the middle of the class is the usual mistake. It moves the whole curve five minutes to the left.

::: Where are you?
? About how many of the 200 finished before 52 minutes?
Between 45 and 55 the total climbs from 24 to 86.
52 is seven tenths of the way: 24 + 0.7 × 62
= about 67 runners
:::

So about a third were faster than you. In a crowd of 200 you are around 68th.

## Percentiles

The value with 10% of the data below it is the 10th percentile, P_10. The quartiles are P_25 and P_75, and the median is P_50.

On the graph, take that percentage of the total on the vertical axis, go across to the curve and read down. For the lower quartile here it is 50 runners, not 25. **Take a percentage of the number of people, not of the axis you happen to see.**

::: The other way round
? The organisers give a medal to the fastest 15%. What time do you need?
15% of 200 is 30 runners.
24 finished by 45 minutes, so 6 more are needed out of the next 62.
45 + {6/62} × 10
= just under 46 minutes
:::

Doctors and public health nurses use percentiles for the height and weight of babies. A baby on the 9th percentile is not ill. It means that 9 in every 100 healthy babies of that age are smaller still.

## From a curve to a box

Five numbers give a summary: smallest, lower quartile, median, upper quartile, largest.

!box 30 90 10 Race:36,49,57,64,84 | The five numbers for the race

| Part | Share of the runners |
| left whisker | 25% |
| box, left of the line | 25% |
| box, right of the line | 25% |
| right whisker | 25% |

Each part holds the **same number** of people. A long part does not mean more people. It means that they are more spread out. In our race the right whisker is long because the walkers at the back took their time.

## Comparing two groups

Say one thing about the centre and one thing about the spread, both in the language of the story.

*“The club runners had the lower median, so they were typically faster. Their interquartile range was also smaller, so their times were more alike.”*

Writing “the median is 48 and the IQR is 9” only copies the numbers out. The marks are for what they mean.

The IQR ignores the extremes, so one person who stopped for tea does not spoil it. The range would be ruined.

## What the Leaving Certificate asks

You need median, quartiles, interquartile range, percentiles and outliers, and you compare data sets with displays such as back-to-back stem-and-leaf plots and histograms. Box plots and cumulative curves are not a required part of the course, but they are the quickest way to **see** what a percentile is, and you will meet them in other subjects and in science.

## Check yourself

1. How many of the runners took 65 minutes or more?
2. Use the table to estimate the 90th percentile.
3. A box plot has its median very close to the right end of the box. What does that say about the third quarter of the data?

*Answers: 1. 44. 2. 180 runners is 24 out of the 32 in that class, so 65 + 7.5 is about 72.5 minutes. 3. Those values are packed closely together.*
