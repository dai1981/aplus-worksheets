## A name and an empty box

f(x) = 3x − 4 is a small machine. Its name is f. The x is only a placeholder, so you can also read it like this:

f(▢) = 3 × ▢ − 4

Whatever stands in the parentheses goes into **every** box, and nothing else changes.

| Put in | Write | Simplify |
| 5 | 3 × 5 − 4 | 11 |
| −2 | 3 × (−2) − 4 | −10 |
| a | 3a − 4 | 3a − 4 |
| x + 1 | 3(x + 1) − 4 | 3x − 1 |

That is the whole trick for "expressions as inputs". A letter or a sum goes into the box exactly like a number. Always bring its parentheses along.

::: Two boxes in the rule
? g(x) = x^2 − 5x. Find g(−3).
g(▢) = ▢^2 − 5 × ▢, so g(−3) = (−3)^2 − 5(−3).
9 + 15 = 24.
= 24
:::

The parentheses save you twice here: (−3)^2 is positive 9, and −5 times −3 is positive 15.

## Two kinds of questions

These two look almost the same, and they go in opposite directions.

- **Find f(6).** The 6 is the input. You calculate.
- **Find x when f(x) = 6.** The 6 is the output. You solve an equation.

!fn -2 6 -6 10 1 2 2*x-3 .A,5,7 .B,2,1 | y = 2x − 3. Point A says f(5) = 7. Point B says f(2) = 1.

On a graph, f(5) means: start at 5 on the x-axis, go to the line, and read the height, 7. For f(x) = 1 you start at 1 on the y-axis, go sideways to the line, and read the x-value, 2. In a table it is the same: search in the x-row or search in the f(x)-row.

::: Backward
? h(x) = 10 − 4x. For which x is h(x) = −6?
Write the rule equal to the output: 10 − 4x = −6.
−4x = −16.
= x = 4
:::

One output can also belong to several inputs. For g(x) = x^2, the equation g(x) = 25 has two answers, 5 and −5. But g(5) has only one answer. That is what makes it a function.

## A sentence hides in every f(3) = 10

In a story, translate the notation into a sentence with units. Input first, then output.

W(t) is the water in a tub, in gallons, t minutes after the faucet is opened.

| Notation | Sentence |
| W(0) = 5 | At the start there are 5 gallons in the tub. |
| W(8) = 29 | After 8 minutes there are 29 gallons. |
| W(8) − W(0) = 24 | In the first 8 minutes, 24 gallons were added. |
| W(t) = 40 | The question: at what time are there 40 gallons? |
| W(3) < W(6) | There is more water after 6 minutes than after 3. |

Tests like to swap the numbers: "After 29 minutes there are 8 gallons." The number **inside** the parentheses is always the time.

## f(x + 2) is not f(x) + 2

These are three different things. Take f(x) = 3x + 1.

- f(x + 2): change the input. 3(x + 2) + 1 = 3x + 7.
- f(x) + 2: change the output. 3x + 1 + 2 = 3x + 3.
- 2f(x): double the output. 2(3x + 1) = 6x + 2.

Ask yourself: is it inside or outside the parentheses? Inside, the change happens **before** the machine works. Outside, it happens after.

A quick way to see that two of them differ is x = 0. Here they give 7, 3, and 2.

## Two machines in a row

f(g(2)) looks scary, but you only work from the inside to the outside.

::: From the inside out
? f(x) = 2x + 5 and g(x) = x^2 − 1. Find f(g(2)) and g(f(2)).
g(2) = 4 − 1 = 3. Then f(3) = 6 + 5 = 11.
f(2) = 4 + 5 = 9. Then g(9) = 81 − 1 = 80.
= f(g(2)) = 11 and g(f(2)) = 80
:::

The order matters. First shoes and then socks is not the same as first socks and then shoes.

If you see f(4) + g(4), it is simpler: calculate both and add. Nothing goes into anything else.

## Why not just write y?

With y you can only talk about one rule at a time. With names you can keep two phone plans apart, A(m) and B(m), and write the interesting question in one line: for which m is A(m) = B(m)? With plan A at $20 plus $0.10 a minute, and plan B at $35 flat, that is 20 + 0.10m = 35, so m = 150 minutes. Below that, plan A is cheaper.
