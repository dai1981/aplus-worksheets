## More than a number

"The wind is 30 km/h." From where? "I moved the wardrobe 2 m." Which way? For such things a number isn’t enough. You need a **size and a direction**. That’s a vector.

| Vector | Only a number (scalar) |
| velocity: 30 km/h from the west | speed: 30 km/h |
| displacement: 5 km north-east | distance: 5 km |
| force, weight | mass, temperature, time |

If you run once round a 400 m track, the distance is 400 m. The displacement is **0**: you’re back where you started.

## Column vectors

[[4; −3]] means: 4 to the right, 3 down. The top is x, the bottom is y. No line in between! It isn’t a fraction.

A vector has no fixed place. The same arrow drawn somewhere else is the *same* vector. It says how to walk, not where to start.

::: From point to point
? A is (−2, 5), and B is (4, 1). Write AB.
End minus start: 4 − (−2) = 6 and 1 − 5 = −4
= [[6; −4]]
:::

BA is the way back: [[−6; 4]]. All the signs are turned round.

## Adding: one walk after another

!draw 430 190 ; - 30,160 120,120 G 3 ; > 30,160 120,120 G ; - 120,120 180,30 O 3 ; > 120,120 180,30 O ; - 30,160 180,30 B 3 ; > 30,160 180,30 B ; t 82 158 "a" 20 G ; t 164 84 "b" 20 O ; t 84 82 "a + b" 18 B ; t 320 70 "first a, then b," 15 ; t 320 94 "or straight away" 15 B | Tip to tail. The short cut is the sum.

::: Calculate
? **a** = [[3; −1]] and **b** = [[−5; 4]]. Find **a** + **b**, 3**a** and 2**a** − **b**.
[[−2; 3]] and [[9; −3]]
[[6 − (−5); −2 − 4]]
= [[−2; 3]], [[9; −3]] and [[11; −6]]
:::

Always top with top, and bottom with bottom. **a** − **b** is **a** + (−**b**): the same walk, but **b** backwards.

::: Find the unknown
? 2[[x; 3]] + [[1; y]] = [[9; 2]]
Top: 2x + 1 = 9. Bottom: 6 + y = 2
= x = 4, y = −4
:::

One vector equation is really two ordinary ones.

## Multiples and parallels

3**a** is three times as long, in the same direction. −2**a** is twice as long, the other way. {1/2}**a** is half as long. But *all* of them are parallel to **a**.

::: Parallel?
? Are [[6; −9]] and [[−4; 6]] parallel?
6 ÷ (−4) = −1.5 and −9 ÷ 6 = −1.5
= Yes, but they point in opposite directions
:::

## How long is it?

The length is called the **magnitude**, and it’s written |**a**|. It’s Pythagoras yet again.

::: Magnitude
? Find |[[−8; 15]]|.
√(64 + 225) = √289
= 17
:::

The minus vanishes when you square. A length is never negative.

::: A trap
? |**a**| = 5 and |**b**| = 12. How big is |**a** + **b**|?
You can’t say! In the same direction: 17. In opposite directions: 7. At a right angle: 13.
= Anything from 7 to 17
:::

## Position vectors

The position vector of a point P is the way from the origin to P: OP. So the point (3, 7) has the position vector [[3; 7]]. The numbers are the same, but one is a *place* and the other is a *walk*.

**AB = OB − OA.** First back to the origin, then out to B.

::: The fourth corner
? A (1, 2), B (6, 3) and C (8, 7) are three corners of a parallelogram ABCD. Where is D?
AB must be the same as DC: [[5; 1]]
D = C − [[5; 1]]
= (3, 6)
:::

Go round in the order A, B, C, D. If you’d used CD, you’d get a different parallelogram, with the letters in the wrong order.

## A swimmer in the river

You swim straight across at 2 m/s. The current carries you along at 1.5 m/s. Where do you end up?

::: Two velocities at once
? How fast do you really move? And if the river is 60 m wide: how far downstream do you land?
√(2² + 1.5²) = 2.5
60 ÷ 2 = 30 seconds. 30 × 1.5 = 45
= 2.5 m/s, and 45 m further down
:::

The current doesn’t make you *later*. You still get across in 30 seconds. The two directions don’t disturb each other. That surprised even great minds, until Galileo explained it.

Pilots do this before each flight: the plane’s own velocity plus the wind. From London to New York against the jet stream you need about an hour longer than on the way back.

## On the screen

In every computer game the player, each ball and each enemy has a position vector and a velocity vector. Sixty times a second the program does this:

**new position = old position + velocity × time**

And gravity? It simply adds [[0; −g]] × time to the velocity. Two additions of vectors, and it looks like a real jump.

## Don’t forget

- By hand you *underline* vectors.
- Right and up are positive.
- "Describe the translation" → the vector.
- The answer to |**a**| is a number, not a column.
