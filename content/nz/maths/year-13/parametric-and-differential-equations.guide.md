## A point on a bicycle wheel

Stick a light on the tyre of a bike and ride past in the dark. What does it draw? Not a circle, and not a wave either. It's a row of arches with sharp points at the bottom: the **cycloid**.

x = t − sin t, y = 1 − cos t.

!draw 360 120 ; - 10,96 350,96 #2b2b2b 2 ; - 15.0,96.0 15.1,95.3 15.5,93.3 16.6,90.1 18.6,86.0 21.9,81.2 26.4,76.0 32.3,70.8 39.6,66.0 48.0,61.9 57.4,58.7 67.4,56.7 77.8,56.0 88.2,56.7 98.3,58.7 107.7,61.9 116.1,66.0 123.3,70.8 129.2,76.0 133.8,81.2 137.0,86.0 139.1,90.1 140.2,93.3 140.6,95.3 140.7,96.0 #b33a3a 3 ; - 140.7,96.0 140.7,95.3 141.1,93.3 142.2,90.1 144.3,86.0 147.5,81.2 152.1,76.0 158.0,70.8 165.2,66.0 173.6,61.9 183.0,58.7 193.1,56.7 203.5,56.0 213.9,56.7 224.0,58.7 233.3,61.9 241.8,66.0 249.0,70.8 254.9,76.0 259.5,81.2 262.7,86.0 264.8,90.1 265.9,93.3 266.3,95.3 266.3,96.0 #b33a3a 3 ; o 310 76 20 #f6d8a8 ; o 310 96 4 #b33a3a | The light on the tyre: at the bottom it stands still for a moment

There's no simple y = … for that. But with a *third* letter, the time t, it's one line. That's what parameters are for: they tell you not only **where** the point is, but also **when**.

At the bottom (t = 0): dx/dt = 1 − cos 0 = 0 and dy/dt = 0. The lowest point of a rolling wheel is standing still! That's why a tyre leaves a clean print.

## Getting rid of t

- Linear: x = 2t + 1 → t = {x − 1//2}, put it into y.
- Trig: x = 3 cos t, y = 2 sin t → **cos² + sin² = 1**: {x²/9} + {y²/4} = 1. An ellipse.
- x = sec t, y = tan t → x² − y² = 1. A hyperbola.

Watch the range: x = t², y = t⁴ gives y = x², but only for **x ≥ 0**. A part of the parabola never appears.

## Equations about change

"*The number of possums grows in proportion to the number that are already there.*" Translated: {dP//dt} = kP. That's not an equation for a number, but for a **function**.

::: Solve dy/dx = {x/y}, with y = 2 at x = 0
? Separate: y dy = x dx
Integrate: {y²/2} = {x²/2} + c
Condition: 2 = 0 + c
y² = x² + 4
= y = √(x² + 4) (positive, because y starts at 2)
:::

Four steps: **separate, integrate, + c immediately, then the condition**. If you only write the c at the end, y = √(x²) + c comes out, and that's wrong.

## The most important one of all

{dP//dt} = kP → ∫ {1/P} dP = ∫ k dt → ln P = kt + c → **P = Ae^(kt)**, with A = e^c the starting value.

::: Possums
? 200 on an island, after 2 years 290. When are there 1000?
290 = 200e^(2k) → k = ln 1.45 ÷ 2 = 0.1858
1000 = 200e^(kt) → t = ln 5 ÷ 0.1858
= 8.7 years
:::

## With a limit

Meat from the oven, hot-water cylinder, a new driver learning: the change is proportional to the *difference* from the final value. {dT//dt} = −k(T − 18).

∫ {1//T − 18} dT = −kt + c → **T = 18 + Ae^(−kt)**. A roast at 88 °C in a kitchen at 18 °C: A = 70. After 10 min 74 °C: 56 = 70e^(−10k) → k = 0.0223. When is it 60 °C? 42 = 70e^(−kt) → **23 minutes**. In crime series this is how they find the time of death.

## In and out

*A 500 L tank with 10 kg of salt in it. 5 L of fresh water flow in per minute, 5 L of mixture out.* S = kg of salt. In: 0. Out: 5 × {S/500} = 0.01S. So {dS//dt} = −0.01S, S = 10e^(−0.01t). Half after 69 min.

"Rate = in − out" is the most useful sentence in this chapter. It holds for lakes, medicine and bank accounts. For Rotorua's lakes, scientists use it to calculate how many decades it'll take until the nitrogen from the farms has gone through.

## Is it a solution?

You don't have to be able to solve an equation to *check* a solution. y = 3e^(2x) + 1, claim: y′ = 2y − 2. Left: 6e^(2x). Right: 6e^(2x) + 2 − 2 ✓. Differentiate, put in, compare. In 91579 there are marks for that.

And second order: y″ = 6x, and at x = 0 the gradient is 2 and y is 1 → y = x³ + 2x + 1. Integrate twice, two conditions.

## Say what the model leaves out

The possums don't grow for ever: there isn't enough food. A better one is {dP//dt} = kP(1 − {P/M}), S-shaped, with a limit at M. A sentence like this at the end shows that you see an animal behind the letters.

## Try these

1. x = 2t, y = t² + 1: Cartesian equation
2. dy/dx = 2xy, y(0) = 5
3. x = 4 cos t, y = 4 sin t: what is it?
4. dN/dt = −0.05N, N(0) = 80. When 20?

*Answers: y = {x²/4} + 1. y = 5e^(x²). A circle with a radius of 4. ln 4 ÷ 0.05 = 27.7.*

## For families

Tape a small light to a bike tyre, ride past slowly in the evening, and take a photo with a long exposure (most phones have a night mode for that). You'll get the cycloid. Everyone bets beforehand what the line will look like. Hardly anyone gets the sharp points right.
