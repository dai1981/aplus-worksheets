## An expression with only two answers

`7 > 3` is **true**, just as `7 + 3` is 10. You can store it, too:

```csp
age ← 17
adult ← age ≥ 18
DISPLAY(adult)
DISPLAY(NOT adult)
---
false true
```

## Learn the borders

| Words | Symbol | Is 60 in? |
| at least 60, 60 or more, no less than 60 | ≥ 60 | yes |
| more than 60, over 60 | > 60 | no |
| at most 60, up to 60, no more than 60 | ≤ 60 | yes |
| less than 60, under 60 | < 60 | no |

## AND, OR, NOT

::: First the parts, then the whole
? x = 20, y = 17: (x > 19) OR (y < 10), and the same with AND
20 is over 19: true. 17 is not under 10: false.
= OR: true. AND: false.
:::

- "**Between** 10 and 20" is AND: `x ≥ 10 AND x ≤ 20`
- "**Outside**" is OR: `x < 10 OR x > 20`

::: Always and never
? What about `x < 10 AND x > 20`? And `x > 10 OR x < 20`?
No number is smaller than 10 and larger than 20 at the same time. And each number fulfills at least one part of the second.
= The first is *always false*, the second *always true*. Such conditions are useless, and nearly always a mix-up of AND and OR.
:::

## Turning a condition around

*De Morgan's laws*: when NOT goes into the parentheses, AND turns into OR, and each comparison is reversed.

| Original | Its opposite |
| `x > 5` | `x ≤ 5` |
| `x = 5` | `x ≠ 5` |
| `a > 5 AND b < 3` | `a ≤ 5 OR b ≥ 3` |
| `a OR b` | `NOT a AND NOT b` |

::: In everyday words
? "It is *not true* that I have been to Rome and Paris." What do you know?
= At least one is missing: not Rome *or* not Paris. It does *not* mean that I have seen neither of them.
:::

Unsure in the exam? Test both expressions with three numbers. If one result differs, they are not equivalent.

## IF and ELSE: exactly one way

```csp
speed ← 75
IF (speed ≥ 75) {
  DISPLAY("high")
}
ELSE {
  IF (speed ≥ 60) {
    DISPLAY("medium")
  }
  ELSE {
    DISPLAY("low")
  }
}
---
high
```

With 75 the second condition would be true, too, but nobody asks it any more. **As soon as one way is taken, the ELSE is out.** Now compare: three separate IFs.

```csp
speed ← 75
IF (speed ≥ 75) {
  DISPLAY("high")
}
IF (speed ≥ 60) {
  DISPLAY("medium")
}
---
high medium
```

::: Does the order matter?
? In the first program, exchange the 75 and 60 (with their words). What does it display for 80?
80 ≥ 60 → "medium," and the rest is skipped.
= "medium." In a chain going down, the strictest condition must come first.
:::

## Trace nested IFs with a path

::: Follow it
? a = 4, b = 9. What is displayed?
```csp norun
IF (a > b) {
  DISPLAY("x")
}
ELSE {
  IF (a + b > 10) {
    DISPLAY("y")
  }
  ELSE {
    DISPLAY("z")
  }
}
```
4 is not over 9 → ELSE. 4 + 9 = 13, over 10 → y
= y. And how would you reach z? For example with a = 2, b = 3.
:::

The question *"For which inputs is z displayed?"* means: write down all the conditions on the way to z. Here: a ≤ b **and** a + b ≤ 10.

## Short forms you should recognize

These two procedures do the same:

```csp
PROCEDURE isEven1(n) {
  IF (n MOD 2 = 0) {
    RETURN(true)
  }
  ELSE {
    RETURN(false)
  }
}
PROCEDURE isEven2(n) {
  RETURN(n MOD 2 = 0)
}
DISPLAY(isEven1(6))
DISPLAY(isEven2(7))
---
true false
```

The expression *is* already true or false. In the same way, `IF (found = true)` is nothing but `IF (found)`.

## A real decision: leap year

Divisible by 4, but not by 100, unless by 400.

```csp
PROCEDURE leap(y) {
  RETURN(y MOD 400 = 0 OR
         (y MOD 4 = 0 AND y MOD 100 ≠ 0))
}
```

::: Check the four typical years
? 2024, 2025, 1900, 2000
2024: 4 yes, 100 no → true. 2025: no. 1900: divisible by 100, not by 400. 2000: divisible by 400.
= true, false, false, true
:::

**Write one yourself:** a movie costs $12. Under 12 or over 64 years it costs $8. On Tuesdays everybody pays $7. Write the code with as few IFs as possible, and test it with a 70-year-old on a Tuesday.
