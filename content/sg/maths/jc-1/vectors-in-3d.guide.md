## Up into the third dimension

A drone over Marina Bay is 40 m east, 30 m north and 120 m above you. How far away is it? √(40^2 + 30^2 + 120^2) = 130 m. One more component, and all you learned at O-Level goes on.

In H2 you write [[40; 30; 120]] or 40**i** + 30**j** + 120**k**, where **i**, **j**, **k** are the unit vectors along the three axes. Vectors are among the topics with the most marks in Paper 1. This unit gives you the foundation: length, unit vectors, collinear points, ratio. Lines and planes stand on it.

## Length and unit vectors

|v| = √(x^2 + y^2 + z^2): Pythagoras on the floor, then once more upwards.

A **unit vector** has length 1. You get it by dividing: {v//|v|}. It is a pure direction. So a vector with a given length is easy:

::: Given length
? Find the vectors of length 21 parallel to 2i − 3j + 6k.
|v| = √(4 + 9 + 36) = 7
21 ÷ 7 = 3
= 6i − 9j + 18k and −6i + 9j − 18k
:::

"Parallel" allows both directions. "In the direction of" allows only one.

## The ratio theorem

If P divides AB in the ratio λ : μ, then

**OP = {μ a + λ b//λ + μ}**

::: Proof
? AP : PB = λ : μ. Express OP.
OP = a + {λ//λ + μ}(b − a)
= {(λ + μ)a + λb − λa//λ + μ}
= {μ a + λ b//λ + μ}
:::

The weights are "crosswise": the point nearer to B gets more of b. For the midpoint both are 1.

::: Use it
? A(1, −2, 4), B(6, 8, −1). P divides AB in the ratio 2 : 3. Find P.
{3a + 2b//5}
x: {3 + 12//5} = 3, y: {−6 + 16//5} = 2, z: {12 − 2//5} = 2
= P(3, 2, 2)
:::

## Collinear points

Three points are collinear if AB = kAC **and** A is common. In three dimensions you have to check three ratios.

::: Find the unknowns
? A(2, 1, −3), B(5, 7, 0), C(p, q, 4) are collinear. Find p and q.
AB = [[3; 6; 3]], AC = [[p − 2; q − 1; 7]]
k = {7/3}
p − 2 = 7, q − 1 = 14
= p = 9, q = 15
:::

## A look ahead: the two products

The syllabus goes on with two ways to multiply vectors. You should know what each is **for**.

| | Scalar product a · b | Vector product a × b |
| result | a number | a vector |
| size | ∣a∣ ∣b∣ cos θ | ∣a∣ ∣b∣ sin θ |
| calculate | x₁x₂ + y₁y₂ + z₁z₂ | see MF27 |
| used for | angles, projections, "perpendicular?" | normal vectors, areas |

::: Angle
? Find the angle BAC for A(1, 0, 2), B(3, 1, 4), C(1, 2, 2).
AB = [[2; 1; 2]], AC = [[0; 2; 0]]
AB · AC = 0 + 2 + 0 = 2. Lengths 3 and 2
cos θ = {2/6}
= 70.5° (1 d.p.)
:::

Both vectors must start at the corner A. With BA and AC you would get the exterior angle.

a · b = 0 means perpendicular (if neither is the zero vector). This is the shortest test for a right angle in all of mathematics.

::: Area
? Find the area of that triangle.
{1/2}|AB||AC| sin θ, sin θ = √(1 − {1/9}) = {√8//3}
{1/2} × 3 × 2 × {√8//3}
= √8 = 2.83 units²
:::

This is {1/2}|AB × AC|.

## Prove geometry with letters

::: Rhombus
? OABC is a rhombus with OA = a, OC = c. Prove that its diagonals are perpendicular.
OB = a + c, AC = c − a
(a + c) · (c − a) = a · c − a · a + c · c − c · a
= |c|^2 − |a|^2, and this is zero, since the sides are equal
= so OB is perpendicular to AC
:::

Note a · a = |a|^2. In a proof with general vectors, components are a detour. Work with the rules.

## Notation costs marks

Write a tilde or line below each vector by hand. |a| is a number, a is a vector: "a = 5" is nonsense. Do not write {a//b} for vectors; there is no division.

## Common mistakes

1. −3 squared as −9 under the root
2. Ratio theorem with the weights the wrong way round
3. Coordinates (3, 2, 2) given when the question asks for a position vector 3i + 2j + 2k

## Check yourself

1. Find a unit vector in the direction of 4i − 4j + 7k.
2. |ti + 2j − tk| = 6. Find t.
3. M is the midpoint of AB with A(3, −1, 5) and M(4, 2, 2). Find B.
4. Are 2i − j + 3k and i + 5j + k perpendicular?

*(1: {1/9}(4i − 4j + 7k). 2: ±4. 3: (5, 5, −1). 4: 2 − 5 + 3 = 0, yes)*

