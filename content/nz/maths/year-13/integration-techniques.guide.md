## How big is that lake?

On the map you've measured the width of a lake every 200 m: 0, 180, 310, 350, 290, 150, 0 metres. No formula, no function. What's the area?

- *Trapeziums*: {200/2} × (0 + 2(180 + 310 + 350 + 290 + 150) + 0) = 256 000 m².
- *Simpson* (little parabolas instead of straight lines): {200/3} × (0 + 4(180 + 350 + 150) + 2(310 + 290) + 0) = 261 333 m².

About **26 hectares**. This way of integrating always works, even if there's no formula, or none that anybody can integrate. In 91579 you'll need it, and in life more often than everything else in this unit.

## Then why learn techniques?

Because you get the *exact* answer, with letters, for ever. The question is always: **what has this been differentiated from?**

| Function | Integral |
| (ax + b)ⁿ | {(ax + b)ⁿ⁺¹//a(n + 1)} |
| {1//ax + b} | {1/a} ln(ax + b), with modulus bars round ax + b |
| e^(ax + b) | {1/a} e^(ax + b) |
| cos ax | {1/a} sin ax |
| sin ax | −{1/a} cos ax |
| sec²ax | {1/a} tan ax |

It's always ÷ a: the chain rule backwards. It only works because the inside is *linear*. With (x² + 1)⁵ it's not allowed.

Test: **differentiate the answer.** Nothing else in maths can be checked so easily.

## Rewrite first

Many of them only look difficult.

- {x² + 3//x} = x + {3/x} → {x²/2} + 3 ln|x|
- {2x + 5//x + 1} = 2 + {3//x + 1} → 2x + 3 ln|x + 1|
- sin²x = {1/2}(1 − cos 2x) → {x/2} − {1/4} sin 2x
- 2 sin 5x cos 3x = sin 8x + sin 2x

If the top is of the same degree or higher, *divide* first. That's where most people get stuck.

## Substitution: find the pair

You're looking for a function and, somewhere beside it, its derivative.

::: ∫ x√(x² + 9) dx from 0 to 4
? u = x² + 9, du = 2x dx, so x dx = {1/2} du
Limits: x = 0 → u = 9. x = 4 → u = 25
{1/2} ∫ u^(1/2) du = {1/3}[u^(3/2)] = {1/3}(125 − 27)
= {98/3} = 32.7
:::

If you change the limits, you never have to go back to x. If you don't, you must put x back in before the limits. Mixing the two is the classic mistake.

A special case: **top is the derivative of the bottom** → ln. ∫ {2x//x² + 5} dx = ln(x² + 5) + c. ∫ tan x dx = −ln|cos x| + c.

## By parts, and partial fractions

From the product rule: **∫ u v′ = uv − ∫ u′v**. Choose the u that gets simpler: logs first, then powers of x, then trig, then e^x.

::: ∫ x cos 2x dx
? u = x, v′ = cos 2x → u′ = 1, v = {1/2} sin 2x
{x/2} sin 2x − ∫ {1/2} sin 2x dx
= {x/2} sin 2x + {1/4} cos 2x + c
:::

And ∫ ln x dx? With v′ = **1**: x ln x − x + c. A nice trick.

::: ∫ {5x + 1//(x − 1)(x + 2)} dx
? {A//x − 1} + {B//x + 2}
Put in x = 1: 6 = 3A, A = 2. x = −2: −9 = −3B, B = 3
= 2 ln|x − 1| + 3 ln|x + 2| + c
:::

These two go beyond what you need for the Level 3 external. For Scholarship and first-year university they're worth gold.

## Which one? A plan

1. In the table? (perhaps with ÷ a)
2. Can I rewrite it: multiply out, divide, a trig identity?
3. Is there a function with its derivative? → substitute
4. A product of two different kinds? → by parts
5. The bottom can be factorised? → partial fractions
6. None of them? → Simpson

∫ e^(−x²) dx belongs to number 6. *Nobody* will ever find a formula, it's been proved. And yet the whole of the normal distribution depends on it.

## Area between a curve and the y-axis

Then turn it round: x as a function of y, ∫ x dy. For y = x² from y = 1 to 4: ∫ √y dy = {2/3} × 7 = {14/3}. Draw it. The picture tells you which one's meant.

## Try these

1. ∫ (3x − 2)⁴ dx
2. ∫ sin x cos³x dx
3. ∫ {6//2x + 1} dx from 0 to 4
4. ∫ x e^(−x) dx

*Answers: {1/15}(3x − 2)⁵ + c. −{1/4}cos⁴x + c. 3 ln 9 = 6.59. −e^(−x)(x + 1) + c.*

## For families

Print out a map of your favourite lake or island, draw parallel lines on it at equal distances, measure them, and use Simpson's rule. (Even number of strips! Ends, then 4, 2, 4, 2, …, 4.) Look up the real area afterwards. Most people come within 5%, with a ruler. It's a good reminder of what integration's *for*.
