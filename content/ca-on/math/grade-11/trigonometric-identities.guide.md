## True for every angle

sin x = 0.5 is true for some angles. sin²x + cos²x = 1 is true for *all* of them. That's called an **identity**. You don't solve it. You *prove* it.

Try it first: 20°. sin is 0.3420, squared 0.1170. cos is 0.9397, squared 0.8830. Together 1.0000. Wow. And why?

## One triangle, one circle

!draw 480 250 ; - 110,130 370,130 #888888 2 ; - 240,8 240,245 #888888 2 ; o 240 130 105 none+#006633 3 ; - 240,130 324,67 #2b2b2b 3 ; - 324,67 324,130 #d98a1f 3.4 ; - 240,130 324,130 #006633 3.4 ; t 272 90 "1" 20 #2b2b2b ; t 284 153 "cos θ" 18 #006633 ; t 384 108 "sin θ" 18 #d98a1f ; t 392 60 "P(x, y)" 18 #2b2b2b | On a circle with radius 1, the point P has x = cos θ and y = sin θ. Now use Pythagoras.

cos²θ + sin²θ = 1². That's the **Pythagorean identity**. (sin²θ is short for (sin θ)².) It works in all four quadrants: a square doesn't care about the minus.

The second one: {sin θ//cos θ} = {y/x} = tan θ. That's the **quotient identity**.

With these two, you can prove nearly everything in this unit.

| Also useful | Because |
| sin²θ = 1 − cos²θ | moved over |
| cos²θ = 1 − sin²θ | moved over |
| csc θ = {1//sin θ}, sec θ = {1//cos θ}, cot θ = {1//tan θ} | definitions |
| 1 + tan²θ = sec²θ | first identity ÷ cos²θ |

csc belongs to *sin* and sec to *cos*. Exactly the opposite of what you'd think.

## Proving: left side, right side

Rule number one: you may *not* move anything across the equal sign. You don't know yet that it's true! Take one side, usually the uglier one, and change it until it looks like the other.

::: Prove tan x + cot x = {1//sin x cos x}
? LS = {sin x//cos x} + {cos x//sin x}
Common denominator: {sin²x + cos²x//sin x cos x}
= {1//sin x cos x} = RS
:::

::: Prove (1 − cos x)(1 + cos x) = sin²x
? LS = 1 − cos²x (difference of squares)
= sin²x = RS
:::

End with "LS = RS" or "QED," so everyone can see you've arrived.

## If you're stuck

1. Turn everything into sin and cos.
2. Two fractions? One common denominator.
3. A square and a 1? Think of Pythagoras.
4. Factor, or multiply it out.
5. 1 − sin x in the denominator? Multiply top and bottom by 1 + sin x. Below you'll get cos²x.

::: Number 5 in action
? Simplify {cos²x//1 − sin x}
{(1 − sin x)(1 + sin x)//1 − sin x}
= 1 + sin x
:::

## The sign comes from the quadrant

| Quadrant | Positive |
| 1 | all |
| 2 | sine |
| 3 | tangent |
| 4 | cosine |

The word for it is **CAST**: C in quadrant 4, then counterclockwise A, S, T.

::: sin θ = {5/13}, θ in quadrant 2
? cos²θ = 1 − {25/169} = {144/169}
cos θ is ±{12/13}. In quadrant 2, cosine is negative.
= cos θ = −{12/13} and tan θ = −{5/12}
:::

The identity gives you the size, the quadrant the sign. You need both.

## Is it an identity at all?

Somebody claims: sin 2x = 2 sin x. Put in 30°: 0.866 against 1. One counterexample, and it's finished. And cos(x + y) = cos x + cos y? 0° and 0°: 1 against 2. Finished!

So before you try to prove something for half an hour, test one angle (not 0°, better 25°). If both sides agree, get to work.

## Make one yourself

Begin with something simple, like tan x. Make it ugly step by step: multiply by {cos x//cos x}, write 1 as sin²x + cos²x, split a fraction. Give your friend "Prove that ... = tan x." You know the proof already: it's your path, backward.

## For the course

MCR3U asks for *simple* identities, with the Pythagorean, quotient and reciprocal identities. A test question is worth 3 or 4 marks, and they're for the *steps*. So never skip one because it's "obvious." In Grade 12 the compound angle formulas are added. The method stays the same.
