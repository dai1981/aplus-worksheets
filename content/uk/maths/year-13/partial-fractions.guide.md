## Adding fractions, played backwards

{2//x − 1} + {3//x + 4} = {5x + 5//(x − 1)(x + 4)}. You’ve been able to do that since GCSE. Now you get the right-hand side, and you have to find out what it was made of.

Why should anyone want that? Because the two small ones are easy to integrate, to expand and to add up. The big one isn’t.

## The cover-up method

::: Two brackets
? {7x − 1//(x − 3)(x + 1)} = {A//x − 3} + {B//x + 1}
Multiply by both brackets: 7x − 1 = A(x + 1) + B(x − 3)
x = 3: 20 = 4A, so A = 5
x = −1: −8 = −4B, so B = 2
= {5//x − 3} + {2//x + 1}
:::

With a little practice you do it in your head. For A: cover (x − 3) with your finger, and put x = 3 into what you still see: {20/4} = 5.

But isn’t it forbidden to put in x = 3, when the bracket underneath then becomes 0? In the *fractions* it is. But 7x − 1 = A(x + 1) + B(x − 3) has no fractions any more, and it’s true for all x. So you may.

Quick check: A + B must be the number in front of x. 5 + 2 = 7 ✓.

## Before you start: two looks

1. Can the denominator be **factorised**? x² − 2x − 3 is (x − 3)(x + 1) in disguise.
2. Is the top’s degree **smaller** than the bottom’s? If not, divide first.

::: Top-heavy
? {x² + 5x + 8//(x + 1)(x + 2)}
The bottom is x² + 3x + 2. It goes in once, and 2x + 6 remains.
1 + {2x + 6//(x + 1)(x + 2)}
x = −1: 4 = A. x = −2: 2 = −B.
= 1 + {4//x + 1} − {2//x + 2}
:::

Just like {17/5} = 3 + {2/5}.

## The same bracket twice

With (x − 2)² you need **two** fractions for it: one with (x − 2) and one with (x − 2)².

::: Repeated
? {3x² − 3x + 3//(x + 1)(x − 2)²} = {A//x + 1} + {B//x − 2} + {C//(x − 2)²}
3x² − 3x + 3 = A(x − 2)² + B(x + 1)(x − 2) + C(x + 1)
x = −1: 9 = 9A, so A = 1
x = 2: 9 = 3C, so C = 3
No x is left that gives you B alone. So compare the x²: 3 = A + B
= A = 1, B = 2, C = 3
:::

Why two? Think of {7/9}: with a denominator of 3 alone you’d never get there. {2/3} + {1/9} works.

A common slip is to multiply by one bracket too many: A gets (x − 2)², B gets (x + 1)(x − 2), and C only (x + 1). Each one gets *what it lacks*.

## What it’s good for

::: 1. Expand
? Expand {3//(1 − x)(1 + 2x)} up to x².
= {1//1 − x} + {2//1 + 2x}
(1 − x)⁻¹ = 1 + x + x² + …
2(1 + 2x)⁻¹ = 2 − 4x + 8x² − …
= 3 − 3x + 9x² + …
:::

It’s valid where *both* are valid: |x| < 1 and |x| < {1/2}. So |x| < {1/2}: always the stricter one.

::: 2. Differentiate
? Find the gradient of y = {7x − 1//(x − 3)(x + 1)} at x = 1.
y = 5(x − 3)⁻¹ + 2(x + 1)⁻¹
y′ = −5(x − 3)⁻² − 2(x + 1)⁻²
−{5/4} − {2/4}
= −{7/4}
:::

No quotient rule! And you see at once that this curve falls everywhere.

And for the third use, integrating, there are the logs. See the chapter on integration techniques.

## A sum that collapses

::: Ninety-nine fractions
? {1//1 × 2} + {1//2 × 3} + {1//3 × 4} + … + {1//99 × 100}
{1//n(n + 1)} = {1//n} − {1//n + 1}
(1 − {1/2}) + ({1/2} − {1/3}) + ({1/3} − {1/4}) + … + ({1/99} − {1/100})
Everything in the middle cancels.
= {99/100}
:::

It’s called a *telescoping* sum, because it slides together like an old telescope. If you go on for ever, you get exactly 1.

## A 3,500-year-old exercise book

In the British Museum lies the Rhind papyrus, written in about 1550 BC by a scribe called Ahmes. The Egyptians had a strange rule: only fractions with a **1** on top were allowed (and {2/3}). {2/5} had to be written as {1/3} + {1/15}, and {2/7} as {1/4} + {1/28}. The papyrus starts with a long table, from {2/3} all the way to {2/101}.

::: Try it yourself
? Write {2/9} as a sum of two different fractions with 1 on top.
Look at {2/9} − {1/5} = {1/45}
= {1/5} + {1/45} (or {1/6} + {1/18})
:::

Taking a fraction apart is therefore one of the oldest maths questions that we have on paper. Well, on papyrus. The museum has photos of it online, so you can look for the {2/5} yourself.
