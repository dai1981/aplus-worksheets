## Three new names

| Name | Means | Look at the … |
| sec θ | {1//cos θ} | … **third** letter: se**c** → **c**os |
| cosec θ | {1//sin θ} | co**s**ec → **s**in |
| cot θ | {1//tan θ} = {cos θ//sin θ} | co**t** → **t**an |

They have gaps where the bottom is 0. And sec θ is never between −1 and 1, because cos θ is never larger than 1.

Two new identities, for free. Take sin²θ + cos²θ = 1 and divide everything

- by cos²θ: **tan²θ + 1 = sec²θ**
- by sin²θ: **1 + cot²θ = cosec²θ**

Don’t learn them. Derive them in five seconds.

::: Into one function
? 2 tan²x + sec x = 1, for 0° ≤ x < 360°
2(sec²x − 1) + sec x − 1 = 0
2 sec²x + sec x − 3 = 0
(2 sec x + 3)(sec x − 1) = 0
cos x = 1 or cos x = −{2/3}
= 0°, 131.8°, 228.2°
:::

## Why sin(A + B) isn’t sin A + sin B

Try 30° + 60°: sin 90° = 1, but {1/2} + {√3//2} is about 1.37. Wrong! The right formula can be read off from one triangle.

!draw 430 200 ; p H+G 30,170 330,170 150,30 ; - 150,30 150,170 O 3 ; t 78 92 "a" 16 ; t 250 92 "b" 16 ; t 162 124 "h" 16 O ; t 138 68 "A" 14 B ; t 168 66 "B" 14 R | The height h cuts the angle at the top into A and B.

::: The proof with areas
? The whole triangle: {1/2}ab sin(A + B). The two parts: {1/2}ah sin A and {1/2}bh sin B.
In the left part h = a cos A. In the right part h = b cos B.
{1/2}ab sin(A + B) = {1/2}a(b cos B) sin A + {1/2}b(a cos A) sin B
Divide by {1/2}ab.
= sin(A + B) = sin A cos B + cos A sin B ∎
:::

For the other formulas you only need this one:

- B → −B: sin(A − B) = sin A cos B − cos A sin B
- cos x = sin(90° − x): **cos(A + B) = cos A cos B − sin A sin B** (the sign turns round!)
- divide: tan(A + B) = {tan A + tan B//1 − tan A tan B}

::: Exact
? tan 75°
tan(45° + 30°), and tan 30° = {1//√3}. Multiply top and bottom by √3: {√3 + 1//√3 − 1}
Multiply both by (√3 + 1): {4 + 2√3//2}
= 2 + √3
:::

## Double angles: put B = A

- sin 2A = 2 sin A cos A
- cos 2A = cos²A − sin²A = 2cos²A − 1 = 1 − 2sin²A

cos 2A has three costumes. Choose the one that fits the *rest* of the equation.

::: Which one?
? cos 2x + 3 sin x = 2, for 0° ≤ x < 360°
There’s a sin. So take 1 − 2 sin²x.
2 sin²x − 3 sin x + 1 = 0
sin x = {1/2} or sin x = 1
= 30°, 90°, 150°
:::

::: Prove
? {sin 2x//1 + cos 2x} = tan x
Below: 1 + 2cos²x − 1 = 2 cos²x
{2 sin x cos x//2 cos²x}
= tan x ∎
:::

Choose the costume so that the **1 vanishes**. That’s nearly always the trick.

## Two waves are one wave

5 sin x + 12 cos x looks complicated. But if you add two waves of the same frequency, you get a single one: R sin(x + α).

::: Find R and α
? 5 sin x + 12 cos x = R sin(x + α)
= R cos α sin x + R sin α cos x
R cos α = 5 and R sin α = 12
R = √(25 + 144) = 13, tan α = {12/5}
= 13 sin(x + 67.4°)
:::

Now difficult questions are suddenly easy. Largest value? 13, when x + 67.4 = 90, so x = 22.6°. No calculus.

::: Solve
? 5 sin x + 12 cos x = 6.5, for 0° ≤ x < 360°
sin(x + 67.4°) = 0.5
x + 67.4 = 150 or 390 (30 is too small)
= 82.6° and 322.6°
:::

::: Largest and smallest
? What’s the smallest value of {39//20 + 5 sin x + 12 cos x}?
The bottom lies between 7 and 33. For the *smallest* value it must be as large as possible.
= {39/33} = {13/11}
:::

## Backwards

arcsin, arccos and arctan are the inverses. sin isn’t one-to-one, so you have to cut a piece out:

- arcsin gives you −{π/2} to {π/2}
- arccos gives you 0 to π
- arctan gives you between −{π/2} and {π/2}, but never quite

That’s why your calculator only ever tells you *one* angle. And arcsin x + arccos x is always {π/2}. Can you see why? In a right-angled triangle they’re the two other angles.

## Multiplying by adding, before there were logs

Add cos(A − B) and cos(A + B). The sines cancel, and there remains

**cos A cos B = {1/2}[cos(A − B) + cos(A + B)]**.

A *product* on the left, a *sum* on the right! In the 1580s the astronomer Tycho Brahe had to multiply seven-digit numbers all day long. So he took a table of cosines and did this:

::: Without multiplying
? 0.6428 × 0.8192
From the table: cos 50° and cos 35°.
cos 15° = 0.9659 and cos 85° = 0.0872. The sum is 1.0531.
Half of it.
= About 0.5266
:::

The news of this trick travelled to Scotland with a doctor who’d been stranded on Tycho’s island in a storm. It’s said that it encouraged a landowner in Edinburgh to finish an even better idea: John Napier and his logarithms.
