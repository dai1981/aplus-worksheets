## Shadows on the axes

Imagine the graph as a wire. Shine a light from above, and the wire throws a shadow on the x-axis. That shadow is the **domain**. Shine a light from the side, and the shadow on the y-axis is the **range**.

!fn -5 6 -4 6 1 1 (x+3)*0.75-2@-3:5 -3,-2 o,5,4 | From left to right the graph covers −3 to 5. From bottom to top it covers −2 to 4.

Now look at the two ends. The dot at −3 is filled: it belongs to the graph. The dot at 5 is open: the graph comes as close as you like, but that point itself is missing.

- Domain: −3 ≤ x < 5, or [−3, 5)
- Range: −2 ≤ y < 4, or [−2, 4)

One open dot changes **both** answers, because the missing point has an x-value and a y-value.

## The range is not always at the ends

It is tempting to read the range from the two end points. That fails as soon as the graph turns.

!fn -2 6 -3 7 1 1 (x-2)^2-2@0:5 0,2 5,7 V,2,-2 | The ends have the heights 2 and 7, but the lowest point is in between.

Here the domain is 0 ≤ x ≤ 5. The range is −2 ≤ y ≤ 7, **not** 2 ≤ y ≤ 7. So for the range, always search for the highest and the lowest point of the whole wire.

## Writing it down

There are two languages, and tests use both.

| In words | Inequality | Interval |
| from −3 to 5, both included | −3 ≤ x ≤ 5 | [−3, 5] |
| between −3 and 5, ends not included | −3 < x < 5 | (−3, 5) |
| 4 or more | x ≥ 4 | [4, ∞) |
| less than 4 | x < 4 | (−∞, 4) |
| everything | all real numbers | (−∞, ∞) |

Three things to remember:

- The smaller number always stands on the left. (4, −∞) does not exist.
- A square bracket grabs its number, a round one lets it go.
- Infinity is not a number that you can reach, so it never gets a square bracket.

Be careful: (−3, 5) can be an interval **or** a point. The sentence around it tells you which one.

## When there is only a rule

Without a graph, ask two different questions.

**Domain: is there a number that I am not allowed to put in?** In this course there are only two forbidden things: a negative number under a square root, and a zero in a denominator.

**Range: which results can come out?** Think about the part that cannot be negative.

| Rule | Not allowed | Domain | Smallest or largest result | Range |
| 2x − 7 | nothing | all real numbers | none | all real numbers |
| x^2 + 4 | nothing | all real numbers | x^2 is at least 0 | y ≥ 4 |
| 9 − x^2 | nothing | all real numbers | you subtract at least 0 | y ≤ 9 |
| \|x\| − 5 | nothing | all real numbers | a distance is at least 0 | y ≥ −5 |
| √(x − 6) + 1 | x below 6 | x ≥ 6 | a root is at least 0 | y ≥ 1 |
| {1/x} | x = 0 | x ≠ 0 | the result is never 0 | y ≠ 0 |

::: Look inside the root
? Find the domain of f(x) = √(10 − 2x).
The inside must not be negative: 10 − 2x ≥ 0.
−2x ≥ −10. Divide by −2 and flip: x ≤ 5.
= x ≤ 5
:::

Many students see a root and write "x ≥ something" automatically. Here it is the other way around. Test it: for x = 0 you get √10, which is fine. For x = 9 you get √(−8), which is not.

## Lists of points

For a few single points there is no "from … to". You just list the values in curly braces, in order, each one once.

::: Dots, not a line
? A relation is {(3, 1), (−2, 4), (0, 1), (5, −6)}. Give the domain and the range.
The first numbers are −2, 0, 3, 5.
The second numbers are −6, 1, 4. The 1 appears twice, but you write it once.
= domain {−2, 0, 3, 5}, range {−6, 1, 4}
:::

A repeated y-value is fine for a function. A repeated **x**-value with two different y-values is not.

## What makes sense in real life?

The rule C(n) = 15n works for n = −4 and for n = 2.7. The bowling alley does not. In a story, ask three questions.

1. Can the input be negative?
2. Can it be a fraction, or do you count whole things?
3. Is there a largest value?

::: A candle
? A candle is 24 cm tall and burns down 3 cm an hour. h(t) = 24 − 3t. Find a sensible domain and range.
Time starts at 0. The candle is gone when 24 − 3t = 0, so at t = 8.
The height goes from 24 down to 0, with every value in between.
= domain 0 ≤ t ≤ 8, range 0 ≤ h ≤ 24
:::

For tickets it is a list instead: with at most 5 tickets at $15 each, the domain is {0, 1, 2, 3, 4, 5} and the range is {0, 15, 30, 45, 60, 75}. A line through these dots would claim that someone bought half a ticket.
