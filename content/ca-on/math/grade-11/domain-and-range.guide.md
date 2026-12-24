## What may go in? What can come out?

The **domain** is everything you're allowed to put into the function. The **range** is everything that can come out.

For a graph there's a simple picture. Shine a light from *above*: the shadow on the x-axis is the domain. Shine it from the *side*: the shadow on the y-axis is the range.

!fn -5 5 -2 8 1 1 0.5*x^2-1 V,0,-1 | y = 0.5x² − 1. The shadow on the x-axis never ends. On the y-axis there's nothing below −1.

- Domain: &#123;x ∈ ℝ&#125;, all real numbers
- Range: &#123;y ∈ ℝ | y ≥ −1&#125;

That's how it's written in Ontario: "the set of all y in the real numbers *such that* y is at least −1." The line | means "such that."

## Two things are forbidden

With the functions of this course, almost everything is allowed. Only these two aren't:

1. Dividing by zero
2. The square root of a negative number

::: A fraction
? f(x) = {5//x − 3}
x − 3 can't be 0
= Domain: all real numbers except 3
:::

::: A root
? g(x) = √(2x − 8)
2x − 8 ≥ 0, so x ≥ 4
= Domain: x ≥ 4. Range: y ≥ 0
:::

With both at once, for example {1//√(x − 2)}: the root needs x ≥ 2, the fraction doesn't allow 0. Together x > 2.

## The parents

| Function | Domain | Range |
| f(x) = x | all | all |
| f(x) = x² | all | y ≥ 0 |
| f(x) = √x | x ≥ 0 | y ≥ 0 |
| f(x) = {1/x} | all except 0 | all except 0 |
| f(x) = 2^(x) | all | y > 0 |

If you move the graph, you move the sets as well. f(x) = √(x − 5) + 2 starts at (5, 2): so x ≥ 5 and y ≥ 2. For parabolas find the vertex, and look whether it opens up or down.

::: A parabola
? f(x) = −2(x + 1)² + 7
Vertex (−1, 7), opens down
= Domain: all. Range: y ≤ 7
:::

## Dots, brackets, signs

| Drawn | Inequality | Interval |
| filled dot at 2, filled dot at 6 | 2 ≤ x ≤ 6 | [2, 6] |
| open dot at 2, filled dot at 6 | 2 < x ≤ 6 | (2, 6] |
| filled dot at 2, arrow to the right | x ≥ 2 | [2, ∞) |

Square brackets hold on to the number, round ones let it slip. ∞ always gets a round one, because nobody ever arrives there. With a list of points, only write each number once: (1, 4), (2, 4), (3, 5) has the range &#123;4, 5&#125;.

## In real life there's less

Movie tickets at $11: C(n) = 11n. As a formula, n could be −3.7. As *tickets*, it's 0, 1, 2, 3 ... up to the number of seats. The range is 0, 11, 22, 33...

::: The ball
? h(t) = −5t² + 20t
It lands at 0 = −5t(t − 4), so after 4 s. Highest point at t = 2: 20 m.
= 0 ≤ t ≤ 4 and 0 ≤ h ≤ 20
:::

Before the throw and after the landing the formula says nothing about the ball.

**Ask three questions:** Can it be negative? Can it be a fraction? Where does the story end?

## Draw a face

In Desmos you can cut functions off: y = x^2 &#123;-2 < x < 2&#125;. Draw a smiley, with every curve in its own domain. Then write under it the domain and range of each piece. How few functions do you need? Can a friend draw your picture from the list alone?

## For the course

In MCR3U you're expected to explain the meanings of domain and range "through investigation," with numbers, graphs and context, and to use set notation. Interval notation is more common in the U.S. and at university. Read both. In a test, write what your teacher uses.
