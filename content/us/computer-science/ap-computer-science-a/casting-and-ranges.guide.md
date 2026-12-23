## A cast looks only at its neighbor

`(int)` and `(double)` stand in front of a value and apply **only to the very next thing**. They bind more strongly than `*` and `/`.

| Expression | Order | Result |
| `(double) 9 / 4` | first 9 → 9.0, then divided by 4 | 2.25 |
| `(double) (9 / 4)` | first 9 / 4 gives 2, then → 2.0 | 2.0 |
| `(int) 3.9 * 2` | first 3.9 → 3, then × 2 | 6 |
| `(int) (3.9 * 2)` | first 7.8, then → 7 | 7 |

::: Predict
? `(int) 5.7 + 2.6` and `(int) (5.7 + 2.6)`
First: 5 + 2.6. Second: 8.3 → 8.
= 7.6 (a double!) and 8 (an int)
:::

```java
int points = 17, games = 4;
System.out.println(points / games);
System.out.println((double) points / games);
System.out.println(1.0 * points / games);
---
4
4.25
4.25
```

An *average* of int values nearly always needs a cast. In free-response solutions, this is the place that graders look at first.

::: What is wrong?
? `double avg = (double) (sum / n);`
sum / n is an int division. What was cut off does not come back.
= Correct: `(double) sum / n`
:::

## Truncate or round?

`(int)` cuts everything after the point: *toward zero*.

| x | `(int) x` | `(int) (x + 0.5)` |
| 7.2 | 7 | 7 |
| 7.5 | 7 | 8 |
| 7.9 | 7 | 8 |
| −7.9 | −7 | −7 (wrong!) |

For negative numbers you **subtract** 0.5: `(int) (-7.9 - 0.5)` gives −8.

::: Round to two decimal places
? 3.14159 → 3.14
Shift the point: 314.159. Round: 314. Shift back: divide by 100.0
= `(int) (x * 100 + 0.5) / 100.0`. With 100 instead of 100.0 you would get just 3.
:::

```java
double x = 3.14159;
double r = (int) (x * 100 + 0.5) / 100.0;
System.out.println(r);
---
3.14
```

## Without a cast: which way is allowed?

- int → double happens **by itself**: `double d = 5;`
- double → int only with a cast: `int n = (int) 5.9;`

And methods: if a method expects a double, you may give it an int. The other way around, the compiler complains.

## The range of int

32 bits, from −2,147,483,648 to 2,147,483,647: `Integer.MIN_VALUE` to `Integer.MAX_VALUE`. What happens after that?

```java
int max = Integer.MAX_VALUE;
System.out.println(max);
System.out.println(max + 1);
---
2147483647
-2147483648
```

!draw 350 170 ; c B 3 "M175 25 A60 60 0 1 1 174.9 25" ; t 175 18 "0" 15 ; t 288 90 "1, 2, 3 …" 14 ; t 62 90 "… −2, −1" 14 ; t 262 158 "MAX" 14 ; t 88 158 "MIN" 14 ; > 195,143 157,143 O | Like the odometer of a car: from the largest number you jump to the smallest.

There is **no error message**. The program goes on calculating with nonsense.

::: Does it overflow?
? `int a = 100000;` What is `a * a`?
100,000 × 100,000 = 10,000,000,000, far above 2.1 billion
= overflow; Java shows 1410065408. With `(double) a * a` it is right: 1.0E10, which is read as 1 times 10 to the 10th.
:::

## Doubles are not exact

```java
System.out.println(0.1 + 0.2);
System.out.println(0.1 + 0.2 == 0.3);
---
0.30000000000000004
false
```

Therefore never compare doubles with `==`. Ask whether they are *close enough*: `Math.abs(a - b) < 0.0001`. And amounts of money are best stored in cents, as an int.

## The four-second check for each division

1. Which types have the two sides *at this moment*?
2. Both int? Then it is cut off.
3. Where does the cast stand: in front of a value or in front of a parenthesis?
4. Does the result fit into the variable?

::: One more, all in one
? `int a = 7, b = 2;` What is `a / b + (double) a / b + a % b`?
3 + 3.5 + 1
= 7.5
:::

**Do it yourself:** a class of 28 with a total of 2,357 points. Print the average (a) exactly, (b) cut off to an int, (c) rounded to an int, (d) rounded to one decimal place. *(84.178…, 84, 84, 84.2)*
