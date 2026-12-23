## The basic form: letter by letter

```java
String s = "code";
for (int i = 0; i < s.length(); i++) {
    String c = s.substring(i, i + 1);
    System.out.print(c + "-");
}
System.out.println();
---
c-o-d-e-
```

`substring(i, i + 1)` is *one* character as a String. Learn it by heart. Nearly every String task in the free-response part begins with these two lines.

| i | i + 1 | Piece |
| 0 | 1 | c |
| 1 | 2 | o |
| 2 | 3 | d |
| 3 | 4 | e |

## How far may i go?

You look at pieces of length k. Then the last start is **length − k**.

| k | Condition |
| 1 | `i < s.length()` |
| 2 | `i < s.length() - 1` |
| 3 | `i < s.length() - 2` |

::: Double letters
? How many double letters are there in "bookkeeper"?
Compare i with i + 1. So i may go only up to length − 2.
oo, kk, ee
= 3
:::

```java
String s = "bookkeeper";
int count = 0;
for (int i = 0; i < s.length() - 1; i++) {
    String a = s.substring(i, i + 1);
    String b = s.substring(i + 1, i + 2);
    if (a.equals(b)) {
        count++;
    }
}
System.out.println(count);
---
3
```

With `i < s.length()` the last trip would crash: i + 2 is beyond the end.

## Three standard tasks

**Count the vowels.** The trick: ask whether the letter occurs in "aeiou."

```java
String s = "education";
int v = 0;
for (int i = 0; i < s.length(); i++) {
    String c = s.substring(i, i + 1);
    if ("aeiou".indexOf(c) >= 0) {
        v++;
    }
}
System.out.println(v);
---
5
```

**Reverse.** Put the new letter *in front*: `r = c + r;`

| c | r |
| | "" |
| c | "c" |
| o | "oc" |
| d | "doc" |
| e | "edoc" |

If you write `r = r + c`, you just copy the word. This tiny difference is a popular exam question.

**Remove a letter.** Copy everything except that letter:

::: Without e
? "eleven" without e
Start with "". If `!c.equals("e")`, add c.
= "lvn"
:::

## Search again and again with indexOf

```java
String s = "the cat in the hat";
int n = 0;
int k = s.indexOf("the");
while (k >= 0) {
    n++;
    s = s.substring(k + 3);
    k = s.indexOf("the");
}
System.out.println(n);
---
2
```

After each find the front part is cut off. Without this line, you would find the same place forever.

::: Overlapping
? How often is "ana" in "banana"? What does this loop count? What does a loop with substring(i, i + 3) count?
ba**na**na: places 1 and 3 overlap.
= The while version counts 1, since it jumps over the whole word. The version letter by letter counts 2. Read the task: which one is wanted?
:::

## Nested loops

The inner loop runs **completely** for each trip of the outer one.

```java
for (int r = 1; r <= 3; r++) {
    for (int c = 1; c <= 4; c++) {
        System.out.print(r * c + " ");
    }
    System.out.println();
}
---
1 2 3 4
2 4 6 8
3 6 9 12
```

The println stands *behind* the inner loop. It ends the row.

### How many times?

- independent: **multiply**. 3 × 4 = 12
- inner depends on outer: **add up**

::: The triangle
? for i from 1 to 5, for j from 1 to i: how many trips?
1 + 2 + 3 + 4 + 5
= 15. In general n(n + 1)/2
:::

::: Four variants of the inner loop
? i runs from 0 to 3. How often does the inside run for j < 4, j < i, j <= i, j = i + 1 to 3?
j < 4: 4 · 4. j < i: 0 + 1 + 2 + 3. j <= i: 1 + 2 + 3 + 4. The last: 3 + 2 + 1 + 0
= 16, 6, 10, 6
:::

The last variant is important: it compares **each pair just once**. In this way you find whether any two values in a list are equal, without comparing a value with itself.

## A pattern from two inner loops

```java
int n = 4;
for (int r = 1; r <= n; r++) {
    for (int k = 0; k < n - r; k++) {
        System.out.print(".");
    }
    for (int k = 0; k < 2 * r - 1; k++) {
        System.out.print("*");
    }
    System.out.println();
}
---
...*
..***
.*****
*******
```

First make a table: row, points, stars. Row 1: 3 and 1. Row 2: 2 and 3. Then you see the formulas n − r and 2r − 1.

**Now you:** write *isPalindrome(String s)*. Compare the first letter with the last, the second with the second-last … How far does i have to go? (Only to the middle: `s.length() / 2`. And `return true` comes only after the loop.) Test with "level," "noon," "ab," "a," and "".
