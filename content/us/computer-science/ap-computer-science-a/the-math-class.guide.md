## Read a method signature

`static double pow(double base, double exponent)`

| Part | Tells you |
| `static` | call it with the class name: `Math.pow` |
| first `double` | this type comes **back** |
| `pow` | name |
| in the parentheses | how many arguments, and which types |

The **signature** in the strict sense is just the *name and the list of parameter types*: pow(double, double). The return type does not belong to it. Two methods of the same class can have the same name if the parameter lists differ: that is **overloading**. `Math.abs(int)` gives an int, `Math.abs(double)` a double.

::: What will the compiler say?
? `int k = Math.pow(2, 3);`
pow gives back a double: 8.0. It does not fit into an int without a cast.
= error. Correct: `int k = (int) Math.pow(2, 3);`
:::

## The four on the reference sheet

```java
System.out.println(Math.abs(-7));
System.out.println(Math.abs(-7.5));
System.out.println(Math.pow(2, 10));
System.out.println(Math.sqrt(49));
---
7
7.5
1024.0
7.0
```

pow and sqrt **always** give a double: 7.0, not 7. In multiple-choice questions this ".0" decides.

::: Translate the formula
? The distance between (x1, y1) and (x2, y2)
Square root of (difference in x)² plus (difference in y)²
```java norun
Math.sqrt(Math.pow(x2 - x1, 2)
        + Math.pow(y2 - y1, 2))
```
= Work from the outside to the inside when you write it.
:::

::: Nested calls
? `Math.sqrt(Math.abs(-9 - 7))`
Inside first: −16, then 16, then 4.0
= 4.0
:::

`x^2` does **not** square anything in Java. The `^` means something else (XOR). Write `x * x` or pow.

## Math.random(): from [0, 1) to any range

You get a double with **0.0 ≤ r < 1.0**. 1.0 itself never comes.

!flow random: 0 to 0.99… ; × 6: 0 to 5.99… ; (int): 0 to 5 ; + 1: 1 to 6 | Stretch, cut, shift.

**Formula for low to high:** `(int) (Math.random() * (high - low + 1)) + low`

::: Forward and backward
? (a) from 6 to 19 (b) What does `(int) (Math.random() * 16) + 2` give?
(a) 19 − 6 + 1 = 14 values
(b) 16 values, starting at 2: the last one is 2 + 16 − 1
= (a) `(int) (Math.random() * 14) + 6` (b) 2 to 17
:::

The *number behind the times sign* says **how many** values. The *number at the end* is the **smallest**.

### The three classic mistakes

| Code | Result |
| `(int) Math.random() * 6 + 1` | always 1: the cast comes too early |
| `(int) (Math.random() * 6)` | 0 to 5: no shift |
| `(int) (Math.random() * (19 - 6)) + 6` | 6 to 18: + 1 forgotten |

::: Steps of ten
? One of the numbers 10, 20, 30, … 100
First a number from 1 to 10, then times 10
= `((int) (Math.random() * 10) + 1) * 10`
:::

## Probabilities

`Math.random() < 0.3` is true in 30% of the cases. No cast is needed at all.

::: A coin and an unfair coin
? Write an if for "heads" (a) with 50% (b) with 65%
= (a) `if (Math.random() < 0.5)` (b) `if (Math.random() < 0.65)`
:::

You need the same random number for several questions? Store it *once*:

```java norun
double r = Math.random();
if (r < 0.5) {
    System.out.println("sun");
} else if (r < 0.8) {
    System.out.println("clouds");
} else {
    System.out.println("rain");
}
```

50% sun, 30% clouds (0.5 to 0.8), 20% rain. If you called Math.random() again in the second line, clouds would be 0.8 of the remaining half: 40%.

## Libraries, packages, API

`Math` belongs to the package *java.lang* and is always there. Other classes must be fetched: `import java.util.ArrayList;`. The **API documentation** tells you what a class offers: signature, meaning, special cases. You need to know *what* a method does, not *how*. That is abstraction.

::: Look into the description
? "static double hypot(double a, double b): returns the length of the hypotenuse." What does Math.hypot(3, 4) give?
= 5.0. You have just used a method that you had never seen before, only by its description. Exactly this is tested on the exam.
:::

## void or a value?

A method with a return value stands *within* an expression: `double d = Math.sqrt(2);`. If you only write `Math.sqrt(2);`, it calculates and throws the result away. That is no error message, but no use either.

**Game:** write a program that draws 5 different random numbers from 1 to 35. How do you prevent a number from coming up twice? Come back to this question when you know ArrayList. Then it is very easy.
