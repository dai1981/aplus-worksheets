## Dividing, as in Year 6

Divide 17 by 5: you get 3, remainder 2. In other words: 17 = 5 × 3 + 2. With polynomials it’s exactly the same.

f(x) = (x − a) × q(x) + R

Now put in x = **a**. The bracket becomes 0, and everything with it. What’s left is f(a) = R.

**That’s the whole proof.** So the remainder is f(a). And if f(a) = 0, nothing remains: (x − a) is a **factor**.

::: Without dividing
? What’s the remainder when x³ − 2x² + 5 is divided by (x + 1)? By (2x − 1)?
x = −1: −1 − 2 + 5 = 2
x = {1/2}: {1/8} − {2/4} + 5 = 4{5/8}
= 2 and 4{5/8}
:::

Which number do you put in? The one that makes the bracket 0. With (2x − 1) that’s {1/2}. With (x + 1) it’s **−1**, not 1.

## Find the first factor

::: Trying, but cleverly
? Factorise f(x) = x³ − 4x² − 7x + 10.
A whole-number root must divide 10: ±1, ±2, ±5, ±10.
f(1) = 1 − 4 − 7 + 10 = 0. Lucky!
= (x − 1) is a factor
:::

Why must it divide 10? If (x − a)(x − b)(x − c) is multiplied out, the last number is −abc. So don’t try 3 or 4. They can’t be right.

## Then divide

You can do long division. Or you can fill in what’s missing, that is often faster.

::: Fill the gap
? x³ − 4x² − 7x + 10 = (x − 1)(x² + ?x − 10)
The first and the last number are clear: x × x² and (−1) × (−10).
x²: ? − 1 = −4, so ? = −3
Check with x: −10 + 3 = −7 ✓
(x − 1)(x² − 3x − 10)
= (x − 1)(x − 5)(x + 2)
:::

As a table it looks like this. Each cell is a multiplication, and the diagonals add up.

| | x² | −3x | −10 |
| x | x³ | −3x² | −10x |
| −1 | −x² | 3x | 10 |

"Factorise **fully**" means: go on with the quadratic. Try the discriminant. If it’s negative, you’re finished, and you say so.

If a power is missing, like in x³ − 7x + 6, write **0x²**. Otherwise the columns slip in a long division.

## Finding letters

::: One unknown
? (x − 2) is a factor of x³ + kx² − 4x + 12. Find k.
f(2) = 8 + 4k − 8 + 12 = 0
= k = −3
:::

::: Two unknowns
? f(x) = 2x³ + ax² + bx − 6 has the factor (x − 1), and dividing by (x + 1) leaves −12. Find a and b.
f(1) = 0: a + b = 4
f(−1) = −12: −2 + a − b − 6 = −12, so a − b = −4
= a = 0 and b = 4
:::

Each piece of information gives you one equation. Two unknowns, two pieces.

## From factors to a sketch

(x − 1)(x − 5)(x + 2): three roots, −2, 1 and 5. At x = 0 it’s 10. The x³ is positive.

!fn -4 7 -40 40 1 10 x^3-4*x^2-7*x+10 | You can draw it in ten seconds, if you’ve factorised first.

::: An inequality of the third degree
? For which x is (x − 1)(x − 5)(x + 2) > 0?
Read off where the curve is above the axis.
= −2 < x < 1 or x > 5
:::

::: Dressed up
? Solve e³ˣ − 4e²ˣ − 7eˣ + 10 = 0.
Let y = eˣ. Then y = 1, 5 or −2.
eˣ = −2 is impossible.
= x = 0 or x = ln 5
:::

Examiners love this step. In part (a) you factorise a harmless cubic. In part (b) the same numbers come back in a costume. Use part (a)!

## Special patterns

- x³ − a³ = (x − a)(x² + ax + a²)
- x³ + a³ = (x + a)(x² − ax + a²)

You don’t need to learn them. The factor theorem gives them to you: a³ − a³ = 0.

::: Primes?
? Is n³ + 1 ever a prime, if n is an integer larger than 1?
(n + 1)(n² − n + 1): two factors, both larger than 1
= Never
:::

## How many roots can there be?

Each root gives a factor, and each factor costs one power of x. So a polynomial of degree 3 has **at most three** roots, one of degree 100 at most a hundred. And a cubic has at least *one*, because it goes from below to above.

In a shop you use polynomials without knowing it. The QR code on a ticket has some extra squares. They’re the remainder of a division of polynomials! If your ticket is dirty or torn, the scanner notices that the remainder isn’t right, and it can even work out what’s missing. Up to 30% of a QR code can be destroyed. Try it: put your thumb on a corner of the pattern (not on the three large squares), and scan it.
