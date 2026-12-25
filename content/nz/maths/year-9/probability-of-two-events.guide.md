## The birthday surprise

How many people have to be in a room before it's more likely than not that two of them share a birthday? 183, half a year? No. **23**.

Your feeling thinks of *your* birthday. But every pair counts, and with 23 people there are 253 pairs. This topic is about not trusting your feelings, and counting properly instead.

## Every outcome gets a place

A coin and a die: 2 × 6 = 12 outcomes. Two dice: 36. Three coins: 8. *Multiply.* For an outfit from 4 T-shirts, 3 shorts and 2 pairs of jandals: 24.

A table is the safest way for two things:

| | R | G | B |
| **R** | RR | RG | RB |
| **G** | GR | GG | GB |
| **B** | BR | BG | BB |

A spinner with three equal parts, twice. P(same colour) = {3/9} = {1/3}. P(at least one red) = {5/9}. RG and GR are two different outcomes, even if the *result* looks the same.

## And: multiply along the branches

Rain on Saturday 0.6, rain on Sunday 0.6, and let's pretend that they have nothing to do with each other. P(both dry) = 0.4 × 0.4 = 0.16.

*Independent* means: the first doesn't change the second. Is that true for the weather? Not really. If it's raining today, rain tomorrow is more likely. So check before you multiply.

## Without putting it back

In a pocket: 4 fifty-cent coins and 6 twenty-cent coins. You take out two.

!ptree A:4/10 B:6/10 ; A:3/9 B:6/9 ; A:4/9 B:5/9 | A = 50c, B = 20c. In the second step only 9 coins are left.

P(both 50c) = {4/10} × {3/9} = {2/15}. P(exactly $0.70)? Two paths: {24/90} + {24/90} = {8/15}. **Along the path times, between the paths plus.**

These are *dependent* events.

## Or: be careful with the overlap

30 students. 14 play netball, 11 play rugby, 5 play both. How many play at least one?

14 + 11 = 25, but you've counted the five twice. 25 − 5 = **20**.

| | Netball | Not | Total |
| Rugby | 5 | 6 | 11 |
| Not | 9 | 10 | 19 |
| Total | 14 | 16 | 30 |

P(netball or rugby) = {20/30}. Only if nobody can do both (*mutually exclusive*: heads and tails, Monday and Tuesday) may you simply add.

And: if you know that somebody plays rugby, what's the probability that they play netball? Now only the 11 count: {5/11}. The question has made the group smaller.

## Solving the birthday puzzle

"At least two the same" is hard to count. "**All different**" is easy: the second person has 364 of 365 days left, the third 363, and so on.

{364/365} × {363/365} × {362/365} × … With 23 people that's 0.493. So P(at least two the same) = 1 − 0.493 = **50.7%**.

With 40 people it's 89%. Try it in your class!

## Let the computer roll

You can type `=RANDBETWEEN(1,6)+RANDBETWEEN(1,6)` into a spreadsheet and pull it down over 1000 rows. How often is it a 7? About 167 times. 30 rolls are good for getting to know it, 100 are better, and with 1000 the bars look as they should. That's the law of large numbers at work, in two seconds.

## Thinking traps

- "Two children: girl/girl, boy/boy or mixed. So {1/3} each." No: mixed comes in two ways, {1/2}.
- "P(A and B) is bigger than P(A)." It can never be.
- "0.6 + 0.6 = 1.2." If a probability is above 1, you've added where you should have multiplied.

## Try these

1. Two dice: P(both even)
2. P(at least one six) with two dice
3. A bag with 5 red and 3 blue, two without replacement: P(different colours)
4. P(A) = 0.4, P(B) = 0.3, mutually exclusive: P(A or B)

*Answers: {1/4}. {11/36}. {15/28}. 0.7.*

## For families

Test the birthday paradox with your sports teams: two football teams and the referee are 23 people! Birthdays of players can be found online. In about half of all the matches there'll be a pair. Before you look it up, let everybody bet.
