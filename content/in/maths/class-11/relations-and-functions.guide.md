## From pairs to a machine

This chapter climbs three steps, and each step is a smaller set than the one before.

!flow A × B: all pairs ; relation: some of the pairs ; function: one pair for every a | Every function is a relation, but not the other way round

Think of a school office. A is the set of students, B the set of classrooms. A × B contains every imaginable pair, even silly ones. “Has been inside” is a relation: a student may have several rooms, or none. “Is enrolled in” is a function: each student has **one** room and no student is left out.

## Counting pairs and relations

If n(A) = p and n(B) = q, the pairs fill a table with p rows and q columns, so n(A × B) = pq. A relation is any subset of that table, and a set with pq elements has 2^(pq) subsets. Hence 2^(pq) relations, the empty one included.

::: Working backwards
? A × B has 6 elements. Three of them are (1, p), (2, q) and (3, p). Find A and B.
First elements 1, 2, 3 are in A; second elements p, q are in B
3 × 2 = 6, so nothing is missing
= A = &#123;1, 2, 3&#125;, B = &#123;p, q&#125;
:::

A × B and B × A have the same number of elements but are different sets, since (1, p) ≠ (p, 1). With φ, everything vanishes: A × φ = φ.

## Three words: domain, range, codomain

Take f = &#123;(1, 4), (2, 5), (3, 4)&#125; from A = &#123;1, 2, 3&#125; to B = &#123;4, 5, 6&#125;.

- The **domain** is &#123;1, 2, 3&#125;, the first members.
- The **codomain** is &#123;4, 5, 6&#125;, everything that was allowed.
- The **range** is &#123;4, 5&#125;, what was really used.

Two students may share a classroom: 1 and 3 both go to 4, and f is still a function. What is forbidden is one first element with **two** second elements.

On a graph the test is a vertical line. Slide a ruler held upright from left to right. If it ever meets the curve twice, the curve is not the graph of a function.

## Finding a domain: hunt for trouble

For a formula, the domain is every real x that causes no trouble. In Class 11 trouble has three faces.

| Trouble | Rule | Example |
| division by 0 | bottom ≠ 0 | 1/(x² − 4): R − &#123;−2, 2&#125; |
| root of a negative | inside ≥ 0 | √(9 − x²): [−3, 3] |
| log of 0 or a negative | inside > 0 | log (x − 5): (5, ∞) |

For the range, turn the question round: *which y can be reached?*

::: Domain and range of √(9 − x²)
? y = √(9 − x²)
9 − x² ≥ 0 gives x² ≤ 9, so −3 ≤ x ≤ 3
The greatest value is at x = 0: √9 = 3
The least value is at x = 3 or −3: 0
= Domain [−3, 3], range [0, 3]
:::

::: Range of x²/(1 + x²)
? y = x²/(1 + x²)
y(1 + x²) = x², so x² = y/(1 − y)
x² ≥ 0 needs y ≥ 0 and 1 − y > 0
= Range [0, 1)
:::

## The step function

The greatest integer function [x] gives the greatest integer that is **not more than** x. For positive numbers it cuts off the decimals: [2.7] = 2. For negative numbers students slip: [−2.7] is −3, because −2 is more than −2.7.

!fn -3 4 -3 4 1 1 -3@-3:-2 -2@-2:-1 -1@-1:0 0@0:1 1@1:2 2@2:3 3@3:4 -2,-2 -1,-1 0,0 1,1 2,2 3,3 o,-1,-2 o,0,-1 o,1,0 o,2,1 o,3,2 | y = [x]: each step keeps its left end and gives away its right end

You meet such steps in daily life. A parking stand that charges per completed hour, or an age given in completed years, is a greatest integer function. Its domain is R and its range is Z.

## A small gallery

| Function | Domain | Range |
| modulus of x | R | [0, ∞) |
| signum | R | &#123;−1, 0, 1&#125; |
| 1/x | R − &#123;0&#125; | R − &#123;0&#125; |
| eˣ | R | (0, ∞) |
| log x | (0, ∞) | R |

!fn -4 4 -4 4 1 1 exp(x) ln(x)@0.01:4 ~x | eˣ and log x are mirror images in the line y = x

The modulus |x| is defined in two pieces: x when x ≥ 0 and −x when x < 0. The −x there is **positive**. For x = −5 it is −(−5) = 5.

## Adding and dividing functions

With f(x) = x² and g(x) = 2x + 1: (f + g)(x) = x² + 2x + 1, and (f/g)(x) = x²/(2x + 1) with x ≠ −1/2. The sum lives where **both** functions live. For the quotient you must also throw out the zeros of g. Leaving out “x ≠ −1/2” is a very common way to lose a mark.

Composition f(g(x)) is in the 2026–27 curriculum for class activities only, not for the summative paper; it returns in earnest with the chain rule in Class 12.

## Make your own graph wall

Draw the graphs of x, x², x³, 1/x, |x|, [x], eˣ and log x on eight half-sheets and hang them by your desk. Cover the names. Can you say the name, domain and range of each in ten seconds? When you can, half of Class 12 calculus has become easier.
