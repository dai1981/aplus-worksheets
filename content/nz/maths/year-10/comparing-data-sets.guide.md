## Do kiwi chicks survive better with trapping?

A conservation group has two valleys. In one of them stoats are trapped, in the other they aren't. For years somebody has been counting: how many kiwi calls per night?

One valley has a higher number. But is that the traps, or just chance? That's the question behind *every* comparison. In this unit you learn to give an honest answer.

## Back to back

The calls on 11 nights each (numbers made up for this page, but it's how the real counts look):

| Trapped | Stem | Not trapped |
| 9 | 0 | 4 6 7 9 |
| 8 5 2 | 1 | 0 1 3 5 8 |
| 7 6 3 1 | 2 | 0 2 |
| 5 2 0 | 3 | |

Key: 2 | 1 means 21 calls. On the left you read from the middle **outwards**: 1, 3, 6, 7. The leaves on both sides get bigger the further they are from the stem.

::: The medians
? 11 values: the 6th one is in the middle.
Trapped: 9, 12, 15, 18, 21, **23**, …
Not trapped: 4, 6, 7, 9, 10, **11**, …
= 23 and 11
:::

## Five numbers each

| | Min | Q1 | Median | Q3 | Max |
| Trapped | 9 | 15 | 23 | 30 | 35 |
| Not trapped | 4 | 7 | 11 | 18 | 22 |

(Q1 is the median of the lower five, Q3 the median of the upper five.)

!draw 360 150 ; - 30,120 340,120 #2b2b2b 2 ; t 30 138 0 13 ; t 107 138 10 13 ; t 185 138 20 13 ; t 262 138 30 13 ; t 340 138 40 13 ; - 100,35 301,35 #1b7f4b 2 ; r 146 20 117 30 #dbeee0 ; - 146,20 263,20 263,50 146,50 146,20 #1b7f4b 2 ; - 208,20 208,50 #1b7f4b 3 ; - 61,85 201,85 #b36b00 2 ; r 84 70 86 30 #f6d8a8 ; - 84,70 170,70 170,100 84,100 84,70 #b36b00 2 ; - 115,70 115,100 #b36b00 3 ; t 318 12 trapped 13 #1b7f4b ; t 250 90 other 13 #b36b00 | Two box plots over the same scale

## Making the call

In New Zealand classrooms there's a rule of thumb for this. Look at the *median* of the higher group:

- If it lies outside the *box* of the other one, so that more than half of group B is above the top quarter mark of group A, you may say: "**B tends to be larger, back in the population as well.**"
- If the boxes overlap so much that both medians lie inside the other box: "I can't make the call. It could just be chance."

Here: the median 23 is higher than Q3 = 18 of the other valley. So more than half of the nights in the trapped valley were better than the top quarter mark in the other one. We make the call.

The rule is meant for samples of about 20 to 40. With 11 nights you should add: "but we need more nights to be sure".

## Four sentences for a good answer

1. **Centre**: "The median in the trapped valley is 12 calls per night higher."
2. **Spread**: "The IQR is 15 compared with 11, so it varies more there."
3. **Shape and special things**: "Neither of them has an outlier. The other valley has most of its nights low down."
4. **Conclusion with care**: "So I'd say that nights in the trapped valley *tend to* have more calls."

Always with numbers *and* units *and* in context. "The mean is higher" without a valley and without kiwi is only worth half.

## Which middle?

House prices, incomes, waiting times: **median**, because a few giants pull the mean up. Heights, exam marks without extremes: both are fine. If mean and median are far apart, that's a message: the shape is skewed.

## The gap isn't the reason

Perhaps the trapped valley also has more food, or a better listener with better ears. Two groups that differ in *one* thing usually differ in others as well. Only an experiment in which chance decides who gets what can show a cause.

## Try these

1. Group A: Q1 12, median 15, Q3 19. Group B: Q1 17, median 21, Q3 26. Make the call?
2. Group C: median 40, box 34 to 47. Group D: median 43, box 36 to 50?
3. In a stem-and-leaf plot with 24 values: where's the median?
4. The mean is $92 000, the median $68 000. What shape?

*Answers: Yes, 21 is above 19. No, both medians lie in the other box. Between the 12th and 13th. A long tail to the right.*

## For families

Two bus routes, two supermarkets, two ways to school: collect ten times each over a few weeks and compare them with a box plot on paper. Then ask: "Would you bet that it's the same next month?" That's exactly what statisticians do. Their bet just has more numbers in it.
