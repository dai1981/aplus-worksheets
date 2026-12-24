## Pythagoras on a grid

How far is it from A(1, 2) to B(7, 10)? You can't count little squares on a slanted line. But you can walk around: 6 to the right, 8 up. A right triangle! 36 + 64 = 100. The distance is 10.

!draw 480 260 ; - 130,220 310,220 #2b2b2b 2.4 ; - 310,220 310,30 #2b2b2b 2.4 ; - 130,220 310,30 #006633 3.4 ; r 294 204 16 16 none+#2b2b2b 0 ; o 130 220 5 #2b2b2b+#2b2b2b 0 ; o 310 30 5 #2b2b2b+#2b2b2b 0 ; o 310 220 5 #2b2b2b+#2b2b2b 0 ; o 220 125 6 #d98a1f+#d98a1f 0 ; t 78 226 "A(1, 2)" 18 #2b2b2b ; t 366 36 "B(7, 10)" 18 #2b2b2b ; t 362 226 "C(7, 2)" 18 #2b2b2b ; t 172 112 "M(4, 6)" 18 #d98a1f ; t 220 246 "6" 20 #2b2b2b ; t 330 130 "8" 20 #2b2b2b ; t 262 110 "10" 20 #006633 | A to C is 6, C to B is 8. The way straight across is 10. M is exactly halfway.

That's the whole **length formula**. Nothing new, only written with letters:

d = √((x₂ − x₁)^(2) + (y₂ − y₁)^(2))

::: With negatives
? From (−3, 4) to (5, −2)
Across: 5 − (−3) = 8
Down: −2 − 4 = −6
64 + 36 = 100
= 10
:::

After squaring there are only positive numbers. So it doesn't matter which point comes first. If you have something negative under the root, you've made a mistake.

## Halfway is an average

Halfway between 1 and 7 is 4: (1 + 7) ÷ 2. The **midpoint** does this twice, once for x, once for y:

M = ({x₁ + x₂//2}, {y₁ + y₂//2})

**Plus** for the midpoint, **minus** for the length. If you mix them up: for the middle you want an average, for the distance a difference.

::: The other end
? M(2, −1) is the midpoint of AB. A is (−4, 3). Where's B?
From A to M: 6 right, 4 down
The same again from M
= B(8, −5)
:::

You don't need a formula for that. Just take the same step once more.

## Exact or rounded?

From (0, 0) to (4, 6): 16 + 36 = 52. √52 = √4 × √13 = 2√13. That's *exact*. 7.21 is rounded. In a proof you need the exact one: 2√13 and √52 are the same, but does 7.2 equal 7.21? Take out the biggest square: 4, 9, 16, 25...

## What kind of triangle?

::: Prove it
? P(1, 1), Q(5, 3), R(3, 7)
PQ: 16 + 4 = 20
QR: 4 + 16 = 20
PR: 4 + 36 = 40
= Two sides equal, and 20 + 20 = 40: isosceles *and* right
:::

You don't even need the roots! If the squares are equal, the lengths are equal.

With length, slope and midpoint you can prove nearly everything about a shape:

| To show | Use |
| equal sides | length |
| parallel, right angle | slope |
| diagonals bisect each other | midpoint |

## Where to build?

Two villages, V(2, 3) and W(10, 7), on a map with 1 unit = 1 km. A rescue station is to be equally far from both. The midpoint, (6, 5), works. But there's a lake! Any point on the **perpendicular bisector** is equally far from both. Slope of VW: {4/8} = {1/2}, so the new slope is −2, through (6, 5): y = −2x + 17. Try (5, 7): to V 9 + 16 = 25, to W 25 + 0 = 25. Both 5 km.

## The middle of Ontario

Find the latitude and longitude of your town and of your grandparents' home, or of two cities. Average both numbers. Where's the midpoint? A field, a lake, a doughnut shop? You've found the fairest place for a family picnic. (For very long distances the Earth's curve spoils the calculation a bit.)

## For grown-ups in Ontario

MPM2D wants students to *develop* the formulas for midpoint and length, not only to use them. That's why the walk around the right triangle comes first. A sketch on squared paper isn't for beginners only. It finds sign mistakes in seconds.
