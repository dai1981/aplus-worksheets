## A fly and a spider

A room is 4 m long, 3 m wide and 2.5 m high. A fly sits in a bottom corner. It wants to get to the opposite corner at the top. The fly goes straight there:

√(4^2 + 3^2 + 2.5^2) = √31.25, about **5.6 m**

A spider has to walk. Unfold the walls so that they're flat, and draw a straight line. Its best way goes over the floor and one long wall: √(4^2 + (3 + 2.5)^2) = √46.25, about **6.8 m**.

The fly's sum is Pythagoras twice: first across the floor (5 m), then up. That's why there are three squares under the root. Everything else about vectors works as it did in 2D, just with a third number.

## Lines: a start and a direction

In 3D there's no y = mx + c. You describe a line like this: *begin at A and go any number of steps t in the direction **d**.*

**r = a + t d**

::: Through two points
? Find the line through A(1, 2, 0) and B(3, 1, 4). Is C(7, −1, 12) on it?
**d** = AB = [[2; −1; 4]]
**r** = [[1; 2; 0]] + t[[2; −1; 4]]
First row: 1 + 2t = 7, so t = 3
Second: 2 − 3 = −1. Third: 0 + 12 = 12.
= Yes, C is on it, with t = 3.
:::

All three rows need the *same* t. If even one doesn't fit, the point isn't on the line.

If t runs from 0 to 1 you get exactly the piece from A to B. t = {1/2} is the midpoint, and t = {2/3} is the point that divides AB in the ratio 2 : 1.

## The paths cross. Do the planes crash?

Two planes fly over the desert. Distances are in km and t in minutes.

Plane 1: [[0; 0; 9]] + t[[12; 0; 0]]

Plane 2: [[60; −40; 10]] + t[[0; 12; 0]]

On a map the paths cross at (60, 0). But plane 1 gets there after 5 minutes, and plane 2 after {40/12}, so 3 min 20 s. So there's no crash. How close do they get?

::: Closest approach
? Find the shortest distance between the two planes.
Difference: [[60−12t; −40+12t; 1]]
D^2 = (60 − 12t)^2 + (12t − 40)^2 + 1
Smallest when both brackets have the same size: 12t = 50
Then both are 10.
√(100 + 100 + 1)
= about 14.2 km, after a bit more than 4 minutes
:::

For "do the lines meet?" use two *different* letters, s and t, because the two needn't be there at the same time. For "do the planes meet?" use the same t.

## In 3D lines can miss each other

In 2D two lines are parallel or they cross. In 3D there's a third possibility: they're **skew**. Think of a road on a bridge and the river under it.

| Directions | A common point? | The lines are … |
| multiples of each other | yes | the same line |
| multiples of each other | no | parallel |
| not multiples | yes | crossing |
| not multiples | no | skew |

To test: set the first two rows equal, solve for s and t, then check in the **third** row.

## Angles with the dot product

**a · b** = a₁b₁ + a₂b₂ + a₃b₃ = |**a**||**b**| cos θ. If it's 0, they're at right angles.

::: The diagonal of a cube
? What angle does the long diagonal of a cube make with an edge? And with another long diagonal?
Edge (1, 0, 0), diagonal (1, 1, 1):
cos θ = {1//√3}, so θ is about 54.7°
Another diagonal (1, 1, −1):
cos θ = {1 + 1 − 1//√3 × √3} = {1/3}
= about 54.7° and 70.5°
:::

It isn't 45°, as you might think. And it's the same for every cube, however large.

## The cross product: a vector at right angles to both

In Specialist you also need a way of finding a direction that's at right angles to *two* others.

**a × b** = [[a₂b₃−a₃b₂; a₃b₁−a₁b₃; a₁b₂−a₂b₁]]

To work out a row, cover it up and multiply crosswise in the other two. Be careful in the middle: there the order's the other way round.

::: Work it out, then test it
? Find **a** × **b** for **a** = (1, 2, 0) and **b** = (3, 1, 4).
1st: 2 × 4 − 0 × 1 = 8
2nd: 0 × 3 − 1 × 4 = −4
3rd: 1 × 1 − 2 × 3 = −5
Test with **a**: 8 − 8 + 0 = 0
Test with **b**: 24 − 4 − 20 = 0
= (8, −4, −5)
:::

Always do the test! Its *length* is |**a**||**b**| sin θ, and that's the area of the parallelogram between the two. Half of it is the triangle. Here √(64 + 16 + 25) = √105, so the triangle with corners 0, A and B has an area of about 5.1.

## Planes

A tabletop has infinitely many directions in it, but only *one* that's at right angles to it: the **normal** **n**. So that's what we use to describe a plane.

::: Plane through three points
? Find the plane through O(0, 0, 0), A(1, 2, 0) and B(3, 1, 4).
**n** = **a** × **b** = (8, −4, −5)
8x − 4y − 5z = d
O is on it, so d = 0
Check A: 8 − 8 = 0
= 8x − 4y − 5z = 0
:::

The numbers in front of x, y and z *are* the normal. That's why you can see at once that 8x − 4y − 5z = 3 is parallel to it.

Where does a line hit a plane? Put its three rows into the equation of the plane, and solve for t.

## Unit vectors

Divide by the length and you get the same direction with length 1. (6, 2, −3) has length 7, so the unit vector's {1/7}(6, 2, −3). If something travels in this direction at 21 m/s, its velocity is (18, 6, −9).

## Before you go on

- A *point* and a *vector* aren't the same. AB = **b** − **a**, end minus start.
- Is a coordinate missing? Then it's 0. Write it down.
- A negative dot product means that the angle's larger than 90°. That isn't a mistake.

## For parents and carers

Use a cardboard box. Stretch a string on the inside from corner to corner, and measure it. Your child calculates it from the three sides. Then ask for the shortest way for an ant on the outside: open the box and lay it flat to check.
