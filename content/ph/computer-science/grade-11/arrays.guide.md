## Seven boxes, one name

A fisher writes down his catch for a week. Seven variables `mon, tue, wed …`? And for a year? An array puts them into one row under **one** name:

```java
int[] kilos = {12, 0, 9, 15, 7, 21, 6};
System.out.println(kilos[0]);
System.out.println(kilos[6]);
System.out.println(kilos.length);
---
12
6
7
```

Monday has index 0. Seven boxes, last index six. `length` stands without parentheses here; with a String you write `length()`. Nobody finds this beautiful.

## Two ways to make one

| You know the values | You only know how many |
| `int[] a = {4, 7, 1};` | `int[] a = new int[31];` |

With `new`, Java fills the boxes: 0 for numbers, `false` for booleans, `null` for objects. The size cannot change later. If you need a row that grows, wait for `ArrayList`.

## One step too far

```java
int[] kilos = new int[7];
kilos[7] = 5;
---
Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 7 out of bounds for length 7
```

Read the message slowly: it tells you the index **and** the length. Then look at your loop. Very often there is a `<=` that should be a `<`.

## Four questions about one week

```java
int[] kilos = {12, 0, 9, 15, 7, 21, 6};
int sum = 0;
int best = kilos[0];
int empty = 0;
for (int k : kilos) {
  sum += k;
  if (k > best) best = k;
  if (k == 0) empty++;
}
System.out.println(sum + " " + best + " " + empty);
System.out.println(sum / kilos.length + " " + (double) sum / kilos.length);
---
70 21 1
10 10.0
```

Start with the **first element**, never with 0. If all values are negative, for example a list of debts, 0 would win although it is not in the list.

## Which loop?

| Enhanced `for (int k : kilos)` | Counting `for (int i = 0; …)` |
| you only want to read | you want to change elements |
| you do not need the position | you need the index, or two neighbors |

In the enhanced loop, `k` is a copy. `k = 0;` empties the copy, and the fish stay where they are.

::: Which day was the best?
? You need the index, not the value.
keep `int day = 0;`
in the loop: `if (kilos[i] > kilos[day]) day = i;`
= day is 5: Saturday
:::

## Moving everybody one place

Shift to the left: `for (int i = 0; i < a.length - 1; i++) a[i] = a[i + 1];` The loop ends **one earlier**, because the last one has no neighbor on the right. If you shift to the right, begin at the back. Otherwise the first value runs over all the others like paint.

## Input from the keyboard

In the curriculum guide, `Scanner` belongs to the same quarter. Together they are strong:

```java
// input: 3
// input: 85 92 78
Scanner in = new Scanner(System.in);
int n = in.nextInt();
int[] g = new int[n];
for (int i = 0; i < n; i++) g[i] = in.nextInt();
int s = 0;
for (int v : g) s += v;
System.out.println(s / (double) n);
---
85.0
```

## A week of your own

Record something for seven days: glasses of water, minutes in the jeep, messages. Put it into an array and let Java find the average, the best day, and how many days were above the average. The last question needs **two** loops. Why?
