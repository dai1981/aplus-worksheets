## When factoring fails

x² + 6x + 2 = 0. Two numbers with product 2 and sum 6? There aren't any (nice ones). And yet the graph crosses the axis. So we need something that *always* works.

## Make a square

x² + 6x is a square with two strips, each 3 wide. Only the little corner is missing: 3 × 3 = 9.

!draw 480 240 ; r 130 20 140 140 #dbefe2+#006633 0 ; r 270 20 60 140 #fdf0dd+#d98a1f 0 ; r 130 160 140 60 #fdf0dd+#d98a1f 0 ; r 270 160 60 60 #ffffff+#c0392b 0 ; t 200 98 "x²" 24 #006633 ; t 300 98 "3x" 20 #2b2b2b ; t 200 197 "3x" 20 #2b2b2b ; t 300 197 "9" 24 #c0392b | Put in the 9, and it's a perfect square: (x + 3)².

::: x² + 6x + 2 = 0
? x² + 6x = −2
x² + 6x + 9 = −2 + 9
(x + 3)² = 7
x + 3 = ±√7
= x = −3 ± √7, about −0.35 and −5.65
:::

Half of the middle number, then squared: 6 → 3 → 9. −10 → −5 → 25. 7 → 3.5 → 12.25.

## Now once and for all

Do the same with *letters*, and you never have to do it again. ax² + bx + c = 0:

1. Divide by a: x² + {b/a}x + {c/a} = 0
2. Move over: x² + {b/a}x = −{c/a}
3. Half of {b/a} is {b//2a}. Add its square on both sides: x² + {b/a}x + {b²//4a²} = {b²//4a²} − {c/a}
4. Left: a perfect square. Right: one fraction. (x + {b//2a})^(2) = {b² − 4ac//4a²}
5. Take the root: x + {b//2a} = ±{√(b² − 4ac)//2a}
6. Move {b//2a} over:

**x = {−b ± √(b² − 4ac)//2a}**

The formula didn't fall from the sky. It *is* completing the square.

::: Use it
? 2x² − 5x − 4 = 0, so a = 2, b = −5, c = −4
b² − 4ac = 25 + 32 = 57
x = {5 ± √57//4}
= about 3.14 and −0.64
:::

Three traps: −b is *plus* 5 here. −4 × 2 × (−4) is *plus* 32. And the whole top is divided by 2a, the 5 as well.

## What the root tells you

D = b² − 4ac is the **discriminant**.

| D | Solutions | Graph |
| positive | 2 | crosses the axis twice |
| 0 | 1 | touches it |
| negative | none (real) | misses it |

And if D is a perfect square, you could have factored. x² + 2x + 5: 4 − 20 = −16. No solution, you can save yourself the rest.

## To the vertex

Completing the square also gives you the highest or lowest point.

::: Vertex form
? y = 2x² − 12x + 7
2(x² − 6x) + 7 = 2(x² − 6x + 9 − 9) + 7
2(x − 3)² − 18 + 7
= 2(x − 3)² − 11, vertex (3, −11)
:::

Why −18 and not −9? Because the 9 sat inside a bracket with a 2 in front of it.

## Which way?

- Easy numbers → factor.
- No x in the middle → take the root.
- You want the vertex → complete the square.
- Everything else → formula.

## How high can you throw?

A ball thrown up at v m/s: h = −5t² + vt + 1.5. With v = 12, when does it hit the ground? 5t² − 12t − 1.5 = 0, D = 144 + 30 = 174. t = {12 + 13.19//10}, about 2.5 s. Now the other way round: throw a ball straight up, let someone stop the time, and calculate your v from it. (From 0 = −5t² + vt + 1.5: v = 5t − {1.5/t}.) Who has the fastest arm?

## For grown-ups in Ontario

MPM2D asks students to *explore the algebraic development* of the quadratic formula, so the six steps above aren't decoration. Nobody needs to know them by heart. But whoever has followed them once with a pencil will trust the formula, and remember what belongs under the root.
