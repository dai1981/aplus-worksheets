## The mistake that everybody makes once

Is sin(30° + 60°) the same as sin 30° + sin 60°? The left side is sin 90° = 1. The right side is 0.5 + 0.87 = 1.37, and no sine can be so large.

So sin is not a number that you can distribute. It is a function, and there is a special formula for sums.

sin(A + B) = sin A cos B + cos A sin B

cos(A + B) = cos A cos B − sin A sin B

A way to remember them: the sine is friendly. It mixes with the others (sin cos, cos sin) and keeps its sign. The cosine is a snob. It stays among its own (cos cos, sin sin) and turns the sign around.

## Where does it come from?

Draw two right triangles on top of each other. The angle A is below, the angle B sits on it, and the long line has the length 1.

!geo O=0,0 P=0.5,0.866 Q=0.7424,0.3462 -R=0.7424,0 -T=0.5,0.3462 -X=1.05,0 OX OQ PQ OP:1 QR ~PT ~TQ <ROQ:A <QOP:B <OQP | The height of P is the height of Q plus the piece above it.

- The line OQ is cos B long, and QP is sin B long.
- Q is at the height sin A cos B.
- The piece from there up to P is cos A sin B, because QP is tilted by the angle A.

Together, this is the height of P, and that is exactly sin(A + B).

The other formulas grow out of this one, so you never have to start again.

- **Minus instead of plus:** put −B in place of B. cos(−B) = cos B stays, and sin(−B) = −sin B turns its sign around. So sin(A − B) = sin A cos B − cos A sin B.
- **Cosine:** cos(A + B) is the distance to the right in the picture. Q is cos A cos B to the right, and P lies sin A sin B further left. So you subtract.
- **Tangent:** divide sin(A + B) by cos(A + B), and then divide each of the four products by cos A cos B. Each {sin//cos} becomes a tangent, and cos A cos B itself becomes the 1 in the denominator.

## Which angles can I combine?

From 30, 45, 60, 90, and their relatives you can build every multiple of 15°.

| Angle | Way |
| 15° | 45° − 30° |
| 75° | 45° + 30° |
| 105° | 60° + 45° |
| 165° | 120° + 45° |
| 195° | 150° + 45° |

::: Exact value
? Find cos 165°.
cos(120° + 45°) = cos 120° cos 45° − sin 120° sin 45°.
−{1/2} × {√2//2} − {√3//2} × {√2//2}.
= −{√2 + √6//4}
:::

Check on the calculator: −(1.414 + 2.449) ÷ 4 = −0.966, and cos 165° = −0.966. Always do this check. It takes ten seconds and finds every wrong sign.

## Read it backward

Sometimes the long form is given, and you must recognize the short one.

::: Put it back together
? Find sin 70° cos 25° − cos 70° sin 25°.
sin cos − cos sin: the sine formula with a minus.
sin(70° − 25°) = sin 45°.
= {√2//2}
:::

If you find cos cos **+** sin sin, it is cos(A **−** B). With the cosine, the sign is always the opposite one.

## With tangents

tan(A + B) = {tan A + tan B//1 − tan A tan B}

::: The angle between two lines
? Two roads go up with the slopes {1/2} and {1/3}. How large are their two angles together?
tan(A + B) = {{5/6}//1 − {1/6}} = {5/6} ÷ {5/6} = 1.
= exactly 45°
:::

Isn't that surprising? tan^(−1)({1/2}) and tan^(−1)({1/3}) are both ugly numbers, 26.565° and 18.435°, but together they are perfect.

## Values without angles

::: Fill in what is missing
? α and β are acute with sin α = {4/5} and cos β = {12/13}. Find cos(α + β).
First find the partners: cos α = {3/5} and sin β = {5/13}.
{3/5} × {12/13} − {4/5} × {5/13} = {36/65} − {20/65}.
= {16/65}
:::

Write down all four values in a small table before you use the formula. If an angle is not acute, think about the signs at this point, and not later.

## Double angles are nothing new

Put B = A into the formulas.

- sin 2A = sin A cos A + cos A sin A = **2 sin A cos A**
- cos 2A = **cos^2 A − sin^2 A**

Because sin^2 A = 1 − cos^2 A, the second one has two more forms: 2 cos^2 A − 1 and 1 − 2 sin^2 A. Take the one that fits what you know. If you only know the sine, choose the form that contains only the sine.

::: The right form
? sin θ = {1/3}. Find cos 2θ.
1 − 2 × {1/9}.
= {7/9}
:::

You did not even need the quadrant. With sin 2θ you do need it, because there both sine and cosine appear.

And again: sin 2θ is not 2 sin θ. For 30°, sin 60° is 0.87, while 2 × 0.5 is 1.

## How far does the ball fly?

A ball that is kicked with the speed v at the angle θ lands at a distance of {v^2 sin 2θ//g}. When is that as large as possible? When sin 2θ is 1, so 2θ = 90°. The best angle is 45°.

And here is something that every goalkeeper should know. sin(2 × 30°) = sin 60°, and sin(2 × 60°) = sin 120° is the same number. So a flat shot of 30° and a high one of 60° land at **the same place**. The high one only takes longer.
