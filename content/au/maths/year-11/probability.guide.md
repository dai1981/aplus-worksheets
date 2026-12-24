## 23 people

How many people have to be in a room for it to be more likely than not that two of them share a birthday? Most people guess 183. The right answer's **23**. By the end of this page you'll be able to work that out yourself.

## The addition rule

**P(A ∪ B) = P(A) + P(B) − P(A ∩ B)**

If you simply add, those who are in both get counted twice. So take them away once.

::: Find the missing piece
? P(A) = 0.6, P(B) = 0.5, P(A ∪ B) = 0.8. Find P(A ∩ B) and P(A only).
0.6 + 0.5 − 0.8 = 0.3
0.6 − 0.3 = 0.3
= 0.3 and 0.3
:::

A small table is often quicker than a formula. Write in what you know, and the rest follows, because all the rows and columns have to add up.

| | B | B′ | |
| **A** | 0.3 | 0.3 | 0.6 |
| **A′** | 0.2 | 0.2 | 0.4 |
| | 0.5 | 0.5 | 1 |

## The multiplication rule

**P(A ∩ B) = P(A) × P(B | A)**

"Both" means: A happens first, and *then*, given that, B. That's exactly why you multiply along the branches of a tree.

Only if A and B are **independent** may you write P(A) × P(B). Don't assume it. In the table above, P(A) × P(B) = 0.3 and P(A ∩ B) = 0.3. So these two really are independent.

::: Prove something
? A and B are independent. Show that A and B′ are independent as well.
P(A ∩ B′) = P(A) − P(A ∩ B)
P(A) − P(A) × P(B)
P(A) × (1 − P(B))
= P(A) × P(B′). That's exactly what independent means.
:::

That makes sense: if knowing A tells you nothing about B, then it tells you nothing about "not B" either.

## Independent or exclusive?

| | Mutually exclusive | Independent |
| Meaning | never together | no influence on each other |
| Test | P(A ∩ B) = 0 | P(A ∩ B) = P(A) × P(B) |
| Shortcut for | **or**: add | **and**: multiply |
| Example | odd / six on one die | six on die 1 / six on die 2 |

## With and without putting back

::: Batteries
? There are 10 batteries in a drawer. 4 are flat. You take 2. What's the chance that both work?
{6/10} × {5/9}
= {1/3}
:::

!ptree W:6/10 F:4/10 ; W:5/9 F:4/9 ; W:6/9 F:3/9 | W works, F is flat. The first battery isn't put back.

What about "exactly one works"? There are *two* paths: WF and FW. {6/10} × {4/9} + {4/10} × {6/9} = {48/90}, about 53%. Forgetting the second path is the most common mistake here.

You can check a whole tree: all the ends together make 1. {30/90} + {48/90} + {12/90} = 1.

## "At least one" → do it the other way round

::: Four dice
? You throw a die 4 times. How likely is at least one six?
The opposite: no six at all: ({5/6})^4 = 0.482…
1 − 0.482
= about 52%
:::

The same thinking helps with floods. A "1 in 100 year flood" doesn't come once every hundred years. It means a chance of 1% *every single year*. You buy a house in such a place and live there for 30 years.

::: Will it be flooded?
? How likely is at least one such flood in 30 years?
No flood at all: 0.99^30 = 0.739…
1 − 0.739
= about 26%, so more than 1 in 4
:::

(This assumes that the years are independent. If the climate's changing, the 1% isn't right for ever either.) Look at the council's flood map before you buy!

## Backwards through the tree

::: Which machine?
? Machine A makes 70% of the bottle tops, and 2% of them are faulty. Machine B makes 30%, and 6% of them are faulty. You find a faulty one. What's the chance that it came from B?
Faulty from A: 0.7 × 0.02 = 0.014
Faulty from B: 0.3 × 0.06 = 0.018
Faulty at all: 0.032
0.018 ÷ 0.032
= about 56%
:::

Although B makes far fewer tops, it's the more likely culprit. The recipe: work out *all* the paths that lead to what you've seen. Then: the path you want ÷ all of these.

## Now the birthdays

Again it's "at least one pair", so go the other way round: how likely is it that they're *all different*?

The first person can have any day. The second has 364 days left out of 365, the third 363, and so on.

{365/365} × {364/365} × {363/365} × …

| People | All different | At least one pair |
| 10 | 88% | 12% |
| 20 | 59% | 41% |
| **23** | 49% | **51%** |
| 30 | 29% | 71% |
| 50 | 3% | 97% |

Why so few? Because it isn't about *your* birthday, it's about any pair at all. Among 23 people there are ²³C₂ = 253 pairs!

Test it: a football match has 22 players and a referee, 23 people. On sports websites you'll find the teams with their dates of birth. Look up ten matches. In about half of them, two should have the same birthday.

## How to begin

1. Give the events letters. Write down what's given, in symbols: is it P(A ∩ B) or P(B | A)? ("30% of the students who …" is conditional.)
2. One thing after another → tree. Two properties of the same person → table or Venn diagram.
3. "At least one" → 1 − P(none).
4. Is the answer between 0 and 1? Is it plausible?

## For parents and carers

Bet with your child (for the washing-up): if you ask people at a big family party or in a queue one after another, how many will you need until two were born *on the same day of the month*? There are only 31 days, so it takes about 7 people for a chance of one half. Try it out!
