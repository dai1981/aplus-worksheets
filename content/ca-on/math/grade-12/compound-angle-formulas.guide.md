## sin(A + B) isn't sin A + sin B

sin(30° + 60°) = sin 90° = 1. But sin 30° + sin 60° is about 1.37. A sine can't even be bigger than 1! So what is it?

| Formula |
| sin(A + B) = sin A cos B + cos A sin B |
| sin(A − B) = sin A cos B − cos A sin B |
| cos(A + B) = cos A cos B − sin A sin B |
| cos(A − B) = cos A cos B + sin A sin B |
| tan(A + B) = {tan A + tan B//1 − tan A tan B} |

Sine mixes, and keeps the sign. Cosine stays with its own kind and *turns the sign round*.

## Where it comes from

Take a triangle with two sides p and q and a height h between them. The height cuts the top angle into A and B.

!geo P=0,0 Q=7.2,0 T=3,4 -F=3,0 PT:p TQ:q PQ ~TF:h | The top angle is A + B. Left of the height lies A, right of it B.

The area of the whole triangle is {1/2}pq sin(A + B). But it's also left plus right: {1/2}ph sin A + {1/2}qh sin B. On the left, h = p cos A. On the right, h = q cos B. Put the *other* one in each time: {1/2}pq sin A cos B + {1/2}pq cos A sin B. Divide by {1/2}pq. There it is!

(That's for acute angles. With the unit circle you can show it for all.) Replace B by −B, and you've got the second one, since sin(−B) = −sin B. And cosine? cos x = sin({π/2} − x). All five from one little triangle.

## New exact values

::: sin 75°
? sin(45° + 30°)
{√2//2} × {√3//2} + {√2//2} × {1/2}
= {√6 + √2//4}, about 0.966
:::

In radians you need to find the sum: {5π/12} = {π/4} + {π/6}, because 3 + 2 = 5 twelfths. {π/12} = {π/3} − {π/4}. {7π/12} = {π/3} + {π/4}.

## Read backward

::: Recognize it
? sin 50° cos 20° − cos 50° sin 20°
That's sin(50° − 20°)
= sin 30° = {1/2}
:::

This is worth marks and takes ten seconds, if you see it.

## With given values

::: Two triangles
? sin A = {3/5}, cos B = {5/13}, both in the first quadrant. Find cos(A + B).
cos A = {4/5}, sin B = {12/13}
{4/5} × {5/13} − {3/5} × {12/13} = {20 − 36//65}
= −{16/65}
:::

Negative, so A + B is more than 90°. Check: 36.9° + 67.4° = 104.3°. In other quadrants think about the signs *first*.

## Double angles

Put B = A:

- sin 2A = 2 sin A cos A
- cos 2A = cos²A − sin²A. Or 2cos²A − 1. Or 1 − 2sin²A.

Three versions for cosine. Take the one with the function you've got. The number in front may be hidden: 6 sin 5x cos 5x = 3 sin 10x.

## How far does the ball fly?

A soccer ball at speed v and angle θ has a range of R = {v² sin 2θ//g}. (It comes from v cos θ times the flying time {2v sin θ//g}: there's the double angle!) sin 2θ is biggest at 2θ = 90°, so θ = 45°.

And 30° and 60° give the *same* range, because sin 60° = sin 120°. Test it with a garden hose: 30°, 45°, 60°, mark the puddles. (With real balls, air resistance spoils it: long goal kicks go farthest at less than 45°.)

## Proving

::: An identity
? Prove {sin 2x//1 + cos 2x} = tan x.
{2 sin x cos x//1 + 2cos²x − 1} = {2 sin x cos x//2cos²x}
= {sin x//cos x} = tan x
:::

Why 2cos²x − 1? Because the 1 has to go. Choose the version that cancels something.

## Two waves make one

3 sin x + 4 cos x is a single wave with amplitude 5! Because 5 sin(x + φ) = 5 cos φ sin x + 5 sin φ cos x, with 5 cos φ = 3 and 5 sin φ = 4. Type both into Desmos. Then find the amplitude of 5 sin x + 12 cos x, before you look.

## For the course

MHF4U: "Explore the algebraic development of the compound angle formulas ... and use the formulas to determine *exact* values." Most exams give you a formula sheet. What it doesn't tell you is which one to take. Ask, "What do I want to get rid of?"
