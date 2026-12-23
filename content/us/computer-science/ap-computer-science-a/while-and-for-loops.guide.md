## for and while are the same thing

```java
for (int i = 0; i < 3; i++) {
    System.out.print(i + " ");
}
int k = 0;
while (k < 3) {
    System.out.print(k + " ");
    k++;
}
---
0 1 2 0 1 2
```

Order: **initialize** once, then again and again: **check, body, update**. At the end there is always one more check, which is false.

- *for*: when you know how many times.
- *while*: when you only know when to stop.

## Count the trips

::: Four variants
? (a) i = 0; i < n (b) i = 0; i <= n (c) i = 1; i <= n (d) i = 3; i < 9, always i++
Number for <: end − start. For <=: end − start + 1
= (a) n (b) n + 1 (c) n (d) 6
:::

::: Steps larger than 1
? `for (int i = 0; i <= 9; i += 2)`: which values? What is printed last with `i * 4`?
0, 2, 4, 6, 8. The next, 10, is too large.
= 5 trips; last output 32 (not 36: i never becomes 9)
:::

::: Backward
? `for (int i = 10; i > 0; i -= 3)`
10, 7, 4, 1
= 4 trips
:::

If you are unsure, write the values down. It is quicker than any formula.

## Off by one: test the first and the last

Ask two questions for each loop: *What is the first value? What is the last?* Then most mistakes are already found.

::: What is wrong?
? The sum of 1 to 100: `for (int i = 1; i < 100; i++) sum += i;`
The last value is 99.
= 100 is missing. Either i <= 100 or i < 101.
:::

## Accumulators

| Goal | Start | In the loop |
| sum | 0 | `sum += x;` |
| product | 1 | `p *= x;` |
| count | 0 | `if (…) n++;` |
| largest | first value | `if (x > max) max = x;` |
| text | "" | `s += x;` |

The start must stand **before** the loop. If it is inside, it begins again at 0 on each trip.

## Taking a number apart

`n % 10` gives the last digit, and `n /= 10` cuts it off.

```java
int n = 4728;
int sum = 0;
while (n > 0) {
    int digit = n % 10;
    System.out.print(digit + " ");
    sum += digit;
    n /= 10;
}
System.out.println("sum " + sum);
---
8 2 7 4 sum 21
```

| n | digit | sum |
| 4728 | 8 | 8 |
| 472 | 2 | 10 |
| 47 | 7 | 17 |
| 4 | 4 | 21 |
| 0 | – | end |

The digits come *backward*. And after the loop the original n is lost. If you still need it, work with a copy.

::: Count the digits
? What must be changed? And what comes out for n = 0?
Instead of sum += digit: count++
= For n = 0 the loop does not run at all: 0 digits. But 0 has one digit! A special case that a do-over or an if must catch.
:::

## Reading unknown amounts

```java
// input: 5
// input: 8
// input: -1
Scanner in = new Scanner(System.in);
int sum = 0;
int x = in.nextInt();
while (x != -1) {
    sum += x;
    x = in.nextInt();
}
System.out.println(sum);
---
13
```

The −1 is a **sentinel**: a value that means "end." The first reading takes place *before* the loop, the next ones at its end. In this way −1 is never added.

## Infinite loops

::: Find the reason
? Why does each of them never end?
```java norun
while (n > 0) { sum += n; }          // a
for (int i = 0; i != 9; i += 2) { }  // b
while (x < 10); { x++; }             // c
```
(a) n never changes. (b) 0, 2, … 8, 10: jumps over 9. (c) the semicolon: an empty loop.
= Look at three things: does it change, does it reach the end, and is there a stray semicolon?
:::

## Leaving early: return

```java
static boolean isPrime(int n) {
    if (n < 2) return false;
    for (int d = 2; d < n; d++) {
        if (n % d == 0) return false;
    }
    return true;
}
// main
System.out.println(isPrime(29));
System.out.println(isPrime(51));
---
true
false
```

**The most frequent mistake in such methods:** `return true` stands *in* the loop as an else. Then only d = 2 is tested, and 51 would be "prime." To say "none," you must have looked at *all*. To say "there is one," the first one is enough.

::: Faster
? For n = 1,000,003 the loop runs a million times. How does it go faster?
If n = a × b, one of the two is at most √n.
= `d * d <= n` as the condition: about 1,000 trips
:::

**Project:** write *digitalRoot(int n)*: add up the digits until only one is left. 4728 → 21 → 3. You need a while inside a while. Afterward compare your results with n % 9. Do you see something?
