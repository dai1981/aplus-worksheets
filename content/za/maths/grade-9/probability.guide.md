## Two things happen

Grade 9 brings **compound events**: first this and then that. For these you have two tools, the *two-way table* and the **tree diagram**.

## The tree

A bag holds 3 red and 2 white beads. Draw one, put it back, and draw again.

!draw 420 210 ; - 30,105 140,55 K 3 ; - 30,105 140,155 K 3 ; t 80 62 "3 of 5" 13 R ; t 80 158 "2 of 5" 13 ; t 156 58 "R" 16 R ; t 156 160 "W" 16 ; - 175,52 280,25 K 3 ; - 175,56 280,80 K 3 ; - 175,152 280,130 K 3 ; - 175,158 280,185 K 3 ; t 296 30 "R" 16 R ; t 296 85 "W" 16 ; t 296 135 "R" 16 R ; t 296 190 "W" 16 ; t 360 30 "9 of 25" 13 ; t 360 85 "6 of 25" 13 ; t 360 135 "6 of 25" 13 ; t 360 190 "4 of 25" 13 | Multiply along a path. The four ends together make 1.

::: Probability of one red and one white bead?
? Two paths lead there.
RW: {3/5} × {2/5} = {6/25}
WR: {2/5} × {3/5} = {6/25}
{6/25} + {6/25}
= {12/25}
:::

**Along** the branches you multiply, **between** different paths you add. Forgetting the second path is the slip number one.

If the first bead is *not* put back, the second branches change: after red there are only 4 beads left, 2 of them red: {2/4}. In Grade 9 the bead normally goes back. Look for the little word "replaced".

## Two-way table

| | Soccer | Netball | Total |
| boys | 12 | 3 | 15 |
| girls | 7 | 8 | 15 |
| total | 19 | 11 | 30 |

A learner is chosen: P(girl and soccer) = {7/30}. But: "It is a girl. How likely does she play soccer?" Now only the 15 girls count: {7/15}. The words "if you already know" make the group smaller.

## How many outcomes?

Coin and dice: 2 × 6 = 12. Three coins: 2 × 2 × 2 = 8. List them to be sure: HHH, HHT, HTH, HTT, THH, THT, TTH, TTT. Exactly two heads: {3/8}.

## Expected number

In 60 throws you expect {1/6} × 60 = 10 sixes. *Expect* does not mean that it must happen. Between 6 and 14 nobody would be surprised.

## Same birthday

How likely do two people in a class of 30 share a birthday? Most people guess "very unlikely". Ask in five classes and make a tally: in how many of them is there such a pair? Then calculate. The second person avoids the first with {364/365}, the third avoids both with {363/365}, and so on. Multiply the 29 fractions with a calculator or a spreadsheet: about 0,29. This is the chance for *no* pair. So a pair appears with about 71%. From how many people on is it more than one half? Do not say the answer to anybody. Let them bet first (for matchsticks).
