## Four tools, one toolbox

There are equations you can solve just by looking, and others where nothing seems to work. So don't grab the largest hammer straight away. Try them in this order:

| Looks like | Tool | Example |
| no x-term | square root | x^2 = 45 |
| no number | take out x | x^2 + 7x = 0 |
| nice factors | factorise | x^2 − x − 12 = 0 |
| anything else | formula, or completing the square | x^2 + 3x − 7 = 0 |

And **always** get 0 on one side first (except in the first case).

::: Quickly done
? a) (x − 4)^2 = 9 b) 2x^2 = 10x
a) x − 4 = 3 or −3
b) 2x(x − 5) = 0
= a) 7 or 1, b) 0 or 5
:::

For a), please don't expand! That would be a long way round. And don't divide b) by x, or you'll lose the solution 0.

## Completing the square: really a square

About 1200 years ago in Baghdad, al-Khwarizmi solved x^2 + 10x = 39 without any formulas. He drew it.

!draw 420 290 ; r 70 30 150 150 #dbeee2+G ; r 220 30 75 150 #fbe7c8+O ; r 70 180 150 75 #fbe7c8+O ; r 220 180 75 75 #ffffff+R ; t 145 112 "x²" 20 G ; t 257 112 "5x" 18 G ; t 145 224 "5x" 18 G ; t 257 224 "25" 18 R ; t 145 20 "x" 17 K ; t 257 20 "5" 17 K ; t 52 112 "x" 17 K ; t 52 224 "5" 17 K | The square x² with 10x split into two strips of 5x. One corner's missing: 5 × 5 = 25.

The square x^2 and the two strips have an area of 39. Fill in the corner, 25, and it's a *whole square*: (x + 5)^2 = 39 + 25 = 64. So x + 5 = 8, x = 3. (He left out the second solution, −13. For him there was no such thing as a side of −13.)

**Halve the number in front of x, square it, add it to both sides.**

::: Nothing nice
? Solve x^2 − 6x + 2 = 0 exactly.
x^2 − 6x = −2
Half of −6 is −3, squared 9: x^2 − 6x + 9 = 7
(x − 3)^2 = 7
= x = 3 + √7 or x = 3 − √7 (about 5.65 and 0.35)
:::

And there's an extra: y = x^2 − 6x + 2 = (x − 3)^2 − 7 tells you the turning point, (3, −7).

## Where the formula comes from

Do the same thing once with letters, and you'll never have to do it again. ax^2 + bx + c = 0:

1. Divide by a: x^2 + {b//a}x + {c//a} = 0
2. Move c over: x^2 + {b//a}x = −{c//a}
3. Half of {b//a} is {b//2a}. Add its square: (x + {b//2a})^2 = {b^2//4a^2} − {c//a}
4. Common denominator on the right: {b^2 − 4ac//4a^2}
5. Root: x + {b//2a} = ±{√(b^2 − 4ac)//2a}
6. Bring {b//2a} over, and it's done:

**x = {−b ± √(b^2 − 4ac)//2a}**

So the formula isn't magic. It's completing the square, finished once and for all.

## Using it safely

First write down a, b and c *with their signs*.

::: Careful
? 2x^2 − 3x − 4 = 0
a = 2, b = −3, c = −4
b^2 − 4ac = 9 + 32 = 41
x = {3 ± √41//4}
= x ≈ 2.35 or x ≈ −0.85
:::

The three classic mistakes: −b is **+3** here. (−3)^2 is 9, not −9. And −4 × 2 × (−4) is **+32**. And then divide the *entire* top by 2a, not only the root.

A good check: the two solutions add up to −{b//a}. Here 2.35 − 0.85 = 1.5, and that's {3/2}. Right!

## How many solutions?

b^2 − 4ac is called the **discriminant**. It decides before you've finished.

| b^2 − 4ac | Solutions | The parabola |
| positive | two | cuts the x-axis twice |
| zero | one | just touches it |
| negative | none | misses it |

If it's even a square number (such as 49), then the solutions are rational, and factorising would have worked too.

::: A letter in it
? For which k does x^2 + kx + 9 = 0 have exactly one solution?
k^2 − 36 = 0
= k = 6 or k = −6
:::

## Out of a story

::: A picture frame
? A photo measures 20 cm by 30 cm. It gets a border of the same width all round, so that the total area is doubled. How wide is the border?
(20 + 2x)(30 + 2x) = 1200
4x^2 + 100x − 600 = 0, divided by 4: x^2 + 25x − 150 = 0
(x + 30)(x − 5) = 0
= 5 cm (−30 makes no sense)
:::

::: The dive
? Someone jumps from the 10 m platform. Their height after t seconds is h = 10 + 2t − 5t^2. When do they hit the water?
5t^2 − 2t − 10 = 0
t = {2 + √204//10} = 1.62…
= after about 1.6 seconds
:::

## The most famous solution of all

Take a rectangle that's 1 wide. Cut off a square. The little piece that's left should have the *same shape* as the whole. How long must the rectangle be?

{x//1} = {1//x − 1}, so x(x − 1) = 1 and x^2 − x − 1 = 0. The formula says x = {1 + √5//2} = 1.618… That's the **golden ratio**. Now type 1.618034 into your calculator and press x^2, and then x^(−1). Look at the digits after the point. Can you see from the equation why that must be so?

## For parents and carers

If your child's stuck, don't ask, "Have you got the right formula?" Better: "What are a, b and c, with their signs?" In my guess at least half of all wrong answers in this topic come from the signs and not from the method. Reading out the three numbers aloud takes five seconds.
