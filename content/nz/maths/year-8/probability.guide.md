## Don't believe your gut

You roll two dice and add. Which is more likely: 7 or 12? Everyone knows: 7. But how much more likely? Your gut says "a bit". Let's count.

| + | 1 | 2 | 3 | 4 | 5 | 6 |
| 1 | 2 | 3 | 4 | 5 | 6 | **7** |
| 2 | 3 | 4 | 5 | 6 | **7** | 8 |
| 3 | 4 | 5 | 6 | **7** | 8 | 9 |
| 4 | 5 | 6 | **7** | 8 | 9 | 10 |
| 5 | 6 | **7** | 8 | 9 | 10 | 11 |
| 6 | **7** | 8 | 9 | 10 | 11 | 12 |

36 equally likely outcomes. 7 appears six times and 12 once. P(7) = {6/36} = {1/6}, and P(12) = {1/36}. **Six times** as likely!

The table shows the *sample space*: everything that can happen. If it's complete, and all the boxes are equally likely, you only have to count.

## Two different numbers

- **Theoretical**: what you work out. {1/6}
- **Experimental** (relative frequency): what really happened. 11 sevens in 50 rolls: 22%

Which one's right? Both. They answer different questions. And they come closer and closer the more often you roll. That's called the *law of large numbers*.

::: Is this die fair?
? 60 rolls, 15 sixes. Expected: 10.
Possible, that happens with a fair one now and then.
600 rolls, 150 sixes. Expected: 100.
= now I'd be very suspicious
:::

It's the same relative frequency, 25%, in both cases. But with 600 rolls chance has no excuse any more.

## What it doesn't mean

After five heads in a row, tails isn't "due". The coin doesn't know what came before. The sixth toss is again {1/2}. The law of large numbers doesn't say that luck is *paid back*. The five heads just hardly matter any more after ten thousand tosses.

## One after another: the tree

In a bag there are 3 green and 2 yellow feijoas (yellow means overripe). You take two without looking.

!ptree G:3/5 Y:2/5 ; G:2/4 Y:2/4 ; G:3/4 Y:1/4 | G is green, Y is yellow. Without putting back: the second row has changed

*Without replacement*: after the first one only 4 are left. If it was a green one, there are 2 green ones left.

::: Both green
? {3/5} × {2/4} = {6/20}
= {3/10}
:::

Along the branches you multiply. If you put the first one **back**, it would be {3/5} × {3/5} = {9/25}, a bit more.

## Not: the shortcut

What's the probability of at least one head in three tosses? Don't count everything. Only *one* case doesn't fit: tails, tails, tails. {1/8}. So 1 − {1/8} = **{7/8}**.

If you see "at least one", think of "none".

## When nobody can count

Will the ferry be on time? Will this kiwi chick survive the first year? There's no table with equal boxes for that. You need data: out of 200 crossings 176 were on time: 88%. It's an experimental probability, and it's only as good as the data. (Were they all in summer?)

## Is the game fair?

Two dice. If the difference is 0, 1 or 2, then I win. With 3, 4 or 5 you win. Three numbers each, so it's fair?

Count: 6 boxes have the difference 0, 10 have the 1, 8 have the 2. That's 24 out of 36. I win twice as often. *Same number of possibilities* doesn't mean *equally likely*. A lot of games at the fair and on phones live on that.

## Try these

1. P(sum of 5) with two dice
2. P(not a six) with one die
3. 5 red, 3 blue marbles, two without replacement: P(both blue)
4. In 80 throws a drawing pin lands point up 52 times. What would you expect in 200?

*Answers: {4/36} = {1/9}. {5/6}. {3/8} × {2/7} = {3/28}. 130.*

## For families

Play the difference game ten times and let your child find out why you keep winning. Then ask them to change the rules so that it's fair. Whoever has understood that sees through lotteries and loot boxes as well.
