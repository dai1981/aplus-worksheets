## Which form do I need?

The same quadratic can be written in three ways. None of them is "the right one". Each of them shows you something different without any calculation.

| Form | Example | You see straight away |
| expanded | y = 2x^2 − 12x + 10 | cuts the y-axis at 10 |
| factorised | y = 2(x − 1)(x − 5) | cuts the x-axis at 1 and 5 |
| turning point | y = 2(x − 3)^2 − 8 | turning point (3, −8) |

!fn -1 7 -10 12 1 2 2*x^2-12*x+10 o,1,0 o,5,0 .A,3,-8 x=3 | One parabola, three forms

In Mathematical Methods you're expected to go from any one to any other. The question tells you where to go: *intercepts* → factorise, *maximum* or *minimum* → turning point form.

## From expanded to turning point

If there's a number in front of x^2, take it out of the first two terms **only**.

::: With a number in front
? Write y = 2x^2 − 12x + 10 in turning point form.
y = 2(x^2 − 6x) + 10
y = 2(x^2 − 6x + 9 − 9) + 10
y = 2(x − 3)^2 − 18 + 10
= y = 2(x − 3)^2 − 8
:::

Look at the −9: when it leaves the bracket, it gets multiplied by 2. That's the step where most mistakes happen. Check it with x = 0: 2 × 9 − 8 = 10. Right.

With letters you get: the axis of symmetry is always **x = −{b//2a}**. That's halfway between the two zeros, because the ±√ part goes the same distance to the left as to the right.

## The discriminant answers questions about lines

You already know that Δ = b^2 − 4ac counts the solutions. In Year 11 it's used for more than that: it tells you *how a line and a parabola meet*.

::: A line that just touches
? For which c is y = 2x + c a tangent to y = x^2 − 4x + 7?
x^2 − 4x + 7 = 2x + c
x^2 − 6x + (7 − c) = 0
Touching means exactly one solution: 36 − 4(7 − c) = 0
8 + 4c = 0
= c = −2
:::

Two solutions: the line cuts it. None: it misses it. No calculus needed! Do check it: x^2 − 6x + 9 = (x − 3)^2, so it touches at x = 3.

If the parabola should be *entirely above* the x-axis, you need a > 0 **and** Δ < 0.

## Finding the rule from facts

How many facts do you need? A quadratic has three unknown numbers, a, b and c, so you need three facts. Choose the form that uses them best.

- two x-intercepts and a point → y = a(x − p)(x − q)
- turning point and another point → y = a(x − h)^2 + k
- three ordinary points → y = ax^2 + bx + c and three equations

::: The Harbour Bridge
? The main arch of the Sydney Harbour Bridge has a span of 503 m, and its top is about 134 m above the water. Suppose that it's a parabola beginning at water level. Find a rule with the origin in the middle, at the water.
Turning point (0, 134): y = ax^2 + 134
It hits the water at x = 251.5: a × 251.5^2 + 134 = 0
a = −134 ÷ 63 252.25 = −0.00211…
= y = −0.00212x^2 + 134
:::

Is it really a parabola? Take a photo of the bridge from the front, put a grid over it and measure five points. (In reality the arch starts from supports a little above the water. A good model tells you what it leaves out.)

## The largest profit

::: Ticket prices
? A school play sells 200 tickets at $12. For each dollar more, 10 fewer people come. Which price brings in the most?
Rise of x dollars: (12 + x)(200 − 10x)
Zeros: x = −12 and x = 20
The maximum is halfway between: x = 4
= $16, with 160 tickets: $2560 instead of $2400
:::

You don't have to expand anything. Zeros, middle, finished. The factorised form is also the fastest way to the turning point if the zeros are nice.

## Quadratic inequalities

Solve x^2 − 2x − 8 > 0. *First* find the zeros, 4 and −2. *Then* look at the picture: a smile that's above the axis on the outside.

> x < −2 or x > 4

Writing "x > 4 or −2" is meaningless. And if it's < 0, you want the part in the middle: −2 < x < 4. A three-second sketch is safer than any rule.

::: For which k?
? When does x^2 + kx + k + 3 = 0 have two different solutions?
k^2 − 4(k + 3) > 0
k^2 − 4k − 12 > 0, so (k − 6)(k + 2) > 0
= k < −2 or k > 6
:::

Here a quadratic inequality hides inside a question about the discriminant. That's a very popular combination in exams.

## Sum and product

If the solutions are p and q, then (x − p)(x − q) = x^2 − (p + q)x + pq. So for x^2 + bx + c = 0 the **sum is −b** and the **product is c**. Use it for checking: x^2 − 7x + 11 = 0 has the solutions 4.62 and 2.38. Sum 7, product 11 (nearly, because they're rounded). It's quicker than substituting.

Something to puzzle over: the solutions of x^2 − 7x + 11 = 0 are p and q. Find p^2 + q^2 *without* working out p and q. (Tip: what's (p + q)^2?)

## For parents and carers

"Mathematical Methods" is the course that most science, engineering and economics degrees expect. In the first few weeks much of it looks like Year 10, but it goes faster, and it's done without a calculator more often. If something from last year is shaky (factorising, fractions, negative numbers), now's the moment to repair it: ten minutes a day helps more than a long Sunday.
