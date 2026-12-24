## Unroll the circle

Ride on a Ferris wheel and draw your height against time. Up, slower at the top, down, up again: a sine curve. A **sinusoidal function** is a circle that somebody has unrolled.

!fn 0 8 -4 4 1 1 sin(x) 3*sin(2*x) | Green: sin x. Orange: 3 sin 2x is three times as high and twice as fast.

**y = a sin(k(x − d)) + c**

| Letter | Means | How to get it |
| a | amplitude | (max − min) ÷ 2 |
| k | speed | period = {2π/k} |
| d | phase shift | right if minus |
| c | the axis (midline) | (max + min) ÷ 2 |

k *isn't* the period! k = 2 means twice as fast, so the period is π.

## Five points are enough

Sine starts on the axis: middle, top, middle, bottom, middle. Cosine starts at the top: top, middle, bottom, middle, top. Cut the period into *four* equal parts.

::: y = 3 sin(2x) + 1
? Axis 1, amplitude 3: from −2 to 4
Period {2π/2} = π, steps of {π/4}
= (0, 1), ({π/4}, 4), ({π/2}, 1), ({3π/4}, −2), (π, 1)
:::

If a is negative, it starts downward (sine) or at the bottom (cosine).

**Factor first:** sin(2x − {π/3}) = sin(2(x − {π/6})). It's shifted by {π/6}, not by {π/3}.

## Sine or cosine?

Both! cos x = sin(x + {π/2}). Each wave can be written with either. Take what's easier: if you know where the *top* is, cosine. If you know where it goes up through the middle, sine. There's no single right answer in a test, but there's a shortest one.

::: From facts to equation
? Max 14 at t = 3, min 2 at t = 9.
a = 6, c = 8. From top to bottom is *half* a period: 6, so the period is 12
k = {2π/12} = {π/6}
= y = 6 cos({π/6}(t − 3)) + 8
:::

Put t = 9 in: cos π = −1, 8 − 6 = 2. Right.

## Daylight in Ontario

In Toronto the longest day has about 15.4 hours of daylight, the shortest about 8.9. So a = 3.25, c = 12.15. The period is 365 days, the top is around June 21, day 172:

D = 3.25 cos({2π/365}(n − 172)) + 12.15

::: Your birthday
? How long is the day on February 14 (n = 45)?
{2π/365} × (−127) is about −2.186, and its cosine is about −0.577
12.15 − 1.88
= about 10.3 hours
:::

Look it up and compare. And now for Moosonee, farther north: which letters change, which don't? (a gets bigger. The period stays.) In Fort Severn, bigger still.

## How fast does it change?

At the top and at the bottom the curve is flat. It's steepest at the *axis*. So the days change the most around March 21 and September 21, about 3 minutes a day, and hardly at all in June. You've felt that before: in the fall it suddenly gets dark so early.

## The other graphs

- tan x: period only **π**, walls at {π/2}, {3π/2}...
- csc x and sec x: U-shapes sitting on the tops of sine and cosine, walls where sine or cosine is 0.

## See your voice

Install a free oscilloscope app or open Audacity. Whistle: a nearly perfect sine wave. Louder: which letter changes? Higher: which one? Sing "ah" and "oo" on the same note. Same period, different shape: many sines added together. That's how a computer tells a violin from a flute.

## For the course

MHF4U repeats the Grade 11 waves, but in *radians*. It also wants reciprocal functions and real data. "Represent a sinusoidal function with an equation in two different ways" is a favourite. Practise it by writing every answer once with sin and once with cos.
