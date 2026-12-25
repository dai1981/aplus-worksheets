## An equation whose solution is a story

"Number of cells: N = 500e^(0.2t)" is a function. "The cells multiply at a rate proportional to their number" is a **differential equation**: {dN//dt} = kN. The second sentence is what a scientist can really observe. The first one is what you want to have in the end. This chapter leads from one to the other.

## Separate the variables

If {dy//dx} = f(x)g(y), then bring all y to one side and all x to the other, and integrate.

::: Step by step
? Solve {dy//dx} = xy^2, with y = {1/2} when x = 0.
∫ y^(−2) dy = ∫ x dx
−{1//y} = {x^2//2} + c
x = 0, y = {1/2}: −2 = c
{1//y} = 2 − {x^2//2}
= y = {2//4 − x^2}
:::

**Write c immediately** after integrating. If you add it at the end, the result is wrong: {1//y} + c is not the same as y + c.

::: The case ln
? Find the general solution of {dN//dt} = −0.1N.
∫ {1//N} dN = ∫ −0.1 dt
ln |N| = −0.1t + c
N = ±e^c × e^(−0.1t)
= N = Ae^(−0.1t)
:::

The A takes in ±e^c. Show this step. In a sketch of the family of curves draw at least one for A > 0, one for A < 0 and the line for A = 0.

## Set up the equation

::: Tank
? A tank gets 30 ℓ of water per minute. It loses water at a rate proportional to the volume V. At V = 200 ℓ the volume does not change. Set up the equation, and solve it for V = 0 at t = 0.
{dV//dt} = 30 − kV. At 200: 0 = 30 − 200k, k = 0.15
∫ {1//30 − 0.15V} dV = ∫ dt
−{1//0.15} ln |30 − 0.15V| = t + c
30 − 0.15V = Ae^(−0.15t), and A = 30
= V = 200(1 − e^(−0.15t))
:::

Rate = **in − out**. What happens after a long time? The e-term goes to 0, V approaches 200. The question "comment on the long-term behaviour" wants exactly this sentence, **in context**: "The volume approaches 200 litres but never exceeds it."

::: Kopi
? Kopi at 90 °C cools in a room of 30 °C. After 5 min it has 70 °C. When does it have 50 °C? (Newton: the rate is proportional to the temperature difference.)
{dT//dt} = −k(T − 30), T = 30 + 60e^(−kt)
40 = 60e^(−5k), k = {ln 1.5//5} = 0.0811
20 = 60e^(−kt), t = {ln 3//k}
= 13.5 min (3 s.f.)
:::

## Logistic growth

Nothing grows for ever. {dP//dt} = kP(1 − {P//M}) grows quickly at first, and slows down as P comes near M. To solve it you need partial fractions. The curve is S-shaped, and the growth is fastest at P = {M//2}.

## With a given substitution

::: Make it separable
? Solve {dy//dx} = (x + y)^2 with u = x + y.
{du//dx} = 1 + {dy//dx}, so {du//dx} − 1 = u^2
∫ {1//1 + u^2} du = ∫ dx
tan⁻¹ u = x + c
= y = tan(x + c) − x
:::

Differentiate the substitution first. Everything else follows.

## Second kind: {d²y//dx²} = f(x)

Integrate twice, and get two constants: y = … + Cx + D. A falling object: {d²s//dt²} = 10 gives s = 5t^2 + Ct + D. C is the speed at the beginning, D the position.

## Parametric equations

The unit also contains curves with a parameter. Three tools:

- To a Cartesian equation: eliminate t. For x = 3 cos t, y = 2 sin t use sin^2 t + cos^2 t = 1.
- Gradient: {dy//dt} ÷ {dx//dt}
- Range: x = t^2 never gives negative values. State it: y^2 = 4x, x ≥ 0.

::: Eliminate
? x = 1 + {1//t}, y = 2 − t, t not 0
t = {1//x − 1}
= y = 2 − {1//x − 1}, x not 1
:::

## Is the model any good?

At the end there is often: "State one assumption" or "Why is the model not suitable?" Think of reality. For the kopi: the room temperature stays constant. For the bacteria: unlimited food. For the tank: well mixed, constant inflow.

## Common mistakes

1. c forgotten or added too late
2. ln(30 − 0.15V) without the factor −{1//0.15}
3. Decreasing quantities without the minus sign

## Check yourself

1. Solve {dy//dx} = {x//y}, y = 3 when x = 0, y > 0.
2. A radioactive substance loses half in 8 days. After how many days is 10% left?
3. {dy//dx} = 2y + 6. Find the general solution.
4. Which curve is x = t + 1, y = t^2 − 1?

*(1: y = √(x^2 + 9). 2: 26.6 days. 3: y = Ae^(2x) − 3. 4: the parabola y = (x − 1)^2 − 1)*
