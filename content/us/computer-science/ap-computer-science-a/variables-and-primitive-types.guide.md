## Declare first, then use

Java wants to know the type *before* you use a variable, and the type never changes.

```java
int players = 5;
double price = 7.25;
boolean open = true;
System.out.println(players * price);
System.out.println(open);
---
36.25
true
```

| Type | Holds | Does **not** hold |
| `int` | whole numbers | 7.5 |
| `double` | decimals | 7.5 as money exactly to the cent |
| `boolean` | true, false | "true" with quotation marks |

::: Will it compile?
? (a) `int a = 7.0;` (b) `double b = 7;` (c) `int c = "7";`
A double could lose something when it becomes an int. The other way around nothing is lost.
= (a) no (b) yes: 7.0 is stored (c) no: a String is not a number
:::

## Integer division: the number one source of lost points

If **both** are int, the result is an int. The decimal part is *cut off*, not rounded.

::: Work it out
? 31 / 3, 31 % 3, 31.0 / 3, 5 / 9
3 fits 10 times into 31, and 1 remains.
9 fits 0 times into 5.
= 10, 1, 10.333…, **0**
:::

```java
int f = 77;
System.out.println(5 / 9 * (f - 32));
System.out.println(5.0 / 9 * (f - 32));
---
0
25.0
```

The first formula looks perfect and always gives 0. In the free-response part this costs a point again and again. **One** double is enough to rescue the calculation, but it must be there *when the division happens*.

::: When exactly?
? `7 / 2 * 2.0` and `2.0 * 7 / 2`
First: 7 / 2 gives 3 (int), then 3 × 2.0. Second: 14.0, then divided by 2.
= 6.0 and 7.0. Java works from left to right.
:::

## % is more useful than you think

- `n % 2 == 0`: n is even
- `n % 10`: last digit; `n / 10`: all the others
- `sec / 60` minutes and `sec % 60` seconds

```java
int cents = 287;
System.out.println(cents / 25);
System.out.println(cents % 25 / 10);
System.out.println(cents % 25 % 10);
---
11
1
2
```

287 cents: 11 quarters, 1 dime, 2 pennies.

*Negative numbers:* `-7 % 3` is −1, not 2. The sign follows the left number.

## The = sign stores

`a = b` copies the value from the **right** to the **left**. After that, a and b have nothing to do with each other.

::: Trace it
? `int x = 3; int a = 5;` then `x = x + a;` then `a = x * 2;`
x: 3 → 8. a: 5 → 16
= x is 8, a is 16
:::

## Shorthand

| Short | Long |
| `x += 3` | `x = x + 3` |
| `x *= 2` | `x = x * 2` |
| `x /= 4` | `x = x / 4` |
| `x %= 5` | `x = x % 5` |
| `x++` | `x = x + 1` |

::: A hidden pair of parentheses
? `int x = 10; x *= 2 + 3;` What is x?
The right side is worked out completely first: 5. Then 10 × 5.
= 50, not 23. The shorthand calculates as if the right side stood in parentheses.
:::

::: Four lines
? `int x = 3; x++; x += 3; x %= 5; x *= x;`
4, 7, 2, 4
= 4
:::

## Order

1. `( )`
2. `*` `/` `%`, from left to right
3. `+` `-`, from left to right

::: Step by step
? `17 - 9 / 2 * 3 % 5`
9 / 2 gives 4, then 4 × 3 = 12, then 12 % 5 = 2, then 17 − 2
= 15
:::

## final: cannot be changed

`final double TAX = 0.0825;` Whoever tries to change TAX later gets a compiler error. Such constants are written in capital letters. It says what the number means, and you change it in *one* place only.

## Errors by the time they appear

| When? | Example |
| compiler | missing semicolon, unknown variable, wrong type |
| while running | `5 / 0` → ArithmeticException |
| never (only wrong) | `5 / 9` instead of `5.0 / 9` |

Surprise: `5.0 / 0` does *not* crash. It gives *Infinity*. Only the int division by 0 throws the exception.

**Exercise without a computer:** write a program that breaks 10,000 seconds down into hours, minutes, and seconds. You need three lines with / and %. *(2 h 46 min 40 s.)* Then test it with 59, 60, and 3,600.
