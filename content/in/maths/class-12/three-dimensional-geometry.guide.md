## Two flyovers that never meet

At a big Delhi interchange one road passes over another. On the map they cross. In reality you cannot drive from one onto the other; there is a gap of some metres. In a plane two lines are parallel or they meet. In space there is a third way: **skew** lines. How large is the gap? This question is the aim of the chapter.

## Direction: cosines and ratios

A line makes angles α, β, γ with the axes. l = cos α, m = cos β, n = cos γ are its direction **cosines**, and l² + m² + n² = 1. Any three numbers in the same proportion are direction **ratios**.

::: From A(1, 2, −1) to B(3, −1, 5)
? Ratios and cosines
Ratios: 3 − 1, −1 − 2, 5 + 1, that is 2, −3, 6
Length: √(4 + 9 + 36) = 7
= Cosines: 2/7, −3/7, 6/7
:::

Can a line make 45° with x and 45° with y? 1/2 + 1/2 + n² = 1, so n = 0: yes, and it must be at 90° to z. And 30° with both? 3/4 + 3/4 is already more than 1: impossible.

## One line, two ways of writing

A line needs a point and a direction, nothing else.

| Form | Point (1, 2, −1), direction (2, −3, 6) |
| vector | r = (î + 2ĵ − k̂) + λ(2î − 3ĵ + 6k̂) |
| Cartesian | (x − 1)/2 = (y − 2)/(−3) = (z + 1)/6 |

λ is like a clock: λ = 0 at A, λ = 1 at B, λ = 1/2 in the middle.

**The trap of signs and coefficients.** For (3 − x)/2 = (2y + 1)/4 = z the direction is *not* (2, 4, 1). Each letter must stand first with the coefficient 1:

(x − 3)/(−2) = (y + 1/2)/2 = z/1. Direction (−2, 2, 1), point (3, −1/2, 0).

## The angle between two lines

It depends on the directions only: cos θ = |b₁ · b₂|/(|b₁||b₂|). The bars give the acute angle.

::: Directions (1, 1, 0) and (0, 1, 1)
? b₁ · b₂ = 0 + 1 + 0 = 1
Lengths √2 and √2
cos θ = 1/2
= 60°
:::

Perpendicular: a₁a₂ + b₁b₂ + c₁c₂ = 0. Parallel: the ratios are proportional.

## Dropping a perpendicular

::: Foot and image of P(3, 0, 2) in the line x/2 = (y − 1)/1 = z/2
? Any point of the line: Q = (2λ, λ + 1, 2λ)
PQ = (2λ − 3, λ + 1, 2λ − 2)
PQ is perpendicular to (2, 1, 2): 4λ − 6 + λ + 1 + 4λ − 4 = 0
9λ = 9, so λ = 1
Foot Q = (2, 2, 2). Q is the middle of P and its image: image = 2Q − P
= Foot (2, 2, 2), image (1, 4, 2)
:::

“General point, then a condition” is the best tool here. It also decides whether two lines meet: put the general points equal, solve for λ and μ with two coordinates, and *test the third*.

## The shortest distance

The shortest bridge between two skew lines is at right angles to both. Its direction is therefore b₁ × b₂. Take **any** bridge a₂ − a₁ and project it on this direction:

d = |(a₂ − a₁) · (b₁ × b₂)| / |b₁ × b₂|

!draw 340 190 ; - 20,60 320,40 G 3 ; - 40,170 310,120 O 3 ; - 160,51 172,146 K 3 ; ~ 70,57 90,161 90,161 S 2 ; o 70 57 4 K ; o 90 161 4 K ; t 58 80 "A" 13 K ; t 76 178 "B" 13 K ; t 184 100 "d" 15 K ; t 300 28 "line 1" 13 G ; t 290 150 "line 2" 13 O | AB is some bridge; d is the one at right angles to both lines

::: r = λ(î + 2ĵ + 2k̂) and r = 3î + μ(2î + ĵ − 2k̂)
? a₂ − a₁ = 3î
b₁ × b₂ = −6î + 6ĵ − 3k̂, of length √(36 + 36 + 9) = 9
3î · (b₁ × b₂) = −18
d = 18/9
= 2 units
:::

If d = 0 and the lines are not parallel, they meet.

For **parallel** lines b₁ × b₂ is zero and the formula collapses. Use d = |b × (a₂ − a₁)|/|b| instead.

::: Direction (2, 1, 2), a₂ − a₁ = 3î
? b × 3î = 6ĵ − 3k̂
Length √(36 + 9) = 3√5, and |b| = 3
= √5 units
:::

So the first step is always: compare the directions.

| Directions | d | Lines |
| proportional | any | parallel, or the same |
| not proportional | 0 | meeting |
| not proportional | more than 0 | skew |

## What is in, what is out

The 2026–27 curriculum contains direction cosines and ratios, both equations of a line, the angle, skew lines and the shortest distance. **Planes** are not in it; many older guide books still give them half the chapter.

**Two sticks and a set square.** Hold two broomsticks so that they do not touch and are not parallel. Let a friend find the shortest gap with a ruler. Then put a set square to it: a right angle at both ends, every time.
