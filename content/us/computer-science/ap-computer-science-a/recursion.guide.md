## Every recursive method has two parts

1. **Base case:** so small that the answer is known at once. No further call.
2. **Recursive case:** calls itself with a *smaller* problem.

```java
class R {
    static int fact(int n) {
        if (n <= 1) {
            return 1;
        }
        return n * fact(n - 1);
    }
}
// main
System.out.println(R.fact(5));
---
120
```

## Down and back up

!draw 370 218 ; r 20 8 200 34 #cfe8fb+B 6 ; t 120 31 "fact(4) = 4 × …" 15 ; r 50 60 200 34 #cfe8fb+B 6 ; t 150 83 "fact(3) = 3 × …" 15 ; r 80 112 200 34 #cfe8fb+B 6 ; t 180 135 "fact(2) = 2 × …" 15 ; r 110 164 200 34 #d7efdf+G 6 ; t 210 187 "fact(1) = 1" 15 ; > 290,162 262,148 O ; > 262,110 234,96 O ; > 234,58 206,44 O ; t 306 156 "1" 16 ; t 278 104 "2" 16 ; t 250 52 "6" 16 | Blue: waiting. The orange numbers are the results that are handed back up. At the top: 24.

Each call waits until the one below it is done. Each has **its own n**. That is no loop, but a stack of waiting papers.

::: Write it down like this
? What is f(4), if f(n) = n + f(n − 2), and f(n) = 0 for n <= 0?
```java norun
f(4) = 4 + f(2)
f(2) = 2 + f(0)
f(0) = 0
```
Now from bottom to top: 0, 2, 6
= 6
:::

## Before or after the call?

```java
class R {
    static void a(int n) {
        if (n > 0) {
            System.out.print(n + " ");
            a(n - 1);
        }
    }
    static void b(int n) {
        if (n > 0) {
            b(n - 1);
            System.out.print(n + " ");
        }
    }
}
// main
R.a(4);
System.out.println();
R.b(4);
---
4 3 2 1
1 2 3 4
```

What stands *before* the call happens on the way down. What stands *behind* it happens on the way back up.

::: Both
? What does c(2) print, if it prints n, calls c(n − 1), and prints n again, and does nothing for 0?
2, then everything from c(1): 1 1, then 2
= 2 1 1 2
:::

## Digits and Strings

| Task | Base case | Step |
| digit sum | n < 10: n | `n % 10 + f(n / 10)` |
| binary | n < 2: n | `f(n / 2)`, then print `n % 2` |
| reverse a word | length 0: "" | `f(s.substring(1)) + s.substring(0, 1)` |
| power a^n | n = 0: 1 | `a * f(a, n - 1)` |

::: The word backward
? rev("cat")
```text
rev("cat") = rev("at") + "c"
rev("at")  = rev("t")  + "a"
rev("t")   = rev("")   + "t"
```
From bottom to top: "", "t", "ta", "tac"
= "tac"
:::

## Counting the calls

```java
class R {
    static int calls = 0;
    static int fib(int n) {
        calls++;
        if (n <= 1) return n;
        return fib(n - 1) + fib(n - 2);
    }
}
// main
System.out.println(R.fib(6));
System.out.println(R.calls);
R.calls = 0;
R.fib(25);
System.out.println(R.calls);
---
8
25
242785
```

fib calls itself **twice** each time. fib(3) is worked out again and again from the beginning. That is why it is beautiful but slow. A loop needs just 24 steps for fib(25).

::: Count it yourself
? How many calls for fact(5)? For fib(4)?
5, 4, 3, 2, 1. For fib: C(n) = 1 + C(n − 1) + C(n − 2) with C(0) = C(1) = 1: 3, 5, 9
= 5 and 9
:::

## When it never ends

- no base case
- the base case is *jumped over*: `if (n == 0)` with n − 2, begun with 5
- the problem does not become smaller: `f(n)` calls `f(n)`

Then the stack of waiting calls becomes too high: **StackOverflowError**. Ask of every recursion: *Does each step come closer to the base case, and does it hit it?*

## Binary search, recursively

```java
class R {
    static int find(int[] a, int t,
                    int low, int high) {
        if (low > high) return -1;
        int mid = (low + high) / 2;
        if (a[mid] == t) return mid;
        if (a[mid] > t) {
            return find(a, t, low, mid - 1);
        }
        return find(a, t, mid + 1, high);
    }
}
// main
int[] a = {3, 9, 14, 22, 31, 40, 58, 77};
System.out.println(R.find(a, 14, 0, 7));
---
2
```

Do not forget the `return` in front of the recursive call! Without it the result found would get lost on the way up.

## What the exam asks for

You need not write recursive methods in the free-response part. You must be able to **trace** them: what is returned, what is printed, how many calls. Anything that recursion does, a loop can do as well. For things that contain themselves, such as folders in folders, recursion is just much shorter.

::: Mystery
? m(n): if n < 10 return 1, otherwise `return 1 + m(n / 10)`. What does it calculate? m(4096)?
409, 40, 4
= the number of digits: 4
:::

**Try it:** what does the method do that returns true if length < 2, otherwise false if the first and last letters differ, otherwise calls itself with everything *between* them? Test it with "racecar."
