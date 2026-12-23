## One more letter

**i** to the right, **j** forward, **k** up. Everything you’ve learnt about vectors stays the same. You just do it three times instead of twice.

::: Why the length has three squares
? How long is a**i** + b**j** + c**k**?
First on the floor: d² = a² + b² (Pythagoras)
Now stand up: the floor line d and the height c form a right angle.
Length² = d² + c²
= √(a² + b² + c²) ∎
:::

!draw 430 200 ; p L+B 60,150 220,150 290,105 130,105 ; - 60,150 290,105 B 3 ; - 290,105 290,25 R 3 ; - 60,150 290,25 O 3 ; ~ 220,150 290,105 G 2 ; t 165 114 "d" 15 B ; t 304 66 "c" 15 R ; t 165 76 "length" 14 O ; t 140 168 "a" 15 ; t 268 138 "b" 15 | Pythagoras on the floor, and Pythagoras once more upwards.

::: The drone
? A drone hovers at (120**i** − 50**j** + 30**k**) m from you. How far is that?
√(14,400 + 2,500 + 900)
= About 133 m
:::

c isn’t "the most important" because it’s the height. Whether you turn a box round or not, its diagonal stays the same length.

## A direction in space

Unit vector = vector ÷ its length. Just like in Year 12.

::: At a given speed
? A plane flies at 90 m/s in the direction 2**i** − **j** + 2**k**. Find its velocity.
Length: √(4 + 1 + 4) = 3
{90/3} = 30
= (60**i** − 30**j** + 60**k**) m/s
:::

::: The angle with an axis
? Which angle does 2**i** − **j** + 2**k** make with **k**, the vertical?
In the right-angled triangle: cos θ = {2/3}
= 48.2°
:::

For **i**, **j** and **k** it’s always the same: the component divided by the length.

## Position vectors

**AB** = **b** − **a**. That’s *end minus start*, for each component.

::: On one line?
? A (1, 2, 3), B (3, 5, 4), C (7, 11, 6)
**AB** = 2**i** + 3**j** + **k**
**BC** = 4**i** + 6**j** + 2**k** = 2**AB**
= Parallel, and B is on both: they lie on a line
:::

You need *both* sentences. Two parallel vectors can also lie on two different lines, like rails.

::: The missing corner
? ABCD is a parallelogram with A (1, 0, 2), B (4, 1, 3), C (6, 5, 1). Find D.
**AD** = **BC** = 2**i** + 4**j** − 2**k**
= D (3, 4, 0)
:::

Check with the diagonals: they bisect each other. The middle of AC is (3.5, 2.5, 1.5), and so is that of BD ✓. (Many people take ABDC by mistake. The letters go *round*.)

::: Finding a number
? |p**i** + 2**j** + (p + 1)**k**| = 3
p² + 4 + p² + 2p + 1 = 9
p² + p − 2 = 0
= p = 1 or p = −2
:::

If you compare coefficients, 3**i** + a**j** = b**i** − 4**j** gives you two equations at once: b = 3 and a = −4. That works only because **i**, **j** and **k** point in really different directions.

## Which kind of triangle?

::: Sides first
? P (2, 1, 0), Q (4, 2, 2), R (1, 3, 2)
**PQ** = (2, 1, 2): 3. **PR** = (−1, 2, 2): 3. **QR** = (−3, 1, 0): √10
PQ = PR: isosceles.
9 + 9 isn’t 10, so there’s no right angle at P.
cos P = {9 + 9 − 10//18} = {4/9}
= Isosceles, with 63.6° at P
:::

There’s no formula for the angle at this level, but you’ve got the cosine rule. You’ll learn the *scalar product* in Further Maths. It’s a shortcut for exactly this.

## Forces

::: In balance
? Three forces keep a particle at rest: **F** = 3**i** − 2**j** + 5**k**, **G** = −**i** + 6**j** + 2**k**, and **H**. Find **H**.
The sum has to be **0**.
= **H** = −2**i** − 4**j** − 7**k**
:::

::: Or not in balance
? Only **F** and **G** act, and the mass is 2 kg. How large is the acceleration?
**F** + **G** = 2**i** + 4**j** + 7**k**, ÷ 2
√(1 + 4 + 12.25)
= About 4.15 m/s²
:::

## The angle inside a gas

Methane, the gas in your cooker, has one carbon atom and four hydrogen atoms around it. They repel each other, and so they sit as far apart as possible. Where? In four corners of a cube, so that no two of them share an edge. With the carbon at the origin: (1, 1, 1), (1, −1, −1), (−1, 1, −1) and (−1, −1, 1).

::: What’s the angle between two of them?
? Take the first two.
Both have the length √3. The difference: (0, 2, 2), so √8
cos θ = {3 + 3 − 8//6} = −{1/3}
= 109.5°
:::

You’ll find this number in every chemistry book. There they tell you to learn it by heart. You can now *calculate* it, in three lines. It’s in the shape of diamonds, and in the bubbles of foam, where the edges of the soap films meet at exactly this angle.
