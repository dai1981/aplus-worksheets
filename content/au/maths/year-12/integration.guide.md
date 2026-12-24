## How much did the panels make today?

A roof with solar panels gives power P in kilowatts. It's 0 at sunrise, rises until midday, and falls again. The electricity company doesn't pay for power, though. It pays for **energy**: kilowatts × hours. With a constant 3 kW for 4 hours that's 12 kWh, the area of a rectangle. But the power's never constant. So we need the area under a curve.

!fn 6 18 0 6 2 1 5*(1-((x-12)/6)^2) | Power in kW from 6 am to 6 pm on a clear day

## First try: rectangles

Cut the day into strips and pretend that the power's constant in each one. For this curve, measured in the middle of each strip:

| Strips | Total |
| 2 strips of 6 h | 6 × (3.75 + 3.75) = 45 kWh |
| 6 strips of 2 h | about 40.6 kWh |
| 12 strips of 1 h | about 40.1 kWh |

The thinner the strips, the closer to 40. That limit has a sign, a long S for "sum": **∫**. And dx stands for the width of a strip, getting smaller and smaller.

## The discovery

Adding up thousands of strips would be tedious. Here's why you don't need to. Let A(x) be the area from the left edge as far as x. Now go a tiny bit further, h.

!fn 0 5 0 5 1 1 0.15*x^2+1 ~0.15*x^2+1@3:3.4 x=3 x=3.4 | The area up to 3, and one thin strip more

The area grows by one thin strip. Its width is h and its height is about f(x). So A(x + h) − A(x) is about h × f(x). Divide by h and let h go to 0:

**A′(x) = f(x)**

The derivative of the area is the curve itself! So to find the area, look for a function whose *derivative* is f. Integrating is differentiating backwards. This is the **fundamental theorem of calculus**. (For the area from a to b, take the area up to b minus the area up to a.)

**∫ from a to b of f(x) dx = F(b) − F(a)**, where F′ = f

::: The panels
? P = 5 − {5//36}u^2, where u is the number of hours from midday, from −6 to 6.
F = 5u − {5//108}u^3
F(6) = 30 − 10 = 20
F(−6) = −20
20 − (−20)
= 40 kWh
:::

## The rules, read backwards

| f(x) | F(x) | Why |
| x^n (n not −1) | {x^(n+1)//n + 1} | the power goes down by 1 when you differentiate |
| e^(kx) | {1//k}e^(kx) | the k cancels |
| sin kx | −{1//k}cos kx | cos gives −sin |
| cos kx | {1//k}sin kx | |
| {1//x} | ln x (for x > 0) | the exception for n = −1 |

You can check every integral yourself. Differentiate your answer: does f come out? There's no other topic where checking is so easy.

::: Tidy up first
? Find ∫ {x^3 + 2//x^2} dx.
{x^3//x^2} + {2//x^2} = x + 2x^(−2)
{x^2//2} + {2x^(−1)//−1}
= {x^2//2} − {2//x} + c
:::

There's no rule for integrating a fraction top and bottom separately. Split it, or multiply it out, *before* you integrate.

## Where does the + c come from?

x^2, x^2 + 5 and x^2 − 100 all have the derivative 2x. If you only know the derivative, you can't tell which it was. So without limits there's always **+ c**. If you know one point, you can find it.

::: Which curve?
? {dy//dx} = 6x^2 − 4, and the curve passes through (1, 3). Find y.
y = 2x^3 − 4x + c
3 = 2 − 4 + c, so c = 5
= y = 2x^3 − 4x + 5
:::

## Below the axis, the integral's negative

There f(x) is negative, so "height × width" is too. An integral counts what's above minus what's below. If the question asks for the **area**, find the zeros first and work out each part separately.

::: Above and below
? y = x^2 − 4x + 3 from x = 0 to x = 3. Find the area between the curve and the x-axis.
Zeros: x = 1 and x = 3
F = {x^3//3} − 2x^2 + 3x
0 to 1: F(1) − F(0) = {4/3}
1 to 3: F(3) − F(1) = 0 − {4/3}
Area: {4/3} + {4/3}
= {8/3} square units
:::

!fn -1 4 -2 4 1 1 x^2-4*x+3 .A,1,0 .B,3,0 | The two parts have the same size. The integral from 0 to 3 is 0, but the area isn't.

## The average of something that changes

What was the *average* power of the panels? Imagine the hill flattened into a rectangle with the same area: 40 kWh ÷ 12 h = {10/3} kW. In general

**average of f from a to b = {1//b − a} × ∫ from a to b of f(x) dx**

::: Average temperature
? For t from 0 to 12 the temperature is 18 + 6 sin({π//12}t) degrees. Find the average.
F = 18t − 6 × {12//π} cos({π//12}t)
F(12) = 216 + {72//π}, F(0) = −{72//π}
216 + {144//π} is about 261.8
261.8 ÷ 12
= about 21.8 °C
:::

It isn't 21, the middle between 18 and 24. The curve stays near the top for longer.

## Between two curves

Area = ∫ (upper − lower) dx, from one point of intersection to the next. It even works if both are below the axis, because the difference is still positive. Draw a sketch, or at least test one x in between, to see which is the upper one.

## Before you hand it in

- + c with no limits, no c with limits.
- Brackets round F(a), especially if a is negative.
- Square units for areas. In a context: units of y × units of x (km/h × h = km).
- Is the answer plausible? Draw a rectangle around it and compare.

## For parents and carers

If you have solar panels or a smart meter, look at the day's graph together. Let your child estimate the area by counting squares and compare it with the kWh in the app. That's exactly what an integral is.
