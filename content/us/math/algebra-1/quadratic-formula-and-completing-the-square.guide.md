## Completing the square, literally

Take x^2 + 6x. As a picture, that is a square with the side x and a strip with the area 6x. Cut the strip into two halves of 3x each, and put one on the right and one below.

!mul x 3 / x 3 / x^2 3x 3x 9 | A small corner is missing: 3 by 3. With 9 more, the square is complete.

So x^2 + 6x + **9** = (x + 3)^2. The missing corner is always "half of the middle number, squared".

| Start | Half | Corner | Square |
| x^2 + 10x | 5 | 25 | (x + 5)^2 |
| x^2 − 8x | −4 | 16 | (x − 4)^2 |
| x^2 + 3x | {3/2} | {9/4} | (x + {3/2})^2 |

The corner is always added, also for x^2 − 8x, because a square is never negative.

::: Solve with the square
? x^2 − 8x + 3 = 0
Number to the right: x^2 − 8x = −3.
Add 16 on **both** sides: (x − 4)^2 = 13.
Root: x − 4 = ±√13.
= x = 4 ± √13
:::

This cannot be factored with whole numbers, but the square does not care.

If there is a number in front of x^2, divide by it first. 2x^2 + 12x − 14 = 0 becomes x^2 + 6x − 7 = 0.

## The formula is this method, done once for everybody

Somebody completed the square with the letters a, b, and c instead of numbers. The result is the quadratic formula:

x = {−b ± √(b^2 − 4ac)//2a}

### Where the formula comes from

Go through the same six steps twice, first with numbers and then with letters. Put a finger on each line, and compare.

::: With numbers
? 2x^2 + 5x − 3 = 0
Divide by 2: x^2 + {5/2}x − {3/2} = 0.
Number to the right: x^2 + {5/2}x = {3/2}.
Add the corner {25/16} on both sides.
Write the square: (x + {5/4})^2 = {49/16}.
Take the root: x + {5/4} = ±{7/4}.
Move {5/4} to the right.
= x = {−5 ± 7//4}
:::

::: With letters
? ax^2 + bx + c = 0
Divide by a: x^2 + {b//a}x + {c//a} = 0.
Number to the right: x^2 + {b//a}x = −{c//a}.
Add the corner {b^2//4a^2} on both sides.
Write the square: (x + {b//2a})^2 = {b^2 − 4ac//4a^2}.
Take the root: x + {b//2a} = ±{√(b^2 − 4ac)//2a}.
Move {b//2a} to the right.
= x = {−b ± √(b^2 − 4ac)//2a}
:::

The numbers give x = {1/2} and x = −3. The letters give the formula.

Two lines need a closer look.

- **The corner.** Half of {b//a} is {b//2a}, and its square is {b^2//4a^2}. It is still "half of the middle number, squared".
- **The right side.** −{c//a} and {b^2//4a^2} need the same denominator. Multiply the top and the bottom of {c//a} by 4a: it becomes {4ac//4a^2}. That is where the 4 in 4ac comes from.

Now each piece of the formula has a meaning. −{b//2a} is the middle between the two solutions, the axis of symmetry of the parabola. The root part tells you how far to walk from there, once to the right and once to the left. And a must not be 0, because the very first step divides by it.

### Three numbers, put in correctly

So you never have to complete the square again if you do not want to. You only have to put in three numbers correctly. That is where the mistakes happen, so write them down first.

::: Label, then calculate
? 3x^2 − 5x − 2 = 0
a = 3, b = −5, c = −2.
Under the root: (−5)^2 − 4 · 3 · (−2) = 25 + 24 = 49.
x = {5 ± 7//6}. Plus: {12/6} = 2. Minus: −{2/6} = −{1/3}.
= x = 2 or x = −{1/3}
:::

Look at the two signs that go wrong most often. −b is +5 here, because b is already negative. And −4ac became **plus** 24, because c is negative.

If the equation is not "= 0" yet, bring everything to one side before you read off a, b, and c. In x^2 = 4x + 1, c is −1, not 1. A missing term counts as 0: in 2x^2 − 9 = 0, b is 0.

## Look under the root first

The number b^2 − 4ac is called the discriminant. Calculate it alone, before the rest. It tells you what kind of answer to expect.

!fn -4 6 -5 8 1 1 (x-1)^2-3 (x-1)^2 (x-1)^2+2 | Three parabolas: two crossings, one touching point, and none.

| Discriminant | Solutions | Example |
| positive, a perfect square | two, without a root | 49 above |
| positive, not a perfect square | two, with a root | x = 4 ± √13 |
| zero | exactly one | x^2 − 6x + 9 = 0 |
| negative | no real solution | x^2 + 2x + 5 = 0 |

If it is a perfect square, the equation could also have been factored. So the discriminant is a test for factoring, too.

::: A question without solving
? For which k does x^2 + 12x + k = 0 have exactly one solution?
The discriminant must be 0: 144 − 4k = 0.
= k = 36
:::

## Simplify to the end

::: Three terms share a factor
? x^2 − 6x + 4 = 0
Discriminant: 36 − 16 = 20, and √20 = 2√5.
x = {6 ± 2√5//2}. Divide **both** terms at the top by 2.
= x = 3 ± √5
:::

Here are two popular wrong endings: 3 ± 2√5 (only the 6 was divided) and 6 ± √5 (only the root was divided). The fraction bar is a parenthesis for the whole top.

Tests also ask for decimals. Then 3 + 2.236 = 5.236 and 3 − 2.236 = 0.764. Round at the very end.

## Which method when?

| The equation | Best way |
| x^2 = 50 or (x − 1)^2 = 7 | take the root |
| x^2 − 9x = 0 | take out x |
| small whole numbers, a pair is easy to see | factor |
| x^2 with an even middle number, or vertex form is wanted | complete the square |
| everything else | formula |

The formula always works, but it is not always fast. For x^2 − 9x = 0 it needs six lines, and factoring needs one.

## A ball in the air

::: One time is negative
? h = −16t^2 + 48t + 6 is the height of a ball in feet. When does it land?
0 = −16t^2 + 48t + 6. Divide by −2: 8t^2 − 24t − 3 = 0.
Discriminant: 576 + 96 = 672, and √672 ≈ 25.92.
t = {24 ± 25.92//16}: about 3.12 or −0.12.
= after about 3.1 seconds
:::

The negative time belongs to a parabola that would have started before the throw. The ball does not know about it.

## A check without putting in

For x^2 + bx + c = 0, the two solutions add up to −b, and their product is c. Test 3 + √5 and 3 − √5 from above: the sum is 6, and the product is 9 − 5 = 4. The equation was x^2 − 6x + 4 = 0. Perfect. This is much faster than squaring 3 + √5.
