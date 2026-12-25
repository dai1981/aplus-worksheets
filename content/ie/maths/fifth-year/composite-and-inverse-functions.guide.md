## Discount first or voucher first?

A jacket costs €80. You have a 20% student discount and a €5 voucher. Does the order matter?

Let d(x) = 0.8x take off the discount and v(x) = x − 5 use the voucher.

| Order | Working | You pay |
| discount, then voucher | v(d(80)) = 64 − 5 | €59 |
| voucher, then discount | d(v(80)) = 0.8 × 75 | €60 |

It does matter. Doing one function after another is called **composition**, and in general the order cannot be swapped.

## Read from the inside out

In v(d(x)), the x meets d first. The function written nearest to the x acts first, although it is second when you read from left to right. You may also see it written vd(x) or (v ∘ d)(x).

!flow x ; d: times 0.8 ; v: take 5 ; 0.8x − 5

::: Write one rule
? f(x) = 2x + 3 and g(x) = x^2. Find f(g(x)) and g(f(x)).
f(g(x)): put x^2 where x stood in f. That gives 2x^2 + 3.
g(f(x)): square the **whole** of f. That gives (2x + 3)^2
= 2x^2 + 3 and 4x^2 + 12x + 9
:::

Put a bracket around what goes in. Without it, (2x + 3)^2 easily turns into 2x + 9 or 4x^2 + 9.

To test yourself, try a number in both. With x = 1, g gives 1 and f of that is 5. The formula gives 2 + 3. Good.

## Undoing

In the morning you put on socks and then shoes. In the evening you take off shoes and then socks. An inverse undoes each step, **and in the opposite order**.

If f(x) = 3x − 4 multiplies by 3 and then takes 4, its inverse adds 4 and then divides by 3.

::: Find an inverse by algebra
? f(x) = {2x + 1//5}. Find f^(−1)(x).
Write y = {2x + 1//5} and make x the subject.
5y = 2x + 1
x = {5y − 1//2}
Swap the letters at the end.
= f^(−1)(x) = {5x − 1//2}
:::

Check that the round trip brings you home: f(2) is 1, and the inverse of 1 is 4 over 2, which is 2.

The little −1 is not a power. f^(−1)(x) does **not** mean 1 over f(x). For f(x) = 3x − 4, f^(−1)(2) is 2, but 1 over f(2) is one half.

## The mirror y = x

If (2, 5) is on the graph of f, then (5, 2) is on the graph of its inverse, because inputs and outputs have changed places. Swapping the two coordinates of every point is a reflection in the line y = x.

!fn -4 6 -4 6 1 1 2*x-1 (x+1)/2 ~x | A function, its inverse and the mirror line

Where a graph meets the mirror, it meets its own inverse. To find such a point you can solve f(x) = x, which is easier than f(x) = f^(−1)(x).

## Not everything can be undone

Suppose I squared a number and got 9. What was it? You cannot tell: 3 or −3. Squaring has no inverse on the whole of ℝ.

At Leaving Certificate Higher Level there are three words for this.

| Word | Meaning | Test on the graph |
| injective | no output is used twice | every horizontal line hits it at most once |
| surjective | every possible output is used | every horizontal line hits it at least once |
| bijective | both | every horizontal line hits it exactly once |

**Only a bijection has an inverse.** You can often mend a function by using less of it. If x^2 is only allowed inputs from 0 upwards and outputs from 0 upwards, then √x undoes it perfectly.

These words depend on the sets as well as the rule. “PPS number of each person” is injective: no two people share one. “Month of birth of each student in the class” is not.

## Functions inside functions

Being able to **split** a function matters later on. √(x^2 + 1) is “square and add 1”, followed by “take the root”. In Sixth Year the chain rule for differentiation needs exactly this.

## Check yourself

1. f(x) = x + 6 and g(x) = 3x. Solve f(g(x)) = g(f(x)).
2. Find the inverse of h(x) = 7 − x. What do you notice?
3. Which jacket deal would you ask for, and does it depend on the price?

*Answers: 1. 3x + 6 = 3x + 18 has no solution, so they are never equal. 2. It is 7 − x, its own inverse. 3. Discount first. It is always €1 cheaper, because 0.8x − 5 is 1 less than 0.8x − 4.*
