## Fold a triangle

Cut out a paper triangle. Fold the top corner down until it touches the bottom side, so that the fold is parallel to that side. The fold is a **midsegment**. It connects the middles of two sides, and it is exactly half as long as the third side.

!geo A=0,0 B=8,0 C=3,5 D=1.5,2.5 E=5.5,2.5 [ABC] AB:16 AC BC DE:8 AD*1 DC*1 CE*2 EB*2 | D and E are the middles of two sides. DE is half of AB, and parallel to it.

If you draw all three midsegments, the triangle falls into four small triangles, all congruent. Each one has half the sides and a quarter of the area.

How can we be sure that it is exactly half, and not only almost? Look at the triangles CDE and CAB. They share the angle at C. CD is half of CA, and CE is half of CB. Two sides in the same ratio and the angle between them equal: the triangles are similar (SAS), with the factor {1/2}. So DE is half of AB as well. And because the angles at D and A are equal corresponding angles, DE is parallel to AB.

::: Which one is doubled?
? D and E are midpoints. DE = 2x + 3 and AB = 7x − 9. Find AB.
The long side is twice the midsegment: 7x − 9 = 2(2x + 3).
7x − 9 = 4x + 6, so x = 5.
= AB = 26, and DE = 13
:::

Write the 2 on the side of the **short** segment. If you are unsure, put in easy numbers: 26 = 2 × 13.

## Fair for two

Two friends live at E and F. Where can they meet so that both walk the same distance? Anywhere on the **perpendicular bisector** of EF.

Two roads meet at a corner. Where can a tree stand so that it is equally far from both roads? Anywhere on the **angle bisector**.

These two sentences are the whole secret of the first two centers.

## Four centers, four questions

| Center | Lines that meet | What is it good for? | Always inside? |
| circumcenter | perpendicular bisectors | equally far from the three **corners** | no |
| incenter | angle bisectors | equally far from the three **sides** | yes |
| centroid | medians | the balance point | yes |
| orthocenter | altitudes | | no |

Read the question and listen for one word. Three houses, three towns, three trees: these are corners, so take the circumcenter. Three roads, three walls, a largest circle that fits inside: these are sides, so take the incenter. "Balance" is always the centroid.

::: A fire station
? Three towns are the corners of a triangle. A fire station shall have the same distance to all three. Where should it be built?
Same distance to corners.
= at the circumcenter, where the perpendicular bisectors of the sides meet
:::

If the triangle is obtuse, this point lies outside. In a right triangle, it is exactly the middle of the hypotenuse. That is a beautiful fact: the middle of the hypotenuse is equally far from all three corners. And the orthocenter of a right triangle is the corner with the right angle, because two of the altitudes are simply the legs.

## Two parts and one part

A median runs from a corner to the middle of the opposite side. The centroid G divides it into a long and a short part, 2 to 1. The long part is at the **corner**.

!geo A=0,0 B=6,0 C=3,5.4 M=3,0 G=3,1.8 [ABC] AB AC BC ~CM AM*1 MB*1 | CG is twice as long as GM. If CM = 9, then CG = 6 and GM = 3.

Think of three equal pieces: two of them from the corner to G, one from G to the side.

::: From one piece to all
? G is the centroid, and AG = 14. How long is the median AM?
AG is two pieces, so one piece is 7.
= AM = 3 × 7 = 21
:::

Many people calculate {2/3} of 14 here. But 14 already **is** the {2/3}. Before you multiply, say which segment is the whole.

On a coordinate plane, the centroid is the average of the three corners. For (0, 0), (6, 0), and (3, 9), it is (3, 3).

## Will it close?

Take three sticks: 4, 5, and 12 inches. Lay down the 12. The other two cannot reach each other, because 4 + 5 is only 9. With 4, 8, and 12 they just touch, but they lie flat. So the two **shorter** sides must together be longer than the longest one. One test is enough.

::: Which third side is possible?
? Two sides are 6 and 14. What can the third side be?
Longer than 14 − 6 = 8, or it does not reach.
Shorter than 14 + 6 = 20, or it is too long.
= more than 8 and less than 20
:::

The numbers 8 and 20 themselves are not allowed. If the question asks for whole numbers, the possible sides are 9 to 19, which are 11 numbers.

## Big angle, big side

Open a pair of scissors wider, and the tips move farther apart. In a triangle it is the same: the longest side lies **opposite** the largest angle, never next to it.

::: Put the sides in order
? ∠A = 48°, ∠B = 71°. Order the sides from the shortest to the longest.
∠C = 180 − 48 − 71 = 61.
Order of the angles: A, C, B.
The opposite sides: BC, AB, AC.
= BC < AB < AC
:::

The side opposite ∠A is the one **without** the letter A in its name. With this little trick you do not even need a drawing.
