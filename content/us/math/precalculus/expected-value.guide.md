## What would happen on average?

A game: you roll one die. With a 6, you get $12. Otherwise nothing. Would you pay $3 to play?

Imagine you play 600 times. You will roll about 100 sixes and win about $1,200. But you have paid $1,800. So you lose $600 in 600 games, one dollar per game. Do not play.

This is the entire idea. The **expected value** is what one round is worth on average, if you play very often. Instead of really playing 600 times, multiply each result by its probability, and add.

12 × {1/6} + 0 × {5/6} = 2

A game that is worth $2 and costs $3.

## A table keeps it tidy

::: Weighted average
? A wheel shows $0 with probability 0.5, $4 with 0.3, and $15 with 0.2. Find the expected value.
0 × 0.5 = 0. 4 × 0.3 = 1.20. 15 × 0.2 = 3.
= $4.20
:::

First check whether the probabilities add up to 1. If one is missing, you can find it that way.

And do **not** divide by 3 at the end. The normal average of 0, 4, and 15 is 6.33, but that would only be right if all three results were equally likely. The probabilities already do the dividing.

You will never win exactly $4.20 on this wheel. The expected value does not have to be a possible result, just as a family does not have 1.9 children.

!bars 5/10 3/10 2/10 | How often each result appears: $0, $4, and $15.

## Pay or do not pay

::: The net gain
? Tickets cost $5. There are 500 of them, with one prize of $800 and four prizes of $100. What is a ticket worth?
Expected prize: 800 × {1/500} + 100 × {4/500} = 1.60 + 0.80 = $2.40.
Minus the price: 2.40 − 5.
= −$2.60 per ticket
:::

There are two ways, and both are correct. Either calculate the prize first and subtract the price once at the end, or subtract the price from **every** result (795, 95, −5). But do not mix them. If you subtract from the winners only, you forget the most common case: paying and getting nothing.

A game is **fair** if the expected gain is 0. For the wheel above, a fair price would be $4.20.

::: What should the prize be?
? A game costs $2. You win with probability {1/8}. For which prize is it fair?
p × {1/8} = 2.
= $16
:::

No casino in the world offers fair games. In American roulette you win $35 with probability {1/38} and lose $1 with {37/38}. Expected value: {35 − 37//38} = −{2/38}, about −5 cents for each dollar. This does not sound like much. But they turn the wheel all night long.

## Many tries of the same kind

If you try something n times, and it works with the probability p each time, you expect n × p successes. 20 free throws with 75 percent: 15 hits. You did not need a table.

But how likely is a certain number of hits?

::: Exactly three
? A seed sprouts with probability 0.8. You plant 4. How likely is it that exactly 3 sprout?
One order: 0.8^3 × 0.2 = 0.1024.
The one that fails can be any of the 4: ₄C₃ = 4.
= 0.4096, about 41 percent
:::

The factor 4 is the one that gets forgotten. "Three yes, one no" can happen in four different orders.

And at least one? 1 − 0.2^4 = 0.9984. Practically certain.

Notice that you expect 3.2 seeds, and still exactly 3 happens in only 41 percent of cases. "Expected" does not mean "will happen".

## Insurance: a bad bet that makes sense

::: From the company's side
? A phone insurance costs $90 per year. With probability 0.12, the company must pay $500. What does it earn on average?
500 × 0.12 = 60.
= $30 per customer
:::

So for you, it is a loss of $30 per year on average. Should nobody buy insurance, then? For a phone, probably not. If it breaks, you are annoyed, but you can pay for it. For a house, yes! A fire would ruin you, and you do not live 600 times. The company has thousands of customers, so the average is real for it. For you there is only one single case.

So the rule is: the expected value is good advice when something happens **often** or when you can afford the loss. It is bad advice for a unique, enormous risk.

## Decide with numbers

::: Two plans
? You sell ice cream at a festival. A large order brings $900 if the sun shines and −$300 if it rains. A small one brings $400 or $100. The chance of rain is 40 percent. What do you do?
Large: 900 × 0.6 − 300 × 0.4 = 540 − 120 = 420.
Small: 400 × 0.6 + 100 × 0.4 = 240 + 40 = 280.
= On average, the large order is better.
:::

At which chance of rain do both plans become equal? Call it r: 900 − 1,200r = 400 − 300r, so r = {500/900}, about 56 percent. Now you do not have to believe the weather report exactly. You only need to know whether it is above or below 56. This is how managers use expected values: not to know the future, but to know what would have to be true for the other choice to be better.

## The trap of the long wait

After ten times black in roulette, many people bet on red, because it "must come now". The wheel has no memory. The expected value of the next round is exactly the same as before, −5 cents. The average only settles because thousands of future rounds water down the ten blacks, and not because the wheel makes up for them.
