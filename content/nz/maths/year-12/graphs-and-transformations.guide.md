## A footbridge on squared paper

The arch of a footbridge starts at (0, 0) and ends at (40, 0). In the middle it's 8 m high. Which equation?

Three ways to the same curve:

- *Zeros*: y = ax(40 − x). At x = 20, y = 8: a = 8 ÷ 400 = 0.02.
- *Turning point*: y = −0.02(x − 20)² + 8.
- *Moving*: take y = x², turn it upside down, squash it, 20 to the right, 8 up.

The third is the most powerful, because it works with **every** curve.

## The one table that you need

| Change | Effect | Point (6, 4) goes to |
| f(x) + 3 | 3 up | (6, 7) |
| f(x + 3) | 3 to the **left** | (3, 4) |
| 2f(x) | twice as high | (6, 8) |
| f(2x) | half as wide | (3, 4) |
| −f(x) | flipped over the x-axis | (6, −4) |
| f(−x) | flipped over the y-axis | (−6, 4) |

Outside the bracket: changes y, and does what you expect. Inside: changes x, and does the **opposite**.

## Why the opposite?

Think of a TV programme. f(t) is what's on at t o'clock. f(t + 1): at 7 o'clock I'm already watching the 8 o'clock programme. Everything comes one hour *earlier*. Earlier = to the left.

## Draw in a fixed order

::: y = 2√(x + 4) − 3
? Start: √x with (0, 0), (1, 1), (4, 2), (9, 3)
4 left: (−4, 0), (−3, 1), (0, 2), (5, 3)
Double the height: (−4, 0), (−3, 2), (0, 4), (5, 6)
3 down
= (−4, −3), (−3, −1), (0, 1), (5, 3)
:::

!fn -5 6 -4 4 1 1 2*sqrt(x+4)-3@-4:6 A,-4,-3 B,-3,-1 C,0,1 D,5,3 | It starts at (−4, −3): domain x ≥ −4, range y ≥ −3

First left/right, then stretch, then up/down. If you do the 3 down before doubling, you get −6.

## Which family is it?

The internal *Apply graphical methods in solving problems* wants you to recognise curves and to give their equations.

| Look for | Family |
| a turning point | parabola a(x − h)² + k |
| two "arms", two asymptotes | hyperbola {a//x − h} + k |
| one asymptote, faster and faster | exponential a × b^(x−h) + k |
| starts at one point | root |
| V shape | absolute value a × (size of x − h) + k |
| repeats itself | sine, cosine |

The h and k you can **see**: turning point, crossing of the asymptotes, starting point, tip. For the a you put in one more point.

::: Asymptotes x = 2 and y = 1, through (4, 4)
? y = {a//x − 2} + 1
4 = {a/2} + 1
a = 6
= y = {6//x − 2} + 1
:::

## Domain and range

*Domain*: which x are allowed? *Range*: which y come out? On the bridge: 0 ≤ x ≤ 40 and 0 ≤ y ≤ 8. The parabola goes on for ever, but the bridge doesn't. If you model something, write the domain with it. That's asked for in almost every task.

## Piece by piece

A tap fills a bath, somebody climbs in, sits there, pulls out the plug. No single formula does that. You use *pieces*:

- y = 12t for 0 ≤ t < 10
- y = 180 for 10 ≤ t < 25
- y = 180 − 20(t − 25) for 25 ≤ t ≤ 34

At t = 10 there's a jump (120 → 180). Is that right? Yes, that's the person getting in. A graph with a jump tells a story, too.

## Try these

1. (2, 5) is on y = f(x). Where's the point on y = f(x − 1) + 4?
2. y = x² is moved 3 left and 2 down. Equation?
3. Which asymptote does y = 2^x − 5 have?
4. V shape with the tip at (1, −2), through (3, 4)?

*Answers: (3, 9). y = (x + 3)² − 2. y = −5. y = 3|x − 1| − 2.*

## For families

Photograph an arch: a bridge, a fountain, a bent flax leaf. Put the picture into a free graphing program (Desmos, GeoGebra), and let your teenager find a curve that lies exactly on it. It takes ten minutes, and after that a, h and k aren't letters any more but sliders.
