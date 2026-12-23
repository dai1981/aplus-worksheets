## Turn your sheet, not your head

ROTATE_LEFT() is a turn *from the robot's point of view*. If it looks down, its left hand points to the right side of your paper. Sounds confusing? Turn the paper so that the arrow points away from you.

| Looks to | after ROTATE_LEFT | after ROTATE_RIGHT |
| up | left | right |
| right | up | down |
| down | **right** | **left** |
| left | down | up |

Rotating never changes the square. Moving never changes the direction.

!robot 5 5 1,5,R F2 TL F2 TR F2 goal=5,3 | MOVE twice, ROTATE_LEFT, MOVE twice, ROTATE_RIGHT, MOVE twice.

::: Follow it with coordinates
? Start column 1, row 5 (at the bottom), looking right. Code as in the picture.
2 forward: column 3, row 5. Left: looks up. 2 forward: column 3, row 3. Right: looks right. 2 forward: column 5, row 3.
= column 5, row 3
:::

If the robot leaves the grid or goes into a black square, the program ends with an *error*. An answer choice in which this happens is wrong, even if the end would be right.

## Repeating code: find the unit

::: A staircase
? The robot goes: 1 right, 1 up, 1 right, 1 up, 1 right, 1 up. It starts looking to the right.
One stair: MOVE, ROTATE_LEFT, MOVE, ROTATE_RIGHT
After it, the robot looks right again, so the next one can start.
= Put this unit into REPEAT 3 TIMES.
:::

**The secret of loops:** at the end of one trip the robot must look the same way as at the beginning. If the last ROTATE is missing, it goes around in circles.

## CAN_MOVE: an algorithm for every maze

```csp norun
REPEAT UNTIL (Goal_Reached()) {
  IF (CAN_MOVE(right)) {
    ROTATE_RIGHT()
    MOVE_FORWARD()
  }
  ELSE {
    IF (CAN_MOVE(forward)) {
      MOVE_FORWARD()
    }
    ELSE {
      ROTATE_LEFT()
    }
  }
}
```

This is the *right-hand rule*: keep one hand on the wall. CAN_MOVE only *asks*. It does not move the robot, nor does it turn it.

::: Will this get there?
? The same loop, but without the question about the right side:
```csp norun
REPEAT UNTIL (Goal_Reached()) {
  IF (CAN_MOVE(forward)) {
    MOVE_FORWARD()
  }
  ELSE {
    ROTATE_LEFT()
  }
}
```
It goes straight on until something stops it, then left. It never takes an open path on the side.
= Only if the way follows the wall by left turns. In many grids it goes around in a circle forever.
:::

## Different code, the same result

An algorithm can be written in several ways. The exam shows two and asks: *do they always do the same?*

```csp
nums ← [4, 7, 10]
s ← 0
FOR EACH n IN nums {
  s ← s + n
}
DISPLAY(s / LENGTH(nums))
t ← 0
FOR EACH n IN nums {
  t ← t + n / LENGTH(nums)
}
DISPLAY(t)
---
7 7
```

Both find the average. The second one only divides more often: *correct, but less efficient*.

::: Equal or not?
? Try x = 1 in A and in B.
```csp norun
// A
IF (x > 0) {
  x ← x - 1
}
IF (x = 0) {
  DISPLAY("zero")
}
```
```csp norun
// B
IF (x > 0) {
  x ← x - 1
}
ELSE {
  IF (x = 0) {
    DISPLAY("zero")
  }
}
```
A: x becomes 0, then "zero" appears. B: x becomes 0, and the ELSE is skipped.
= Not equal. **One** counterexample is enough. For "always the same," on the other hand, single tests are not a proof.
:::

## Build new algorithms from old ones

You already know: sum, counter, maximum, "is it divisible." Now put them together:

::: The largest even number
? How?
Take the maximum pattern, and change the condition: n MOD 2 = 0 AND n > max
= Only one line is different.
:::

```csp
nums ← [9, 4, 12, 15, 8]
max ← 0
FOR EACH n IN nums {
  IF (n MOD 2 = 0 AND n > max) {
    max ← n
  }
}
DISPLAY(max)
---
12
```

*(Works for positive numbers. What if there is no even one? Then it displays 0. A good program would say so.)*

Using correct pieces that already exist saves time, and there are fewer new errors to look for.

## Three ways to write an algorithm

1. **Natural language:** "Go to the right as long as you can."
2. **Diagram:** boxes and arrows
3. **Pseudocode or a programming language**

All use the same three building blocks: **sequencing** (one after the other), **selection** (IF), **iteration** (REPEAT). These are enough for every algorithm that can be computed at all.

**Game for two:** draw a 6 × 6 grid with five black squares, a start, and a goal. One writes a program without speaking, the other plays the robot and does *exactly* what it says. Points: reached the goal 5, each line saved compared with the other one 1.
