## How fast, exactly now?

A car covers s = t^2 metres in t seconds. Between t = 3 and t = 4 it averages {16 − 9//1} = 7 m/s. Between 3 and 3.1: 6.1. Between 3 and 3.01: 6.01. Clearly it is heading for 6. Differentiation is the art of taking this last step **without** guessing.

::: From first principles
? Differentiate f(x) = x^2.
{f(x + h) − f(x)//h} = {x^2 + 2xh + h^2 − x^2//h} = 2x + h
Now let h go to 0.
= f′(x) = 2x
:::

You may cancel h because it is not yet 0. In the limit the secant becomes the tangent. For x^n the binomial expansion gives x^n + nx^(n − 1)h + (terms with h^2 and more); divide by h, let h go to 0, and nx^(n − 1) is all that survives. That is the proof of the power rule for positive integers n.

## Rewrite before you differentiate

{3//x^2} = 3x^(−2), √x = x^(1/2), {x^2 + 1//x} = x + x^(−1). Then multiply by the index and reduce it by 1.

::: Practice
? y = 4√x − {6//x}
y = 4x^(1/2) − 6x^(−1)
= {dy//dx} = {2//√x} + {6//x^2}
:::

## Tangent and normal

::: At a point
? Find the tangent and the normal to y = x^3 − 4x + 1 at x = 2.
y = 1. {dy//dx} = 3x^2 − 4 = 8
Tangent: y − 1 = 8(x − 2)
Normal: gradient −{1/8}
= y = 8x − 15 and y = −{1/8}x + {5/4}
:::

Trap: the normal at a stationary point is vertical, x = a. −{1/0} does not exist.

## Stationary points

{dy//dx} = 0 finds candidates. Then you must decide the **nature**.

- Second derivative: positive means minimum (the gradient is growing), negative means maximum.
- If it is 0, or horrible to find: the first derivative test. Make a table with values just left and just right.

::: Nature
? Find and classify the stationary points of y = x^3 − 6x^2 + 9x + 2.
3x^2 − 12x + 9 = 3(x − 1)(x − 3) = 0
6x − 12: at 1 it is −6, at 3 it is 6
= maximum (1, 6), minimum (3, 2)
:::

"{d²y//dx²} = 0, so it is a point of inflexion" is wrong! For y = x^4 it is 0 at x = 0, but there is a minimum. Only the first derivative test decides.

## Read f′ from f

| Graph of f | Graph of f′ |
| increasing | above the x-axis |
| stationary point | zero |
| concave upwards | f′ increasing |
| oblique asymptote y = mx + c | horizontal asymptote y = m |
| vertical asymptote x = a | vertical asymptote x = a |

Every year there is a sketch question of this type. The GC is of no use, because no formula is given.

## Optimisation

1. Name the quantity to be maximised.
2. Use the condition to remove one variable.
3. Differentiate, set to 0, solve.
4. **Prove** that it is a maximum or minimum.
5. Answer the question that was asked.

::: The can
? A closed drinks can holds 330 cm³. Which radius needs the least metal?
πr^2h = 330, h = {330//πr^2}
A = 2πr^2 + 2πrh = 2πr^2 + {660//r}
{dA//dr} = 4πr − {660//r^2} = 0, r^3 = {165//π}
{d²A//dr²} = 4π + {1320//r^3} > 0, so minimum
= r = 3.74 cm (3 s.f.), h = 2r
:::

A real can is slimmer. Can you think of reasons? Your hand, thicker lids, and the vending machine.

## Rates of change

Chain rule with time: {dV//dt} = {dV//dr} × {dr//dt}.

::: Balloon
? A ball-shaped balloon gets 50 cm³ of air per second. How fast is the radius growing when r = 10 cm?
V = {4/3}πr^3, {dV//dr} = 4πr^2 = 400π
{dr//dt} = {50//400π}
= 0.0398 cm/s (3 s.f.)
:::

Put in r = 10 only **after** differentiating.

## Common mistakes

1. {d//dx}(π^2) = 2π. It is a constant: 0.
2. Nature not proved
3. Values from the end of the domain not looked at

## Check yourself

1. Differentiate {x^3 − 2//x^2}.
2. Where is y = x^3 − 12x decreasing?
3. Differentiate {1//x} from first principles.
4. The sides of a square grow at 0.2 cm/s. How fast does the area grow at 5 cm?

*(1: 1 + {4//x^3}. 2: −2 < x < 2. 3: {−h//hx(x + h)} becomes −{1//x^2}. 4: 2 cm²/s)*
