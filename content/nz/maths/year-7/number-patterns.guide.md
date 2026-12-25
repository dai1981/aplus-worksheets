## You see three, and you want to know the hundredth

7, 11, 15, 19 … The next one? 23, that's easy. The hundredth? If you add 4 over and over again, you'll be sitting here until tomorrow. There's a quicker way.

::: The 100th term
? The first term is 7. To get to the 100th you make **99** jumps, not 100.
99 × 4 = 396
7 + 396
= 403
:::

Why 99? From the 1st to the 2nd it's one jump. From the 1st to the 3rd it's two. It's always one less.

## A rule that needs no predecessor

Put the position and the term in a table:

| Position n | 1 | 2 | 3 | 4 |
| 4 × n | 4 | 8 | 12 | 16 |
| Term | 7 | 11 | 15 | 19 |

The terms are always 3 more than the 4 times table. So: **term = 4 × n + 3**, or shorter, 4n + 3. Test: n = 4 → 16 + 3 = 19. Right. n = 100 → 403.

Two kinds of rule: *from one to the next* ("+ 4") and *straight to the place* ("4n + 3"). The second is harder to find, and much stronger.

## Read the picture

A fence of ice-block sticks: 1 section takes 4 sticks, 2 take 7, 3 take 10.

!draw 460 90 ; - 20,20 20,75 K 5 ; - 20,30 75,30 G 5 ; - 20,60 75,60 G 5 ; - 75,20 75,75 G 5 ; - 150,20 150,75 K 5 ; - 150,30 205,30 G 5 ; - 150,60 205,60 G 5 ; - 205,20 205,75 G 5 ; - 205,30 260,30 O 5 ; - 205,60 260,60 O 5 ; - 260,20 260,75 O 5 | One post at the start, and three more for every section

Every new section needs **3** more. At the beginning there's **1** post. So 3n + 1. For 50 sections: 151 sticks. And how many sections can you build with 100 sticks? 100 − 1 = 99, and 99 ÷ 3 = 33.

You can see the rule in the picture! The number that's multiplied is the part that *grows*, and the number that's added is the part that was there from the *beginning*.

## Decimals and fractions

0.35, 0.65, 0.95, 1.25 … Difference: 0.3. Going over the whole is the hard bit: 0.95 + 0.3 = 1.25 and not 0.125.

2, 1 {3/4}, 1 {1/2}, 1 {1/4} … Take away {1/4} each time. When will you be at 0? After 8 steps.

## Not all of them are straight

| Pattern | What happens | Linear? |
| 5, 8, 11, 14 | + 3 | yes |
| 3, 6, 12, 24 | × 2 | no |
| 1, 4, 9, 16 | + 3, + 5, + 7 | no: square numbers |
| 1, 1, 2, 3, 5, 8 | the last two added | no: Fibonacci |

*Linear* means: the same step every time. Then the points on a graph lie on a straight line.

!fn 0 5 0 20 1 4 A,1,7 B,2,11 C,3,15 D,4,19 | 4n + 3 as points: up by 4 each time

Always check at least **three** steps. 2, 4 … could go on with 6, or 8, or 7.

## Patterns that were stitched

In a tukutuku panel, *poutama* is a staircase pattern. It stands for growing in knowledge, one step after another. Imagine a staircase: step 1 has 1 square, step 2 has 2, step 3 has 3. How many squares are there altogether after 10 steps? 1 + 2 + 3 + … + 10.

::: Pair them
? 1 + 10 = 11, 2 + 9 = 11, 3 + 8 = 11 …
Five pairs
5 × 11
= 55
:::

After 100 steps? 50 pairs of 101: 5050.

## Try these

1. The rule for 5, 9, 13, 17 …
2. The 20th term of 3, 8, 13, 18 …
3. 60, 54, 48 … Which position has the 0?
4. Is 90 in the pattern 6n + 2?

*Answers: 4n + 1. 98. The 11th. 90 − 2 = 88, and that can't be divided by 6: no.*

## For families

A taxi costs $4 to get in and $3 for each kilometre: 3n + 4. Phone plans, hire cars, a sausage sizzle with a fixed cost for the barbecue: they're all built like that. Let your child find the rule. The question "What do you pay before you've even started?" helps.
