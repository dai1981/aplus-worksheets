## Saving for a phone

A phone costs ₱6,000. You have ₱800 and put ₱350 into the alkansya every week. How many weeks? You could calculate it. Or you let the computer live through the weeks, one by one:

```java
int savings = 800;
int weeks = 0;
while (savings < 6000) {
  savings += 350;
  weeks++;
}
System.out.println(weeks + " weeks, " + savings + " pesos");
---
15 weeks, 6050 pesos
```

A `while` loop asks **before** each round: *shall I go on?* If the answer is no at the very beginning, the loop does not run at all.

## Pseudocode first

Before typing, write the plan in plain words. In the DepEd guide this is a topic of its own, and in a practical exam it calms you down.

> set savings to 800, weeks to 0
> while savings is less than 6000
> – add 350 to savings
> – add 1 to weeks
> print weeks

Every loop of this kind has the same three organs: a **start**, a **condition**, and a **change** inside the body that brings the end closer. Take away the change and the loop runs until you pull the plug.

## for: the three organs in one line

```java
for (int i = 1; i <= 5; i++) {
  System.out.print(i * 13 + " ");
}
System.out.println();
---
13 26 39 52 65
```

A fare table for five passengers. The start runs once, the condition is asked before each round, the change happens **after** the body.

| Head of the loop | Values of i | Rounds |
| `for (int i = 0; i < 5; i++)` | 0 1 2 3 4 | 5 |
| `for (int i = 1; i <= 5; i++)` | 1 2 3 4 5 | 5 |
| `for (int i = 0; i <= 5; i++)` | 0 1 2 3 4 5 | 6 |
| `for (int i = 10; i > 0; i -= 3)` | 10 7 4 1 | 4 |

The third line is the famous **off-by-one error**: one round too many. Check the first value and the last value, and the middle will take care of itself.

## do-while: ask later

`do { … } while (condition);` runs the body first and asks afterwards. So it runs **at least once**. It is made for menus and passwords: you must ask the user one time before you can judge the answer.

```java
// input: 1111
// input: 2580
Scanner in = new Scanner(System.in);
int tries = 0;
int pin;
do {
  pin = in.nextInt();
  tries++;
} while (pin != 2580 && tries < 3);
System.out.println(tries);
---
2
```

## Taking a number apart

`n % 10` is the last digit. `n / 10` is the number without it. Repeat, and you have all digits.

::: Sum of the digits of 472
? Trace `while (n > 0) { sum += n % 10; n /= 10; }`
n = 472: add 2; n = 47: add 7; n = 4: add 4
n is 0, stop
= sum is 13
:::

## break and continue

`break` leaves the loop at once: *found it, stop searching.* `continue` skips the rest of this round: *this one is not for us, next.* Use them rarely. A loop with four exits is a building nobody can guard.

## Three ways to a loop that never ends

1. You change nothing in the body.
2. You change it in the wrong direction: `n++` when `n > 0`.
3. A semicolon behind the head: `while (n > 0);` That loop has an empty body.

When it happens, press the red square in the IDE. It happens to everybody.

## Now you

Take the phone and change one thing: every fourth week is the fiesta, and you save nothing. How many weeks now? Guess first, then add one `if` with `%`.
