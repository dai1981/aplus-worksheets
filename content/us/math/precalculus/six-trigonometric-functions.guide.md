## Three new names for old friends

You know sine, cosine, and tangent. The other three are just their fractions turned upside down.

| Function | Is 1 divided by | With x, y, r |
| csc θ | sin θ | {r/y} |
| sec θ | cos θ | {r/x} |
| cot θ | tan θ | {x/y} |

The names are a trap. You would expect that **s**ecant belongs to **s**ine. It is the other way around: s goes with c, and c goes with s. In every pair there is exactly one "co": sine and **co**secant, **co**sine and secant, tangent and **co**tangent.

Why do they exist? In the times before calculators, it was much easier to multiply by a long number than to divide by one. Sailors had tables of the secant, so that they could multiply. Today you can always write {1//cos θ} instead, and your calculator expects you to do so.

## Where do the names come from?

!geo O=0,0 -X=1.9,0 -T=1,1.3333 -S=1,0 (O:1 OX> OT:sec_θ ST:tan_θ OS:1 <SOT:θ <OST | The unit circle, with a line that touches it on the right.

Tangent comes from the Latin word for "touching". It is the length on the line that touches the circle. Secant means "cutting": it is the whole slanted line from the center to that touching line. So the tangent really is a tangent.

## One point gives all six

The point (x, y) lies on the end side of the angle, and r is its distance from the origin.

::: From a point
? The point (−8, 15) lies on the terminal side of θ. Find all six values.
r = √(64 + 225) = √289 = 17.
sin θ = {15/17}, cos θ = −{8/17}, tan θ = −{15/8}.
Turn each of them over.
= csc θ = {17/15}, sec θ = −{17/8}, cot θ = −{8/15}
:::

r is never negative. The signs only come from x and y. When you turn a fraction over, the sign stays: sin and csc always have the same sign, and so do the other pairs.

## Exact values

::: Step by step
? Find sec 225°.
Turn it into a cosine: 1 ÷ cos 225°.
225° is left and below, reference angle 45°.
cos 225° = −{√2//2}.
Turn it over: −{2//√2}.
= −√2
:::

{2//√2} = √2, because √2 × √2 = 2. This one comes up so often that it is worth knowing by heart. Its cousin is {2//√3} = {2√3//3}.

| | 30° | 45° | 60° |
| csc | 2 | √2 | {2√3//3} |
| sec | {2√3//3} | √2 | 2 |
| cot | √3 | 1 | {√3//3} |

Do you see that the first two rows are mirrored? sec 30° = csc 60°. This is the meaning of "co": the function of the **co**mplementary angle.

::: Undefined
? Find csc 180° and cot 90°.
sin 180° = 0, and 1 ÷ 0 does not exist.
cot 90° = cos 90° ÷ sin 90° = 0 ÷ 1.
= csc 180° is undefined, and cot 90° = 0
:::

For the cotangent at 90°, do not go through the tangent, because it does not exist there. Use {x/y} instead.

## A quick test of size

Sine and cosine are never larger than 1. So their reciprocals are never **smaller** than 1 (without the sign). If you find sec θ = {3/5}, something went wrong. If you find csc θ = 0.4, too. Only the tangent and the cotangent can be any number.

## Two hints are enough

::: Which quadrant?
? sec θ = {13/5} and sin θ < 0. Find cot θ.
sec positive means cos positive: on the right. sin negative: below. So Quadrant IV.
x = 5, r = 13, so y = −√(169 − 25) = −12.
= cot θ = −{5/12}
:::

Draw a small triangle in the right quadrant, and write the numbers with their signs on it. After that, every one of the six functions can be read from the picture.

## On the calculator

There is no key for sec. Type 1 ÷ cos(…). And watch out for the key cos^(−1): this is **not** the secant. It goes backward from a number to an angle. sec 60° is 2, but cos^(−1)(60) gives an error, because no angle has the cosine 60. And always check whether the calculator is set to degrees or to radians. sin 30 is 0.5 in degrees, but −0.988 in radians.

## The fence in the graph

Where the cosine is 0, the secant has a wall: at 90°, 270°, and so on. Where the cosine is 1, the secant is also 1. The graph of the secant therefore looks like a row of cups that alternately stand on the hills of the cosine wave and hang below its valleys.

!fn -pi/2 5*pi/2 -4 4 pi/2 1 1/cos(x) ~cos(x) x=pi/2 x=3*pi/2 0,1 pi,-1 2*pi,1 | The secant touches the dashed cosine wave at its tops and bottoms.
