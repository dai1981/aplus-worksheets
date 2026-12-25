## Take-off from Wellington

The runway in Wellington is about 2 km long, with the sea at both ends. A jet has to reach roughly 75 m/s to lift off. It accelerates at about 2 m/s². Is that enough?

v² = u² + 2as → 75² = 0 + 2 × 2 × s → s = **1406 m**. All right. But at what point is it too late to stop? Braking at 3 m/s² from 65 m/s needs 65² ÷ 6 = 704 m, and up to there it's already used 1056 m. Together 1760 m. Pilots call that speed V₁: before it you can still stop, after it you go. Two lines of maths before every single flight.

## The letters and the plan

| s | displacement (m) |
| u | velocity at the beginning |
| v | velocity at the end |
| a | acceleration (constant!) |
| t | time |

Write down all five. Three known, one wanted, **one that doesn't occur**. That one tells you the formula.

| Without | Formula |
| s | v = u + at |
| v | s = ut + {1/2}at² |
| t | v² = u² + 2as |
| a | s = {1/2}(u + v)t |

## Derived with calculus

Only a is known: constant. v = ∫ a dt = at + **u**. s = ∫ v dt = {1/2}at² + ut (+ s₀). And t = (v − u) ÷ a put into it gives the third. So you don't need to memorise anything apart from this:

*s → differentiate → v → differentiate → a, and backwards with integrals.*

If a is *not* constant, only this works. The five letters are then forbidden.

## Throw it up

::: A pōhutukawa seed pod is thrown up at 14 m/s from a cliff 21 m high. When does it hit the sea?
? Up is positive: u = 14, a = −9.8, s = −21
−21 = 14t − 4.9t²
4.9t² − 14t − 21 = 0
= t = 3.94 s (the other one's negative)
:::

You don't have to split it into "up" and "down". One equation does the lot, if the signs are right. At the highest point v = 0, but a is still −9.8.

## Read the graph

In a **v–t graph**: gradient = acceleration, area = displacement.

!trend 0 4 20 0:0 2:4 4:8 6:12 8:16 10:16 12:16 14:16 16:16 18:16 20:16 22:10.67 24:5.33 26:0 | Velocity (m/s) of a commuter train between two stations, against time (s)

- Accelerates: 16 ÷ 8 = 2 m/s²
- Brakes: 16 ÷ 6, about 2.67 m/s²
- Distance: 64 + 192 + 48 = **304 m**
- Average: 304 ÷ 26, about 11.7 m/s

In an s–t graph the gradient's the velocity. Always look at the axis first. The same curve tells two completely different stories.

## Changing acceleration

::: v = t² − 6t + 8 (m/s), 0 ≤ t ≤ 5
? Stands still: (t − 2)(t − 4) = 0 → t = 2 and 4
s = {t³/3} − 3t² + 8t: s(0) = 0, s(2) = 6{2/3}, s(4) = 5{1/3}, s(5) = 6{2/3}
Displacement 6{2/3} m. Distance: 6{2/3} + 1{1/3} + 1{1/3}
= 9{1/3} m travelled
:::

Between 2 and 4 it runs *backwards*. Distance travelled: turn round at every zero of v.

## Two that meet

*A cyclist passes a parked police car at a steady 9 m/s. It starts immediately at 3 m/s².* Same place, same time: 9t = 1.5t² → t = 6 s, 54 m further on. And at that moment the car's doing 18 m/s, exactly twice as fast. Is that always so? 9t = {1/2}vt → v = 18. Yes, *always* twice, whatever the acceleration!

## Reality

9.8 m/s² without air. A skydiver over Taupō would, after 45 s, be doing 441 m/s, faster than sound. In reality about 55 m/s: the air resistance grows until it's as big as the weight. *Terminal velocity*. "I've neglected the air resistance" is therefore not an empty phrase. For a stone from a bridge it's fine. For a feather it isn't.

## Try these

1. From 20 m/s to a stop in 50 m. a?
2. A stone falls for 1.8 s. How deep is the well?
3. s = t³ − 12t. When does it turn round, and what's a then?
4. From rest, 1.5 m/s² for 6 s, then 10 s at a steady speed. Distance?

*Answers: −4 m/s². 15.9 m. t = 2, 12 m/s². 27 + 90 = 117 m.*

## For families

Measure reaction time with a ruler: one holds it, the other has their fingers open at 0. Drop! Caught at 18 cm: t = √(2 × 0.18 ÷ 9.8) = 0.19 s. Repeat it while they're holding a conversation on the phone. On the open road, 0.2 s more is 5.6 m. That's a conversation worth having before the full licence.
