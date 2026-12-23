## Angles without a triangle

What could sin 200° mean? There’s no right-angled triangle with 200°. So let’s make a new definition. A point goes round a circle with radius 1, starting at (1, 0), anticlockwise. After the angle θ it’s at

**(cos θ, sin θ)**.

In the first quarter it’s the same as before. But now it works for each angle, even for −50° or 1,000°.

!draw 430 210 ; o 110 105 85 H+G ; - 10,105 210,105 K 1.5 ; - 110,5 110,205 K 1.5 ; - 110,105 178,54 O 3 ; - 110,105 178,105 B 3 ; - 178,105 178,54 R 3 ; o 178 54 5 K ; t 144 122 "cos θ" 14 B ; t 217 84 "sin θ" 14 R ; t 132 98 "θ" 14 ; t 334 60 "1st quarter: all positive" 14 ; t 334 84 "2nd: only sin" 14 ; t 334 108 "3rd: only tan" 14 ; t 334 132 "4th: only cos" 14 | sin is the height, cos is the way across.

And from it you get at once:

- Pythagoras in the circle: **sin²θ + cos²θ = 1**.
- The gradient of the radius: **tan θ = {sin θ//cos θ}**.

Two identities, and one picture is the proof.

## Exact values from two triangles

Take a square of 1 × 1 and cut it diagonally: 1, 1, √2. That gives you 45°. Take an equilateral triangle with sides of 2 and cut it in half: 1, √3, 2. That gives you 30° and 60°.

| | 0° | 30° | 45° | 60° | 90° |
| sin | 0 | {1/2} | {√2//2} | {√3//2} | 1 |
| cos | 1 | {√3//2} | {√2//2} | {1/2} | 0 |
| tan | 0 | {1//√3} | 1 | √3 | – |

A trick for the sin row: {√0//2}, {√1//2}, {√2//2}, {√3//2}, {√4//2}.

## Solving: one from the calculator, the rest from you

| Equation | Second solution | Then |
| sin x = k | 180° − x | ± 360° |
| cos x = k | 360° − x | ± 360° |
| tan x = k | x + 180° | and again + 180° |

::: Negative
? sin x = −0.4, for 0° ≤ x < 360°
Calculator: −23.6°. Not in the interval!
180 − (−23.6) = 203.6. And −23.6 + 360 = 336.4.
= 203.6° and 336.4°
:::

Always make a small sketch of the wave and draw the line at −0.4 through it. Then you’ll *see* that there are two, and roughly where.

::: More than x inside
? cos 2x = 0.5, for 0° ≤ x < 360°
Let u = 2x. So u goes from 0° to **720°**.
u = 60, 300, 420, 660
Now halve them.
= 30°, 150°, 210°, 330°
:::

Change the *interval* first! If you only look for u up to 360°, you lose half the answers.

::: With a shift
? tan(x − 20°) = 1, for 0° ≤ x < 360°
x − 20 = 45 or 225
= 65° and 245°
:::

## One function only

If sin² and cos appear together, use the identity to replace the square.

::: A quadratic in disguise
? 2 sin²x + 3 cos x = 3, for 0° ≤ x < 360°
2(1 − cos²x) + 3 cos x − 3 = 0
2 cos²x − 3 cos x + 1 = 0
(2 cos x − 1)(cos x − 1) = 0
cos x = {1/2} or cos x = 1
= 0°, 60°, 300°
:::

::: Never divide by it
? sin x cos x = sin x, for 0° ≤ x < 360°
sin x (cos x − 1) = 0
sin x = 0: 0° and 180°. cos x = 1: 0°.
= 0° and 180°
:::

If you’d divided by sin x, only 0° would be left. 180° would be gone. Take it out, don’t throw it out.

If you get sin x = 1.7? No solution. The height on the circle can’t be more than 1.

## Prove an identity

::: From one side to the other
? Prove that {1//cos θ} − cos θ = sin θ tan θ.
Left: {1 − cos²θ//cos θ} = {sin²θ//cos θ}
= sin θ × {sin θ//cos θ} = sin θ tan θ ∎
:::

Start with the more complicated side. Put things over a common denominator. Look for 1 − cos² or 1 − sin². And don’t move anything across the "=".

## cos known, sin wanted

::: Exact, and in which quarter?
? cos θ = −{5/13}, and θ is between 180° and 270°. Find tan θ exactly.
sin²θ = 1 − {25/169} = {144/169}
In the third quarter sin is negative: −{12/13}
= tan θ = {12/5}
:::

The identity only gives you sin²θ. The *quarter* decides about the sign.

## The wave in a harbour

The tide in Bristol rises and falls by up to 14 m: one of the largest in the world. For one day it looks something like h = 7.5 + 6 cos(29x), with x in hours and the angle in degrees.

::: When may the ship come in?
? It needs at least 9 m of water. High tide is at x = 0. Until when can it enter?
6 cos(29x) = 1.5, so cos(29x) = 0.25
29x = 75.5
= Until x = 2.6, about two and a half hours after high tide
:::

360 ÷ 29 is about 12.4: from one high tide to the next it takes about 12 hours and 25 minutes, and not 12. That’s because the Moon has moved on in the meantime. So each day high tide comes about 50 minutes later. The sailors knew that long before anybody had heard of cos.
