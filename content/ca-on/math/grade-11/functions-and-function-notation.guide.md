## A machine with a rule

You put in a 5, out comes a 13. Put in 5 again: 13 again. A **function** is a machine you can rely on. For each input there's *exactly one* output.

!flow 5 ; × 2 ; + 3 ; 13 | The machine f. Its rule: f(x) = 2x + 3.

A vending machine that gives you juice for B4 today and chips tomorrow isn't a function. But two buttons may well give the *same* juice. That's allowed!

**In a graph:** move a vertical ruler across. If it ever hits the curve twice, it isn't a function. A circle fails, a parabola passes.

## f(x) is not f times x

f is the *name* of the machine, x what goes in, f(x) what comes out. f(4) says: "Replace each x with 4."

::: With a negative
? f(x) = x² − 3x + 1. Find f(−2).
(−2)² − 3(−2) + 1
4 + 6 + 1
= 11
:::

Put brackets around whatever goes in. −2² without them would be −4, and everything after that is wrong.

## Forward and backward

Two questions that look nearly the same:

- **f(3) = ?** You know the input. Put it in.
- **f(x) = 3** You know the *output*. Solve an equation.

::: Backward
? g(x) = x² − 5. When is g(x) = 11?
x² = 16
= x = 4 or x = −4
:::

On the graph: f(3) means go to 3 on the *x-axis* and up. f(x) = 3 means go to 3 on the *y-axis* and across. And f(3) = 10 is only another way to write the point (3, 10).

## Not only numbers go in

::: Letters in the machine
? f(x) = 5x − 1. Find f(a + 2).
5(a + 2) − 1
= 5a + 9
:::

f(a + 2) isn't f(a) + 2! That would be 5a + 1. And f(2x) isn't 2f(x). Here f(2x) = 10x − 1, but 2f(x) = 10x − 2.

You'll need this for the famous expression {f(x + h) − f(x)//h}. For f(x) = x² that's {x² + 2xh + h² − x²//h} = 2x + h. In Grade 12 the whole of calculus begins there. Now you've already seen it.

## Several functions at once

f(x) = 4x + 1 and g(x) = x² − 2. Then f(2) + g(3) = 9 + 7 = 16. First work out each one on its own. Only then add.

## What does it mean?

C(n) = 11n + 6 is the cost of n pizzas with delivery.

| Written | In words |
| C(4) = 50 | 4 pizzas cost $50 |
| C(n) = 83 | How many can I get for $83? (7) |
| C(5) − C(4) | the price of one more pizza |
| C(0) = 6 | delivery without any pizza |

A sentence with *units* shows that you've understood it: "4 pizzas," "50 dollars."

## Function or not?

Decide, and give a reason.

1. student → birthday
2. birthday → student
3. postal code → street
4. temperature in °C → temperature in °F
5. time of day → height of the tide in Moosonee

(1 yes. 2 no, two students can share a day. 3 no, often there are several. 4 yes. 5 yes.) Look for two more from your day, one that works and one that doesn't.

## Coding knows it, too

`def f(x): return 2*x + 3`. In Python a function looks almost exactly like that. f(5) gives 13. If you know one, you know the other.

## For the course

MCR3U begins here because everything later, exponential, sinusoidal, discrete, is written with f(x). The Ontario curriculum also asks you to explain the difference between a *relation* and a *function*, and to connect "numeric, graphical and algebraic representations." So for each of the questions above, draw a quick graph. It costs a minute, and it's worth marks.
