## A guard who knows only yes and no

Imagine a guard at a gate who may only nod or shake his head. You cannot ask him “How old is she?” You can ask “Is she at least eighteen?” A **boolean expression** is a question for this guard. The answer is `true` or `false`, nothing else.

| Java | Say it aloud |
| `age >= 18` | at least eighteen |
| `age > 18` | older than eighteen: 18 itself is out |
| `answer == 7` | equal to seven |
| `answer != 7` | anything but seven |

One sign `=` stores a value. Two signs `==` ask a question. Mixing them up is the classic mistake.

## From flowchart to code

In the curriculum guide, flowcharts come before Java, and for a good reason: a **diamond** becomes an `if`. Everything on the yes-arrow goes between the first braces, everything on the no-arrow after `else`.

!chart Start ; /Input_age ; ?age_≥_60 => Price_40 => Price_50 ; End | A museum gives seniors a lower price. One diamond, one if.

```java
int age = 60;
int price;
if (age >= 60) {
  price = 40;
} else {
  price = 50;
}
System.out.println(price);
---
40
```

Test the border! 59, 60 and 61 tell you more than 20 and 80. Most mistakes live where one group ends and the next begins.

## The first open door

```java
int grade = 91;
if (grade >= 75) System.out.println("passed");
else if (grade >= 90) System.out.println("with honors");
else System.out.println("try again");
---
passed
```

A learner with 91 gets no honors. Java stops at the **first** true condition, and 91 is also at least 75. Put the strictest condition on top.

## and, or, not

| Sign | True when |
| `&&` | both sides are true |
| two bars | at least one side is true |
| `!` | the thing behind it is false |

“Free entrance for children under 7 and for seniors” sounds like *and*, but nobody is both. In Java it is *or*: `age < 7 || age >= 60`. Everyday language is sloppy; read what is **meant**.

::: Between two numbers
? Wind of 62 to 88 km/h. Can you write `62 <= wind <= 88`?
Java compares two things at a time
`wind >= 62 && wind <= 88`
= two complete questions, joined by &&
:::

## Java is lazy, and that helps

```java
int people = 0;
int total = 300;
if (people != 0 && total / people > 50) System.out.println("expensive");
else System.out.println("no bill to split");
---
no bill to split
```

The left side is false, so `&&` cannot become true any more. Java does not even look at the right side, and the division by zero never happens. This is **short-circuit evaluation**. Turn the two sides around and the program crashes.

## switch: when one value has many cases

```java
int day = 3;
switch (day) {
  case 1: System.out.println("Lunes"); break;
  case 2: System.out.println("Martes"); break;
  case 3: System.out.println("Miyerkules"); break;
  default: System.out.println("another day");
}
---
Miyerkules
```

Without `break`, Java falls through into the next case. `switch` is for exact values; for ranges such as grades you need `if`.

## Homework that is not on a screen

Find three rules on signs around you: at the pool, in the bus, at the clinic. Write each one as a boolean expression. Then ask: what does the rule say about the border value? You will be surprised how often the sign does not say it.
