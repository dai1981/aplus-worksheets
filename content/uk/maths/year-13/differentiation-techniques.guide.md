## A chain of gears

If y turns three times as fast as u, and u twice as fast as x, then y turns six times as fast as x. You multiply:

**{dy//dx} = {dy//du} × {du//dx}**

!flow x ; inside: u ; outside: y | Differentiate the outside, leave the inside alone, times the derivative of the inside.

| y | {dy//dx} |
| (x² + 1)⁵ | 5(x² + 1)⁴ × 2x |
| e^(3x) | e^(3x) × 3 |
| ln(x² + 1) | {1//x² + 1} × 2x |
| sin³x = (sin x)³ | 3 sin²x × cos x |
| sin(x³) | cos(x³) × 3x² |

Look closely at the last two. The brackets are in different places, so the inside is a different one.

## sin x from first principles

You have to be able to do this at A level.

::: The proof
? f(x) = sin x
{sin(x + h) − sin x//h} = {sin x cos h + cos x sin h − sin x//h}
= sin x × {cos h − 1//h} + cos x × {sin h//h}
For small h: sin h ≈ h, and cos h ≈ 1 − {h²//2}.
So the first fraction ≈ −{h/2} → 0. The second one → 1.
= f′(x) = cos x ∎
:::

It only works because {sin h//h} → 1, and that’s true only in **radians**. In degrees there’d be a factor of 0.01745 everywhere. That’s why calculus never uses degrees.

## Turned round

{dy//dx} = 1 ÷ {dx//dy}. With that you get functions that you couldn’t differentiate before.

::: ln x
? y = ln x, so x = e^y
{dx//dy} = e^y = x
= {dy//dx} = {1//x} ∎
:::

::: aˣ
? y = aˣ = e^(x ln a)
The inside is x ln a, and its derivative ln a.
= {dy//dx} = aˣ ln a ∎
:::

## When y isn’t alone: implicit

Some curves can’t be written as "y = …". Then differentiate term by term, and remember: y is itself a function of x. So each y-term gets a {dy//dx} from the chain rule.

- y² → 2y{dy//dx}
- xy → y + x{dy//dx} (product rule!)

::: A tilted ellipse
? x² + xy + y² = 7. What’s the gradient at (1, 2)?
2x + y + x{dy//dx} + 2y{dy//dx} = 0
Put the numbers in now: 2 + 2 + {dy//dx} + 4{dy//dx} = 0
= −{4/5}
:::

If only the gradient at *one* point is wanted, put in the numbers straight away. It saves half of the algebra.

## When there’s a third one: parametric

{dy//dx} = {dy//dt} ÷ {dx//dt}

::: A loop
? x = t², y = t³ − 3t. The curve crosses itself at (3, 0). At which angle?
t = √3 and t = −√3 give the same point.
{dy//dx} = {3t² − 3//2t}: √3 and −√3
A gradient of √3 is 60° up, −√3 is 60° down.
= They cross at 60° (or 120°, on the other side)
:::

## Connected rates

"How fast does the *radius* grow, if I know how fast the *volume* grows?" The recipe: write down what you know, what you want, and the chain that connects them.

::: The balloon
? You blow 100 cm³ of air per second into a balloon. How fast does the radius grow when it’s 5 cm?
V = {4/3}πr³, so {dV//dr} = 4πr² = 100π
{dr//dt} = {dV//dt} ÷ {dV//dr} = {100//100π}
= About 0.32 cm per second
:::

When the radius is 10 cm it’s only a quarter of that. You blow just as hard, but it hardly seems to grow any more.

::: The ladder
? A 5 m ladder leans on a wall. The foot slides away at 0.5 m/s. How fast does the top slide down when the foot is 3 m from the wall?
x² + y² = 25: 2x{dx//dt} + 2y{dy//dt} = 0
x = 3, y = 4: 3 × 0.5 + 4{dy//dt} = 0
= 0.375 m/s downwards
:::

And when it’s nearly at the bottom, y is tiny, and the formula says the top falls faster and faster, without any limit. Nature doesn’t do that. The ladder comes away from the wall first. **Every model has an end.**

## Which way does it bend?

- y″ > 0: **convex**, like a bowl
- y″ < 0: **concave**, like a hill
- y″ changes sign: a **point of inflexion**

y″ = 0 on its own isn’t enough. For y = x⁴ it’s 0 at x = 0, but the bowl stays a bowl.

::: Find it
? y = x³ − 6x² + 5x
y″ = 6x − 12: negative before 2, positive after
= At (2, −6)
:::

A racing driver at Silverstone knows this with her hands. Going from Maggotts into Becketts she steers left, right, left, right. In the moment when she goes from left to right, the wheel is dead straight. On the map, that’s a point of inflexion. If you sit on a bike and ride an S, you go through one as well, whether you like it or not.
