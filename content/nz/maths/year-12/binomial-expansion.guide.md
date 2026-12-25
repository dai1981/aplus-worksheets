## Pizza with seven toppings

A pizzeria has 7 toppings. How many different pizzas can it make? For every topping: yes or no. 2 × 2 × 2 × 2 × 2 × 2 × 2 = 128.

And with exactly 3 toppings? Now you're counting *choices*: ⁷C₃ = 35. With 0, 1, 2, … 7 toppings you get 1, 7, 21, 35, 35, 21, 7, 1. Add them up: 128 again. You've just found a row of Pascal's triangle and proved that it adds up to 2⁷.

## Expanding is choosing

(a + b)³ = (a + b)(a + b)(a + b). From each bracket you take *either* an a *or* a b. All the ways are added.

- a from all three: 1 way → a³
- b from exactly one: 3 ways → 3a²b
- b from two: 3 ways → 3ab²
- b from all: 1 way → b³

So the number in front of aⁿ⁻ʳbʳ is the number of ways to choose r brackets for the b. That's the entire binomial theorem. You don't need to believe it. You can see it.

## How to count: ⁿCᵣ

::: 3 out of 7
? In order: 7 × 6 × 5 = 210
But ham, corn, onion is the same pizza as corn, onion, ham. Each one's been counted 3 × 2 × 1 = 6 times.
210 ÷ 6
= 35
:::

ⁿCᵣ = {n!//r!(n − r)!}. On the calculator: nCr. And ⁷C₃ = ⁷C₄, because choosing 3 toppings means the same as choosing 4 to leave off.

## A clean way of writing it

::: Expand (2x − 3)⁴
? Row 4: 1, 4, 6, 4, 1. Powers of 2x go down, those of (−3) go up.
1 × (2x)⁴ = 16x⁴
4 × (2x)³ × (−3) = −96x³
6 × (2x)² × (−3)² = 216x²
4 × (2x) × (−3)³ = −216x
1 × (−3)⁴ = 81
= 16x⁴ − 96x³ + 216x² − 216x + 81
:::

Check with x = 1: (2 − 3)⁴ = 1 and 16 − 96 + 216 − 216 + 81 = 1 ✓. It takes ten seconds and finds almost every mistake.

Put brackets round 2x and round −3. (2x)⁴ is 16x⁴, not 2x⁴. That's mistake number one.

## Only one term

*The x⁵ term in (3 + 2x)⁸.* r = 5: ⁸C₅ × 3³ × 2⁵ = 56 × 27 × 32 = **48 384**. Nobody writes out all nine terms for that.

::: The constant term in (x² + {2/x})⁶
? General term: ⁶Cᵣ × (x²)^(6−r) × (2x⁻¹)^r = ⁶Cᵣ × 2^r × x^(12−3r)
No x: 12 − 3r = 0, r = 4
⁶C₄ × 2⁴ = 15 × 16
= 240
:::

This trick, *write the general term and collect the powers*, is what takes you from Achieved to Merit.

## An unknown in the bracket

In (1 + kx)⁶ the coefficient of x² is 135. ⁶C₂ × k² = 15k² = 135. k² = 9, k = **3 or −3**. Two answers. Read the question again: does it say k > 0?

## What does it have to do with chance?

A netball shooter scores with a probability of 0.8. Exactly 4 goals out of 5? Choose which one misses: ⁵C₄. Then 0.8⁴ × 0.2. Together 5 × 0.4096 × 0.2 = **0.4096**. It's a term of (0.8 + 0.2)⁵. All the terms together are 1⁵ = 1, just as it should be. In Year 13 it's called the binomial distribution.

## Try these

1. Expand (x + 2)³.
2. The coefficient of x³ in (1 − 2x)⁵?
3. The constant term in (x + {1/x})⁴?
4. A team of 7 out of 10 players: how many?

*Answers: x³ + 6x² + 12x + 8. −80. 6. 120.*

## For families

"How many different … are there?" is a dinner-table question. Three scoops out of eight kinds of ice cream, two children who may choose the film, five of seven people in the car. First ask: does the order matter? If it doesn't, then it's nCr.
