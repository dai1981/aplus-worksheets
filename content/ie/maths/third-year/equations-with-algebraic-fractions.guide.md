## Two cyclists, one equation

Aoibhín and Donal both cycle the same 24 km route from Sligo out by Strandhill. Aoibhín goes 4 km/h faster and arrives half an hour earlier. How fast does each of them cycle?

You know a distance and something about times. Time is distance over speed, so the unknown speed lands in the **denominator**. That is where these equations come from in real life.

Let Donal’s speed be x.

{24//x} − {24//x + 4} = {1/2}

We shall solve it at the end of the page. First, the method.

## Clear the bottom, but clear all of it

Multiply **every** term by the common denominator. Each fraction then loses its bottom.

::: One unknown denominator
? Solve {12//x} = x + 1.
Multiply both sides by x: 12 = x(x + 1)
12 = x^2 + x, so x^2 + x − 12 = 0
Factorise: (x + 4)(x − 3) = 0
= x = −4 or x = 3
:::

Check both. Twelve over 3 is 4, which is 3 + 1. Twelve over −4 is −3, which is −4 + 1. Good.

A term with no fraction also has to be multiplied. In {6//x} + 1 = x, the 1 becomes x and not 1. **Writing the plain number down unchanged is the mistake seen most often.**

## Two brackets below

::: Two different denominators
? Solve {3//x − 1} + {4//x + 2} = 2.
Common denominator: (x − 1)(x + 2)
3(x + 2) + 4(x − 1) = 2(x − 1)(x + 2)
Left: 7x + 2. Right: 2x^2 + 2x − 4
0 = 2x^2 − 5x − 6
The factors are not whole numbers, so use the formula: b^2 − 4ac is 25 + 48, or 73.
x = {5 ± √73//4}
= x ≈ 3.39 or x ≈ −0.89
:::

Notice what multiplied what. The 3 had x − 1 under it, so it is left with the **other** bracket.

## The answer that is not an answer

Division by zero has no meaning. Before you start, write down the values that would make a denominator zero. They can never be solutions, even if your algebra produces them.

::: A solution that must go
? Solve {x//x − 3} = {3//x − 3} + 2.
Forbidden: x = 3
Multiply by x − 3: x = 3 + 2(x − 3)
x = 3 + 2x − 6, so x = 3
But 3 is forbidden.
= No solution
:::

Every step was correct, and still there is no solution. Multiplying by x − 3 was only allowed when it was not zero. So the check at the end is not politeness. It is part of the method.

## Back to Sligo

Multiply every term by 2x(x + 4):

48(x + 4) − 48x = x(x + 4)

The 48x terms cancel, leaving 192 = x^2 + 4x.

::: Finish the ride
? Solve x^2 + 4x − 192 = 0 and answer the question.
Two numbers that multiply to −192 and differ by 4: 16 and 12
(x + 16)(x − 12) = 0
x = −16 makes no sense as a speed.
= Donal rides at 12 km/h and Aoibhín at 16 km/h
:::

Check in the story, not in the equation: 24 km at 12 km/h takes 2 hours, and at 16 km/h it takes 1.5 hours. Half an hour apart. If your equation were wrong, only this check would show it.

## Setting up the story

| Story | The fraction | The usual link |
| journey | distance over speed | one time is longer |
| shared cost | total over number of people | each pays more when some drop out |
| buying | total over price | you get fewer when the price rises |

Put the **bigger** fraction first when you subtract. Smaller speed means more time, and fewer people means a bigger share. If you put them in the wrong order, your quadratic will have no sensible root.

## Check yourself

1. Which values of x are forbidden in {5//x + 2} = {x//x − 7}?
2. Solve {10//x} = x − 3.
3. A bus costs €240. Two people cancel and each of the others pays €4 more. How many had booked?

*Answers: 1. −2 and 7. 2. x = 5 or x = −2. 3. 240 over (x − 2) less 240 over x is 4, which gives x^2 − 2x − 120 = 0, so 12 people had booked.*
