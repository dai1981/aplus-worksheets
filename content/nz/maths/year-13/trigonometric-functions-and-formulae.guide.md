## Two notes at once

Two guitar strings, nearly in tune: 440 Hz and 444 Hz. You hear *one* note that gets louder and softer, four times a second. Wah-wah-wah-wah. Tighten one of them until the wah-wah stops, and it's in tune.

Where does it come from? From a formula: sin A + sin B = 2 sin({A + B//2}) cos({A − B//2}). A sound in the middle (442 Hz), multiplied by a slow cosine. The slow factor swells and fades. A trig identity that you can **hear**.

## Compound angles

sin(A + B) isn't sin A + sin B. Test: sin(30 + 60) = 1, but 0.5 + 0.87 = 1.37.

- sin(A ± B) = sin A cos B **±** cos A sin B
- cos(A ± B) = cos A cos B **∓** sin A sin B
- tan(A + B) = {tan A + tan B//1 − tan A tan B}

Sine: mixed, same sign. Cosine: like with like, opposite sign.

!geo O=0,0 -A=5.2,0 -C=5.2,3 -D=3.2,6.46 -E=3.2,3 -F=3.2,0 OA AC~ OC CD OD DF~ EC~ [OAC] <AOC:A <COD:B | Two right-angled triangles on top of each other: the height of the top corner is sin A cos B + cos A sin B

::: cos 15° exactly
? cos(45 − 30) = cos 45 cos 30 + sin 45 sin 30
= {√6 + √2//4}
:::

## Double angles

Put B = A in it, that's all.

- sin 2A = 2 sin A cos A
- cos 2A = cos²A − sin²A = 2cos²A − 1 = 1 − 2sin²A
- tan 2A = {2 tan A//1 − tan²A}

Three versions of cos 2A: take the one that makes things disappear. With "+ 1" beside it take 2cos²A − 1. With "1 −" take 1 − 2sin²A.

::: sin A = {3/5}, and A is obtuse. sin 2A?
? cos A = −{4/5} (second quadrant!)
2 × {3/5} × (−{4/5})
= −{24/25}
:::

## Three more names

sec = {1/cos}, cosec = {1/sin}, cot = {1/tan}. The third letter tells you which: se**c** → **c**os, co**s**ec → **s**in.

Divide sin² + cos² = 1 by cos²: **tan² + 1 = sec²**. By sin²: 1 + cot² = cosec². So you need only remember one.

## Prove an identity

::: Show {sin 2x//1 + cos 2x} = tan x
? Left: {2 sin x cos x//1 + 2cos²x − 1}
= {2 sin x cos x//2cos²x}
= tan x ∎
:::

- Start on the more complicated side. Only change that one.
- If nothing comes to mind: everything into sin and cos.
- With 1 + cos or 1 − cos below: multiply top and bottom by the partner.
- If you see squares, think of Pythagoras.

## Turning a sin + b cos into one wave

::: 3 sin x + 4 cos x = R sin(x + α)
? R cos α = 3, R sin α = 4
R = √(9 + 16) = 5, tan α = {4/3}, α = 53.1°
= 5 sin(x + 53.1°)
:::

Now you can read off everything: maximum 5 at x = 36.9°. And 3 sin x + 4 cos x = 6 has *no* solution. Two waves of the same length always add up to one wave. In electricity, with sound, at sea.

## General solutions

One round isn't always enough. All solutions:

| sin θ = sin α | θ = nπ + (−1)ⁿα |
| cos θ = cos α | θ = 2nπ ± α |
| tan θ = tan α | θ = nπ + α |

They're in the formulae booklet. Use radians here.

*2 cos 3x = 1*: 3x = 2nπ ± {π/3} → x = {2nπ/3} ± {π/9}. **Divide only at the end**, and the 2nπ as well.

## Model a real tide

91575 asks: *Apply trigonometric methods in solving problems*. You need y = A sin(B(x − C)) + D.

- D = (max + min) ÷ 2
- A = (max − min) ÷ 2
- B = 2π ÷ period
- C = where it goes up through the middle

A tide: high 3.2 m at 04:30, low 0.6 m at 10:42. Half a period 6.2 h, period 12.4 h. D = 1.9, A = 1.3, B = 0.5067. With cosine you save yourself the C: h = 1.3 cos(0.5067(t − 4.5)) + 1.9.

*A boat needs 1.5 m. When can it get over the bar?* cos(…) = −0.3077 → 1.884 → t − 4.5 = 3.72. So from 00:47 to **08:13**. Then not again until 13:11. And the sentence for Excellence: "Wind and air pressure can change the height by tens of centimetres, so I'd plan half an hour's margin."

## Try these

1. sin 105° exactly
2. Solve sin 2x = cos x for 0 ≤ x ≤ 2π
3. Show (sin x + cos x)² = 1 + sin 2x
4. 5 cos x − 12 sin x: the largest value?

*Answers: {√6 + √2//4}. {π/6}, {π/2}, {5π/6}, {3π/2}. sin² + cos² + 2 sin x cos x. 13.*

## For families

If there's a guitar in the house: play the 5th fret of the E string and the open A string at the same time, and turn the tuning peg a little. Listen to the wah-wah getting slower and slower and finally stopping. "That was the cosine of half the difference" is a sentence that you can only say once in your life, so enjoy it.
