## How fast *right now*?

You drive from Barrie to Toronto, 110 km in 1.25 hours. That's 88 km/h on average. But the speedometer said 0 at a red light and 104 on the 400. Average speed needs two moments. The speedometer knows *one*. How can that be?

A ball falls: s = 5t². What's its speed at exactly t = 2?

| From 2 to ... | Distance | Time | Average |
| 3 | 25 m | 1 s | 25 m/s |
| 2.1 | 2.05 m | 0.1 s | 20.5 m/s |
| 2.01 | 0.2005 m | 0.01 s | 20.05 m/s |
| 2.001 | 0.020005 m | 0.001 s | 20.005 m/s |

It's heading for 20. That's the **instantaneous** rate of change: 20 m/s.

## From secant to tangent

On the graph, the average is the slope of a **secant** through two points. Move the second point closer and closer. The secant turns into the **tangent**, which only touches the curve.

!fn 0 4 0 50 1 10 5*x^2 ~25*x-30 ~20*x-20 .,2,20 .,3,45 | y = 5t². The orange secant has slope 25. The blue tangent at t = 2 has slope 20.

Why not simply put both points on the same spot? Because then you'd have {0/0}. So we ask what the number is *heading for*.

## The limit

lim (x → a) f(x) = L means: f(x) gets as close to L as you like, if x is close enough to a. What happens *at* a doesn't matter at all.

::: Just put it in
? lim (x → 3) of x² + 2x
9 + 6
= 15
:::

::: {0/0}: do some work first
? lim (x → 3) of {x² − 9//x − 3}
{(x − 3)(x + 3)//x − 3} = x + 3, as long as x ≠ 3
3 + 3
= 6
:::

The graph is the line y = x + 3 with a tiny hole at 3. The limit is the height of the hole. {0/0} doesn't mean "no answer." It means "keep going": factor, or multiply by the conjugate if there's a root.

::: With a root
? lim (x → 0) of {√(x + 4) − 2//x}
Times √(x + 4) + 2, top and bottom: {x//x(√(x + 4) + 2)}
{1//2 + 2}
= {1/4}
:::

## When there's no limit

- Left and right disagree. A parking lot: $5 up to an hour, then $9. At exactly 1 h there's a jump.
- It shoots off: {1//x − 2} at 2.

So check both sides. If they agree, the limit exists. If it's also equal to f(a), the function is **continuous** there: you can draw it without lifting your pencil.

## First principles

Now do the speedometer trick for *every* point at once. The second point is h away:

**f′(x) = lim (h → 0) of {f(x + h) − f(x)//h}**

::: f(x) = 5x²
? {5(x + h)² − 5x²//h}
{5x² + 10xh + 5h² − 5x²//h} = {10xh + 5h²//h}
10x + 5h, and h goes to 0
= f′(x) = 10x
:::

At x = 2: 20. There's our speed! The h in the denominator *always* has to cancel. If it doesn't, look for an algebra mistake.

## One very special limit

{sin x//x} for x → 0 (in radians!): 0.1 gives 0.99833, 0.01 gives 0.99998. It goes to **1**. That's why {sin 3x//5x} goes to {3/5}. In MCV4U that's an extra, but you'll see it in first-year university.

## Your own speedometer

Let someone film you starting a sprint along a chalk line with a mark each metre. From the video, write down the time at each mark. Calculate the average speeds between neighbouring marks, then your speed at 3 m from smaller and smaller stretches. Where does the method stop working? (When the camera has too few pictures.) Real data has no h → 0.

## For the course

The first strand of MCV4U is called "Rate of Change," and it starts with secants and tangents, not with rules. In a test, "from first principles" means: write the limit, and don't use the power rule. Keep writing "lim" in every line until h has gone to 0. Leaving it out costs marks.
