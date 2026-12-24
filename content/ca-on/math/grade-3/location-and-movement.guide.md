## Every square has an address

Look at the map. The letters go across, and the numbers go down. The Rink is in column C, row 2. Its address is **C2**.

!gmap 6x5 School:A1 Rink:C2 Library:E1 Park:B4 Arena:E4 | A small town. The number 1 row is at the top.

Letter first, then number. It's like a street and a house number: if you mix them up, the mail goes to the wrong place.

::: Find it
? What is at E4?
Go across to E. Then go down to 4.
= the Arena
:::

## Give good directions

"Go over there and then up a bit." Would you find it? Good directions tell **how far** and **which way**.

!gmap 6x5 School:A1 Rink:C2 Library:E1 Park:B4 Arena:E4 *A1 A1>C1>C2 | From the School: 2 right, 1 down.

Count the *moves*, not the squares. From A to C there are three letters, but only two moves.

::: From the Park to the Arena
? Park is at B4, Arena at E4.
They're in the same row. So I only move right.
B to C, C to D, D to E
= 3 squares right
:::

## Turns: a quarter, a half

Stand up and look at the door. Turn a **quarter** to the right. Then another quarter. You've made a **half** turn, and now you look away from the door.

!turns quarter:right half | A quarter turn to the right, and a half turn.

*Clockwise* means the way the hands of a clock go. That's a turn to the right. *Counterclockwise* is a turn to the left.

::: Where am I looking?
? I look up on the map. I make 3 quarter turns clockwise.
After one: right. After two: down. After three: left.
= to the left
:::

Quick trick: 3 quarter turns to the right end in the same place as **1** quarter turn to the left.

## A robot only does what you say

This robot looks up. It understands: forward (F), turn right (R), turn left (L).

```
repeat 2 times:
    forward 2
    turn right
```

It goes up 2, turns right, goes right 2, turns right. Where does it look now? Down!

What if you repeat it 4 times? It walks around a square and comes back home. That's a **loop**: you write the steps once, and the robot repeats them.

::: Fix the bug
? The robot should walk around a square, but it stops with one side missing. The code says "repeat 3 times".
A square has 4 sides.
= Change 3 to 4.
:::

## Left and right get tricky

On the map, "right" is always the same side. But for *you*, right depends on where you look. If you walk toward the bottom of the map, then turning to **your** right takes you to the *left* side of the page!

Not sure? Turn the page so that you walk "up" on it. Then your right is the map's right.

## Hide the treasure

Draw a 6 by 6 grid with four landmarks. Write directions with at least two turns to a hidden treasure. Swap with a friend. If they don't find it, look for the mistake *together*. Was it the directions or the reading?

## For grown-ups in Ontario

E1.4 asks for multistep instructions with **distances and half and quarter turns**, and coding expectation C3.1 adds repeating events in the same grade. So a walk around the block is math class: "Go two blocks, turn right, then take the second left." Let your child be the GPS and only speak when they ask for help.
