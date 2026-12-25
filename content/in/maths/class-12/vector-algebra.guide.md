## Rowing across the Ganga

A boatman at Varanasi points his boat straight to the other bank and rows at 4 km/h. The river carries him 3 km/h downstream. What is his real speed? Not 7. He moves along the slant, at 5 km/h.

!draw 320 200 ; > 40,160 220,160 G "" ; > 220,160 220,25 O "" ; > 40,160 216,28 K "" ; t 130 182 "rows: 4 km/h" 13 G ; t 262 98 "river: 3" 13 O ; t 108 84 "real: 5" 13 K | Tip to tail: the third side is the sum

Speeds with a direction, forces, displacements: these are **vectors**. Money, mass and temperature have only a size: scalars.

The *triangle law* puts the tail of the second at the tip of the first. The *parallelogram law* draws both from one point; the diagonal is the same sum.

## Components do the work

a = 2î + 3ĵ + 6k̂ means 2 along x, 3 along y, 6 along z. Its magnitude is Pythagoras in space: √(4 + 9 + 36) = 7. Divide by it and you have the **unit vector** in its direction, (2/7)î + (3/7)ĵ + (6/7)k̂. Its components are the *direction cosines* l, m, n, and l² + m² + n² = 1.

| Task | Do |
| from A to B | position of B − position of A |
| vector of length 21 along a | 21 × unit vector |
| are a and b collinear? | is b = λa? |

The first row is reversed by many: it is **end minus start**.

::: Section formula
? P(1, 2, −1), Q(4, −1, 5). R divides PQ in the ratio 2 : 1, inside and outside
Inside: (2q + 1p)/3 = (9, 0, 9)/3
Outside: (2q − 1p)/1 = (7, −4, 11)
= (3, 0, 3) and (7, −4, 11)
:::

The multipliers cross over: with 2 : 1, the 2 goes to the *far* point Q. Check: R is nearer to Q.

## The scalar product: how much of a lies along b?

a · b = |a||b| cos θ, and in components a₁b₁ + a₂b₂ + a₃b₃. The answer is a **number**.

| Sign of a · b | Angle |
| positive | acute |
| 0 | right angle |
| negative | obtuse |

::: Projection of a = 5î + ĵ − k̂ on b = 2î + ĵ + 2k̂
? a · b ÷ |b|
a · b = 10 + 1 − 2 = 9
|b| = √(4 + 1 + 4) = 3
= 3
:::

If you pull a cart with a rope at an angle, only the part of your force along the road does the work. That part is this projection.

::: Three vectors that close
? a + b + c = 0 with |a| = 2, |b| = 3, |c| = √7. Find a · b + b · c + c · a, and the angle between a and b.
Square the sum: 4 + 9 + 7 + 2S = 0, so S = −10
c = −(a + b): square it: 13 + 2(a · b) must be 7, so a · b = −3
cos θ = −3/(2 × 3) = −1/2
= S = −10 and θ = 120°
:::

“Square the sum” is the key to a whole family of questions.

## The vector product: a new direction

a × b is a **vector**, at right angles to both, with the length |a||b| sin θ. That length is the area of the parallelogram on a and b. Turn a screw from a to b: the way it moves is the way a × b points. So b × a = −(a × b), and a × a is the zero vector.

::: a = 3î + ĵ + 2k̂, b = î − ĵ + k̂
? Expand [[|î ĵ k̂; 3 1 2; 1 −1 1|]]
î: 1 × 1 − 2 × (−1) = 3
ĵ, with the minus sign: −(3 × 1 − 2 × 1) = −1
k̂: 3 × (−1) − 1 × 1 = −4
= 3î − ĵ − 4k̂, area √(9 + 1 + 16) = √26
:::

Test it at once with two scalar products: 9 − 1 − 8 = 0 and 3 + 1 − 4 = 0. Both zero, so it is at right angles to both. This ten-second check finds the forgotten minus at ĵ.

For a **triangle** with corners A, B, C take *half* of |AB × AC|. If the diagonals of a parallelogram are given, not the sides, the area is half of |d₁ × d₂| too.

## Which product?

| Question speaks of | Use |
| angle, perpendicular, projection, work | dot |
| area, a vector normal to two others | cross |
| parallel | cross = zero vector |

Two warnings. a · b = 0 does not force a or b to be zero; they may be perpendicular. And from a · b = a · c you cannot cancel a.

## Where it counts

Vectors and three-dimensional geometry together bring 14 marks in 2026–27, and physics uses the same two products from work to the magnetic force. The scalar triple product is no longer in the mathematics list.

**In the park.** Pull a school bag along the floor, once with a low rope and once with a steep one. Feel the difference and explain it with cos θ. At which angle does your whole effort go into lifting?
