## Four friends and a pizza

A pizza costs ₱350 and four friends share it. A program says each pays ₱87. Somebody is ₱2 short, and it is not a thief. It is **integer division**.

```java
int price = 350;
int friends = 4;
System.out.println(price / friends);
System.out.println((double) price / friends);
System.out.println((double) (price / friends));
---
87
87.5
87.0
```

Look at the last two lines. Only the parentheses differ. In the second one, the price becomes a `double` first and the division keeps its decimals. In the third one, the division happens first, the .5 is already lost, and the cast only paints “.0” on the wrong result.

**Rule of thumb: cast before you divide, not after.**

## Two directions

| From | To | What happens |
| `int` | `double` | automatic, nothing is lost |
| `double` | `int` | only with `(int)`, the decimals are cut off |

Java pours a small cup into a big one without asking. For the other direction it wants your signature, because something may spill.

## Cutting is not rounding

```java
System.out.println((int) 7.99);
System.out.println((int) -7.99);
System.out.println((int) (7.99 + 0.5));
System.out.println((int) (7.2 + 0.5));
---
7
-7
8
7
```

The cast walks toward zero. Adding 0.5 before the cut turns it into rounding, at least for positive numbers.

::: How many jeeps?
? 50 learners go on a field trip. One jeep takes 18. What does `50 / 18` give, and is it enough?
50 / 18 gives 2, but 2 × 18 = 36
14 learners are still standing on the road
= you need one more: 3 jeeps
:::

A computer gives you a correct result of a wrong question. The number 2 is right; the plan is not.

## The odometer runs over

An `int` can go up to 2,147,483,647. That is enough for the inhabitants of the Philippines and not enough for the inhabitants of the earth. What happens one step after the end?

```java
int big = Integer.MAX_VALUE;
System.out.println(big);
System.out.println(big + 1);
long safe = (long) big + 1;
System.out.println(safe);
---
2147483647
-2147483648
2147483648
```

No warning, no red text: the number jumps to the other end like an old odometer that rolls over. This is called **overflow**. For large amounts, use `long` and put an `L` behind long literals: `8200000000L`.

## Do not count money with double

```java
System.out.println(0.1 + 0.2);
---
0.30000000000000004
```

The computer stores fractions in binary, and one tenth has no exact end there, just as one third has none in decimals. For a homework average it does not matter. For a cash register, count **centavos in an int**: ₱12.75 is 1275. Divide by 100 only when you print.

## Checklist for every division

1. Are both sides `int`? Then the decimals are gone.
2. Do I want them? Cast one side **before** the slash.
3. Do I need whole things, such as jeeps or trays? Decide: up or down?

## A bet for your seatmate

Write `(int) 3.7 + 3.7` on paper and let your seatmate guess. The cast belongs only to its neighbor, so Java adds 3 and 3.7. The result is 6.7. Now invent one yourself.
