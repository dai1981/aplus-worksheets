## Swimming carnival: who's got the best times?

| | A | B | C | D |
| **1** | Swimmer | Heat 1 | Heat 2 | Heat 3 |
| **2** | Amira | 42 | 40 | 41 |
| **3** | Luca | 39 | 44 | 40 |
| **4** | Bea | 45 | 43 | 38 |

Seconds for 50 m. With a pencil you'd be sitting there till the next carnival. Let the **functions** do it.

| Formula | Gives | Meaning |
| =SUM(B2:D2) | 123 | everything together |
| =AVERAGE(B2:D2) | 41 | shared out evenly |
| =MIN(B2:D4) | 38 | the smallest |
| =MAX(B2:D4) | 45 | the biggest |

::: Careful with swimming!
? Who's the fastest: the one with MAX or with MIN?
= **MIN**: the fewest seconds win. Always think about what the number **means**
:::

## The colon

*B2:D2* means **from B2 to D2**, all the boxes in between included. *B2:D4* is a whole rectangle.

::: How many boxes?
? a) *B2:B4* b) *B2:D4* c) *A1:D1*
= a) 3 b) 9 c) 4
:::

::: What's the average?
? Luca: *=AVERAGE(B3:D3)*
39 + 44 + 40 = 123. 123 ÷ 3
= 41. The same as Amira, although his times jump up and down much more
:::

So two people may have the same average and still swim quite differently. That's why coaches look at MIN and MAX, too.

## Not the heading!

*=SUM(B1:B4)*? In B1 there's the word *Heat 1*. SUM jumps over it, but in other formulas it makes an error. Start where the **numbers** start.

## The formula stays alive

Bea's Heat 1 was typed wrongly: not 45 but 40. Change B4. Her average jumps from 42 to about 40.3. You haven't worked out anything new.

::: What went wrong here?
? Somebody has typed **42** as Bea's average, not a formula.
= Then it stays 42 for ever, even if her times change
:::

## Text, number, date, money

Set the right **format**: *$4.50* instead of *4.5*. The number behind it is the same; it only looks different. That's called **representing** the same data in another way.

::: Same or different?
? *0.5 · 50% · $0.50*
= behind it is 0.5 each time
:::

## Your own carnival

Three friends, three tries at something you can measure: standing long jump, seconds on one leg, paper planes. Make a table with headings. Work out AVERAGE and the best try. Decide **before** you start: is it MAX or MIN that wins? Then write one sentence about who's best on average, and one about who's the most reliable.
