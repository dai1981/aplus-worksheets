## Create

- with values: `int[] a = {4, 8, 15, 16};`
- with a size: `double[] d = new double[50];` all 0.0

| Type | Filled with |
| `int[]` | 0 |
| `double[]` | 0.0 |
| `boolean[]` | false |
| `String[]`, other objects | **null** |

The length is fixed. `a.length` has *no* parentheses (String: `s.length()`, ArrayList: `list.size()`).

!cells 4 8 15 16 23 42 | a.length is 6. a[6] throws an ArrayIndexOutOfBoundsException.

::: Read
? With the array above: `a[a.length - 1]`, `a[a[0]]`, `a[2] - a[1]`, `a[a.length / 2]`
a[0] is 4, and a[4] is 23.
= 42, 23, 7, 16
:::

## Two loops

| | `for (int i = 0; …)` | `for (int x : a)` |
| gives | the position | the value |
| change elements | yes | **no** |
| only some, backward, neighbors | yes | no |
| just look at everything | yes | yes, shorter |

```java
int[] a = {1, 2, 3};
for (int x : a) {
    x = x * 10;
}
System.out.println(a[0] + " " + a[2]);
for (int i = 0; i < a.length; i++) {
    a[i] = a[i] * 10;
}
System.out.println(a[0] + " " + a[2]);
---
1 3
10 30
```

x is only a *copy*. The exam asks this question practically every year.

## The standard algorithms

**Largest value.** Begin with the first *element*, not with 0:

```java
int[] t = {-8, -3, -12};
int max = t[0];
for (int x : t) {
    if (x > max) max = x;
}
System.out.println(max);
---
-3
```

With `max = 0` you would get 0, a value that does not occur at all.

**Average:** `(double) sum / a.length`

**At least one, or all?**

| Question | in the loop | after the loop |
| at least one even? | found: `return true` | `return false` |
| all even? | counterexample: `return false` | `return true` |

**Neighbors:** compare `a[i]` with `a[i + 1]`, so `i < a.length - 1`.

::: Count the climbs
? temps 61, 64, 63, 70, 75, 75: how often is a day warmer than the day before?
61→64 yes, 64→63 no, 63→70 yes, 70→75 yes, 75→75 no
= 3
:::

## Shift

Everything one place to the left, and the first goes to the end. Before you overwrite something, save it!

!cells before: 7~ 2 9 5 / after: 2* 9* 5* 7! | The gray 7 has to wait in a variable until the end.

```java
int[] a = {7, 2, 9, 5};
int first = a[0];
for (int i = 0; i < a.length - 1; i++) {
    a[i] = a[i + 1];
}
a[a.length - 1] = first;
for (int x : a) {
    System.out.print(x + " ");
}
---
2 9 5 7
```

::: To the right
? What happens if you write `a[i] = a[i - 1]` for i = 1, 2, 3 …?
a[1] becomes 7, then a[2] becomes a[1], again 7, and so on.
= Everything becomes 7. To the right you must run *from the end to the front*.
:::

## Reverse

Swap the first and the last, the second and the second-last. Only to the middle!

```java
int[] a = {1, 2, 3, 4, 5};
for (int i = 0; i < a.length / 2; i++) {
    int j = a.length - 1 - i;
    int temp = a[i];
    a[i] = a[j];
    a[j] = temp;
}
System.out.println(a[0] + "" + a[1] + a[4]);
---
541
```

::: What if you run to the end?
? The loop goes to `a.length` instead of `a.length / 2`.
Each pair is swapped twice.
= The array looks the same as before.
:::

## Arrays are objects

`int[] b = a;` does **not** copy. Both names point to the same array. For a real copy you need `new int[a.length]` and a loop. If a method changes the elements of an array parameter, the caller sees it.

```java
int[] a = {1, 2, 3};
int[] b = a;
b[0] = 99;
System.out.println(a[0]);
---
99
```

## Arrays of objects

`Dog[] dogs = new Dog[3];` makes three empty places (null), not three dogs. Each one must be created. While going through: `dogs[i].getAge()`.

::: A counting table
? 500 dice rolls are to be counted. How, without six variables?
An array of length 7 (place 0 stays empty): `count[roll]++`
= The value itself is the index. A strong trick, and a very short one.
:::

**Challenge:** a method that finds the *longest run* of equal neighbors: {3, 3, 5, 5, 5, 2} → 3. You need two variables: the current run and the best one. Think of the case in which the longest run stands at the very end.
