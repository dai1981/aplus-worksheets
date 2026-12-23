## Two movements that know nothing of each other

Lay two coins on the edge of a table. Flick one of them away, and at the same time let the other one simply drop. You’ll hear **one** click, not two. Sideways and downwards have nothing to do with each other. That’s the whole secret of projectiles.

| | Sideways → | Up ↑ |
| at the start | u cos θ | u sin θ |
| acceleration | **0** | −9.8 |
| formula | x = u cos θ × t | suvat |

Only the **time** is the same for both. So find t on one side, and carry it across to the other.

::: The complete flight
? A ball is kicked at 28 m/s at 30° to flat ground. How long does it fly, how high, and how far?
Up: 14. Sideways: 24.25.
Lands: 0 = 14t − 4.9t², so t = 2.86 s
Highest point: 0 = 14² − 19.6h, so h = 10 m
24.25 × 2.86
= 2.86 s, 10 m, 69.3 m
:::

At the top the velocity is **not 0**. Only its vertical part is. It’s still flying sideways at 24.25 m/s.

::: A free kick
? 24 m from the goal a player hits the ball at 25 m/s, with sin θ = 0.28 and cos θ = 0.96. The wall stands 9.15 m away and is 1.9 m high. The crossbar is at 2.44 m. Goal?
Sideways 24, up 7.
At the wall: t = {9.15//24} = 0.381. y = 7t − 4.9t² = 1.96 m. Over it!
At the goal: t = 1. y = 7 − 4.9 = 2.1 m. Under the bar!
= Yes, if the keeper lets it
:::

"Does it clear …?" means: find t for that x, then y for that t.

## You should be able to derive these

::: The path is a parabola
? x = u cos θ × t, so t = {x//u cos θ}
y = u sin θ × t − {1/2}gt²
= y = x tan θ − {gx²//2u² cos²θ} ∎
:::

::: The range
? y = 0: t = {2u sin θ//g}
x = u cos θ × {2u sin θ//g} = {u²//g} × 2 sin θ cos θ
= {u² sin 2θ//g} ∎
:::

You can see two things in it. sin 2θ is largest at 2θ = 90°, so **45° takes you furthest**. And 30° and 60° take you exactly as far as each other, because sin 60° = sin 120°. One flat and fast, one high and slow.

But these formulas are only true on *flat* ground. If you throw from a height, go back to the beginning.

::: Shot put
? The shot leaves the hand at a height of 2.1 m with 13 m/s, at 40°. How far does it go?
Up 8.36, sideways 9.96
−2.1 = 8.36t − 4.9t², so t = 1.93
= 19.2 m
:::

Here the best angle isn’t 45° any more, but about 42°. And real shot-putters use about 37°, because at a flatter angle their arms can push harder. Then u is larger, and u counts *squared*.

## All in one line, with vectors

**r** = **u**t + {1/2}**a**t² and **v** = **u** + **a**t. They’re the same formulas, for both directions at once.

::: With i and j
? A particle starts at the origin with **u** = 3**i** + 10**j** and has **a** = 2**i** − 4**j**. When does it move parallel to **i**, and where is it then?
**v** = (3 + 2t)**i** + (10 − 4t)**j**
The **j** part must be 0: t = 2.5
**r** = (7.5 + 6.25)**i** + (25 − 12.5)**j**
= After 2.5 s, at 13.75**i** + 12.5**j**
:::

- "Parallel to **i**": the **j** part of **v** is 0.
- "North-east of O": the two parts of **r** are equal.
- "Speed": the *length* of **v**.

## When a depends on t

Then no suvat. Differentiate and integrate, each component by itself.

!flow r ; v ; a | Differentiate to the right, integrate to the left.

::: And the constant is a vector as well
? **a** = 6t**i** − 4**j**, and at t = 0 the velocity is **i** + 8**j**. When does it move parallel to **i**, and how fast?
**v** = 3t²**i** − 4t**j** + **c**, and **c** = **i** + 8**j**
**v** = (3t² + 1)**i** + (8 − 4t)**j**
t = 2: 13**i**
= After 2 s, at 13 m/s
:::

How do you decide? If there’s a **t** in the acceleration (or t² or a higher power in v), it’s variable. "Moves under gravity" or "constant acceleration" means suvat.

## What the model leaves out

- **Air**: a badminton smash leaves the racket at over 400 km/h, and it’s at a quarter of that when it reaches the other side. A parabola? Not a bit.
- **Spin**: that’s what bends a free kick round the wall.
- **Size**: a javelin glides.
- **g** isn’t the same everywhere: 9.83 at the poles, 9.78 at the equator. That makes some centimetres of difference in the long jump!

::: Is the answer too large or too small?
? A model without air gives 69 m for the kick. What happens in reality?
Air slows the ball down.
= It flies less far. The model gives an *upper limit*
:::

## Galileo’s notebook

Before Galileo people thought that a cannonball flew straight, and when it was tired it fell down. In about 1608 he let small balls roll across a table and over the edge, and marked where they hit the floor. In his notebook you can still see the arcs today. Twice as fast: twice as far, in the *same* time. He was the first to split a movement into two. A table, a ball and an evening: you could do it, too.
