## Pythagoras in disguise

sin^2 θ + cos^2 θ = 1 is not a new formula. On the circle with the radius 1, the cosine is one leg, the sine is the other leg, and 1 is the hypotenuse. a^2 + b^2 = c^2, and nothing else.

You can get the other two from it, so you do not need to learn them.

- Divide everything by cos^2 θ: tan^2 θ + 1 = sec^2 θ.
- Divide everything by sin^2 θ: 1 + cot^2 θ = csc^2 θ.

Test one of them with 45°: tan 45° = 1, so 1 + 1 = 2. And sec 45° = √2, squared 2. It fits.

By the way, sin^2 θ means (sin θ)^2. It is just a lazy way of writing. sin θ^2 would be the sine of a squared angle.

## Turn it around

Often you do not see a 1, but something that is equal to 1 minus a square. Train your eye.

| You see | Think |
| 1 − sin^2 θ | cos^2 θ |
| 1 − cos^2 θ | sin^2 θ |
| sec^2 θ − 1 | tan^2 θ |
| sec^2 θ − tan^2 θ | 1 |
| (1 − cos θ)(1 + cos θ) | sin^2 θ |

But 1 − sin θ is **not** cos θ. The rule is only true for the squares. For 30°, 1 − 0.5 = 0.5, and the cosine is 0.87.

## Simplify: a plan that almost always works

1. Write everything with sine and cosine.
2. Do the fraction work: common denominators, canceling, factoring.
3. Look for a Pythagorean pair.

::: Two fractions
? Simplify {sin θ//1 + cos θ} + {1 + cos θ//sin θ}.
Common denominator: sin θ (1 + cos θ).
Top: sin^2 θ + (1 + cos θ)^2 = sin^2 θ + 1 + 2 cos θ + cos^2 θ.
sin^2 θ + cos^2 θ is 1, so the top is 2 + 2 cos θ = 2(1 + cos θ).
(1 + cos θ) cancels.
= {2//sin θ} = 2 csc θ
:::

::: Factor
? Simplify cos θ − cos θ sin^2 θ.
cos θ (1 − sin^2 θ) = cos θ × cos^2 θ.
= cos^3 θ
:::

::: Difference of squares
? Simplify {cos^2 θ//1 − sin θ}.
cos^2 θ = 1 − sin^2 θ = (1 − sin θ)(1 + sin θ).
= 1 + sin θ
:::

You see that it is ordinary algebra. If sin θ confuses you, write s and c instead, and put the real names back at the end.

## Prove an identity

"Show that tan θ + cot θ = sec θ csc θ." Here the rule is: work on **one** side only, and do not touch the other one until you have arrived there. If you moved things from side to side, you would be using what you are supposed to prove.

::: One side only
? Show that tan θ + cot θ = sec θ csc θ.
Start on the left, because there is more to do: {sin θ//cos θ} + {cos θ//sin θ}.
Common denominator: {sin^2 θ + cos^2 θ//sin θ cos θ}.
The top is 1.
{1//cos θ} × {1//sin θ}.
= sec θ csc θ
:::

Always begin with the more complicated side. It is easier to clean up a messy room than to make a clean one messy in exactly the right way.

If you do not believe an identity, put in a number, such as 20°. If the two sides differ, it is false, and you have saved yourself an hour. (Do not test with 0° or 45°. Too many wrong formulas are accidentally right there.)

## One value gives the others

::: Without the angle
? cos θ = {2/5}, and θ is in Quadrant IV. Find sin θ and tan θ.
sin^2 θ = 1 − {4/25} = {21/25}.
Below the axis: minus.
= sin θ = −{√21//5} and tan θ = −{√21//2}
:::

A small triangle with the sides 2, √21, and 5 gives the same result. Use whichever you like better.

## Minus and "co"

- cos(−θ) = cos θ: up or down makes no difference for how far **right** you are.
- sin(−θ) = −sin θ: the height is turned around.
- sin(90° − θ) = cos θ: in a right triangle, what is opposite for one angle is adjacent for the other one.

::: All together
? Simplify sin(−θ) × sec(90° − θ).
sec(90° − θ) = csc θ.
−sin θ × {1//sin θ}.
= −1
:::

## What is it good for?

When polarized light meets the lens of polarized sunglasses that is turned by an angle θ, cos^2 θ of it comes through and sin^2 θ is held back. Together it must be all of the light, so 1. The identity says that no light is lost. In calculus and in physics, long expressions shrink to a single word all the time because of this one line. People who know it by heart look like magicians.
