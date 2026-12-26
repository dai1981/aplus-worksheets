## Ask the one in front of you

You stand in a long line and want to know your number. You do not see the front. So you ask the person ahead: “What is your number?” That person does not know either and asks the next. At last someone says: “I am first. One.” The answer comes back, and everyone adds one.

That is recursion. Nobody counted the line. Everybody solved a **slightly smaller** problem.

```java
static int number(int peopleAhead) {
  if (peopleAhead == 0) return 1;
  return number(peopleAhead - 1) + 1;
}
// main
System.out.println(number(6));
---
7
```

## Two parts, always

1. **Base case**: the one who knows the answer without asking.
2. **Recursive case**: ask for something smaller, then do a little bit yourself.

If the first part is missing, or the problem does not get smaller, the calls pile up until the memory for them is full: **StackOverflowError**.

## Way there and way back

```java
static void show(int n) {
  if (n == 0) { System.out.print("| "); return; }
  System.out.print(n + " ");
  show(n - 1);
  System.out.print(n + " ");
}
// main
show(3);
System.out.println();
---
3 2 1 | 1 2 3 
```

What stands **before** the call happens on the way down. What stands **after** it waits and happens on the way back, in reverse order. Cover one of the two prints and predict the output.

## Trace it on paper

::: f(4) with `if (n <= 1) return 1; return n * f(n - 1);`
? Write each call on its own line, indented.
f(4) = 4 × f(3); f(3) = 3 × f(2); f(2) = 2 × f(1); f(1) is 1
back: f(2) is 2, f(3) is 6
= f(4) is 24
:::

Do not try to hold it all in your head. Even experienced people take a pencil.

## Trust

When you **write** a recursive method, do not trace. Trust. Assume the method already works for the smaller case, and ask only: *What do I add?*

> The sum of the digits of 472 is the last digit, 2, plus the sum of the digits of 47.

```java
static int digits(int n) {
  if (n < 10) return n;
  return n % 10 + digits(n / 10);
}
// main
System.out.println(digits(472));
---
13
```

The sentence became the program, almost word for word.

## Loop or recursion?

| Take a loop | Take recursion |
| you simply repeat | the thing contains smaller copies of itself |
| counting, adding up | folders in folders, family trees, merge sort |

Everything a loop can do, recursion can do as well, and the other way around. The question is which version you will still understand next month. A folder contains files and folders, which contain files and folders. For that, the recursive version is five lines long. The loop is a headache.

## A warning called Fibonacci

`fib(n) = fib(n-1) + fib(n-2)` looks elegant. But `fib(5)` computes `fib(3)` twice and `fib(2)` three times, and it gets worse quickly. Beautiful is not always fast.

## Three exercises for a rainy day

1. Reverse a word recursively: *the last letter, then the reverse of the rest.*
2. A frog climbs a stair with n steps and takes one or two at a time. In how many ways? Try 1, 2, 3, 4 by hand. Do you know these numbers?
3. Find something recursive at home. Hint: hold a mirror in front of a mirror.
