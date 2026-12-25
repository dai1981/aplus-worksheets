## The question the calculator cannot decide

sin x = 1/2. What is x? 30°, says one student. 150°, says another. 390°, −210°: they are all right, and there are infinitely many. A function must give **one** answer. So before we may write sin⁻¹(1/2), the mathematicians have to agree which answer counts.

They choose a piece of the sine curve on which every height from −1 to 1 occurs exactly once: from −π/2 to π/2. On this piece sine is one-one and onto, so it can be reversed. The piece is the **principal value branch**.

!fn -2*pi 2*pi -1.5 1.5 pi/2 1 ~sin(x) sin(x)@-pi/2:pi/2 | The orange piece meets every height once: this is the part that sin⁻¹ reverses

## Six branches, two families

| Function | Domain | Principal branch |
| sin⁻¹ | [−1, 1] | [−π/2, π/2] |
| cosec⁻¹ | R − (−1, 1) | [−π/2, π/2] − &#123;0&#125; |
| tan⁻¹ | R | (−π/2, π/2) |
| cos⁻¹ | [−1, 1] | [0, π] |
| sec⁻¹ | R − (−1, 1) | [0, π] − &#123;π/2&#125; |
| cot⁻¹ | R | (0, π) |

Learn it as two families. **sin, cosec, tan** live around 0, so a negative input gives a *negative angle*. **cos, sec, cot** live from 0 to π, so a negative input gives an *obtuse angle*.

Why does cos⁻¹ not use [−π/2, π/2] as well? There the cosine is never negative, and it takes most values twice. The piece would be useless.

## Principal value in two steps

First ignore the sign and find the acute angle. Then let the family decide.

::: Four negatives
? sin⁻¹(−1/2), tan⁻¹(−√3), cos⁻¹(−1/2), cot⁻¹(−1/√3)
Acute angles: π/6, π/3, π/3, π/3
First family, put a minus: −π/6 and −π/3
Second family, take it from π: π − π/3 = 2π/3, twice
= −π/6, −π/3, 2π/3, 2π/3
:::

So sin⁻¹(−x) = −sin⁻¹ x, but cos⁻¹(−x) = π − cos⁻¹ x.

::: A mixed sum
? tan⁻¹(1) + cos⁻¹(−1/2) + sin⁻¹(−1/2)
π/4 + 2π/3 − π/6
= (3π + 8π − 2π)/12
= 3π/4
:::

## When does sin⁻¹(sin θ) give back θ?

Only if θ was in the branch before. It is like a lost-property office that always hands back the item from the first shelf: put something in from the third shelf and you receive its twin from the first.

::: sin⁻¹(sin 3π/5)
? 3π/5 is more than π/2, so it is outside the branch
sin(π − θ) = sin θ, so sin 3π/5 = sin 2π/5
2π/5 lies in [−π/2, π/2]
= 2π/5
:::

::: Two more
? cos⁻¹(cos 7π/6) and tan⁻¹(tan 3π/4)
cos 7π/6 = cos(2π − 7π/6) = cos 5π/6, and 5π/6 lies in [0, π]
tan 3π/4 = tan(3π/4 − π) = tan(−π/4)
= 5π/6 and −π/4
:::

The other way round there is no trap: sin(sin⁻¹ x) = x for every x in [−1, 1].

## Draw a triangle, not a table

For something like sin(tan⁻¹ 3/4) there is no need for the angle. Call it θ and draw the right triangle with opposite side 3 and adjacent side 4.

!geo A=0,0 B=4,0 C=4,3 AB:4 BC:3 CA:5 <CAB:θ | tan θ = 3/4, so sin θ = 3/5 and cos θ = 4/5

::: With letters
? Write cot⁻¹(1/√(x² − 1)), x > 1, in a simpler form
A triangle with adjacent side 1 and opposite side √(x² − 1) has the hypotenuse √(1 + x² − 1) = x
sec θ = x/1
= sec⁻¹ x
:::

## Which substitution?

| You see | Put | Because |
| √(1 − x²) or √(a² − x²) | x = a sin θ | 1 − sin² θ = cos² θ |
| √(1 + x²) | x = tan θ | 1 + tan² θ = sec² θ |
| √(x² − 1) | x = sec θ | sec² θ − 1 = tan² θ |

::: tan⁻¹[(√(1 + x²) − 1)/x]
? Simplify for x ≠ 0
x = tan θ: (sec θ − 1)/tan θ = (1 − cos θ)/sin θ
Half angles: 2 sin²(θ/2) ÷ [2 sin(θ/2) cos(θ/2)] = tan(θ/2)
= θ/2 = (1/2) tan⁻¹ x
:::

The same table will return in the chapter on integrals. Learn it once.

## The graphs are mirror images

!fn -1.6 1.6 -1.6 1.6 0.5 0.5 sin(x)@-1.57:1.57 c:sin(t);t@-1.57:1.57 ~x | Reflect sin x in the line y = x and you have sin⁻¹ x

Domain and range change places, just as the two axes do. From the picture you can see at once that sin⁻¹ and tan⁻¹ are increasing and cos⁻¹ is decreasing.

## Notation that bites

sin⁻¹ x is an angle. 1/sin x is cosec x. The little −1 means “the reverse function”, though in sin² x the little 2 means a square; history is not always logical.

The 2026–27 curriculum names definition, domain, range, principal value branch and graphs. Relations such as sin⁻¹ x + cos⁻¹ x = π/2 are quickly seen from complementary angles and are useful in the entrance tests.

**Fold the sine curve.** Draw sin x from −π/2 to π/2 on thin paper, both axes with the same unit. Fold along y = x and trace the curve through. Unfold: you have drawn the graph of sin⁻¹ x without calculating a single value.
