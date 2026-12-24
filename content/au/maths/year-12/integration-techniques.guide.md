## Detective work

Differentiating is like following a recipe. Integrating is like tasting a dish and working out the recipe. There's no method that always works. But there are clues, and with practice you see them quickly.

| Clue | Try this |
| the function's on the standard list, but with ax + b inside | list, then divide by a |
| you see a function *and* its derivative | substitution |
| a fraction, and the bottom factorises | partial fractions |
| x (or x^2, ln x) times something different | by parts |
| sin^2 x or cos^2 x | double angle formula |
| bottom like x^2 + a^2 | arctan |

## The list with ax + b

∫ cos 4x dx = {1//4}sin 4x + c. The {1//4} is there because differentiating would produce a 4. The same with (5x − 6)^6: raise the power to 7, divide by 7, *and* divide by 5.

This shortcut's only allowed if the inside is **linear**. ∫ (x^2 + 1)^3 dx isn't {(x^2 + 1)^4//8x}. Try differentiating that!

## Why ln|x| has bars

For x > 0 we know (ln x)′ = {1//x}. But {1//x} also exists on the left of 0, so it should have an integral there, too. For negative x, ln(−x) works: its derivative is {−1//−x} = {1//x}. The bars put both together: **∫ {1//x} dx = ln|x| + c**.

One warning: never integrate *across* 0. From −1 to 1 the formula would give 0, but the area doesn't exist at all.

## Substitution: spot the pair

::: The derivative's already there
? Find ∫ {x//√(x^2 + 6)} dx.
u = x^2 + 6, so du = 2x dx
x dx = {1/2}du
∫ {1/2}u^(−1/2) du = u^(1/2)
= √(x^2 + 6) + c
:::

If there's only a *number* missing (here the 2), it's no problem. If there's an x missing, this substitution won't work.

::: The integral of tan
? Find ∫ tan x dx.
{sin x//cos x}: the top is (nearly) the derivative of the bottom.
u = cos x, du = −sin x dx
−∫ {1//u} du = −ln|u|
= −ln|cos x| + c
:::

Remember the pattern: **∫ {f′(x)//f(x)} dx = ln|f(x)| + c**.

With limits, change them too. For ∫ from 0 to 2 of 2x(x^2 + 1)^3 dx, u goes from 1 to 5, and you get {5^4 − 1^4//4} = 156. You never have to go back to x.

## Partial fractions

::: Cover up
? Find ∫ {5x − 1//(x − 2)(x + 1)} dx.
{5x − 1//(x − 2)(x + 1)} = {A//x − 2} + {B//x + 1}
Cover (x − 2), put x = 2: A = {9/3} = 3
Cover (x + 1), put x = −1: B = {−6//−3} = 2
∫ {3//x − 2} + {2//x + 1} dx
= 3 ln|x − 2| + 2 ln|x + 1| + c
:::

Is the power on top as big as the one below, or bigger? Then divide first.

## By parts

It's the product rule, read backwards: **∫ uv′ dx = uv − ∫ u′v dx**. Choose as u what gets *simpler* when you differentiate it.

::: x with an exponential
? Find ∫ xe^(2x) dx.
u = x, v′ = e^(2x), so u′ = 1, v = {1/2}e^(2x)
{1/2}xe^(2x) − ∫ {1/2}e^(2x) dx
= {1/2}xe^(2x) − {1/4}e^(2x) + c
:::

Order for choosing u: **L**ogs, **I**nverse trig, **A**lgebra (x, x^2), **T**rig, **E**xponentials. The first one on the list that turns up is u. (LIATE.)

## Electricity and sin^2

The voltage in an Australian socket isn't constant. It swings like V = 325 sin(100πt), from +325 to −325 and back, 50 times a second. So why does it say "230 V" everywhere?

The heat in a toaster depends on V^2. So we need the average of sin^2. With cos 2x = 1 − 2 sin^2 x:

sin^2 x = {1 − cos 2x//2}

Over a whole period cos 2x cancels out, and **the average of sin^2 is exactly {1/2}**. So the average of V^2 is {325^2//2}, and the root of that is {325//√2}, about 230 V. A constant voltage of 230 V would toast your bread equally quickly.

!fn 0 2*pi -1 1 pi/2 1 sin(x)^2 ~0.5+0*x ~sin(x) | sin² x (solid) swings evenly round its average, ½.

## Where arctan turns up

If y = arctan x, then x = tan y, so {dx//dy} = sec^2 y = 1 + tan^2 y = 1 + x^2. Turn it over: (arctan x)′ = {1//1 + x^2}. So

**∫ {1//x^2 + a^2} dx = {1//a}arctan({x//a}) + c**

Compare {1//x^2 − 4} (factorises: logs) with {1//x^2 + 4} (doesn't: arctan). Only a sign's different, but it's a completely different answer.

## Turn it round: volumes

Let a curve spin round the x-axis. Each thin slice becomes a disc with radius y and thickness dx, so its volume is πy^2 dx. Add them up: **V = π∫ y^2 dx**.

::: The volume of a ball, at last
? A semicircle y = √(r^2 − x^2) spins round the x-axis. Find the volume.
V = π∫ from −r to r of (r^2 − x^2) dx
π(r^2 x − {x^3//3}) from −r to r
At r: {2/3}r^3. At −r: −{2/3}r^3
= {4/3}πr^3
:::

You've used this formula since Year 10. Now you know where it comes from.

## Quick checks

- Differentiate your answer. It takes 30 seconds, and it finds almost every mistake.
- Is the function odd (like x cos x) and are the limits −a and a? The integral's 0, without any work.
- On a CAS the answer may look different. ln|2x| and ln|x| differ only by a constant, so both are right.

## For parents and carers

Your child may sit in front of one integral for a quarter of an hour. That's normal here. Ask: "What have you tried, and what did you see?" Writing down failed attempts is useful, because the clues get sharper each time.
