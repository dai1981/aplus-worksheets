## Two expressions are equivalent if …

… they give the same result for **every** possible input. A single counterexample is enough to disprove it. To *prove* it, you check all rows of a truth table, or use laws.

## De Morgan: three changes

To remove a ! in front of a parenthesis:

1. `&&` ↔ `||`
2. turn each part around
3. take away the parenthesis's !

| Before | Turned around |
| `==` | `!=` |
| `<` | `>=` |
| `>` | `<=` |
| `<=` | `>` |
| `a` | `!a` |
| `!a` | `a` |

::: Step by step
? `!(x < 17 || y == 20)`
|| → &&, x < 17 → x >= 17, y == 20 → y != 20
= `x >= 17 && y != 20`
:::

::: The proof with a table
? `!(a && b)` and `!a || !b`
a, b = T T: F and F. T F: T and T. F T: T and T. F F: T and T.
= The same in all four rows, so they are equivalent. (With !a && !b the rows T F and F T would differ.)
:::

::: Three parts, one of them already with !
? `!(a && !b || c)`
Mind the order: (a && !b) belongs together. Outside first: !(a && !b) && !c
Then the inside: (!a || b)
= `(!a || b) && !c`. **The parentheses are needed**, because && binds more strongly.
:::

## Why does this come up in real programs?

"Repeat until *found or at the end*" must be turned into a while condition:

- stop when: `found || i >= n`
- so continue while: `!(found || i >= n)`
- which is: `!found && i < n`

```java
int[] a = {4, 8, 15, 16};
int i = 0;
while (i < a.length && a[i] != 15) {
    i++;
}
System.out.println(i);
---
2
```

## Simplify

| Long | Short |
| `b == true` | `b` |
| `!(!b)` | `b` |
| `x > 5 && x > 9` | `x > 9` |
| `x > 5 \|\| x > 9` | `x > 5` |
| `x > 5 \|\| x <= 5` | `true` |
| `x > 5 && x <= 5` | `false` |

::: Remember with a picture
? Why does && keep the *stricter* one and || the *looser* one?
= && is the overlap of the two rays on the number line, || is everything that is covered by at least one.
:::

!cells x: 3 5 6 7 9 10 12 / >5: F~ F~ T* T* T* T* T* / >9: F~ F~ F~ F~ F~ T* T* / and: F F F F F T! T! / or: F F T! T! T! T! T! noidx | “And” gives the same row as x > 9. “Or” gives the same row as x > 5.

## Test instead of thinking: a strategy for the exam

You are to find the equivalent expression among five? Take one value for each case, for example x = 16, 17, 18 and y = 20, 21. Work out the original. Cross out every choice that differs. After two or three tests, mostly just one is left.

## Comparing objects

!draw 360 160 ; r 10 12 60 32 #eaf4ec+G 6 ; t 40 33 "a" 17 ; r 10 62 60 32 #eaf4ec+G 6 ; t 40 83 "b" 17 ; r 10 112 60 32 #eaf4ec+G 6 ; t 40 133 "c" 17 ; r 215 22 130 40 #cfe8fb+B 8 ; t 280 48 '"java"' 16 ; r 215 100 130 40 #cfe8fb+B 8 ; t 280 126 '"java"' 16 ; > 72,28 211,40 O ; > 72,78 211,50 O ; > 72,128 211,120 O | a == b is true, a == c is false. a.equals(c) is true.

| | asks | for |
| `==` | the same object? | int, double, boolean, null |
| `equals` | the same content? | String and other objects |

::: Three questions about the picture
? a == b, b == c, b.equals(c)
= true, false, true
:::

If two references are ==, then equals is also true. The other way around it need not be.

**With null always ==:** `s == null`. If s is null, `s.equals(null)` throws an exception.

## Your own classes

Without anything further, equals in your own class does the same as ==. If two points with the same coordinates are to be "equal," the class itself must say so. Until then you compare by hand:

```java
class Point {
    private int x, y;
    public Point(int a, int b) {
        x = a;
        y = b;
    }
    public boolean same(Point p) {
        return x == p.x && y == p.y;
    }
}
// main
Point p = new Point(2, 3);
Point q = new Point(2, 3);
System.out.println(p == q);
System.out.println(p.equals(q));
System.out.println(p.same(q));
---
false
false
true
```

Within the class Point you may use the private data of *another* Point: `p.x`.

## Integers, too, are objects

With `ArrayList<Integer>`, `list.get(0) == list.get(1)` compares the arrows! With small numbers it often works by chance, with large ones it does not. Take `equals`, or store the value in an int first.

**Puzzle:** in an old house there are two switches a and b for one lamp. It is on when exactly one of them is up. Write this (1) with &&, ||, and !, (2) as short as possible for booleans. *(1: a && !b || !a && b. 2: a != b.)*
