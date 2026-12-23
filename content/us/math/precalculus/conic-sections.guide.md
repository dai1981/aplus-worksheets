## One flashlight, four curves

Hold a flashlight straight against a wall: you see a circle. Tilt it a little: an ellipse. Tilt it more, until the upper edge of the light is parallel to the wall: a parabola. Even more: one branch of a hyperbola. The light is a cone, and the wall cuts through it. That is where the name comes from.

## Gardeners draw ellipses

Put two sticks into the ground, tie a long string to both, pull it tight with a pen, and walk around. The two sticks are the **foci**. At every point, the two pieces of string together are equally long.

!fn -6.6 6.6 -6 6 2 2 c:5*cos(t);3*sin(t)@0:2*pi -4,0 4,0 | {x^2//25} + {y^2//9} = 1. The foci are at −4 and 4, and the string is 10 long.

How long is the string? Stand at the right end, at (5, 0). It is 1 to the right focus and 9 to the left one: 10. This is 2a, the whole width.

And where are the foci? Stand at the top, at (0, 3). There both pieces are equally long, 5 each. The right triangle has the legs 3 and c, and the hypotenuse is 5. So c^2 = 25 − 9 = 16. That is the reason for the minus in **c^2 = a^2 − b^2**. You do not need to learn it if you see this triangle.

### From the string to the equation

Can we find the equation with only the string? The foci are (−c, 0) and (c, 0). Call the distance from (x, y) to the right focus R, and the distance to the left one L. The rule is L + R = 2a.

1. L = 2a − R. Square both sides: L^2 = 4a^2 − 4aR + R^2.
2. By the distance formula, L^2 − R^2 = (x + c)^2 − (x − c)^2 = 4cx. The y^2 cancels.
3. So 4cx = 4a^2 − 4aR. Divide by 4 and sort: aR = a^2 − cx.
4. Square again, with R^2 = (x − c)^2 + y^2: a^2x^2 − 2a^2cx + a^2c^2 + a^2y^2 = a^4 − 2a^2cx + c^2x^2.
5. The terms −2a^2cx cancel. Sort: (a^2 − c^2)x^2 + a^2y^2 = a^2(a^2 − c^2).
6. Call a^2 − c^2 by a shorter name, b^2, and divide by a^2b^2.

What is left is {x^2//a^2} + {y^2//b^2} = 1. The letter b is not an extra invention. It is only a short name for what appears in step 5, and it turns out to be half of the height.

For a hyperbola, start with L − R = 2a. The steps are the same, but now c is larger than a, so a^2 − c^2 is negative. You call it **−b^2**, and that is how the minus gets into the equation.

::: Read an ellipse
? Find the center, the ends of the long axis, and the foci of {(x − 2)^2//9} + {(y + 1)^2//25} = 1.
Center: (2, −1).
25 is larger and stands below y: the ellipse is **tall**. a = 5.
Ends: (2, 4) and (2, −6).
c^2 = 25 − 9 = 16, so c = 4.
= foci (2, 3) and (2, −5)
:::

Always take the root. The number below is a^2, not a. And the signs in the parentheses are reversed, as with circles.

## Hyperbola: the difference counts

Now it is not the sum of the distances that is constant, but the difference. The equation has a minus, and the curve has two pieces.

!fn -8.8 8.8 -8 8 2 2 c:3/cos(t);4*tan(t)@-1.1:1.1 ~4/3*x ~-4/3*x c:-3/cos(t);4*tan(t)@-1.1:1.1 5,0 -5,0 | {x^2//9} − {y^2//16} = 1, with its foci at ±5. The dashed lines are the asymptotes.

::: Three questions
? Find the vertices, the foci, and the asymptotes of {x^2//9} − {y^2//16} = 1.
x^2 is positive, so it opens left and right. a = 3.
c^2 = 9 + 16 = 25, so c = 5.
Slopes: up 4, right 3.
= (±3, 0), (±5, 0), y = ±{4/3}x
:::

What decides is not the larger number, but **which one has the plus**. {y^2//4} − {x^2//100} = 1 opens up and down, although 100 is larger.

To draw it: make a rectangle that is 3 to each side and 4 up and down. Its diagonals are the asymptotes. The curve starts at the vertices and leans toward the diagonals.

Here c^2 = a^2 **+** b^2. The foci of a hyperbola lie outside, beyond the vertices, so c must be larger than a. In an ellipse they lie inside, so c is smaller. This tells you every time which sign you need.

## Parabola: equally far from a point and a line

::: Find p
? Where are the focus and the directrix of (y − 1)^2 = 12(x + 2)?
4p = 12, so p = 3.
y is squared: it opens to the side, and 12 is positive: to the right.
Vertex: (−2, 1).
= focus (1, 1), directrix x = −5
:::

The focus always lies **inside** the curve, and the directrix outside, equally far from the vertex.

## Which one is it?

If the equation is in the long form, look only at the squares.

| The squares | Curve |
| only one of them | parabola |
| both, same number in front | circle |
| both, same sign, different numbers | ellipse |
| both, different signs | hyperbola |

::: Clean it up
? Which curve is 4x^2 + 9y^2 − 16x + 18y − 11 = 0?
Same sign, different numbers: an ellipse. Complete the square:
4(x^2 − 4x + **4**) + 9(y^2 + 2y + **1**) = 11 + **16** + **9** = 36.
Divide by 36.
= {(x − 2)^2//9} + {(y + 1)^2//4} = 1
:::

You added 4 in the parentheses, but there is a 4 in front of them. So on the right side it is 16. This is the trap in every problem of this kind.

## Where they hide

- **Parabola**: all rays that come in parallel meet at the focus. So satellite dishes have their receiver there. A dish that is 80 cm wide and 10 cm deep: x^2 = 4py with (40, 10) gives 1,600 = 40p, so p = 40 cm.
- **Ellipse**: whatever starts at one focus arrives at the other one. In some domes you can hear a whisper from the other end of the hall. Doctors use it to destroy kidney stones: the shock wave starts at one focus, and the stone lies at the other one.
- **Hyperbola**: a ship hears the signals of two stations at different times. The difference tells it on which hyperbola it is. With two pairs of stations it knows where the curves cross. Before GPS, ships and planes really found their way like this.

And the Earth? It moves around the sun on an ellipse, and the sun stands in **one of the foci**, not in the center. In the other focus there is nothing at all.
