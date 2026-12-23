## Three squares

The theorem is not about letters. It is about **areas**. Draw a square on each side of a right triangle. The two small squares together are exactly as large as the big one.

!pyth 4 3 | 16 small tiles and 9 small tiles are just enough to cover the big square with 25.

So a^2 is a real square that you can color in. And the last step, the square root, only asks: if the big square has 25 tiles, how long is its side?

This helps against the most common mistake. The **areas** can be added, but the lengths cannot. 3 + 4 is 7, and that is the way around the corner. The direct way has to be shorter.

## First find the longest side

Before you write anything down, look for the right angle. The side across from it is the hypotenuse. It never touches the right angle, and it is always the longest one. Put a big c on it.

Now there are only two cases.

| You are looking for | Do this |
| the hypotenuse (the longest side) | add the squares |
| one of the legs | subtract from the largest square |

::: Look for the longest side
? The legs are 9 cm and 12 cm. How long is the hypotenuse?
81 + 144 = 225.
√225 = 15.
= 15 cm
:::

::: Look for a leg
? The hypotenuse is 25 ft, and one leg is 24 ft. How long is the other leg?
625 − 576 = 49.
√49 = 7.
= 7 ft
:::

After each answer, check: is the hypotenuse the longest one? If a leg comes out longer than c, you have added instead of subtracted.

## Families of triangles

If you know 3, 4, 5, you know many more. Multiply all three by the same number, and it is still a right triangle: 6, 8, 10, or 9, 12, 15, or 30, 40, 50.

So look for a common factor first. For legs of 27 and 36, both are multiples of 9: 3 × 9 and 4 × 9. The hypotenuse is 5 × 9 = 45, without a single square. The same trick works with 5, 12, 13 and with 8, 15, 17.

## When the root does not come out even

::: Between two whole numbers
? The legs are 5 m and 7 m. How long is the hypotenuse, to the nearest tenth?
25 + 49 = 74.
8 × 8 = 64 and 9 × 9 = 81, so it is between 8 and 9.
8.6 × 8.6 = 73.96. That is very close.
= √74, or about 8.6 m
:::

## Is the corner square?

The theorem works backwards, too. If a^2 + b^2 = c^2, there must be a right angle. Builders use this to check the corners of a house: they measure 3 feet along one wall and 4 feet along the other. If the distance between the two marks is exactly 5 feet, the corner is square.

::: Three sticks
? Do sticks of 7, 9, and 12 inches make a right triangle?
The longest one is 12, and 144 is its square.
49 + 81 = 130.
130 is less than 144.
= No, the angle is larger than a right angle
:::

You must compare with the **longest** side. And if the two smaller squares are more than the largest one, the angle is smaller than 90°.

## Find the hidden triangle

In most word problems nobody says "right triangle". You have to see it. Look for a wall and a floor, for north and east, or for the corner of a rectangle.

::: The ladder
? A 13-foot ladder leans against a wall. Its foot is 5 feet away from the wall. How high does it reach?
The wall and the floor make the right angle, so the ladder is the hypotenuse.
169 − 25 = 144, and √144 = 12.
= 12 feet
:::

::: The screen
? A TV is sold as a "50-inch TV". This is the diagonal. The screen is 40 inches wide. How high is it?
2,500 − 1,600 = 900, and √900 = 30.
= 30 inches
:::

::: An isosceles triangle
? A tent has two sloping sides of 10 ft, and it is 12 ft wide. How high is it in the middle?
The height cuts the triangle into two equal right triangles.
Each one has a bottom side of 6 ft, not 12.
100 − 36 = 64, and √64 = 8.
= 8 ft
:::

## Into the third dimension

::: Does the fishing rod fit?
? A box is 12 in. long, 9 in. wide, and 8 in. high. How long is the longest rod that fits inside?
First the diagonal of the bottom: 144 + 81 = 225, so 15.
Now a new triangle stands upright: legs 15 and 8.
225 + 64 = 289, and √289 = 17.
= 17 inches
:::

You use the theorem two times. Draw the bottom of the box first, and then the triangle that stands on its diagonal. If you see that √225 is squared again at once, you can save a step: 144 + 81 + 64 = 289.
