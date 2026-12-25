## The best box

Take a square sheet of card, 30 cm by 30 cm. Cut a square with side x out of each corner and fold up the sides. You have an open box. With tiny corners it is wide and flat. With big corners it is tall and thin. Somewhere in between is the box that holds the most.

!draw 380 200 ; r 30 20 160 160 L+G 0 ; r 30 20 32 32 W+O 0 ; r 158 20 32 32 W+O 0 ; r 30 148 32 32 W+O 0 ; r 158 148 32 32 W+O 0 ; t 46 42 "x" 14 O ; t 110 104 "30 − 2x" 14 ; > 205,100 255,100 O ; p H+G 270,80 350,80 350,130 270,130 ; t 310 110 "box" 14 ; t 364 110 "x" 14 O | Cut the corners, fold the sides

The volume is V = x(30 − 2x)^2. You could try a hundred values. Or you could ask: **where is the graph of V flat?** At the very top of a hill the slope is zero. Differentiation finds slopes.

## Where the rule comes from

The slope between two points is rise over run. Bring the second point closer and closer to the first, and the line through them turns into the tangent.

::: From first principles
? Differentiate f(x) = 3x^2 − x from first principles.
f(x + h) = 3(x + h)^2 − (x + h) = 3x^2 + 6xh + 3h^2 − x − h
Take away f(x): 6xh + 3h^2 − h
Divide by h: 6x + 3h − 1
Now let h go to 0.
= f′(x) = 6x − 1
:::

You must divide by h **before** you let it go to 0. Otherwise you have nought over nought. At Higher Level first principles can be asked for with linear and quadratic functions, so keep the four lines in this order and write “lim” until the h has gone.

Do the same with x^n and you find the rule: bring the power down in front and take one off it.

| f(x) | f′(x) |
| 7 | 0 |
| 5x | 5 |
| x^3 | 3x^2 |
| {1/x} = x^(−1) | −x^(−2) |
| √x = x^(1/2) | {1/2}x^(−1/2) |

Write roots and fractions as powers first. The rule does not work on {1/x} as it stands.

## Back to the box

::: Maximum volume
? Find x so that V = x(30 − 2x)^2 is as large as possible.
V = 4x^3 − 120x^2 + 900x
V′ = 12x^2 − 240x + 900 = 12(x − 5)(x − 15)
V′ = 0 at x = 5 or x = 15. But at 15 there is no card left.
V″ = 24x − 240, which is −120 at x = 5, so it is a maximum.
= x = 5 cm, and the box holds 5 × 20 × 20 = 2,000 cm³
:::

Three parts belong to a full answer: the equation V′ = 0, a reason why it is a maximum, and the answer to the question that was asked. Did they want x, or the volume?

## What the signs tell you

| | Meaning |
| f′ > 0 | the curve is going up |
| f′ < 0 | the curve is going down |
| f′ = 0 | flat: a maximum, a minimum or a point of inflection |
| f″ < 0 at a flat point | maximum, curve like ∩ |
| f″ > 0 at a flat point | minimum, curve like ∪ |

Putting the x-value into the wrong one of the three functions is a common slip. **f gives the height, f′ gives the slope, f″ gives the bend.**

::: Tangent to a curve
? Find the tangent to y = x^3 − 2x at the point where x = 2.
Height: 8 − 4 = 4. Point (2, 4)
Slope: 3x^2 − 2 = 10
y − 4 = 10(x − 2)
= y = 10x − 16
:::

## Rates of change

A round pool of spilled oil grows. Its radius increases by 0.3 m a minute. How fast does the area grow when the radius is 5 m?

A = πr^2, so {dA//dr} = 2πr. For the rate in time, multiply: {dA//dt} = {dA//dr} × {dr//dt} = 2π × 5 × 0.3, about 9.4 m² a minute.

It looks as if dr cancels, and that is exactly how to remember the chain rule. The units help too: square metres per metre, times metres per minute.

## Check yourself

1. Differentiate 4x^3 − 9x + 2.
2. The height of a ball is h = 14t − 5t^2 metres. When is it highest?
3. Explain why the derivative of a constant is 0, without using the rule.

*Answers: 1. 12x^2 − 9. 2. 14 − 10t is 0, so after 1.4 s. 3. Its graph is a horizontal line, and that has slope 0.*
