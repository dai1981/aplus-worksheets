## What does {1/4} promise?

A spinner has four equal parts, and one of them is green. So P(green) = {1/4}. Does this mean that you get green once in every four spins? No. You may get it three times in a row, or not at all in ten spins.

A probability is about the **long run**. If you spin a thousand times, about a quarter of the spins will be green. For the next single spin it only tells you how much you should expect it.

!line 0.0 1.0 0.25 0.25 0.5 | From impossible at 0 to certain at 1. Green is at 0.25.

You can write the same probability as {1/4}, 0.25, or 25%. A result like 1.4 or −0.2 can never be a probability, so you know at once that something went wrong.

## Count everything first

The number at the bottom of the fraction is the number of **all** outcomes. Write it down before you think about the good ones.

::: A bag of buttons
? A bag has 4 red, 6 white, and 10 black buttons. You take one without looking. What is P(white)?
All buttons: 4 + 6 + 10 = 20.
White: 6.
{6/20} = {3/10}.
= {3/10}
:::

The common mistake is {6/14}: white compared with the others. But white buttons are in the bag, too. They have to be counted in the total.

What does "equally likely" mean here? You can only count like this if every single button has the same chance. That is why the problem says "without looking".

::: Colors are not outcomes
? The same bag has three colors. So is P(white) = {1/3}?
There are 20 buttons, and each **button** has the same chance.
The colors do not have the same chance: there are more black ones.
= No, it is still {3/10}
:::

## "Or" and "not"

::: Two colors are fine
? What is P(red or white) for this bag?
Red and white together: 4 + 6 = 10.
{10/20} = {1/2}.
Or the other way: "not black" is 1 − {10/20} = {1/2}.
= {1/2}
:::

The second way is often shorter. If a question has "not" or "at least one" in it, look at the opposite first. It may be much easier to count.

## A model and an experiment

Sometimes you can work out a probability by thinking, as with the buttons. This is the theoretical probability. Sometimes you cannot. What is the chance that a dropped piece of toast lands on the butter side? You have to try it.

| Tosses | Heads | Part that is heads |
| 10 | 7 | 0.70 |
| 100 | 56 | 0.56 |
| 1,000 | 508 | 0.508 |

With 10 tosses the result is far from 0.5. With 1,000 tosses it is close. The coin did not "remember" anything, and it did not make up for the early heads. The first tosses just count less and less among so many.

::: Is the cube fair?
? A number cube is rolled 60 times. The 6 comes up 11 times. Another cube is rolled 600 times, and the 6 comes up 190 times. Is one of them strange?
You expect {1/6} of the rolls: 10 out of 60, and 100 out of 600.
11 is close to 10. That can happen easily.
190 is almost twice as many as 100, and there were many rolls.
= The second cube is probably not fair
:::

## Making a prediction

::: How many winners?
? A game at a fair is won with a probability of 0.15. On Saturday 400 people play. About how many win?
0.15 × 400 = 60.
= About 60
:::

The word "about" is important. If 54 or 67 people win, the prediction was still good.

## The coin has no memory

A coin has shown heads five times in a row. What is the chance of heads now? It is still {1/2}. Many people feel that tails is "due", but the coin does not know what happened before. The same is true for number cubes and spinners.

It is different when you take something out of a bag and keep it. Then there is one button less, and the chances change. So always ask: is everything the same as before?

## Try it

Write the numbers 1 to 10 on small papers and put them in a hat. Before you start, work out P(even), P(greater than 7), and P(a prime number). Then draw 50 times, put the paper back each time, and keep a tally. Compare the two lists. Where is the difference largest? Draw 50 more times and look again.
