## Adding means walking on

Walk ⟨4, 1⟩, and from there ⟨−1, 3⟩. Where are you, seen from the start? 4 − 1 = 3 to the right and 1 + 3 = 4 up. So the sum is ⟨3, 4⟩.

!geo O=0,0 -A=4,1 -B=3,4 OA>>:u AB>>:v ~OB>> | Put the second arrow at the tip of the first one. The dashed arrow is the sum.

The order makes no difference. If you walk v first and then u, you arrive at the same place on the other side of the parallelogram.

But do not add the lengths! u is √17 = 4.12 long and v is √10 = 3.16. The sum has the length 5, and not 7.28. You took a detour, and the dashed line is the shortcut. Only if both arrows point in the same direction do the lengths add up.

## Subtracting means turning around

u − v is u + (−v): turn the second arrow around, and walk on. There is another picture, too: if both arrows start at the same place, then u − v leads from the tip of v to the tip of u.

::: A mixture
? u = ⟨2, −5⟩ and v = ⟨−4, 3⟩. Find 3u − 2v.
3u = ⟨6, −15⟩ and 2v = ⟨−8, 6⟩.
6 − (−8) = 14, and −15 − 6 = −21.
= ⟨14, −21⟩
:::

Finish the multiplications first, then subtract. Minus a minus is where the errors sit.

## A number in front

2v is twice as long, {1/2}v is half as long, and −v points backward. The direction (except for turning around) never changes. So two vectors are **parallel** if one is a multiple of the other. ⟨6, −9⟩ and ⟨−4, 6⟩ are: divide ⟨6, −9⟩ by 3 and multiply by −2.

## Length exactly 1

Sometimes you only need the direction. Then shrink the vector to the length 1.

::: Divide by the length
? Find a vector of length 20 in the direction of ⟨−3, 4⟩.
Length: 5. Unit vector: ⟨−{3/5}, {4/5}⟩.
Now times 20.
= ⟨−12, 16⟩
:::

Check: √(144 + 256) = 20. This trick is used in every video game. The figure should run at the same speed, no matter whether you press "right" or "right and up". Without the unit vector it would run 1.41 times as fast diagonally, and in some old games it really does.

The vectors i = ⟨1, 0⟩ and j = ⟨0, 1⟩ are only another way of writing. 7i − 2j is ⟨7, −2⟩. This i has nothing to do with √−1.

## The dot product: how much do they agree?

Multiply the first numbers, multiply the second numbers, add. The result is **one number**, and not a vector.

⟨3, 4⟩ · ⟨5, −2⟩ = 15 − 8 = 7

What does this number tell you?

| Dot product | The two arrows |
| positive | point more or less the same way |
| 0 | are perpendicular |
| negative | point more or less against each other |

::: Find the missing number
? For which k are ⟨k, 6⟩ and ⟨4, −2⟩ perpendicular?
4k − 12 = 0.
= k = 3
:::

A quick way to a perpendicular vector: swap the two numbers and change **one** sign. For ⟨5, 2⟩, it is ⟨−2, 5⟩. Dot product: −10 + 10 = 0.

## The angle between them

cos θ = {u · v//‖u‖‖v‖}

::: Three numbers, then a fraction
? Find the angle between ⟨3, 4⟩ and ⟨5, −2⟩.
Dot product: 7. Lengths: 5 and √29.
cos θ = 7 ÷ (5 × 5.385) = 0.26.
= about 74.9°
:::

If the cosine comes out larger than 1, you have forgotten a root or multiplied wrongly. This is a free check.

## Work

Physics needs exactly this number. If you push a box with the force F and it moves along d, then the work is F · d. If you push in the direction in which it moves, it counts fully. If you push at a right angle to it, you get tired, but the dot product is 0. Carrying a heavy bag across a flat room is, in the sense of physics, no work at all. Tell this to your parents after shopping.

## Several forces

::: Tug of war with three ropes
? Forces pull on a ring: ⟨30, 40⟩, ⟨−50, 10⟩, and ⟨5, −35⟩ N. What is the resultant?
Right-left: 30 − 50 + 5 = −15. Up-down: 40 + 10 − 35 = 15.
Length: √450 = 21.2. Direction: left and above, 135°.
= 21.2 N at 135°
:::

Which fourth force would hold the ring still? Exactly the opposite one: ⟨15, −15⟩. If nothing moves, all forces add up to ⟨0, 0⟩. Engineers calculate bridges with this sentence, joint by joint.

If the forces are given with angles, there is one more step at the beginning: change each of them to components. You can never add angles, and you can never add lengths. You can only add components.
