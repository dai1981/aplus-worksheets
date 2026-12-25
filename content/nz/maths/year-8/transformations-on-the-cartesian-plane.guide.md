## Program a kite

A tool for animation only knows numbers. If a kite on the screen is supposed to fly, turn over and get bigger, somebody has to tell the computer what to do with *every single corner*. Here are the commands.

| Move | (x, y) becomes | Example with (3, 2) |
| 4 right, 5 down | (x + 4, y − 5) | (7, −3) |
| mirror: y-axis | (−x, y) | (−3, 2) |
| mirror: x-axis | (x, −y) | (3, −2) |
| half a turn around (0, 0) | (−x, −y) | (−3, −2) |
| quarter turn anticlockwise | (−y, x) | (−2, 3) |
| quarter turn clockwise | (y, −x) | (2, −3) |
| enlarge by 2 from (0, 0) | (2x, 2y) | (6, 4) |

Don't learn it by heart. Take *one* easy point such as (3, 0), do the move in your head and see where it lands. Then you know which sign and which place.

## The quarter turn

The hard one. Imagine that the point sits at the tip of a letter L: first 3 along, then 2 up. Turn the whole L anticlockwise by 90°. "3 along" becomes "3 up", and "2 up" becomes "2 to the left". So (−2, 3).

!xy4 5 A,3,2 B,-2,3 C,-3,-2 D,2,-3 | A turns into B, C and D: always a quarter turn

A, B, C and D are the corners of a square. If you turn once more, you're back at A. Four quarter turns do nothing.

## Name the corners

The image of A is written A′ ("A dash"). That way you can see which corner has gone where.

::: Reflect the triangle A(1, 1), B(4, 1), C(1, 3) in the y-axis
? Only the sign of x changes.
= A′(−1, 1), B′(−4, 1), C′(−1, 3)
:::

Go round the original: A, B, C is anticlockwise. In the image A′, B′, C′ is **clockwise**. That's how you recognise a reflection. With slides and turns the direction stays.

## Be a detective

*(2, 5) → (5, 2).* What was that? x and y have swapped places: a reflection in the slanting line y = x. *(2, 5) → (−2, −5)*: half a turn. But careful: one point alone isn't enough evidence. (2, 5) could have got to (−2, −5) by a slide, too: 4 left, 10 down. You need at least two or three corners.

## What stays the same?

| | Lengths | Angles | Area | Direction around |
| slide | ✓ | ✓ | ✓ | ✓ |
| turn | ✓ | ✓ | ✓ | ✓ |
| flip | ✓ | ✓ | ✓ | changes |
| enlarge | changes | ✓ | changes | ✓ |

What doesn't change is called *invariant*. With an enlargement by 3 the lengths are times 3, the area is times 9, and the angles stay.

And which **points** stay where they are? With a reflection, all those on the mirror line. With a turn, only the centre. With a slide, none at all.

## Kōwhaiwhai with coordinates

A koru has the corners of its frame at (0, 0), (2, 0), (2, 1), (0, 1). For the next piece: slide 2 to the right *and* reflect in the line through the middle. That's a *glide reflection*, like footprints in the sand: left, right, left, right. Many rafter patterns are made exactly like that.

Design your own on squared paper. Write down only the first motif and the command. Can a friend draw the whole strip from that?

## One after another

First reflect in the y-axis, then in the x-axis: (x, y) → (−x, y) → (−x, −y). The result is half a turn! Two flips make one turn.

First slide, then turn, or first turn, then slide? Try (1, 0): "3 right" then "quarter turn anticlockwise": (4, 0) → (0, 4). The other way round: (0, 1) → (3, 1). Totally different. In programming that's the most common reason for a figure flying off the screen.

## Try these

1. (−2, 6) reflected in the x-axis
2. (5, 1): a quarter turn clockwise around (0, 0)
3. (−3, 4) → (1, 2). Which slide was it?
4. A shape of 7 cm² is enlarged by factor 4. Its area?

*Answers: (−2, −6). (1, −5). 4 right, 2 down. 112 cm².*

## For families

Look for logos, tiles and playing cards that look the same after half a turn. And in Scratch (free) you can try out the commands straight away: "set x to −1 × x" makes the cat jump to the other side. If it lands in the wrong place, then the debugging is the maths.
