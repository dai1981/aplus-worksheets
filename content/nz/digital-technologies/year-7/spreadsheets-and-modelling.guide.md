## Can we fill the tank before Christmas?

A bach has no town water. What falls on the roof is what you have. The family wants to know in October whether there will be enough. A **model** answers questions about something that has not happened yet.

|  | A | B | C |
| 1 | roof (m²) | 80 |  |
| 2 | use per day (L) | 300 |  |
| 4 | Month | Rain (mm) | Water in (L) |
| 5 | Oct | 100 | =B5*$B$1 |
| 6 | Nov | 80 | =B6*$B$1 |
| 7 | Dec | 90 | =B7*$B$1 |

One millimetre of rain on one square metre is one litre. That is why you may simply multiply.

::: October
? How much comes in? How much is used in 31 days? What is left?
= 100 × 80 = 8000 L. 31 × 300 = 9300 L. That is 1300 L too little!
:::

## What the dollar signs do

If you pull =B5*B1 down, it turns into =B6*B2, and suddenly you multiply rain by showers. **$B$1** holds the cell still.

::: Predict it
? You copy =B5*$B$1 from C5 into C7. What does C7 say?
= =B7*$B$1. The B5 has walked along, $B$1 has stayed
:::

## Never hide a number in a formula

=B5*80 gives the same result today. But when the shed gets a gutter and the roof grows to 110, you have to find every single 80. With $B$1 you change one cell.

::: What if the shed counts too?
? Set B1 to 110. What comes in now in October?
= 100 × 110 = 11 000 L. Now there is enough for 9300, with 1700 left
:::

This is what a model is for. You try it out without buying a gutter.

## Functions

| Formula | Question | Result |
| =SUM(B5:B7) | how much rain in all? | 270 |
| =AVERAGE(B5:B7) | in a normal month? | 90 |
| =MAX(B5:B7) | in the wettest? | 100 |
| =MIN(B5:B7) | in the driest? | 80 |
| =COUNTIF(B5:B7,">85") | how many above 85? | 2 |

::: Which one do you need?
? You want to be sure that nobody has to carry water. Which one do you plan with: AVERAGE or MIN?
= MIN. A tank is empty in the **worst** month and not in the average one
:::

## Let the cell decide

=IF(C5<9300,"too little","enough")

::: Fill it in
? C5 is 8000, C6 is 6400, C7 is 7200, and each is compared with 9300.
= Three times "too little". With the bigger roof: 11 000 enough, 8800 too little, 9900 enough
:::

## Every model leaves something out

Ours thinks that every drop from the roof lands in the tank. Some evaporates, some goes over the edge in a cloudburst. It thinks everybody uses 300 L a day, though at New Year there are eleven people in the bach.

::: Better or worse?
? Should we build all of that in?
= Only what changes the answer. The eleven people do. The splashing hardly does. And say what you have left out, so that nobody trusts the model too much
:::

## At home

Model something with a decision at the end: is a monthly bus pass cheaper, when will I have saved enough for the bike, how much food for three dogs. Put every guess into its own cell at the top. Then ask at the dinner table: "Which of these numbers are you least sure about?" Change that one first.

## Try it yourself

Build the tank model with a new column *in the tank at the end of the month*. The start is 5000 L, the tank holds 25 000 L. How do you keep it from showing more than the tank can hold? (=MIN(…,25000) will help you.)
