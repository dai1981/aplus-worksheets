## Can you trust the forecast?

In a dry town it rains on 20% of days. The weather app's good, but not perfect. If it's going to rain, the app says so 90% of the time. If it isn't, it still says "rain" 15% of the time.

This morning the app says "rain". How likely is it, really? Many people say 90%. But that's the answer to a different question. Work with 100 days instead:

| | App: rain | App: dry | Total |
| It rains | 18 | 2 | 20 |
| Stays dry | 12 | 68 | 80 |
| Total | 30 | 70 | 100 |

The app says "rain" on 30 days, and on 18 of them it does. **{18/30} = 60%.** The umbrella's worth it, but it's far from certain.

- P(app says rain | it rains) = {18/20} = 0.9
- P(it rains | app says rain) = {18/30} = 0.6

The bar is read as "given that". What's *behind* the bar has already happened. That's your new total. Confusing the two directions is the biggest mistake in the topic, for journalists as well.

## The formula says the same thing

**P(A | B) = {P(A ∩ B)//P(B)}**

On top: both happen. Below: what you already know. Multiply by P(B) and you get the rule for a path on a tree: P(A ∩ B) = P(B) × P(A | B).

::: Putting it together
? P(A) = 0.7, P(B) = 0.4 and P(A | B) = 0.5. Find P(A ∪ B) and P(B | A).
P(A ∩ B) = 0.4 × 0.5 = 0.2
P(A ∪ B) = 0.7 + 0.4 − 0.2
P(B | A) = 0.2 ÷ 0.7
= 0.9 and {2/7}
:::

You nearly always need P(A ∩ B) first. If you don't know how to begin, look for that.

## Two dice: colour the grid

With dice you don't need a formula at all. Draw the 36 squares, shade what you know, and count only inside.

!draw 330 300 ; r 40 20 270 240 #ffffff+K ; r 265 60 45 40 #fbe7c8+O ; r 220 60 90 40 #fbe7c8+O ; r 265 100 45 40 #dbeee2+G ; r 220 100 45 40 #dbeee2+G ; r 175 100 45 40 #dbeee2+G ; r 175 60 45 40 #dbeee2+G ; r 175 20 45 40 #dbeee2+G ; r 130 60 45 40 #fbe7c8+O ; r 130 20 45 40 #fbe7c8+O ; r 85 20 45 40 #fbe7c8+O ; r 220 20 45 40 #fbe7c8+O ; r 265 20 45 40 #fbe7c8+O ; r 220 140 45 40 #fbe7c8+O ; r 265 140 45 40 #fbe7c8+O ; r 265 180 45 40 #fbe7c8+O ; - 85,20 85,260 #999999 1 ; - 130,20 130,260 #999999 1 ; - 175,20 175,260 #999999 1 ; - 220,20 220,260 #999999 1 ; - 265,20 265,260 #999999 1 ; - 40,60 310,60 #999999 1 ; - 40,100 310,100 #999999 1 ; - 40,140 310,140 #999999 1 ; - 40,180 310,180 #999999 1 ; - 40,220 310,220 #999999 1 ; t 62 280 "1" 14 #333333 ; t 107 280 "2" 14 #333333 ; t 152 280 "3" 14 #333333 ; t 197 280 "4" 14 #333333 ; t 242 280 "5" 14 #333333 ; t 287 280 "6" 14 #333333 ; t 25 45 "6" 14 #333333 ; t 25 85 "5" 14 #333333 ; t 25 125 "4" 14 #333333 ; t 25 165 "3" 14 #333333 ; t 25 205 "2" 14 #333333 ; t 25 245 "1" 14 #333333 | Shaded: the sum is 8 or more. Green: with at least one 4.

::: At least one 4
? Two dice are thrown. The sum is 8 or more. How likely is it that at least one die shows a 4?
Shaded squares: 5 + 4 + 3 + 2 + 1 = 15
Green ones: 4-4, 4-5, 4-6, 5-4, 6-4
5 out of 15
= {1/3}
:::

Without the information about the sum it'd be {11/36}. So knowing it makes a 4 a little more likely.

## A tree, read from right to left

::: Three machines
? Machines A, B and C make 50%, 30% and 20% of the bolts. Of these 2%, 3% and 5% are faulty. A bolt is faulty. How likely is it that it came from C?
Imagine 1000 bolts: 500, 300 and 200.
Faulty: 10 + 9 + 10 = 29
From C: 10
= {10/29}, about 34%
:::

C only makes a fifth of the bolts, but a third of the faulty ones. Imagining 1000 pieces turns the whole question into counting. You're allowed to do this in the exam, too. In symbols: the path to C divided by the sum of all the faulty paths.

## Independent: the news doesn't change anything

A and B are independent if **P(A | B) = P(A)**. Knowing B doesn't help you at all. Put that into the formula and you get the test

**P(A ∩ B) = P(A) × P(B)**

::: Check it
? In a year group 60% play a sport, 25% play an instrument, and 15% do both. Are the two independent?
0.6 × 0.25 = 0.15
That's exactly the 15%.
= Yes
:::

Don't mix up **independent** and **mutually exclusive**. Nearly everyone does at first. If A and B can't happen together, then B's news about A is as strong as it can be: A is now impossible! So two events that exclude each other are *never* independent (unless one of them can't happen anyway).

::: A little proof
? A and B are independent. Show that A and "not B" are too.
P(A ∩ not B) = P(A) − P(A ∩ B)
= P(A) − P(A)P(B)
= P(A)(1 − P(B))
= P(A) × P(not B), as we wanted
:::

## Second out of the bag

There are 3 red and 7 blue marbles in a bag. You take two without putting any back. How likely is it that the *second* one's red? On the tree: {3/10} × {2/9} + {7/10} × {3/9} = {27/90} = {3/10}. Exactly the same as for the first!

It's surprising, but logical: as long as you haven't looked at the first one, you know nothing new. Only information changes a probability. The order alone doesn't.

## The two children

A family has two children. You find out that at least one's a girl. How likely is it that both are? The four equally likely cases are GG, GB, BG, BB. BB drops out. So it's {1/3}, not {1/2}. And if you're told that the *older* one's a girl? Then only GG and GB are left: {1/2}. It depends on exactly **what** you were told. That's why these questions need careful reading.

## In the exam

- Underline the words after "given that", "if" or "of those who". They're the denominator.
- Is it P(A | B) or P(A ∩ B)? "Rains *and* the app says so" is not the same as "rains *if* the app says so".
- Fractions are exact. Round only at the end.

## For parents and carers

Look out for sentences like "Most accidents happen close to home". Is it dangerous there, or do we simply drive there most? Ask your child to say it with a bar: P(near home | accident) or P(accident | near home)? You'll soon find such mix-ups everywhere.
