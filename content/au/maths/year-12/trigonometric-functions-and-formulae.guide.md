## Six lengths in one picture

You've known sin, cos and tan for years. **sec**, **cosec** and **cot** aren't new ideas, only their reciprocals. You can see most of them as *lengths*. Take a circle with radius 1 and draw the tangent on the right.

!draw 340 295 ; o 135 170 120 #ffffff+K ; - 35,170 335,170 #999999 1.5 ; - 255,250 255,20 #999999 1.5 ; - 135,170 227,93 G 3 ; - 227,93 255,69 B 3 ; - 255,170 255,69 O 4 ; - 227,93 227,170 #7a3b8f 3 ; t 168 158 "θ" 15 #333333 ; t 185 188 "cos θ" 13 #333333 ; t 203 140 "sin θ" 13 #7a3b8f ; t 281 125 "tan θ" 13 O ; t 175 88 "sec θ" 13 B ; t 170 104 "(green + blue)" 11 B | On the unit circle: the slanting line from the centre as far as the tangent is sec θ.

The big triangle has sides 1, tan θ and sec θ. Pythagoras gives you a formula for free:

**1 + tan^2 θ = sec^2 θ**

The other one works in the same way: **1 + cot^2 θ = cosec^2 θ**. If you forget them, divide sin^2 θ + cos^2 θ = 1 by cos^2 θ or by sin^2 θ. Twenty seconds.

Memory aid for the names: the *third* letter tells you which one's underneath. se**c** → **c**os, co**s**ec → **s**in, co**t** → **t**an.

::: One value, many others
? tan θ = {5/12}, and θ is in the third quadrant. Find sec θ and sin θ.
sec^2 θ = 1 + {25/144} = {169/144}
Third quadrant: cos is negative.
sec θ = −{13/12}, so cos θ = −{12/13}
sin θ = tan θ × cos θ
= sec θ = −{13/12}, sin θ = −{5/13}
:::

The quadrant decides on the sign. Without it you'd only know half.

## cos(A − B), with vectors

Is cos(60° − 30°) the same as cos 60° − cos 30°? The first is 0.866, the second's negative. No! Here's a proof of the right formula that only needs the dot product from Year 11.

::: Two arrows of length 1
? Show that cos(A − B) = cos A cos B + sin A sin B.
**u** = (cos A, sin A), **v** = (cos B, sin B)
Coordinates: **u** · **v** = cos A cos B + sin A sin B
Lengths and angle: **u** · **v** = 1 × 1 × cos(A − B)
= Both are the same dot product, so they're equal.
:::

All the others follow from it. Replace B by −B, and you have cos(A + B). Replace A by 90° − A, and you have sine.

- **sin(A ± B) = sin A cos B ± cos A sin B** (sine mixes them, and keeps the sign)
- **cos(A ± B) = cos A cos B ∓ sin A sin B** (cosine doesn't mix, but turns the sign round)
- **tan(A + B) = {tan A + tan B//1 − tan A tan B}**

::: Exact, without a calculator
? Find cos 15° exactly.
cos(45° − 30°)
{√2//2} × {√3//2} + {√2//2} × {1//2}
= {√6 + √2//4}, about 0.966
:::

::: Two triangles
? α and β are acute, sin α = {4/5} and cos β = {8/17}. Find sin(α + β).
From 3-4-5: cos α = {3/5}
From 8-15-17: sin β = {15/17}
{4/5} × {8/17} + {3/5} × {15/17}
{32/85} + {45/85}
= {77/85}
:::

## Three squares and a surprise

Put three equal squares side by side, and draw the diagonals from the bottom left corner. The angles there are arctan 1, arctan {1/2} and arctan {1/3}.

!draw 340 150 ; r 20 25 100 100 #ffffff+K ; r 120 25 100 100 #ffffff+K ; r 220 25 100 100 #ffffff+K ; - 20,125 120,25 G 3 ; - 20,125 220,25 O 3 ; - 20,125 320,25 B 3 | The lower two angles add up to exactly the largest one.

::: Why?
? Find arctan {1/2} + arctan {1/3}.
tan(A + B) = ({1/2} + {1/3}) ÷ (1 − {1/6})
{5/6} ÷ {5/6} = 1
A + B is between 0° and 90°.
= Exactly 45°
:::

You can also see it by drawing on squared paper. Have a go!

## Double angles

Put B = A: **sin 2A = 2 sin A cos A** and **cos 2A = cos^2 A − sin^2 A**. For cos 2A there are two more versions, 2cos^2 A − 1 and 1 − 2sin^2 A. Choose the one that matches the rest of the question.

**How far does a ball fly?** If you throw it at speed v and angle θ, on flat ground it lands after a distance of {v^2 × 2 sin θ cos θ//g} = {v^2 sin 2θ//g}. Now you can see at a glance what's best: sin 2θ is 1 at most, and that's at 2θ = 90°. So **45°**. And 30° goes exactly as far as 60°, because sin 60° = sin 120°.

::: An equation
? Solve sin 2x = cos x for 0 ≤ x ≤ π.
2 sin x cos x − cos x = 0
cos x(2 sin x − 1) = 0
cos x = 0: x = {π//2}
sin x = {1/2}: x = {π//6} or {5π//6}
= x = {π//6}, {π//2}, {5π//6}
:::

**Never divide by cos x.** It'd make {π//2} disappear.

## Backwards: arcsin, arccos, arctan

Infinitely many angles have the sine {1/2}. A calculator has to choose *one*, so everybody agreed on a range.

| Function | allowed input | answers |
| arcsin | −1 to 1 | −{π//2} to {π//2} |
| arccos | −1 to 1 | 0 to π |
| arctan | everything | between −{π//2} and {π//2} |

That's why arcsin(sin {5π//6}) isn't {5π//6}. It's {π//6}. And arccos(−{1/2}) = {2π//3}, not −{π//3}.

## Proving an identity

- Begin with the more complicated side, and only work on that one.
- Turn everything into sin and cos if you can't think of anything better.
- Fractions? Common denominator. Then look for sin^2 + cos^2.
- Never move things from one side to the other. You'd be using what you still have to show.

## For parents and carers

Let your child explain the picture with the three squares. Everything you need is a sheet of squared paper: draw it, cut out the two smaller angles, and lay them on the biggest one. They fit exactly.
