## A calculator that is already in the bag

Nobody builds a hammer before hanging a picture. Java brings a class full of ready tools, and you call them by the name of the class: `Math.` and then the tool. No `new`, no object. `Math` with a capital M, please; `math.sqrt` does not exist.

| Call | Answer | Type |
| `Math.abs(-9)` | 9 | int |
| `Math.pow(2, 5)` | 32.0 | double |
| `Math.sqrt(81)` | 9.0 | double |
| `Math.random()` | something from 0.0 to just below 1.0 | double |

Note the third column. `pow` and `sqrt` always give a `double`, even when the answer is a whole number. `int side = Math.sqrt(81);` will not compile. `int side = (int) Math.sqrt(81);` will.

## The diagonal of a basketball court

The court in the barangay is 28 m long and 15 m wide. A player runs from corner to corner. Pythagoras knows the way, and Java does the work.

```java
double way = Math.sqrt(Math.pow(28, 2) + Math.pow(15, 2));
System.out.println((int) (way * 10) / 10.0);
---
31.7
```

Read it from the inside to the outside, like peeling an onion: two powers, one sum, one root. The second line keeps one decimal.

## abs: how far, no matter in which direction

```java
int yesterday = 34;
int today = 27;
System.out.println(Math.abs(today - yesterday));
---
7
```

You need `abs` whenever the question is “how different?” and not “how much more?”: temperatures, scores, the distance between two floors.

## Dice from nothing

`Math.random()` never gives 1. That small detail makes the recipe work:

1. `Math.random()` gives 0.0 up to 0.999…
2. `* 6` stretches it: 0.0 up to 5.999…
3. `(int)` cuts: 0, 1, 2, 3, 4 or 5
4. `+ 1` pushes: 1 to 6

The parentheses are the whole secret. `(int) Math.random() * 6` cuts first. Zero point something becomes 0, and 0 times 6 is 0, every single time.

::: A raffle for the fiesta
? Tickets have the numbers 100 to 250. Write the call.
how many numbers are there? 250 − 100 + 1 = 151
start at 100
= `(int) (Math.random() * 151) + 100`
:::

**The pattern:** `(int) (Math.random() * howMany) + first`. If you forget the *+ 1* in “how many”, the last ticket can never win, and its owner will be right to complain.

## Is it fair?

Roll 6,000 times and count. Each face should come up near 1,000 times, but almost never exactly. That is not a mistake; that is chance. A face that comes up 0 times would be a mistake.

```java norun
int[] count = new int[7];
for (int i = 0; i < 6000; i++) {
  int roll = (int) (Math.random() * 6) + 1;
  count[roll]++;
}
for (int f = 1; f <= 6; f++) System.out.println(f + ": " + count[f]);
```

## Before you use a tool

Read three things in the documentation: what goes in, what comes out, **which type** comes out. Most red lines in this chapter are not wrong mathematics. They are a `double` that somebody tried to press into an `int`.

## Project for one afternoon

Write a “Who recites today?” program for a class of 42 names. Then the harder version: nobody may be called twice in one day. How would you remember who was already called?
