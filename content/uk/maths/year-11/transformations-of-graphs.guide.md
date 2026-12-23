## Any curve, no formula

In these questions often nobody tells you what f(x) *is*. You see a curve with one or two marked points, and that’s all you need. A transformation does the same to **every** point.

| New equation | What happens | (x, y) becomes |
| y = f(x) + a | up by a | (x, y + a) |
| y = f(x + a) | **left** by a | (x − a, y) |
| y = −f(x) | reflection in the x-axis | (x, −y) |
| y = f(−x) | reflection in the y-axis | (−x, y) |

**Outside** the bracket: it’s about y, and it does what you expect.
**Inside** the bracket: it’s about x, and it does the opposite.

## Why the opposite?

Imagine f tells you the temperature at x o’clock. Then f(x + 2) says: "At x o’clock show me the temperature of *two hours later*." So at 10 you already see the 12 o’clock value. Everything comes two hours *earlier*, and on the graph that’s to the **left**.

Or with numbers. The lowest point of y = x² is where the bracket is 0. For y = (x + 2)² that’s at x = −2. Left.

!fn -6 6 -3 9 1 1 x^2 ~(x+3)^2 ~x^2-2 | Dashed: (x + 3)², three to the left, and x² − 2, two down.

::: One point is enough
? y = f(x) has its highest point at (4, 9). Where is the highest point of y = f(x + 1) − 5?
Left 1, down 5
= (3, 4)
:::

::: As a vector
? Describe the move from y = f(x) to y = f(x − 6) + 2.
= A translation by the vector [[6; 2]]
:::

"It moves 6 right and 2 up" isn’t wrong. But the word **translation** and the vector are what earns the marks.

## Reflections

::: Which mirror?
? (3, −2) is on y = f(x). Where does it go on y = −f(x), and where on y = f(−x)?
−f(x): the y changes its sign: (3, 2)
f(−x): the x changes its sign: (−3, −2)
= (3, 2) and (−3, −2)
:::

If a maximum is turned upside down, it becomes a **minimum**. Points on the mirror stay where they are. With −f(x) these are the points on the x-axis: the roots.

::: With an equation
? Reflect y = x² − 4x + 1 in the y-axis, and then in the x-axis instead.
y-axis: (−x)² − 4(−x) + 1
x-axis: −(x² − 4x + 1)
= x² + 4x + 1, and −x² + 4x − 1
:::

In the second one *every* sign changes, not only the first.

## Two in a row

::: Order counts
? Start at (2, 5). First reflect in the x-axis, then move up 3. And now the other way round.
(2, −5), then (2, −2)
(2, 8), then (2, −8)
= Two different points. −f(x) + 3 is the first one.
:::

Read −f(x) + 3 like a sum: first the minus, then + 3.

## Find the equation

::: From the picture
? The curve y = x³ was moved so that its centre is now at (−2, 5). What’s the new equation?
Left 2: (x + 2)³. Up 5.
= y = (x + 2)³ + 5
:::

::: Complete the square
? How do you get from y = x² to y = x² − 10x + 28?
x² − 10x + 28 = (x − 5)² + 3
= By a translation of [[5; 3]]
:::

So here’s something wonderful: *all* the parabolas x² + bx + c are the same curve. They just stand in different places.

## With waves

sin and cos are the same wave as well. cos x = sin(x + 90°): the sine curve, 90° to the left. If you hear two notes together, two waves are added. If one is exactly the *opposite* of the other, −f(x), the sum is 0: silence. That’s how noise-cancelling headphones work. A microphone hears the engine, the chip works out −f(x) at lightning speed, and the loudspeaker plays it into your ear.

::: Tides
? The height of the water in a harbour is h = f(t). Tomorrow high tide comes 50 minutes later. What is tomorrow’s curve, with t in minutes?
Later means to the right.
= h = f(t − 50)
:::

## Your checklist

1. Inside or outside the bracket?
2. A number that’s added (move), or a minus sign (mirror)?
3. Apply it to the marked points, one by one.
4. Draw the *same* shape through the new points. Nothing gets wider or steeper.
5. Write down the new coordinates. They’re usually worth more marks than the curve.

## Stretches come later

2f(x) and f(2x) aren’t moves, they change the shape: twice as high, or half as wide. For GCSE you only need the four in the table. But you can guess now which way f(2x) goes. It’s *inside*. So it does the opposite: it gets narrower.
