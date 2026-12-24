## A family with one ancestor

You don't have to learn hundreds of graphs. There are about six basic ones, and the rest are the same shapes moved, stretched or turned over.

| Basic graph | Look out for |
| y = x^2 | turning point (0, 0) |
| y = x^3 | flat point (0, 0) |
| y = {1//x} | asymptotes x = 0 and y = 0 |
| y = {1//x^2} | the same, but always above |
| y = √x | begins at (0, 0) |
| y = 2^x | through (0, 1), asymptote y = 0 |

## Outside and inside

Compare y = f(x) + 3 and y = f(x + 3). What's **outside** the bracket changes the *y-values*, and it does what you'd expect: +3 is 3 up. What's **inside** changes the *x-values*, and it does the opposite: +3 is 3 to the *left*.

Why the opposite? Think of a TV program. f(x) is what's on at x o'clock. g(x) = f(x + 3) shows at 4 o'clock what used to be on at 7. So everything's on 3 hours *earlier*, and on the time axis that's to the left.

| Rule | Effect | Point (x, y) goes to |
| f(x) + k | k up | (x, y + k) |
| f(x − h) | h to the right | (x + h, y) |
| af(x) | × a from the x-axis | (x, ay) |
| f(nx) | × {1//n} from the y-axis | ({x//n}, y) |
| −f(x) | flip over the x-axis | (x, −y) |
| f(−x) | flip over the y-axis | (−x, y) |

In Methods a stretch is called a **dilation**: "a dilation by a factor of 2 *from the x-axis*" means that every point gets twice as far away from the x-axis.

## The order matters

Put a point through "times 2, then plus 3": y becomes 2y + 3. "Plus 3, then times 2": 2(y + 3) = 2y + 6. That's not the same!

If the rule has the form **y = a f(n(x − h)) + k**, a safe order is: first the dilations and reflections, then the translations.

::: Describe it
? How do you get from y = √x to y = −2√(x + 4) + 6?
a = −2, h = −4, k = 6
1. reflection in the x-axis
2. dilation by a factor of 2 from the x-axis
3. 4 to the left
4. 6 up
= Starting point (−4, 6), and from there it falls.
:::

!fn -5 6 -2 7 1 1 -2*sqrt(x+4)+6@-4:6 ~sqrt(x)@0:6 .A,-4,6 | y = √x (dashed) and y = −2√(x + 4) + 6

::: Take out the factor first
? What does f(2x − 6) do?
2x − 6 = 2(x − 3)
= dilation by {1/2} from the y-axis, then 3 to the right. Not 6!
:::

## Follow a point

You don't trust yourself? Take a point and follow it.

::: Where does it go?
? (2, 5) is on y = f(x). Which point is on y = 3f(x + 1) − 4?
x + 1 = 2, so x = 1
y = 3 × 5 − 4 = 11
= (1, 11)
:::

This also works *without* knowing any rules: the bracket has to become 2, because that's the only place where you know f. It's the best check there is.

## Hyperbolas

y = {a//x − h} + k has the asymptotes x = h and y = k. Draw those first, dashed. They're the new axes.

::: Sketch it
? y = {4//x − 1} + 2
Asymptotes: x = 1 and y = 2
x = 0: −4 + 2 = −2
y = 0: x − 1 = −2, so x = −1
= Through (0, −2) and (−1, 0); the other branch is at the top right.
:::

!fn -5 7 -6 10 1 2 4/(x-1)+2 x=1 ~2+0*x o,0,-2 o,-1,0 | y = 4/(x − 1) + 2 with its two asymptotes

Sometimes the form is hidden. {2x + 5//x + 1} doesn't look like that at all. But the top's 2(x + 1) + 3, so it's 2 + {3//x + 1}. Now you can see it.

## Is it a function?

For every x a function has **exactly one** y. Test: does a vertical line ever hit the graph twice? If so, it isn't a function. A circle isn't one. It's a **relation**. But the upper half, y = √(25 − x^2), is.

- **Domain**: all the x-values allowed. No dividing by 0, no root of a negative number.
- **Range**: all the y-values that come out.

::: Domain and range
? f(x) = −2√(x + 4) + 6
x + 4 ≥ 0
The root is 0 or more, so the result is 6 or less.
= domain [−4, ∞), range (−∞, 6]
:::

Square bracket: the end belongs to it. Round bracket: it doesn't. ∞ always gets a round one, because it isn't a number.

## What you can hear

If you turn the volume up, the sound wave gets higher: that's y = 2f(x). If you play a recording at double speed, the wave gets squashed together: y = f(2x), and it sounds higher. If you start it a second later: y = f(x − 1). All of audio editing consists of transformations. Open a recording in a free sound editor and find these three in the menu.

And a riddle: which graph doesn't change if you flip it over the y-axis? Which one doesn't if you turn it by 180° around the origin? (These are called even and odd functions. Look at the exponents of x^2, x^4 and x, x^3. That's where the names come from.)

## For parents and carers

Set a picture challenge in a graphing app: who can draw a face, a boat or the Harbour Bridge using only transformed basic graphs? Every line has to be moved to exactly the right place, and nobody notices that it's 30 exercises in a row.
