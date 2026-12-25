## A graph that keeps its data

A bar chart tells you that 7 pupils scored between 60 and 69. But which marks were they? They are gone. A stem-and-leaf diagram has the shape of a bar chart, and every single value can still be read. It was made popular by the statistician John Tukey in the 1970s, for people who work with a pencil.

## Build one

Resting pulse of 15 pupils, in beats per minute:

72, 65, 81, 78, 69, 74, 90, 66, 72, 85, 77, 63, 72, 80, 68

**Step 1.** Smallest 63, greatest 90. So the stems are 6, 7, 8, 9.

**Step 2.** Write the leaves in the order in which they come.

**Step 3.** Order the leaves and add the key.

| Stem | Leaf |
| 6 | 3 5 6 8 9 |
| 7 | 2 2 2 4 7 8 |
| 8 | 0 1 5 |
| 9 | 0 |

Key: 6 | 3 means 63 beats per minute.

Count the leaves: 5 + 6 + 3 + 1 = 15. Nothing is lost.

Three rules: a leaf is **one digit**, all leaves have the same width (so that the length of the row shows the number), and a stem without leaves stays there empty. If you leave it out, a gap in the data becomes invisible.

## The key decides

4 | 7 may be 47 marks, 4.7 seconds or 470 g. Without a key, nobody knows.

::: Decimals
? Key: 12 | 4 means 12.4 s. What is the difference between 12 | 4 and 14 | 1?
14.1 − 12.4
= 1.7 s
:::

## Read the averages

- **Mode:** the leaf that comes most often in one row. Above: 72
- **Median:** 15 values, so the 8th. Count along the rows: 5 in the first, then three more: 72
- **Range:** 90 − 63 = 27
- **Mean:** add everything; the row helps: 60 × 5 + (3 + 5 + 6 + 8 + 9) = 331, and so on. The sum is 1112, the mean 74.1.

You may count from the back as well. The 8th from the front and the 8th from the back must be the same value: a nice check.

::: Even number
? A diagram has 20 leaves. Which leaves do you need for the median?
(20 + 1) ÷ 2 = 10.5
= the mean of the 10th and the 11th
:::

::: Percentage
? How many per cent of the 15 pupils have a pulse of 80 or more?
4 of 15
= 26.7% (3 s.f.)
:::

## Back to back

Two groups can share a stem. The left side is read **from the inside outwards**.

| Before training | Stem | After training |
| 9 8 6 5 3 | 6 | 0 1 2 4 5 5 8 9 |
| 8 7 4 2 2 2 | 7 | 0 1 3 3 6 |
| 5 1 0 | 8 | 0 2 |
| 0 | 9 | |

3 | 6 on the left is 63. After three months of running, the leaves have moved up in the table, that is, to lower numbers. The median after training is the 8th value: 69. It has gone down from 72 to 69.

A good comparison has **two** sentences with numbers and one conclusion: "The median fell from 72 to 69, and the range from 27 to 22. So the pulse is lower on the whole and a little more even."

Does this prove that running did it? Not alone. Perhaps the pupils were nervous the first time. Statistics shows a change; the reason must be found with a careful experiment.

## Shape

Turn the page by 90° and look at the row lengths. One hill in the middle: symmetrical. A long tail to the high values: skewed. Two hills: perhaps two groups are mixed, such as juniors and seniors.

A single value far away from the others is an **outlier**. Check it. A pulse of 172 could be a typing error, or somebody ran up the stairs.

## When not to use it

With 500 values the rows become endless. With values from 3 to 90 000 you would need thousands of stems. For such data, group into classes and draw a histogram. The diagram is at its best with about 15 to 50 values.

## Common mistakes

1. 7 | 2 2 2 written with a single 2
2. The leaf read as the value: median "2" instead of 72
3. Left side of a back-to-back diagram read in the wrong direction

## Check yourself

1. Write 8.3, 9.1, 8.7, 10.2 and 9.1 in a diagram with a key.
2. In the pulse diagram, a new pupil has 79. What is the new median?
3. Which is easier to see in a stem-and-leaf diagram than in a pie chart: the shares or the median?

*(1: 8 | 3 7, 9 | 1 1, 10 | 2, key 8 | 3 means 8.3. 2: 16 values, the 8th is 72 and the 9th is 74, so 73. 3: the median)*
