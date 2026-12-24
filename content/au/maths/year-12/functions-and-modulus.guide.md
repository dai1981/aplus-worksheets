## Which voucher first?

You have two vouchers for the same shop: "$10 off" and "20% off". You're allowed to use both on a $90 jacket. In which order?

- First $10, then 20%: (90 − 10) × 0.8 = $64
- First 20%, then $10: 90 × 0.8 − 10 = $62

The order matters! With t(x) = x − 10 and p(x) = 0.8x, the first is p(t(x)) and the second is t(p(x)). It's always a difference of $2, whatever the price: 0.8(x − 10) = 0.8x − 8, but the other's 0.8x − 10.

## Composite functions: start inside

In f(g(x)), also written fg(x) or f ∘ g, **g is next to the x, so it goes first**. It feels backwards, because we read from left to right.

::: Number and formula
? f(x) = x^2 − 3 and g(x) = 3x − 5. Find f(g(2)) and a formula for f(g(x)).
g(2) = 1, and f(1) = −2
f(3x − 5) = (3x − 5)^2 − 3
9x^2 − 30x + 25 − 3
= −2 and 9x^2 − 30x + 22
:::

Check with the number: 9 × 4 − 60 + 22 = −2. Right. A check like that costs five seconds.

**Does it work at all?** Everything that comes out of g has to be allowed in f. If f(x) = √x and g(x) = x − 4, then f(g(x)) only exists for x ≥ 4. Rule: the *range* of the inner one has to fit into the *domain* of the outer one.

## Undoing

An inverse function sends you back: if f(3) = 10, then f^(−1)(10) = 3. To find it, swap x and y and rearrange.

The little −1 isn't an exponent here. f^(−1)(x) is **not** {1//f(x)}. For f(x) = 2x they are {x//2} and {1//2x}.

In the morning you put on your socks, then your shoes. In the evening it's the shoes *first*. Inverses of composites work like that too:

::: Socks and shoes
? Show that the inverse of f(g(x)) is g^(−1)(f^(−1)(x)).
Let y = f(g(x)).
f^(−1)(y) = g(x)
g^(−1)(f^(−1)(y)) = x
= Undo f first, then g. As with the shoes.
:::

## Not every function can be undone

If I tell you that the square of my number is 9, you don't know whether it's 3 or −3. Two inputs, one output: no way back. Only a **one-to-one** function has an inverse. Test on the graph: every *horizontal* line may hit it once at most.

You can help it, though: use only one half of the parabola.

::: Cut it in half
? f(x) = (x − 1)^2 + 2 for x ≥ 1. Find f^(−1) and its domain.
x = (y − 1)^2 + 2
(y − 1)^2 = x − 2
y = 1 + √(x − 2), with plus because y ≥ 1
= f^(−1)(x) = 1 + √(x − 2) for x ≥ 2
:::

!fn 0 7 0 7 1 1 (x-1)^2+2@1:3.2 1+sqrt(x-2)@2:7 ~x .A,1,2 .B,2,1 | f, its inverse, and the mirror y = x. Domain and range change places.

If f and its inverse meet, look for the points on y = x. Then you can solve f(x) = x, which is usually easier.

## The modulus

The modulus |x| is the size without the sign. |a − b| is the **distance** between a and b. If you see |x − 3| < 2 as "closer to 3 than 2 units", you'll have the answer in your head: 1 < x < 5.

::: Two cases
? Solve |2x + 5| = 4 and |2x + 5| > 4.
2x + 5 = 4 gives x = −{1/2}
2x + 5 = −4 gives x = −{9/2}
"Greater" means outside, further away.
= x = −{1/2} or −{9/2}; then x < −{9/2} or x > −{1/2}
:::

"Less than" gives *one* piece in the middle. "Greater than" gives *two* pieces outside.

## Where should they meet?

Three friends live on the same long, straight road, at km 1, km 5 and km 6. Where should they meet so that together they travel as little as possible? The total is

D(x) = |x − 1| + |x − 5| + |x − 6|

!fn 0 8 0 14 1 2 abs(x-1)+abs(x-5)+abs(x-6) .M,5,5 | The total distance is smallest at the friend in the middle.

Most people guess 4, the mean. But D(4) = 3 + 1 + 2 = 6 and D(5) = 4 + 0 + 1 = 5. The **median** wins, always. Why? If you move from the middle friend to the left, one person gets closer and two get further away. The graph consists of straight pieces with corners at the houses, so the lowest point has to be at a house.

## Drawing {1//f(x)}

In Specialist you should be able to sketch the reciprocal of a graph without a calculator. Take f(x) = x^2 − 4.

| Where f … | … there {1//f} |
| is 0 | has a vertical asymptote |
| is huge | is nearly 0 |
| is 1 or −1 | is the same point |
| is positive / negative | has the same sign |
| has a minimum (0, −4) | has a maximum (0, −{1/4}) |

!fn -5 5 -5 5 1 1 1/(x^2-4)@-5:-2.05 1/(x^2-4)@-1.95:1.95 1/(x^2-4)@2.05:5 ~x^2-4 x=2 x=-2 | Dashed: y = x² − 4 and the two asymptotes. The other curve is its reciprocal.

For any fraction, first ask: where's the bottom 0? What happens for very large x? Where does it cross the axes? With these three answers you've nearly finished the sketch.

## Three traps

- fg(x) isn't f(x) × g(x).
- |x + y| isn't always |x| + |y|. Try 3 and −5.
- √(x^2) is |x|, and not simply x. For x = −4 it's 4.

## For parents and carers

Look for functions that you can and can't undo: from a licence plate to a car, yes. From a birthday to a person, no. From a mark in per cent to a grade letter? You can't get back. It's a good game for the car, and it's exactly the idea of "one-to-one".
