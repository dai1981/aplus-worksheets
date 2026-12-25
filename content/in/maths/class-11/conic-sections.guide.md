## Shine a torch at the wall

In a dark room, hold a torch straight at the wall: the edge of the light is a circle. Tilt it a little: the circle stretches to an ellipse. Tilt until the upper edge of the beam runs parallel to the wall: a parabola, open at the far end. Tilt still more: one branch of a hyperbola. The beam is a cone and the wall is a plane, so with one torch you have seen all the **conic sections**.

If the plane passes through the very tip of the cone you get only a point, a line, or two crossing lines. These are called degenerate conics, and the curriculum asks you to name them.

## One question behind all equations

Each curve is a rule about **distance**. Write the rule with the distance formula, square, tidy up, and the standard equation appears.

| Curve | Rule for the moving point P |
| circle | distance from C is always r |
| parabola | distance from F = distance from a line |
| ellipse | PF₁ + PF₂ is constant, 2a |
| hyperbola | difference of PF₁ and PF₂ is constant, 2a |

## The parabola from its rule

::: Focus (a, 0), directrix x = −a
? P(x, y) with PF = distance from the line
√((x − a)² + y²) = x + a
Square: x² − 2ax + a² + y² = x² + 2ax + a²
= y² = 4ax
:::

So in y² = 12x the number 12 is 4a, and a = 3: focus (3, 0), directrix x = −3, latus rectum 12.

Which way does it open? The letter **without** the square shows the axis, and its sign shows the direction. x² = −8y opens downwards, along the negative y-axis, with focus (0, −2).

!fn -2 6 -5 5 1 1 c:t^2/4;t@-4.8:4.8 x=-1 F,1,0 P,4,4 | y² = 4x: P(4, 4) is 5 away from F and 5 away from the line x = −1

::: The arch
? A parabolic arch with a vertical axis is 10 m high and 5 m wide at the base. How wide is it 2 m below the top?
Top at the origin, opening downwards: x² = −4ay
The base point (2.5, −10): 6.25 = 40a, so 4a = 0.625
At y = −2: x² = 0.625 × 2 = 1.25, x ≈ 1.118
= About 2.24 m wide
:::

The choice of the origin at the vertex did most of the work. Make it your first step in every arch, bridge and dish-antenna question.

## The ellipse: a gardener’s string

Two nails, a loop of string, a stick: gardeners mark oval flower beds like that. The nails are the foci; the string keeps PF₁ + PF₂ constant.

!fn -6 6 -4 4 1 1 c:5*cos(t);3*sin(t)@0:2*pi c:4*(1-t);3*t@0:1 c:-4*(1-t);3*t@0:1 F1,-4,0 F2,4,0 ^B,0,3 | x²/25 + y²/9 = 1: from B each piece of string is 5 long

Look at B, the end of the short axis. By symmetry both pieces of string are equal, a each. The triangle O F₂ B has the sides c, b and the hypotenuse a. Hence **a² = b² + c²**, and you need not learn it.

::: Read an ellipse
? x²/16 + y²/25 = 1
The larger number 25 is under y², so the major axis is along the y-axis
a = 5, b = 4, c = √(25 − 16) = 3
Vertices (0, ±5), foci (0, ±3), e = 3/5
= Latus rectum 2b²/a = 32/5
:::

If the equation is 36x² + 4y² = 144, divide by 144 first: x²/4 + y²/36 = 1. The right side has to be 1 before you read anything.

The eccentricity e = c/a says how flat it is. e = 0 is a circle. The orbit of the Earth has e ≈ 0.017; drawn in your notebook it would look like a perfect circle.

## The hyperbola: now a plus

Here c is the largest: c² = a² + b² and e > 1. And the axis is decided by the **sign**, not by the size of the number.

::: 9y² − 4x² = 36
? Bring it into standard form
Divide by 36: y²/4 − x²/9 = 1
y² has the plus: the curve opens up and down, a = 2, b = 3
c = √(4 + 9) = √13
= Vertices (0, ±2), foci (0, ±√13), e = √13/2
:::

Though 9 is greater than 4, a is 2. In the hyperbola a always belongs to the positive term.

| | Ellipse | Hyperbola |
| axis along | larger number | positive term |
| relation | c² = a² − b² | c² = a² + b² |
| e | less than 1 | more than 1 |

## Circle: complete the squares

::: Centre and radius
? x² + y² + 8x + 10y − 8 = 0
(x² + 8x + 16) + (y² + 10y + 25) = 8 + 16 + 25
(x + 4)² + (y + 5)² = 49
= Centre (−4, −5), radius 7
:::

Two signs, two traps: the centre has the opposite signs to the brackets, and the radius is 7, not 49.

## Conics around you

Satellite dishes and the mirrors of solar cookers are parabolic: rays coming in parallel to the axis all meet at the focus. In Gol Gumbaz at Vijayapura people go to hear a whisper travel round the gallery; an elliptical room would do something similar between its two foci. The planets run on ellipses with the Sun at **one** focus, and at the other there is nothing.

**An activity from the lab manual.** Put a point F near a straight edge of tracing paper. Fold so that the edge falls on F, make a crease, open, and fold again at another place. After twenty creases the outline of a parabola stands on the paper, though you have drawn no curve. Do the same with a circular sheet and a point inside it. Which conic is it this time?
