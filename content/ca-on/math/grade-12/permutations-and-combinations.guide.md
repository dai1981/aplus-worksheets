## Counting without counting

How many licence plates are there in Ontario with 4 letters and 3 digits? You'll never list them. But: 26 choices for the first place, 26 for the second... 26⁴ × 10³ = 456 976 000. (The province leaves out some letters, so a few less.)

**First AND then: multiply. Either OR: add.**

::: With conditions
? Three-digit numbers without repeated digits, and even?
Ends in 0: 9 × 8 = 72
Ends in 2, 4, 6, 8: 4 × 8 × 8 = 256 (the first can't be 0)
= 328
:::

Start with the place that has the *condition*. And if one case disturbs another, split it up.

## In a row

5 people in a queue: 5 × 4 × 3 × 2 × 1 = 120. The short way to write it is 5!, "5 factorial." It grows like mad: 10! = 3 628 800. By the way, 0! = 1. There's one way to line up nobody.

## Does the order matter?

| | Permutation | Combination |
| Order | matters | doesn't matter |
| Words | gold, silver, bronze; president and secretary; PIN | team, committee, pizza toppings, hand of cards |
| Formula | nPr = {n!//(n − r)!} | nCr = {n!//r!(n − r)!} |

Test: swap two of them. Is it something *new*? Aisha president and Ben secretary, or the other way round? Different. Aisha and Ben on the team, or Ben and Aisha? Same.

::: Same people, two questions
? 9 runners. How many ways for gold, silver, bronze? How many ways to choose 3 for a relay?
9 × 8 × 7 = 504
504 ÷ 3! = 504 ÷ 6
= 504 and 84
:::

That's the whole formula: count *with* order, then divide by the r! orders that are the same to you.

## Letters that repeat

BANANA has 6 letters: 6! = 720. But the three A's look the same, the two N's as well. 720 ÷ (3! × 2!) = 60. MISSISSAUGA? 11 letters, 4 S's, 2 I's, 2 A's: 11! ÷ (4! × 2! × 2!) = 415 800.

## Together, or not together

::: Two best friends
? 6 people in a row, Mia and Noah side by side.
Glue them together: 5 things, 5! = 120
Inside the glue: 2 orders
= 240
:::

*Not* together: 720 − 240 = 480. Often the opposite is easier to count. Remember the word **complement**.

## Committees

::: A mixed one
? 7 girls and 5 boys. A group of 4 with exactly 2 girls?
7C2 × 5C2 = 21 × 10
= 210
:::

::: At least one boy
? All minus "only girls": 12C4 − 7C4 = 495 − 35
= 460
:::

"At least one" → go through the complement. "Exactly" → multiply the groups. "At least 2" → add up the cases.

Two things that save time: nCr = nC(n − r). Choosing 3 out of 10 to come along is the same as choosing 7 to stay at home. And 52C5 = 2 598 960 is how many poker hands there are.

## From counting to probability

Lotto 6/49: 49C6 = 13 983 816 tickets, all equally likely. If you bought one *every day*, you'd wait about 38 000 years on average. And 1, 2, 3, 4, 5, 6 is exactly as likely as any other six numbers.

::: Two aces
? P(both cards are aces) = {4C2//52C2} = {6/1326}
= {1/221}
:::

## Never the same deck twice

52! is a number with 68 digits. If you shuffle a deck of cards well, it's practically certain that this order has *never existed before* on Earth. Shuffle one, photograph the order, and be proud: nobody ever saw it. How many people would have to shuffle once a second since the Big Bang to get through them all? (There aren't enough people. Not by far.)

## For the course

MDM4U's counting strand is short on formulas and long on thinking. A good habit before each calculation: write "order: yes/no, repeats: yes/no." These two words decide everything. And then, "Does my answer make sense?" 0.3 ways or −5 ways can't be right.
