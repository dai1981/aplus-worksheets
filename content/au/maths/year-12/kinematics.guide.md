## Wipe off 5?

Two cars are driving side by side, one at 50 km/h and one at 60 km/h. A child runs onto the road. Both drivers need 1.5 seconds to react, and both brake with 7 m/s^2. The slower car stops just in time. How fast is the other one still going at that point?

Most people guess 10 km/h. The answer's at the bottom of this section, and it's frightening.

First change the units: 50 km/h ÷ 3.6 = 13.9 m/s, and 60 km/h = 16.7 m/s.

::: Stopping distance at 50
? 13.9 m/s, 1.5 s reaction time, then a = −7
Reaction: 13.9 × 1.5 = 20.85 m
Braking: v^2 = u^2 + 2as, so 0 = 13.9^2 − 14s
s is about 13.8 m
= about 34.6 m altogether
:::

| Speed | Reaction | Braking | Together |
| 50 km/h | 20.8 m | 13.8 m | 34.6 m |
| 60 km/h | 25.0 m | 19.8 m | 44.8 m |
| 100 km/h | 41.7 m | 55.1 m | 96.8 m |

The faster car has used up 25 m just for reacting. When the first one has stopped, this one has only braked for 9.6 m: v^2 = 16.7^2 − 14 × 9.6. That's a speed of about 12 m/s, or **43 km/h**. Hardly slower than before!

Look at the columns again: twice the speed means twice the reaction distance, but **four times** the braking distance. That's the square in v^2 = u^2 + 2as.

## All formulas from one picture

Draw v against t. With constant acceleration it's a straight line. Two facts are enough:

- the **gradient** is the acceleration
- the **area** underneath is the displacement

!draw 360 230 ; f #dbeee2+G "M60 190 L60 120 L300 120 L300 190 Z" ; f #fbe7c8+O "M60 120 L300 50 L300 120 Z" ; > 60,190 340,190 K ; > 60,190 60,20 K ; t 42 125 "u" 16 #333333 ; t 318 50 "v" 16 #333333 ; t 300 210 "t" 16 #333333 ; t 180 160 "ut" 16 #333333 ; t 240 105 "½at²" 16 #333333 ; t 330 90 "at" 15 #333333 | A rectangle and a triangle: s = ut + ½at²

- Gradient: a = {v − u//t}, so **v = u + at**
- Rectangle plus triangle: **s = ut + {1/2}at^2**
- As a trapezium: **s = {u + v//2} × t** (average speed × time)
- Without t: put t = {v − u//a} into the trapezium. s = {(v + u)(v − u)//2a}, so **v^2 = u^2 + 2as**

## Which one?

Write down the five letters s, u, v, a, t. Fill in three, put a question mark at the one you want, and cross out the fifth. Take the formula *without* the crossed-out letter.

| Not needed | Formula |
| s | v = u + at |
| v | s = ut + {1/2}at^2 |
| t | v^2 = u^2 + 2as |
| a | s = {1/2}(u + v)t |

"From rest" is u = 0. "Comes to a stop" is v = 0. "At the highest point" is also v = 0. In the text these are hidden numbers.

## How long is a kangaroo in the air?

A big red kangaroo can jump about 1.8 m high.

::: Up and down again
? Find the take-off speed (upwards) and the time in the air. Take g = 9.8.
Up is positive, so a = −9.8. At the top v = 0.
0 = u^2 − 2 × 9.8 × 1.8
u^2 = 35.28, so u is about 5.94 m/s
Up: t = 5.94 ÷ 9.8 = 0.606…
Twice that
= about 5.9 m/s and 1.2 s
:::

On the way down it takes as long as on the way up, and it lands at the speed it took off with. That's true for every jump without air resistance.

At the top the speed's 0 for a moment, but the **acceleration isn't**. It's −9.8 the whole time. Otherwise the kangaroo would stay up there!

## Direction and sign

Choose one direction as positive, and write it down. Then v = −3 simply means "3 m/s the other way". And "a is negative" doesn't always mean braking: if v is negative as well, it's getting faster. It slows down when v and a have *different* signs.

**Displacement or distance?** If you go 5 m forward and 2 m back, the displacement is 3 m, but the distance 7 m. In a v–t graph, areas below the axis count as negative for the displacement, and as positive for the distance.

::: Read a journey off the graph
? A train speeds up from rest to 20 m/s in 40 s, keeps that speed for 100 s, then brakes to a stop in 20 s. How far does it go?
Trapezium: parallel sides 160 and 100, height 20
{160 + 100//2} × 20
= 2600 m
:::

## If a isn't constant

Then all these formulas are wrong! You need calculus:

- from s to v to a: **differentiate** with respect to t
- from a to v to s: **integrate**, with a + c each time

In Specialist the acceleration may also depend on the *position*. Then there's a trick:

a = {dv//dt} = {dv//dx} × {dx//dt} = v{dv//dx}, and that's the derivative of {1/2}v^2 with respect to x.

**a = {d//dx}({1/2}v^2)**

::: On a spring
? A trolley on a spring has a = −4x. It passes x = 0 at 6 m/s. How far out does it get?
{1/2}v^2 = ∫ −4x dx = −2x^2 + c
At x = 0: {1/2} × 36 = 18, so c = 18
At the furthest point v = 0: 2x^2 = 18
= 3 m
:::

## Before you write the answer

- km/h? Divide by 3.6 *first*.
- Has t come out negative? In a quadratic, only take the answer that makes sense, and say why.
- Give units: m, m/s, m/s^2.

## For parents and carers

Learner drivers can use the table straight away. Pace out 35 m and 45 m on a footpath, and stand there. How far is a car length? Two or three *extra* car lengths make the difference between a fright and an accident. And the 1.5 seconds only hold if nobody's looking at a phone.
