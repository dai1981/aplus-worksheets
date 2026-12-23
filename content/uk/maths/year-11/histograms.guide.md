## A chart that lies

100 people were asked how long they need to get to work.

| Minutes | People |
| 0–10 | 20 |
| 10–20 | 30 |
| 20–60 | 40 |
| 60–80 | 10 |

If you draw bars with the heights 20, 30, 40 and 10, the third bar is the tallest *and* four times as wide as the first two. It looks enormous, as if nearly everybody needed about 40 minutes. But that isn’t true. It is a wide group, so of course it collects more people.

The repair: let the **area** show how many, not the height.

## Frequency density

**frequency density = frequency ÷ class width**

In plain words: how many people *for each minute*?

| Minutes | People | Width | Density |
| 0–10 | 20 | 10 | 2 |
| 10–20 | 30 | 10 | 3 |
| 20–60 | 40 | 40 | 1 |
| 60–80 | 10 | 20 | 0.5 |

!draw 430 220 ; r 50 70 40 120 H+G ; r 90 10 40 180 H+G ; r 130 130 160 60 H+G ; r 290 160 80 30 H+G ; - 50,190 400,190 K 2 ; - 50,190 50,5 K 2 ; t 34 15 "3" 14 ; t 34 75 "2" 14 ; t 34 135 "1" 14 ; t 50 208 "0" 14 ; t 90 208 "10" 14 ; t 130 208 "20" 14 ; t 210 208 "40" 14 ; t 290 208 "60" 14 ; t 370 208 "80" 14 ; t 70 136 "20" 16 G ; t 110 106 "30" 16 G ; t 210 166 "40" 16 G ; t 330 180 "10" 14 G | The number in each bar is its area: width × height.

Now you see the truth: most people live near, and there’s a long, low tail.

It’s the same idea as with *population density*. Scotland has more people than Edinburgh. But where is it more crowded?

## Histogram or bar chart?

| Bar chart | Histogram |
| colours, sports, countries | lengths, times, masses |
| gaps between the bars | no gaps |
| height counts | **area** counts |
| all bars are equally wide | widths may differ |

## Backwards: how many?

**frequency = width × density**

::: Read a bar
? The bar for 25 < t ≤ 40 has a height of 1.6. How many are in it?
15 × 1.6
= 24
:::

::: No numbers on the axis
? The scale is missing. But you know that the bar from 0 to 10, which is 6 squares high, stands for 30 people. The bar from 10 to 25 is 4 squares high. How many people are in it?
Areas in "squares": 10 × 6 = 60 for 30 people. So 2 units of area for each person.
15 × 4 = 60 units
= 30 people
:::

Examiners love this one. Don’t look for the scale. Ask: *how much area is one person?*

## Only a part of a bar

::: More than 30 minutes
? How many of our 100 people need more than 30 minutes?
From the bar 20–60 the part from 30 to 60: 30 × 1 = 30
The last bar: 10
= About 40
:::

We act as if the people were spread evenly inside the group. That’s why it’s an *estimate*.

::: The median
? Between which times is the middle person?
50 people up to there. 20 + 30 = 50. That is exactly at 20 minutes.
= 20 minutes
:::

In other cases you’ll land in the middle of a bar. Then take as much *width* as you need: missing people ÷ density.

::: The upper quartile
? 75 people. 50 are done. 25 are missing, and in the next bar the density is 1.
25 ÷ 1 = 25 minutes further
= 45 minutes
:::

## The mean from a histogram

First back to a table: midpoint × frequency.

5 × 20 + 15 × 30 + 40 × 40 + 70 × 10 = 100 + 450 + 1,600 + 700 = 2,850. ÷ 100 = **28.5 minutes**.

The mean (28.5) is clearly more than the median (20). The long tail on the right pulls it up.

## Three mistakes you can hear

- "The tallest bar has the most people." No: the largest *area*.
- "Width 60." The bar goes from 20 *to* 60, so its width is 40.
- "The y-axis is called frequency." It’s called **frequency density**, and that’s a mark.

## Draw one

1. Add two columns to the table: width and density.
2. x-axis with a normal, even scale. (Not one box for each group!)
3. Bars without gaps, from the lower to the upper limit.

::: Try it
? Ages in a swimming pool: 0 < a ≤ 5: 10 people. 5 < a ≤ 15: 45. 15 < a ≤ 40: 50. 40 < a ≤ 80: 20. Find the four heights.
10 ÷ 5, 45 ÷ 10, 50 ÷ 25, 20 ÷ 40
= 2, 4.5, 2, 0.5
:::

## Age pyramids

The government shows the ages of the population in a histogram lying on its side: women on one side, men on the other. For the UK you can see history in it. There’s a bulge for the babies born after 1945, another one in the 1960s, and a dent for the late 1970s. Planners look at it and know today how many Year 7 places will be needed in eleven years, and how many care homes in thirty.
