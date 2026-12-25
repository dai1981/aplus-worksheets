## Press the same key again and again

Put your calculator in radian mode, type in any number you like and press **cos**. Then press cos again on the answer, and again, about forty times. Everybody in the class ends up at 0.739085…, whatever number they began with.

You have just solved the equation cos x = x, and no algebra on earth can solve it exactly. That is **iteration**: feed each answer back in as the next question.

## A square root from the Stone Age of computing

The clerks of Babylon found square roots four thousand years ago with a method that calculators still use in one form or another.

Suppose 3 is a guess for √10. Then 10 ÷ 3 is about 3.333. One of the two is too small and the other too big. So take the middle of them, and that is the next guess.

x_(n+1) = {1/2}(x_n + 10 ÷ x_n)

::: Two steps are nearly enough
? Start with x_0 = 3 and find x_1 and x_2.
x_1 is half of 3 + 3.3333, about 3.16667
x_2 is half of 3.16667 + 3.15789, about 3.16228
= √10 is 3.162277…, so x_2 is already right to five figures
:::

The small number at the foot of the x is only a label: first guess, second guess, third guess. It is not a power and not a multiplier.

## Quicker with ANS

You do not need to type every value again.

!flow Type 3, then the equals key ; Type 0.5 × (ANS + 10 ÷ ANS) ; Press equals again ; Stop when nothing changes

Keep all the digits while you work. If you round in the middle, the last figures of your answer may be wrong. Round once, at the end.

## Making a formula from an equation

Any equation can be rearranged to say “x equals something with x in it”. Take x^3 − 2x − 1 = 0.

| Rearranged | Formula |
| x^3 = 2x + 1 | x_(n+1) = the cube root of (2x_n + 1) |
| 2x = x^3 − 1 | x_(n+1) = {1/2}(x_n^3 − 1) |

Both are correct algebra. But start both at x = 2 and see what happens.

| Step | First formula | Second formula |
| 0 | 2 | 2 |
| 1 | 1.7100 | 3.5 |
| 2 | 1.6411 | 20.94 |
| 3 | 1.6241 | over 4,500 |

The first one settles at 1.618. The second one runs away. So a rearrangement can be right and still useless. In an exam the formula will be given, or it will be one that works.

**To go back** from a formula to the equation, drop the labels and tidy up. From x = the cube root of (2x + 1) you get x^3 = 2x + 1.

## Is there a solution at all?

Before you start, look for one. If a smooth curve is below the axis at one place and above it at another, it must have crossed on the way.

::: Trap the root
? Show that x^3 − 2x − 1 = 0 has a solution between 1 and 2.
At x = 1: 1 − 2 − 1 is −2
At x = 2: 8 − 4 − 1 is 3
The sign changes and the curve has no gaps.
= There is a solution between 1 and 2
:::

Say both things: the sign **changes** and the function is **continuous**. The graph of 1 over x changes sign from −1 to 1 without ever being zero, because it has a gap.

The same idea proves how accurate an answer is. To show that the root is 1.62 correct to two decimal places, test 1.615 and 1.625. If the signs differ, the root lies between, and everything between rounds to 1.62.

## Iteration in your pocket

A savings account does it: take the balance, multiply by the factor, add this month’s deposit, repeat. So does a weather forecast, which works out the next few minutes from the present ones, thousands of times over. On a spreadsheet you write the formula once and drag it down.

## Is it on the course?

Iteration formulas are not named in the Leaving Certificate syllabus. Two close relatives are: sequences given by a rule, and approximate solutions read from a graph. Understanding this page will help you with both, and with limits, because you can **watch** a sequence close in on a number.

## Check yourself

1. x_(n+1) = 6 − 5 ÷ x_n and x_0 = 2. Find x_1 and x_2.
2. Which equation is being solved in question 1? Solve it exactly.
3. Why can you not start the method for √10 at 0?

*Answers: 1. 3.5 and about 4.571. 2. x^2 − 6x + 5 = 0, so x is 1 or 5. The steps go to 5. 3. You would have to divide by 0.*
