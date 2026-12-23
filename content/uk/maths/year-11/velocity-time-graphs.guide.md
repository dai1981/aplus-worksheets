## Two graphs that look alike

The same picture can mean two completely different things. So **read the label on the axis** before anything else.

| | Distance–time | Velocity–time |
| gradient | speed | **acceleration** |
| area underneath | nothing useful | **distance** |
| horizontal line | standing still | moving at a steady speed |
| line slopes down | coming back | slowing down |

The horizontal line causes the most mistakes. On a v–t graph the car isn’t standing. It’s perhaps doing 30 m/s!

## A bus between two stops

!draw 430 220 ; f H- "M50 180L122 60L290 60L380 180Z" ; - 50,180 122,60 G 3.5 ; - 122,60 290,60 G 3.5 ; - 290,60 380,180 G 3.5 ; - 50,180 405,180 K 2 ; - 50,180 50,20 K 2 ; ~ 122,60 122,180 S 1.5 ; ~ 290,60 290,180 S 1.5 ; ~ 50,60 122,60 S 1.5 ; t 34 65 "10" 14 ; t 34 185 "0" 14 ; t 122 199 "12" 14 ; t 290 199 "40" 14 ; t 380 199 "55" 14 ; t 26 28 "m/s" 13 ; t 400 160 "s" 14 ; t 98 145 "A" 17 O ; t 206 125 "B" 17 O ; t 318 145 "C" 17 O | Setting off, driving, braking. The area is the way between the two stops.

::: Acceleration
? How does it speed up in the first 12 seconds, and how does it brake?
Speeding up: 10 ÷ 12. Braking: −10 ÷ 15.
= 0.83 m/s², and a deceleration of 0.67 m/s²
:::

m/s²? Read it as "metres per second, *each second*". Every second the bus gets 0.83 m/s faster.

::: Distance
? How far apart are the stops?
A: {1/2} × 12 × 10 = 60. B: 28 × 10 = 280. C: {1/2} × 15 × 10 = 75.
= 415 m
:::

Or at once, as a trapezium: {1/2} × (28 + 55) × 10 = 415 ✓. Always check one way with the other.

## Why is the area a distance?

If you drive for 28 s at 10 m/s, you travel 28 × 10. That’s exactly the rectangle: base × height. The units show it, too: s × m/s = m.

And if the speed changes? Then cut the time into thin strips. In a tiny moment the speed hardly changes at all, so each strip is nearly a rectangle. Add them all up, and you have the area. This thought is 350 years old. Newton and Leibniz made the whole of *calculus* out of it.

## A curve: estimate

::: With trapezia
? A sprinter’s velocity is 0, 7, 10, 11 m/s after 0, 1, 2, 3 seconds. Estimate the distance.
{1/2}(0 + 7) + {1/2}(7 + 10) + {1/2}(10 + 11)
3.5 + 8.5 + 10.5
= 22.5 m
:::

Is that too much or too little? The curve bends *over* the straight lines. So a small piece is missing everywhere: it’s an **underestimate**. If the curve sags below the lines, it’s an overestimate. Make a sketch, and you can see it.

**A shortcut** for strips of the same width: half the first, half the last, and all the ones between them in full.

## Acceleration at one moment

On a curve draw a **tangent**, and take its gradient. With a chord between two points you get the *average* acceleration.

::: Tangent
? The tangent at t = 1 passes through (0, 2.5) and (2, 11.5). How large is the acceleration there?
9 ÷ 2
= About 4.5 m/s²
:::

## Work backwards

::: The missing time
? A train speeds up steadily from 0 to 40 m/s in 80 s, and then goes on at 40 m/s. When has it travelled 10 km?
Triangle: {1/2} × 80 × 40 = 1,600 m. 10,000 − 1,600 = 8,400 are left.
8,400 ÷ 40 = 210
= After 290 s
:::

::: The missing top speed
? A lift goes up 48 m in 16 s. It speeds up for 4 s and slows down for 4 s, both steadily. What’s its top speed?
Trapezium: {1/2} × (8 + 16) × v = 48
12v = 48
= 4 m/s
:::

## Units!

km/h and seconds don’t go together. ÷ 3.6 first.

::: Mixed
? A car brakes steadily from 90 km/h to 0 in 5 s. How far does it get?
90 ÷ 3.6 = 25 m/s
{1/2} × 5 × 25
= 62.5 m
:::

## Why speed kills

The Highway Code says: from 30 mph a car needs 14 m to brake, from 60 mph 55 m. Twice as fast, *four* times as far! The triangle explains it. At twice the speed it’s twice as high, and because the brakes are the same, also twice as long. 2 × 2 = 4.

And before that comes the *thinking distance*: a rectangle. For about two thirds of a second nothing happens at all, because your brain hasn’t told your foot yet. If you look at a phone, the rectangle gets terribly long. At 30 m/s two seconds are 60 m, blind.

## Falling

Near the ground everything that falls speeds up by 9.8 m/s². So the line is straight, with a gradient of 9.8. But a skydiver’s line soon bends over and becomes flat at about 55 m/s: the air pushes as hard as the Earth pulls. That’s **terminal velocity**. Then the parachute opens, and the line plunges to about 5 m/s. What does the area tell you? How many metres he has fallen.

## Tell the story

Cover up the text, look at the graph and tell someone what’s happening: "It sets off, it gets faster, now it stays the same …" If you can do that, the calculation is the easy part.
