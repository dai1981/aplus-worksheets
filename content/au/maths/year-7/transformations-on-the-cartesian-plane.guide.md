## Moving with numbers

In primary school you flipped, slid and turned shapes on paper. Now the shape gets coordinates, and you can work out where it lands without drawing anything. Every point has its own move, and the shape is simply connected up again at the end.

The point before is P. After it's P′ (say "P dash"). It's called the **image**.

## Slide: translation

Right and left change x. Up and down change y.

::: Add
? Move A(−2, 5) by 6 to the right and 8 down.
x: −2 + 6 = 4
y: 5 − 8 = −3
= A′(4, −3)
:::

And backwards: what was done to B(3, −1) if it's now B′(−2, 4)? *New minus old.* x: −2 − 3 = −5, so 5 left. y: 4 − (−1) = 5, so 5 up.

## Flip: reflection

!xy4 6 A,2,5 B,2,-5 C,-2,5 | A(2, 5), its mirror image B in the x-axis and C in the y-axis

- In the **x-axis**: x stays and y changes its sign. (2, 5) → (2, −5)
- In the **y-axis**: y stays and x changes its sign. (2, 5) → (−2, 5)

That sounds the wrong way round, and half the class mixes it up. Think of it like this: the x-axis is the *surface of a lake*. The point is 5 above the water, and its mirror image is 5 below it. Nothing moves sideways. So x stays.

**"Change the sign" doesn't mean "make it negative".** (−4, −3) reflected in the x-axis is (−4, **3**).

What about points on the mirror? (6, 0) lies on the x-axis and doesn't move at all.

::: Another mirror
? Reflect P(3, 7) in the horizontal line y = 4.
P is 3 above the line. So P′ is 3 below it: 4 − 3 = 1.
= P′(3, 1)
:::

Changing signs doesn't work there. That's only for the axes. Everywhere else, count the distance to the mirror and go just as far on the other side.

## Turn: rotation

For a rotation you need three things: the **centre**, the **angle** and the **direction**. (With 180° the direction doesn't matter.)

About the origin:

| Turn | (x, y) becomes | (4, 2) becomes |
| 180° | (−x, −y) | (−4, −2) |
| 90° anticlockwise | (−y, x) | (−2, 4) |
| 90° clockwise | (y, −x) | (2, −4) |

!xy4 5 P,4,2 Q,-2,4 R,-4,-2 S,2,-4 | P(4, 2) after turns of 90° anticlockwise: Q, R, S

You needn't learn the table by heart. Take a piece of tracing paper, or just turn your exercise book. Or think of an **L**: to (4, 2) you go 4 right and 2 up. Turn the whole path 90° anticlockwise: right becomes up, and up becomes left. So 4 up and 2 left: (−2, 4).

The L also works with other centres.

::: Centre not at the origin
? Rotate A(5, 3) by 90° clockwise about C(2, 1).
From C to A: 3 right and 2 up.
Turned clockwise: right becomes down, up becomes right.
So from C: 3 down and 2 right.
(2 + 2, 1 − 3)
= A′(4, −2)
:::

## Which one was it?

You see a shape and its image. How do you find out what happened?

1. **Is it a mirror image?** Read the corners A, B, C round in order. If you've gone clockwise in one and anticlockwise in the other, it's a reflection.
2. **Is it pointing the same way?** Then it was a translation.
3. **Otherwise** it's a rotation. Look for the angle and the centre.

And then check it with *two* points, not with one. (2, 2) → (−2, 2) could be a reflection in the y-axis, or a translation 4 to the left, or a quarter turn. The second point decides.

::: Three candidates
? A(2, 2) → (−2, 2) and B(5, 2) → (−2, 5). What was it?
Reflection: B would go to (−5, 2). No.
Translation by 4 left: B would go to (1, 2). No.
90° anticlockwise: (5, 2) → (−2, 5). Yes!
= 90° anticlockwise about the origin
:::

## What stays the same

After all three, lengths, angles and area are the same as before. The image is **congruent** to the original: it would fit on top of it exactly. Only position and direction change. If your triangle has suddenly become longer on one side, you've made a mistake with a coordinate. That's a good check.

## One after the other

::: Two flips
? Reflect (3, 5) first in the x-axis and then in the y-axis.
(3, −5), then (−3, −5)
= (−3, −5), exactly a half turn!
:::

Two reflections make a rotation. Is it always like that? Try it with other points. Then try two *parallel* mirrors, for example x = 1 and x = 4. What comes out now? How far does the point move? (Twice the distance between the mirrors.)

Does the order matter? Start with (4, 1). First turn it 90° anticlockwise, and then move it 3 to the right. Then do it the other way round. Two different points! It's like putting on socks and shoes.

## Animation

Computer games do nothing else, 60 times a second: every figure is a set of points, and every movement is a calculation with coordinates. Program a small one yourself. In Scratch, "change x by 10" is a translation. Put a star at (50, 100), make a second one that always goes to (−x, y), and drag the first one around. You've built a mirror.

## For parents and carers

A mirror tile or the dark screen of a phone is a great help with reflections: stand it on the axis and look in. For rotations, take baking paper: trace it, hold the centre with the tip of a pencil, and turn. After ten examples like that your child won't need either of them any more.
