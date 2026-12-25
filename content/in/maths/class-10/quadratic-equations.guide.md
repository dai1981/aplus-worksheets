## How many monkeys were in the forest?

Bhaskara asks in the *Bijaganita*, more than 850 years ago: the square of an eighth part of a troop of monkeys was playing in the grove, and twelve were chattering on the hill. How many were there?

Let there be x. Then (x/8)² + 12 = x. Multiply by 64: x² − 64x + 768 = 0. This factorises as (x − 16)(x − 48) = 0.

Now try both. For 16: an eighth is 2, squared 4, and 4 + 12 = 16. For 48: an eighth is 6, squared 36, and 36 + 12 = 48. **Both are right.** A quadratic equation may have two true answers, and you must not throw one away without a reason.

## First make it standard

Is (x − 2)² + 1 = 2x − 3 quadratic? Expand and bring all to one side: x² − 6x + 8 = 0. Yes. And x(x + 1) + 8 = (x + 2)(x − 2)? There the x² disappears: x + 12 = 0. No.

Only after this step may you read a, b and c. They come **with their sign**. In x² − 6x + 8 = 0 the b is −6.

## Factorising: the product of two things is zero

::: Solve 6x² − x − 2 = 0
? Split the middle term
6 × (−2) = −12. Two numbers with the product −12 and the sum −1 are −4 and 3
6x² − 4x + 3x − 2 = 2x(3x − 2) + 1(3x − 2)
(2x + 1)(3x − 2) = 0
= x = −1/2 or x = 2/3
:::

A product is zero only if one factor is zero. That works for zero alone. From (x − 1)(x − 2) = 6 you may **not** conclude x − 1 = 6. Expand it first.

And never divide by x. x² = 5x has the roots 0 and 5. Divide, and the 0 is lost.

## Sridhara’s idea

What if no two numbers fit? Around the year 750 Sridhara found a way that always works. Multiply by 4a, add b² on both sides, and a perfect square appears.

::: The formula, step by step
? ax² + bx + c = 0
Times 4a: 4a²x² + 4abx + 4ac = 0
Add b² and move 4ac: 4a²x² + 4abx + b² = b² − 4ac
The left side is (2ax + b)²
Take the root: 2ax + b = ±√(b² − 4ac)
= x = (−b ± √(b² − 4ac)) ÷ 2a
:::

In many Indian classrooms it is still called **Sridharacharya’s formula**. His own book on algebra is lost. We know the rule because Bhaskara quoted it with his name, a good reason to name your sources.

When using it, calculate b² − 4ac **on its own first**. For 2x² − 7x + 4 = 0 it is 49 − 32 = 17, so x = (7 ± √17) ÷ 4. The whole top is divided, not only the root.

## The discriminant looks ahead

| D = b² − 4ac | Roots | The parabola |
| D > 0 | two different real roots | cuts the x-axis twice |
| D = 0 | two equal real roots, −b ÷ 2a | touches it |
| D < 0 | no real roots | never reaches it |

!fn -1 7 -2 8 1 1 x^2-6*x+8 x^2-6*x+9 x^2-6*x+11

If a question says “equal roots”, write D = 0. For “real roots” it is D ≥ 0, with the equal sign, because equal roots are real as well.

::: Find k for equal roots
? x² + kx + 25 = 0
k² − 4 × 1 × 25 = 0
k² = 100
= k = 10 or k = −10
:::

The −10 is missing in many answers.

## The slower bus

::: Speed and time
? A bus drives 240 km. If it were 20 km/h slower, it would need 1 hour more. How fast is it?
Let the speed be x km/h: 240/(x − 20) − 240/x = 1
Times x(x − 20): 240x − 240(x − 20) = x(x − 20)
4,800 = x² − 20x, so x² − 20x − 4,800 = 0
(x − 80)(x + 60) = 0
= 80 km/h. The −60 is no speed
:::

The check is quick: 240 km at 80 are 3 hours, and at 60 they are 4 hours. Write one short sentence about why you reject the other root. That sentence is part of the solution.

A second kind that comes again and again is the rectangle: the length is 3 m more than the breadth, and the area is 70 m². So x(x + 3) = 70, and x = 7.

## Build your own

Choose two roots, for instance 3 and −5. The equation is (x − 3)(x + 5) = 0, so x² + 2x − 15 = 0. Now wrap it in a story: *the product of a number and the number that is 2 larger is 15*. Give it to someone. Did you want both answers, or only the positive one? Then you have to say so in the story.
