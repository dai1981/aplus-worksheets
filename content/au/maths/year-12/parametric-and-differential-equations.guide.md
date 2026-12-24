## You've seen this curve on TV

x = sin t, y = cos 3t. Let t run from 0 to 2π and plot the points. Do you recognise it?

!fn -1.5 1.5 -1.5 1.5 1 1 c:sin(t);cos(3*t)@0:2*pi | x swings once while y swings three times.

It's the shape of the ABC's logo! In the 1960s engineers used curves like this to test their equipment: one signal moved the dot sideways, and the other one up and down. A designer saw it on the screen and drew the logo.

That's the idea of **parametric equations**: instead of one equation for x and y, both have their own, and t tells you *when* the dot is where.

## Getting rid of t

::: With algebra
? x = 2t − 3, y = 2t^2. Find the Cartesian equation.
t = {x + 3//2}
y = 2 × {(x + 3)^2//4}
= y = {1/2}(x + 3)^2, a parabola with its vertex at (−3, 0)
:::

With sin and cos you don't solve for t. Use sin^2 t + cos^2 t = 1 instead.

::: With an identity
? x = 3 + 2 cos t, y = 1 + 2 sin t
cos t = {x − 3//2}, sin t = {y − 1//2}
= (x − 3)^2 + (y − 1)^2 = 4, a circle round (3, 1) with radius 2
:::

What gets lost? The direction and the speed. x = cos 2t, y = sin 2t is the same circle as x = cos t, y = sin t, but twice as fast. And sometimes only *part* of the curve is used: for x = t^2, y = t^4 we get y = x^2, but only for x ≥ 0.

**Gradient:** {dy//dx} = {dy//dt} ÷ {dx//dt}. Where {dx//dt} = 0 (and {dy//dt} isn't), the tangent's vertical.

## Equations about change

Often you don't know a quantity, but you do know *how it changes*. An equation with a derivative in it is a **differential equation**. Its solution isn't a number but a function.

Learn to translate:

| In words | As an equation |
| y grows at a constant rate | {dy//dt} = k |
| the rate is proportional to y | {dy//dt} = ky |
| … to the difference from 22 | {dT//dt} = −k(T − 22) |
| … to the root of the depth | {dh//dt} = −k√h |

## See the solutions before you solve

{dy//dx} = −{x//y} tells you the gradient at every point. So draw a tiny line at each one. That's called a **slope field**.

!draw 300 300 ; - 10,150 290,150 #999999 1 ; - 150,290 150,10 #999999 1 ; - 30,286 14,270 G 2 ; - 29,255 15,237 G 2 ; - 27,224 17,204 G 2 ; - 25,193 19,171 G 2 ; - 22,161 22,139 G 2 ; - 19,129 25,107 G 2 ; - 17,96 27,76 G 2 ; - 15,63 29,45 G 2 ; - 14,30 30,14 G 2 ; - 63,285 45,271 G 2 ; - 62,254 46,238 G 2 ; - 60,223 48,205 G 2 ; - 57,192 51,172 G 2 ; - 54,161 54,139 G 2 ; - 51,128 57,108 G 2 ; - 48,95 60,77 G 2 ; - 46,62 62,46 G 2 ; - 45,29 63,15 G 2 ; - 96,283 76,273 G 2 ; - 95,252 77,240 G 2 ; - 94,222 78,206 G 2 ; - 91,192 81,172 G 2 ; - 86,161 86,139 G 2 ; - 81,128 91,108 G 2 ; - 78,94 94,78 G 2 ; - 77,60 95,48 G 2 ; - 76,27 96,17 G 2 ; - 129,281 107,275 G 2 ; - 128,249 108,243 G 2 ; - 128,219 108,209 G 2 ; - 126,190 110,174 G 2 ; - 118,161 118,139 G 2 ; - 110,126 126,110 G 2 ; - 108,91 128,81 G 2 ; - 108,57 128,51 G 2 ; - 107,25 129,19 G 2 ; - 161,278 139,278 G 2 ; - 161,246 139,246 G 2 ; - 161,214 139,214 G 2 ; - 161,182 139,182 G 2 ; - 139,118 161,118 G 2 ; - 139,86 161,86 G 2 ; - 139,54 161,54 G 2 ; - 139,22 161,22 G 2 ; - 193,275 171,281 G 2 ; - 192,243 172,249 G 2 ; - 192,209 172,219 G 2 ; - 190,174 174,190 G 2 ; - 182,139 182,161 G 2 ; - 174,110 190,126 G 2 ; - 172,81 192,91 G 2 ; - 172,51 192,57 G 2 ; - 171,19 193,25 G 2 ; - 224,273 204,283 G 2 ; - 223,240 205,252 G 2 ; - 222,206 206,222 G 2 ; - 219,172 209,192 G 2 ; - 214,139 214,161 G 2 ; - 209,108 219,128 G 2 ; - 206,78 222,94 G 2 ; - 205,48 223,60 G 2 ; - 204,17 224,27 G 2 ; - 255,271 237,285 G 2 ; - 254,238 238,254 G 2 ; - 252,205 240,223 G 2 ; - 249,172 243,192 G 2 ; - 246,139 246,161 G 2 ; - 243,108 249,128 G 2 ; - 240,77 252,95 G 2 ; - 238,46 254,62 G 2 ; - 237,15 255,29 G 2 ; - 286,270 270,286 G 2 ; - 285,237 271,255 G 2 ; - 283,204 273,224 G 2 ; - 281,171 275,193 G 2 ; - 278,139 278,161 G 2 ; - 275,107 281,129 G 2 ; - 273,76 283,96 G 2 ; - 271,45 285,63 G 2 ; - 270,14 286,30 G 2 ; o 150 150 96 none+O | At each point a little line shows the gradient −x/y. Follow them and you get circles.

The circle in orange is *one* solution. Another starting point gives another circle. That's why there's always a constant in the answer, and why you need a starting value.

If the lines in a row (same y) are all parallel, the equation doesn't have an x in it. If they're parallel in each column, there's no y. With this you can match pictures and equations quickly.

## Separate the variables

::: Prove the circles
? Solve {dy//dx} = −{x//y} if y = 4 when x = 3.
y dy = −x dx
{y^2//2} = −{x^2//2} + c
9 and 16: {16//2} = −{9//2} + c, so c = {25//2}
= x^2 + y^2 = 25
:::

Four steps, always: **separate** (all y left, all x right), **integrate** both sides, **+ c** at once (one's enough), then the **starting value**. If you add the c only at the end, it's wrong.

::: The most important one
? Solve {dy//dt} = ky.
∫ {1//y} dy = ∫ k dt
ln|y| = kt + c
y = ±e^c × e^(kt)
= y = Ae^(kt), where A is the value at the beginning
:::

So "the rate is proportional to the amount" always means exponential. Not because somebody decided so, but because of this proof.

## When can I drink my tea?

A cup of tea is at 90 °C, and the room at 22 °C. After 5 minutes it's 76 °C. You like it at 55 °C. How long do you have to wait?

::: Newton's law of cooling
? {dT//dt} = −k(T − 22)
∫ {1//T − 22} dT = −∫ k dt
T − 22 = Ae^(−kt), with A = 90 − 22 = 68
After 5 min: 54 = 68e^(−5k)
k = ln({68/54}) ÷ 5, about 0.0461
33 = 68e^(−0.0461t)
t = ln({68/33}) ÷ 0.0461
= about 15.7 minutes after you made it
:::

It's not the temperature that shrinks exponentially but the *difference* from the room. That's why the tea never gets colder than 22 °C. 

Something to think about: should you put cold milk in straight away or just before you drink? Hot tea loses heat faster. If you add the milk at the *beginning*, it's cooler, so it loses less on the way. If you want it as hot as possible later on: milk first. You can test it with two cups and a thermometer.

## When there's no solution to write down

Many equations can't be solved with a formula. Then go in small steps along the slope: **new y = old y + h × gradient** (Euler's method).

::: Two steps
? {dy//dx} = x + y, y = 1 at x = 0. Estimate y at x = 0.2 with h = 0.1.
At (0, 1) the gradient's 1: y = 1 + 0.1 = 1.1
At (0.1, 1.1) it's 1.2: y = 1.1 + 0.12
= about 1.22 (the exact value is 1.2428…)
:::

The curve bends upwards, so we've been a bit too low. Smaller steps are better. Weather forecasts work on this principle, with millions of numbers.

## Typical mistakes

- Dividing by a *sum*: {dy//dx} = x + y can't be separated. Only products can.
- e^(kt + c) isn't e^(kt) + c. It's e^c × e^(kt).
- Answering with ln y = … when y = … was asked for.

## For parents and carers

Do the tea experiment! A kitchen thermometer, a reading every 2 minutes for half an hour, and a graph. Your child can work out k from the first two values and predict the rest. How close will it get?
