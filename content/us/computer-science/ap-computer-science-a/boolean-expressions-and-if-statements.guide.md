## Comparing is not storing

`==` compares, `=` stores. `if (x = 5)` does not even compile in Java, since x = 5 is no boolean. And for Strings: equals.

## if, else if, else

```java
int score = 17;
if (score >= 40) {
    System.out.println("high");
} else if (score >= 10) {
    System.out.println("medium");
} else {
    System.out.println("low");
}
---
medium
```

At most **one** block runs: the first whose condition is true. In the second condition you already know that score is under 40. That is why `score >= 10 && score < 40` would be correct but superfluous.

::: Separate ifs
? What is x at the end? And with *else if* in the second place?
```java norun
int x = 50;
if (x > 40) { x = x - 20; }
if (x > 25) { x = x - 20; }
```
Separate: 50 → 30, then 30 is still over 25 → 10. With else if: 50 → 30, done.
= 10 and 30
:::

## Braces and the traps without them

Without braces only the **next statement** belongs to the if. The indentation does not count!

```java
int a = 1;
if (a > 5)
    System.out.println("one");
    System.out.println("two");
---
two
```

And a semicolon in the wrong place: `if (a > 5);` ends the if with an empty statement. The block below always runs. Get used to: *always write braces*.

**Whose else is this?** An else belongs to the *nearest* if before it that has no else yet.

::: Look closely
? What is printed?
```java norun
int n = 3;
if (n > 5)
    if (n < 10)
        System.out.println("A");
else
    System.out.println("B");
```
The else belongs to the inner if (n < 10). The outer condition is false, so *everything* is skipped.
= nothing at all
:::

## && and || and !

| a | b | a && b | a \|\| b |
| T | T | T | T |
| T | F | F | T |
| F | T | F | T |
| F | F | F | F |

Order: `!` first, then `&&`, then `||`.

::: Which first?
? `true || false && false`
&& first: false. Then true || false.
= true. (From left to right it would have been false.)
:::

`10 < x < 20` does not work in Java. Write `x > 10 && x < 20`.

## Short-circuit evaluation

Java stops as soon as the result is certain:

- `false && …` → the right side is not even looked at
- `true || …` → the same

```java
int x = 0;
System.out.println(x != 0 && 10 / x > 1);
System.out.println(x == 0 || 10 / x > 1);
---
false
true
```

No division by zero! It is a *protection*, and the order is what matters:

::: Turned around
? `10 / x > 1 && x != 0`, with x = 0
The division comes first.
= ArithmeticException. First the check, then the use. The same with null: `s != null && s.length() > 0`
:::

::: How often is it called?
? The method check() prints "!" and returns true. What does `false && check() || check()` print?
false && … skips the first call. Then false || check(): the second one is called.
= a single !
:::

## Nested ifs and &&

These two are the same:

```java norun
if (age >= 16) {
    if (hasTicket) {
        enter();
    }
}

if (age >= 16 && hasTicket) {
    enter();
}
```

But only as long as there is **no else**. If you want to say "too young" *or* "no ticket," you need the nested form.

## Return the condition itself

| Long | Short |
| `if (n > 0) { return true; } else { return false; }` | `return n > 0;` |
| `if (found == true)` | `if (found)` |
| `if (found == false)` | `if (!found)` |

::: A small free-response part
? A method inRange(int n, int low, int high) should tell whether n lies between low and high, both included.
= `return n >= low && n <= high;`
:::

## Test at the borders

For `score >= 40` test 39, 40, 41. The exam likes to ask: *"For which value do these two programs give different results?"* It is almost always the border itself.

::: Find the difference
? A begins with `if (x >= 10)`, B with `if (x > 10)`. After it both have the same `else if (x >= 5)`. For which int do they differ?
= Only for x = 10
:::

**Write it:** shipping costs. Under $25: $6. From $25 to under $75: $3. From $75: free. Members never pay more than $3. Write the method *shipping(double total, boolean member)*, and test six cases.
