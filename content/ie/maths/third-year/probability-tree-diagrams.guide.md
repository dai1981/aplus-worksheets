## Behind one of three doors

A game show has three doors. A car is behind one of them and a goat behind each of the others. You choose door 1. The host knows where the car is. He opens another door, always one with a goat, and asks: *do you want to change?*

Nearly everyone says it makes no difference. In 1990 a magazine printed the right answer, and thousands of readers wrote in to say it was wrong. Some of them were mathematicians. A tree settles the argument in two lines, and we shall draw it at the end.

## Reading a tree

Every fork is one event. Every path from left to right is one complete story.

- The branches at each fork add to **1**. If they do not, stop and fix it.
- **Multiply along** a path. This happens *and then* that happens.
- **Add between** paths. This story *or* that story.

Multiplying makes sense if you think of a crowd. Imagine 100 people. Half of them take the left branch, and a fifth of those go left again. A fifth of a half is a tenth, so 10 people.

## Socks in the dark

There are 5 black and 3 white socks in a drawer. You take two without looking.

!ptree B:5/8 W:3/8 ; B:4/7 W:3/7 ; B:5/7 W:2/7

The second fork has sevenths, since one sock has gone. Which number on top has dropped depends on what you already hold.

::: Do they match?
? What is the probability that the two socks are the same colour?
Black and black: {5/8} × {4/7} = {20/56}
White and white: {3/8} × {2/7} = {6/56}
Two different stories, so add.
{26/56}
= {13/28}
:::

That is a little less than a half. Do not simplify until the end: fractions with the same bottom are easier to add.

A useful check: all four paths together must make 1. The other two are {15/56} each, and 20 + 6 + 15 + 15 is 56.

## Put back or keep?

| Clue in the question | Second fork |
| “replaced”, spinners, dice, coins | the same as the first |
| “without replacement”, “takes two”, “both picked” | one fewer below, and perhaps above |
| “if it rains… if it does not…” | given to you; the two forks differ |

“She takes two sweets **at the same time**” still counts as without replacement. Imagine that one touches her fingers a moment earlier.

## “At least one” has a shortcut

::: Will the bus ever be late?
? A bus is late with probability 0.2 each day, independently. What is the probability that it is late at least once in 5 days?
The opposite of “at least once” is “never”.
Never late: 0.8^5 is about 0.328
1 − 0.328
= about 0.672
:::

The full tree would have 32 paths, and 31 of them contain a late bus. The one path you do not want is far quicker.

## Trees run on whole people too

Put frequencies on the tree if the decimals make you dizzy. Say that 30% of a school’s students cycle, 60% of the cyclists wear a hi-vis vest, and 10% of the others wear one. Take 200 students.

!flow 200 students ; 60 cycle, 140 do not ; 36 cyclists and 14 others wear a vest ; 50 vests in all

So 50 out of 200, or {1/4}, wear a vest. Now a harder question: you see someone in a vest. How likely is it that they cycle? 36 of the 50, so 72%. That kind of question, where you are told the *end* of the story, is much friendlier with whole people.

## Back to the doors

Suppose you decide in advance to change.

- With probability {1/3} your first door has the car. Changing **loses**.
- With probability {2/3} your first door has a goat. The host must open the other goat, so the remaining door has the car. Changing **wins**.

So changing wins two times out of three. The host is not picking at random. He gives you information, and it would be a pity to waste it.

Try it with three playing cards and a friend. Play 30 rounds of “always change” and 30 of “never change”, and compare the relative frequencies with the theory.

## Check yourself

1. A bag has 4 red and 6 green counters. Two are taken without replacement. Find the probability of one of each colour.
2. A coin is tossed 4 times. What is the probability of at least one head?
3. In the sock drawer, how many socks must you take to be **certain** of a matching pair?

*Answers: 1. Two paths of 24/90 each, together 8/15. 2. 15/16. 3. Three.*
