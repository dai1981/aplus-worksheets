## Proving things without a protractor

Someone gives you four points: A(1, 1), B(6, 2), C(7, 5) and D(2, 4). On squared paper they look like a parallelogram. Looking is not proof. Coordinate geometry lets you settle it with subtraction.

!xy4 8 A,1,1 - B,6,2 - C,7,5 - D,2,4 - ,1,1 | Is it exactly a parallelogram, or only nearly?

From A to B you go 5 right and 1 up. From D to C you also go 5 right and 1 up. So AB and DC are parallel **and** equal. That is enough: ABCD is a parallelogram.

You can get the same result another way. The midpoint of AC is (4, 3) and the midpoint of BD is (4, 3). The diagonals bisect each other, and only a parallelogram does that.

## Four tools and what each one proves

| Tool | Formula | Use it to show |
| slope | {y_2 − y_1//x_2 − x_1} | parallel, perpendicular, in one line |
| length | √((x_2 − x_1)^2 + (y_2 − y_1)^2) | equal sides, isosceles, radius |
| midpoint | average the x’s, average the y’s | diagonals that bisect |
| equation | y − y_1 = m(x − x_1) | a point is on a line, or where lines cross |

These are printed in the *Formulae and Tables* booklet, so spend your effort on choosing the right one. The length formula is only Pythagoras with subtraction inside.

## Slopes that make a right angle

Take a line with slope 2 over 3: three across, two up. Turn the page a quarter turn. “Three across” becomes “three up” and “two up” becomes “two back”. The new slope is 3 over −2.

So the slope turns upside down and changes sign. Multiply the two slopes and you always get −1.

::: Perpendicular through a point
? Find the equation of the line through (4, −1) perpendicular to 2x − 3y = 6.
Get the slope first: 3y = 2x − 6, so the slope is {2/3}.
Perpendicular slope: −{3/2}
y + 1 = −{3/2}(x − 4)
Multiply by 2: 2y + 2 = −3x + 12
= 3x + 2y = 10
:::

Test the point: 3 × 4 is 12, take away 2 leaves 10. It is on the line.

## Three ways to write one line

| Form | What you can read off |
| y = mx + c | slope m and y-intercept c |
| y − y_1 = m(x − x_1) | slope m and a point |
| ax + by + c = 0 | neat whole numbers; slope is −a over b |

To draw a line quickly, find where it cuts the axes. Put y = 0 to get the x-axis crossing, and x = 0 for the y-axis. In 3x + 2y = 10 that gives ten thirds on the x-axis and 5 on the y-axis.

**Watch which letter is zero.** On the x-axis your height is nothing, so y is 0. Swapping them is the most common slip on this topic.

## A meeting point

::: Where should the kiosk go?
? Two straight paths in a park follow y = 2x − 1 and x + y = 8. A kiosk is to stand where they cross. Where is that?
Replace y in the second line: x + 2x − 1 = 8
3x = 9, so x = 3
y = 2 × 3 − 1 = 5
= (3, 5)
:::

The crossing point satisfies both equations. Geometry has turned into simultaneous equations, and the reverse is true as well: every pair of simultaneous equations is a picture of two lines.

## Are three points in line?

Work out the slope from A to B and the slope from B to C. If they are equal, the points are collinear, because both pieces share B. Slopes 1 and {5/4} are close, but close does not count. In a drawing you would never see the difference, and that is the whole reason for using numbers.

## Slips worth a check

- **Subtracting in a different order on top and bottom.** If you start with the second y, start with the second x.
- **Minus a minus.** From −3 to 4 is 4 − (−3), which is 7.
- **Slope of a vertical line.** The run is 0 and you cannot divide by 0. It has no slope, and its equation looks like x = 4.

## Check yourself

1. Is the triangle with corners (0, 0), (4, 2) and (3, 4) right-angled?
2. The midpoint of PQ is (2, 5) and P is (−1, 3). Find Q.
3. Does the point (6, −4) lie on 3x + 2y = 10?

*Answers: 1. Yes. The slopes from (4, 2) are one half and −2, and their product is −1. 2. (5, 7). 3. Yes, because 18 − 8 is 10.*
