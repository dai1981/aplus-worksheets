## The gradient of a single point

For a gradient you need two points. A curve has a different gradient at each *one*. That looks impossible. The trick: take two points, and let them move together.

::: From first principles
? Find the gradient of y = x² at the point x = 3.
A second point: x = 3 + h, y = 9 + 6h + h²
Gradient: {6h + h²//h} = 6 + h
Now let h get smaller and smaller.
= 6
:::

h is never 0: you couldn’t divide by it. But you can see *where it’s going*. This is called a **limit**, and it’s written lim.

!fn -1 5 -4 16 1 2 x^2 ~9*x-18 ~6*x-9 .P,3,9 | The chord through x = 3 and x = 6 is too steep. The tangent at P has the gradient 6.

::: The proof for x³
? Differentiate f(x) = x³ from first principles.
f(x + h) = x³ + 3x²h + 3xh² + h³
{f(x + h) − f(x)//h} = 3x² + 3xh + h²
As h → 0, the last two terms vanish.
= f′(x) = 3x²
:::

That’s a standard exam question. For full marks you need the words "as h → 0". And with the binomial theorem you see why it works for every power: only *one* term, nxⁿ⁻¹h, survives.

## Prepare, then differentiate

The rule needs powers of x, added together. So first tidy up.

| You see | Write |
| √x | x^(1/2) |
| {5//x²} | 5x⁻² |
| (x + 2)(x − 3) | x² − x − 6 |
| {x³ + 4//x} | x² + 4x⁻¹ |

::: Roots and fractions
? y = 6√x + {8//x}. Find {dy//dx}.
y = 6x^(1/2) + 8x⁻¹
{dy//dx} = 3x^(−1/2) − 8x⁻²
= {3//√x} − {8//x²}
:::

−1 − 1 = −2, and not 0! Reducing a negative power makes it *more* negative.

## Tangent and normal

::: Both
? y = x² − 5x + 7 at x = 4
y = 3. {dy//dx} = 2x − 5 = 3
Tangent: y − 3 = 3(x − 4)
Normal: y − 3 = −{1/3}(x − 4)
= y = 3x − 9 and x + 3y = 13
:::

The point comes from the *curve*, the gradient from the *derivative*. If you put x into the wrong one, everything after it is wrong.

## Stationary points

{dy//dx} = 0: for a moment the curve is flat.

::: Find and decide
? y = x³ − 6x² + 9x + 2
{dy//dx} = 3x² − 12x + 9 = 3(x − 1)(x − 3) = 0
x = 1: y = 6. x = 3: y = 2.
{d²y//dx²} = 6x − 12: at 1 it’s −6, at 3 it’s +6
= Maximum (1, 6), minimum (3, 2)
:::

Negative means maximum? It’s like a sad mouth: it bends down. And if the second derivative is **0**, you don’t know *anything*. Look at the gradient left and right of the point. y = x⁴ has a minimum at 0, and y = x³ neither.

**Increasing** means {dy//dx} > 0. So the function above increases for x < 1 and for x > 3.

## Best possible

::: The cheapest tin
? A tin holds 500 cm³. Which radius needs the least metal?
h = {500//πr²}
A = 2πr² + 2πrh = 2πr² + 1,000r⁻¹
{dA//dr} = 4πr − 1,000r⁻² = 0
r³ = {1,000//4π} = {250//π}, about 79.6
= About 4.3 cm (and h is about 8.6 cm)
:::

So the best tin is exactly as high as it’s wide. Go to the kitchen: most tins aren’t! Cutting out circles leaves waste, and a tall tin looks as if there were more in it.

The steps are always the same: a formula with *one* letter, differentiate, = 0, check that it’s a minimum, and answer in words.

## A function tells its own story

s metres after t seconds. {ds//dt} is the velocity, and {d²s//dt²} is the acceleration. If prices rise, but more slowly than last year, then the first derivative is positive and the second is negative. In 1972 President Nixon announced that the *rate of increase of inflation* was decreasing. A mathematician remarked that it was the first time a president had used a *third* derivative to win an election.

## The quarrel

Newton had these ideas in about 1666, but hardly told anybody. Leibniz found them on his own, and published them in 1684. The British said he’d stolen them. The Royal Society set up a committee, which decided against Leibniz. Later it came out who’d written its report: Newton himself. The notation {dy//dx} is from Leibniz. For a hundred years the British stubbornly kept Newton’s dots instead, and fell far behind the rest of Europe.
