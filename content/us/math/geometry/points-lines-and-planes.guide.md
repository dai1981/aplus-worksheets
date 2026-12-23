## Why three words have no definition

Look up "large" in a dictionary, and you find "big". Look up "big", and you find "large". Every definition uses other words, so somewhere you must begin with words that everybody simply understands. In geometry these are **point**, **line**, and **plane**.

They are ideas, not things. A dot on paper has a width, a point has none. The edge of a ruler ends, a line does not. The top of a table has a border, a plane does not.

## The name tells you where it ends

!geo A=0,0 B=3,0 C=6,0 D=9,0 AD<> | Four points on one line.

From this one picture you can read many figures. Look at the ends.

| Name | Starts | Ends | How many names? |
| segment AC | at A | at C | two: AC or CA |
| ray BC | at B | never | also BD, because it runs through D |
| ray CB | at C | never, on the other side | also CA |
| line AB | never | never | many: AC, BD, DA, … |

So BC and CB are the same **segment** and the same **line**, but two different **rays**. The first letter of a ray is its starting point, and that point can never be exchanged. The second letter only shows the direction, so any other point on the ray does the job.

::: Opposite rays
? Which ray is opposite to ray CD?
It must start at the same point, C, and go exactly the other way.
= ray CB (or ray CA)
:::

Ray DC is not the answer. It runs in the opposite direction, but it starts at D.

## How many points does it take?

- One point: endless lines go through it, like the spokes of a wheel.
- Two points: exactly **one** line. That is why two nails are enough to hold a shelf straight.
- Three points that are not on one line: exactly **one** plane.

The last one explains why a stool with three legs never wobbles. Its three feet always lie in one plane, whatever the floor is like. The fourth leg of a chair may or may not touch that plane.

Two points are always collinear, so it makes no sense to ask. For three points, the question becomes interesting.

## Counting without missing any

::: Lines through pairs of points
? There are 6 points, and no three of them are on one line. How many lines go through two of them?
From the first point there are 5 lines, one to each other point.
From each of the 6 points it is the same: 6 × 5 = 30.
But each line was counted twice, once from each end.
= 30 ÷ 2 = 15 lines
:::

This is the handshake problem in disguise: 6 people, everybody shakes hands with everybody.

If the 6 points lie on **one** line, there is only 1 line, but there are still 15 different segments. Read carefully which one the question wants.

## Look at the room you are sitting in

A room is the best model for this chapter. The walls, floor, and ceiling are planes. The edges are lines. The corners are points.

| Look at | They meet in | Relation |
| two walls next to each other | an edge (a line) | intersecting planes |
| floor and ceiling | nothing | parallel planes |
| three planes in a corner | one point | |
| two edges of the ceiling that face each other | nothing | parallel lines |
| an edge of the floor and an upright edge in a far corner | nothing | **skew** lines |

Parallel and skew lines both never meet. What is the difference? Parallel lines point in the same direction, and you could lay one flat sheet of cardboard on both of them. With skew lines that is impossible.

::: Parallel or skew?
? A road goes over a railroad track on a bridge. The road runs north, the track runs east. How are they related?
They do not meet, because one is above the other.
They run in different directions.
= skew
:::

## Two surprises

**Two planes never meet in just one point.** Many people imagine two sheets of paper touching at a corner. But planes have no corners, they go on. If they meet at all, they meet in a whole line.

**A line that has two points in a plane lies completely in it.** Lay a straight stick on a table so that two spots touch, and all of it touches. A curved roof is different: that is how a carpenter tests with a ruler whether a surface is flat.

## Exact words are the point of this chapter

"A midpoint is in the middle" is not a definition. In the middle of what, and measured how? A good definition can be read in both directions: "The midpoint of a segment is the point on the segment that divides it into two congruent segments." Whatever fits this sentence is a midpoint, and every midpoint fits it.

Test yourself with this one: "Collinear points are points on a line." It sounds right, but it is not complete. Any point is on *a* line. The word that is missing is **the same** line.
