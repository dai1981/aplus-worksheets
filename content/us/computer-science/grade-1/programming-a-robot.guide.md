## A program is a plan

First you think. Then you put the arrows in a row. That row is the **program**. Then you press **GO**, and the robot does it all without stopping to ask you.

So the thinking comes *before* the moving!

## Read a program with your finger

!robot 5 4 1,4,U U U R R R goal=4,2 | The program is ↑ ↑ → → →

1. Put your finger on the robot.
2. Read the first arrow. Move one square.
3. Read the next one. Move again.
4. Tick off each arrow, so that you do not read it twice.

::: Where does it stop?
? The robot stands in the bottom left corner. The program is → → ↑. Where is it at the end?
Two squares to the right. One square up.
= In the third column, one row above the bottom
:::

## Write a program: count across, then up

You need only two numbers! Count how many squares the star is **to the side**. Then count how many it is **up or down**.

::: Two countings
? The star is 2 squares to the left of the robot and 3 squares above it. Write a program.
To the side: ← ←. Up: ↑ ↑ ↑.
= ← ← ↑ ↑ ↑
:::

How long is the program? 2 + 3 = 5 arrows. You can know this before you write it!

## Short ways and long ways

Look at two robots that go to the same star.

!robot 5 4 1,4,U U U R R goal=3,2 | Robot A: 4 arrows
!robot 5 4 1,4,U U U U R R R D L goal=3,2 | Robot B: 8 arrows

Both get there. Robot A saves power and time. But if there is a puddle in the way, the long way can be the clever one.

!robot 5 4 1,3,R D R R U R goal=4,3 wall=2,3;2,2 | A wall is in the way. Go down, around, and up.

::: Around the wall
? The robot in the last picture takes the way ↓ → → ↑ →. Why not simply → → →?
Try it with your finger. What is in the second square?
= A wall. The robot would bump into it.
:::

## Say it shorter

→ → → → is long. You can also write:

```blocks
repeat 4 times
  go right
```

It means the same. When a program says "repeat," look at **how many times** and at **what**.

::: Unpack it
? "Repeat 3 times: up." Which arrows are these?
= ↑ ↑ ↑
:::

## Go home again

The robot went → → ↑. How does it come back? Turn every arrow around, and read from the *end*: ↓ ← ←. Try it with your finger. It works every time!

## Play with a friend

Draw a grid of 5 by 5 squares. Hide a "treasure" by drawing an X. Your friend writes a program with arrows. You test it with a coin.

- *Level 1:* no walls.
- *Level 2:* color three squares black. They are walls.
- *Level 3:* the robot must visit an apple *and then* the treasure.

## Think about it

Why does the robot not say, "This way is wrong"? Because it does not know where the star is. It only knows the arrows that you gave it. If something goes wrong, we do not scold the robot. We look at our plan.
