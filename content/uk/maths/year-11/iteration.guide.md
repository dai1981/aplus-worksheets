## When there’s no formula

x² − 6x + 2 = 0? You’ve got a formula for that. x³ + 2x = 20? None that you know. And for most equations in engineering there *isn’t* one at all. So what do computers do? They guess, and then they make the guess better, again and again. That’s **iteration**.

The answers aren’t exact. But they’re as good as you like: 3 decimals, 10, a thousand.

## First: where is it roughly?

x³ + 2x = 20 is the same as f(x) = x³ + 2x − 20 = 0.

| x | f(x) | |
| 2 | −8 | too small |
| 3 | 13 | too large |

Between 2 and 3 the curve has to get from below the axis to above it. It can’t do that without *crossing* it.

::: The sentence for the mark
? Show that x³ + 2x − 20 = 0 has a solution between 2 and 3.
f(2) = −8 and f(3) = 13
= There’s a change of sign, and the function is continuous, so there’s a solution between 2 and 3.
:::

Two numbers *and* the reason. "Because one is negative" isn’t enough.

## Then: a machine that improves itself

Rearrange the equation to get "x = something with x".

x³ = 20 − 2x, so x = ∛(20 − 2x)

Now make a rule out of it: **xₙ₊₁ = ∛(20 − 2xₙ)**. The little n + 1 only means "the next one".

::: Round and round
? Start with x₀ = 2.5.
x₁ = ∛(20 − 5), about 2.466
x₂ = ∛(20 − 4.932), about 2.470
x₃ = 2.469 …
= 2.47 to 2 decimal places
:::

After three rounds it hardly changes. It has arrived.

**On the calculator:** type 2.5 and =. Then ∛(20 − 2 × Ans). Now press = again and again. Each press is one step. No writing down, no rounding.

!draw 430 215 ; - 40,190 400,190 K 2 ; - 40,190 40,10 K 2 ; ~ 40,190 230,10 S 2 ; c G 3 "M40 40C130 58 200 90 260 160" ; - 90,190 90,51 O 2.5 ; - 90,51 187,51 O 2.5 ; - 187,51 187,96 O 2.5 ; - 187,96 139,96 O 2.5 ; - 139,96 139,68 O 2.5 ; - 139,68 168,68 O 2.5 ; - 168,68 168,82 O 2.5 ; t 90 207 "start" 14 ; t 262 18 "y = x" 14 ; t 310 145 "the curve" 14 G ; t 330 60 "the path winds" 14 O ; t 330 80 "towards the crossing" 14 O | It looks like a cobweb, and that’s what it is called.

## Is it right? The proof

You think it’s 2.47. How do you *know* that it isn’t 2.46 or 2.48? Test the bounds of 2.47: **2.465** and **2.475**.

::: Certain
? f(2.465) = −0.092 and f(2.475) = 0.111
= A change of sign. So the solution lies between them, and every number there rounds to 2.47.
:::

## Which equation does it solve?

::: Backwards
? Which equation belongs to xₙ₊₁ = √(5xₙ + 2)?
At the end xₙ₊₁ and xₙ are the same: x = √(5x + 2)
x² = 5x + 2
= x² − 5x − 2 = 0
:::

Leave out the little numbers, and it’s normal algebra.

::: "Show that" with a fraction
? Show that x³ − 4x² + 7 = 0 can be written as x = 4 − {7//x²}.
x³ = 4x² − 7
Divide everything by x²
= x = 4 − {7//x²}
:::

## Sometimes it runs away

There are many ways to rearrange the same equation. From x³ + 2x = 20 you also get x = {20 − x³//2}. Start with 2.5: 2.19, 4.77, −44.1, 43,000 … It **diverges**. Good rearrangement, bad rearrangement. You can’t see it straight away, but you’ll notice at the second step.

In the exam they give you one that works. If yours runs away, look for a typing mistake. Brackets under the root!

## A different kind: decimal search

Without any formula: between 2 and 3 try 2.5. Too large? Then 2.4. Then between them. Always halve what is left. It’s slow, but it can never go wrong. With ten halvings you’re a thousand times as exact as at the beginning.

## A square root by hand

How did people find √10 before there were calculators? The Babylonians knew this:

**new = (old + 10 ÷ old) ÷ 2**

::: Try it
? Start with 3.
(3 + 3.3333) ÷ 2, about 3.1667
(3.1667 + 3.1579) ÷ 2
= 3.1623
:::

Two steps, and four decimals are right. If 3 is a bit too small, then 10 ÷ 3 is a bit too large, and the truth lies in the middle. Your calculator still does something like it when you press √.

## Populations and chaos

::: Fish
? In a lake there are pₙ₊₁ = 1.1pₙ − 40 fish from year to year: 10% growth, and 40 are caught. p₀ = 500. What happens?
510, 521, 533 … it grows.
And with p₀ = 300: 290, 279, 266.9 …
= It depends on the start. With exactly 400 it stays the same: 440 − 40.
:::

In 1961 Edward Lorenz let a computer work out the weather by iteration. To save time he typed 0.506 instead of 0.506127. The weather that came out was completely different after a while. So he discovered *chaos*: a tiny difference at the start can grow enormously. That’s why nobody can tell you the weather for your birthday next year, however big the computer is.
