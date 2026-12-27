## A secret message

Turn letters into numbers (A = 0, B = 1, …), and send f(x) = 3x + 5, taking away 26 as often as you can. M = 12 → 41 → 15 = P. Your friend gets the P. How does she get back?

She needs the **inverse**: 5 away, then ÷ 3. And what if you'd chosen f(x) = 2x + 5? Then A and N would both become F. Nobody could ever tell which one it was. A secret writing has to be *one-to-one*. That's the core of this unit.

## Machines one after the other

fg(x) = f(g(x)). Read from right to left, like getting dressed: in "shoe(sock(foot))" the sock comes first.

::: f(x) = x² + 1, g(x) = 2x − 3
? fg(x) = (2x − 3)² + 1 = 4x² − 12x + 10
gf(x) = 2(x² + 1) − 3 = 2x² − 1
When are they equal? 2x² − 12x + 11 = 0
= x = 1.13 or 4.87
:::

So hardly ever. The order matters.

*Domain of fg*: first g has to be allowed, then its result has to be allowed for f. f(x) = √x and g(x) = 5 − x: x ≤ 5.

## Take something apart

h(x) = e^(sin x). Inside sin, outside e^. That's exactly the same skill as for the chain rule: what do I do first, what last? Practise it here, and differentiating will be easy.

## The inverse

Swap x and y, then rearrange.

::: f(x) = {2x + 1//x − 3}
? x = {2y + 1//y − 3}
xy − 3x = 2y + 1
y(x − 2) = 3x + 1
= f⁻¹(x) = {3x + 1//x − 2}
:::

Look at it: f isn't defined at 3, f⁻¹ never gives the value 3. Domain and range swap places. f has the horizontal asymptote y = 2, f⁻¹ the vertical one x = 2.

The graph: reflected in y = x. Because (a, b) becomes (b, a). That's why f and f⁻¹ often meet on the line y = x. Then you just have to solve f(x) = x.

## Making it one-to-one

x² has no inverse: 3 and −3 both become 9. *Horizontal line test*: does every horizontal line cut the graph at most once? If not, cut a piece off.

f(x) = (x − 2)² + 1 for **x ≥ 2** → f⁻¹(x) = 2 + √(x − 1) for x ≥ 1. With x ≤ 2 it would be 2 − √(x − 1). The restriction decides about the sign.

Sine on the calculator does the same: from −90° to 90°. That's why sin⁻¹ only ever gives you values from there.

## Modulus = distance

|x − 4| is the distance between x and 4 on the number line. So:

- |x − 4| = 3 → 3 away from 4: **1 and 7**
- |x − 4| < 3 → between 1 and 7
- |x − 4| > 3 → outside
- |x + 2| = |x − (−2)|: distance from −2

And |x − 1| = |x − 7|? Equally far from both: x = 4. No calculation at all.

## Solve it properly

::: |2x − 1| = x + 4
? 2x − 1 = x + 4 → x = 5
−(2x − 1) = x + 4 → x = −1
Test: |9| = 9 ✓. |−3| = 3 ✓
= x = 5 or x = −1
:::

With |2x − 1| = x − 4 you'd get x = −3 and {5/3}. Both of them are wrong: the right-hand side would be negative. **No solution.** The test isn't a formality.

!fn -4 7 0 10 1 1 abs(2*x-1) x+4 A,-1,3 B,5,9 | |2x − 1| and x + 4 meet at x = −1 and x = 5

## Draw it

- y = |f(x)|: everything below the axis is folded *up*.
- y = f(|x|): delete the left half, and reflect the right one.

For y = x² − 2x − 3: |f(x)| has a W with a hump at (1, 4). f(|x|) has two valleys at x = ±1 and a point at (0, −3).

## Where do you meet it?

*Tolerance*: a 500 g pack with |m − 500| ≤ 8. *Manhattan distance* in a city with blocks: |x₁ − x₂| + |y₁ − y₂|. And in statistics the mean absolute deviation. Whenever "how far off" matters and not the direction, it's the modulus.

## Try these

1. f(x) = 3x + 2, g(x) = {1/x}: gf(x) and fg(x)
2. The inverse of f(x) = e^x + 4, with its domain
3. |3x + 2| = 10
4. |x − 5| ≤ |x + 1|

*Answers: {1//3x + 2} and {3/x} + 2. ln(x − 4), x > 4. {8/3} and −4. x ≥ 2.*

## For families

Make a secret code together: number × 3 + 5. Write a word, let the others decode it. Then with × 2 + 5, and wait until someone says: "But this could be two different letters!" At that moment they've discovered *one-to-one* themselves. Then talk about where codes like this protect you: every time you use online banking.

