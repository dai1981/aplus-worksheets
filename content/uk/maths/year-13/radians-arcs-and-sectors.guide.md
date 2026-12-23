## Why leave degrees behind?

360 is a human invention. Nothing in a circle has the number 360 in it. So mathematicians measure an angle with the circle’s own ruler: the **radius**.

Lay the radius along the edge, like a piece of string. The angle you get is **1 radian**. It’s about 57.3°.

!draw 420 210 ; o 110 105 85 H+G ; - 110,105 195,105 G 3 ; - 110,105 156,33 G 3 ; c O 6 "M195 105 A85 85 0 0 0 156 33" ; t 150 124 "r" 15 G ; t 122 62 "r" 15 G ; t 200 62 "r" 15 O ; t 138 90 "1" 14 ; t 318 80 "arc as long as the radius:" 14 ; t 318 104 "that’s 1 radian" 14 | Three times the same length.

The whole edge is 2πr long, so the string fits 2π times: **2π = 360°**, and π = 180°.

| 30° | 45° | 60° | 90° | 180° | 270° |
| {π/6} | {π/4} | {π/3} | {π/2} | π | {3π/2} |

Learn this table. Then you don’t have to convert.

## The formulas get shorter

- Arc: **s = rθ**. That *is* the definition, nothing more.
- Sector: {θ//2π} of the disc πr². So **A = {1/2}r²θ**.
- Segment = sector − triangle: **{1/2}r²(θ − sin θ)**.

In degrees each of them has an ugly {π//180} in it. In radians it’s gone.

::: Two answers
? A sector has the perimeter 20 cm and the area 24 cm². Find r.
2r + rθ = 20, so rθ = 20 − 2r
{1/2} × r × rθ = {1/2}r(20 − 2r) = 24
r² − 10r + 24 = 0
= r = 4 (θ = 3) or r = 6 (θ = {4/3})
:::

Note the trick: rθ was replaced as a *whole*. And the perimeter contains the two straight sides!

::: The lens
? Two circles with radius 6 cm pass through each other’s centres. How large is the overlap?
Two equal segments. Half the angle: cos = {3/6}, so {π/3}. The whole: {2π/3}.
2 × {1/2} × 36 × ({2π/3} − {√3//2})
= 24π − 18√3, about 44.2 cm²
:::

The calculator must be on **RAD**. A quick test: sin(π) has to be 0. If you see 0.0548, it’s on degrees. Do this at the start of every exam paper.

## Solving in radians

::: Think in fractions of π
? 2 sin x = √3, for 0 ≤ x ≤ 2π
sin x = {√3//2}: {π/3}
The second one: π − {π/3}
= {π/3} and {2π/3}
:::

"0 ≤ x ≤ 2π" tells you that the answer should be in radians. And if you see π there, give it *exactly*.

## Small angles: a wonderful simplification

When θ is small (and in radians!):

- sin θ ≈ θ
- tan θ ≈ θ
- cos θ ≈ 1 − {θ²//2}

| θ | sin θ | tan θ |
| 0.1 | 0.0998 | 0.1003 |
| 0.05 | 0.04998 | 0.05004 |
| 0.01 | 0.0099998 | 0.0100003 |

You can see why in the picture: when the angle is tiny, the arc (rθ) and the straight line opposite (r sin θ) are nearly the same.

And cos? cos θ = 1 − 2 sin²({θ/2}). Put in {θ/2} for the sine: 1 − 2 × {θ²//4} = 1 − {θ²//2} ∎

::: A typical question
? Simplify {1 − cos 2θ//θ sin 3θ} for small θ.
1 − cos 2θ ≈ {(2θ)²//2} = 2θ²
θ sin 3θ ≈ 3θ²
= {2/3}
:::

Replace *each* θ correctly: cos 2θ becomes 1 − {(2θ)²//2}, not 1 − {2θ²//2}.

## Things that turn

If something turns by ω radians per second, then a point at the distance r moves at v = rω. A single multiplication!

::: The London Eye
? One turn takes about 30 minutes, and a capsule is about 65 m from the centre. How fast does it move?
{2π//30}, about 0.209 radians per minute
65 × 0.209, about 13.6 m per minute
= About 0.23 m/s
:::

Slower than walking. That’s why it doesn’t even have to stop for people to get in.

## A ruler for the sky

Stretch out your arm. Your thumb is about 2 cm wide and 60 cm from your eye: {2/60}, about 0.03 radians. The Moon is only 0.009 radians across. So it would fit more than *three times* behind your thumb, however big it looks when it’s rising. Try it tonight.

And now the lovely part. Distance to the Moon: about 384,000 km. So its diameter is 384,000 × 0.009, about 3,500 km. One small angle, one multiplication, and you’ve measured another world. The Sun is 390 times as far away and has almost exactly the *same* angle. Therefore the Moon can just cover it, and we’re lucky enough to have total eclipses.
