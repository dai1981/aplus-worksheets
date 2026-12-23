## Fractions, only with x

Everything that you know about {6/8} is still true here. {6/8} = {3 × 2//4 × 2}, and the common **factor** 2 disappears. You would never write {6/8} = {5 + 1//7 + 1} and cross out the 1. With x, exactly this happens all the time.

**Only cancel what is multiplied, and never what is added.**

{x + 4//x + 7} cannot be simplified. If you are tempted, put in x = 1: {5/8}. If you cross out the x, you get {4/7}. That is a different number.

::: Factor, then cancel
? Simplify {x^2 + 3x − 10//x^2 − 4}.
Top: (x + 5)(x − 2). Bottom: (x + 2)(x − 2).
Now (x − 2) is a factor on both sides.
= {x + 5//x + 2}
:::

So the first step is always the same: **factor everything**. Do not start to calculate before that.

A small special case: 5 − x and x − 5 are opposites. {5 − x//x − 5} = −1.

## Numbers that are not allowed

In the example, x must not be 2 and not be −2, because then you would divide by 0. In the simplified result, only the −2 is still visible. The 2 is forbidden all the same, because you find forbidden numbers in the **original** denominator.

!fn -8 8 -6 8 2 2 (x+5)/(x+2) x=-2 o,2,1.75 | The graph of the original fraction: a wall at −2 and a tiny hole at 2.

## Multiply and divide: the easy part

Multiplying is easier than adding, as with normal fractions. Factor all four parts, cancel across, done.

::: Divide = flip the second one
? Simplify {x^2 − 9//x + 1} ÷ {x − 3//2x + 2}.
{(x − 3)(x + 3)//x + 1} × {2(x + 1)//x − 3}.
(x − 3) and (x + 1) cancel.
= 2(x + 3)
:::

Flip first, and cancel afterward. If you cancel before flipping, you cancel the wrong parts.

## Add and subtract: find a common bottom

{1/6} + {3/4} needs 12, not 24. In the same way, take each factor only as often as you really need it.

| Denominators | Common denominator |
| x and x + 2 | x(x + 2) |
| 3x and x^2 | 3x^2 |
| x^2 − 1 and x + 1 | (x − 1)(x + 1) |
| (x + 4)^2 and 5(x + 4) | 5(x + 4)^2 |

::: Watch the minus
? Simplify {5//x − 2} − {3//x + 1}.
Common denominator: (x − 2)(x + 1).
Top: 5(x + 1) − 3(x − 2).
5x + 5 − 3x **+ 6**.
= {2x + 11//(x − 2)(x + 1)}
:::

The minus in front of the second fraction belongs to its **whole** top. Put it in parentheses, always. This is the most expensive mistake in the chapter.

You may leave the denominator in factored form. It is easier to read, and you see the forbidden numbers at once. But look at the top again: can it be factored, and does something cancel?

::: It is not over yet
? Simplify {x//x^2 − 4} + {1//x + 2}.
Common denominator: (x − 2)(x + 2).
Top: x + (x − 2) = 2x − 2 = 2(x − 1).
Nothing cancels here.
= {2(x − 1)//(x − 2)(x + 2)}
:::

## A fraction inside a fraction

It looks frightening, but there is a simple way. Find the common denominator of all the **small** fractions, and multiply the big top and the big bottom by it.

::: One step makes it flat
? Simplify {1 − {4/x}//1 − {16/x^2}}.
The small denominators are x and x^2. Multiply top and bottom by x^2.
{x^2 − 4x//x^2 − 16} = {x(x − 4)//(x − 4)(x + 4)}.
= {x//x + 4}
:::

## Check with a number

Is your result right? Take a harmless number, such as x = 3, and put it into the original problem and into your answer. For {5//x − 2} − {3//x + 1}, the original gives 5 − {3/4} = 4.25. The answer gives {17/4} = 4.25. If the two agree, you are almost certainly right. Do not take 0 or 1, because too many mistakes stay hidden there.

## There and back

You drive 60 miles to your grandparents at x miles per hour. On the way back there is traffic, and you are 20 miles per hour slower. The total time is {60/x} + {60//x − 20}. With the common denominator, this is {120x − 1,200//x(x − 20)}.

For x = 60: {6,000//2,400} = 2.5 hours. Check: 1 hour there and 1.5 hours back. By the way, the average speed is 120 miles ÷ 2.5 hours = 48, and **not** 50, the middle of 60 and 40. You spend more time on the slow way, so it counts more.
