## The notebook under the counter

Aling Nena keeps her sari-sari store in a notebook: *eggs 24, sugar 3.5 kilos, Mang Tino has not paid yet.* Three notes, three kinds of data. A program needs the same three kinds, and Java wants to know the kind **before** it stores anything.

| In the notebook | Type | Declaration |
| 24 eggs | `int` | `int eggs = 24;` |
| 3.5 kilos | `double` | `double sugar = 3.5;` |
| paid? no | `boolean` | `boolean paid = false;` |

Java has eight primitive types. The others are `byte`, `short`, `long`, `float` and `char`. You will read them in books, but these three do most of the work in this course.

## Why Java is so strict

A variable in Java is a box with a fixed label. `eggs` was made for whole numbers and will refuse 24.5. This feels like an annoying clerk, but the clerk catches mistakes before the program runs. The compiler finds them; your customer does not.

```java
int eggs = 24;
double price = 9.5;
double total = eggs * price;
System.out.println(total);
---
228.0
```

An `int` times a `double` gives a `double`. If you had written `int total`, the program would not compile.

## Trays of twelve

The most useful pair of operators in a store is `/` and `%`.

```java
int eggs = 50;
System.out.println(eggs / 12);
System.out.println(eggs % 12);
---
4
2
```

Four full trays, two eggs left. When both numbers are `int`, the slash **throws the decimals away**. The percent sign has nothing to do with percent: it gives the remainder.

::: Change in bills
? You owe a customer ₱87. How many ₱20 bills, and how much is left?
`87 / 20` gives 4
`87 % 20` gives 7
= four ₱20 bills and ₱7 in coins
:::

## Reading short forms

| Short | Long | If `x` was 10 |
| `x += 3` | `x = x + 3` | 13 |
| `x -= 3` | `x = x - 3` | 7 |
| `x *= 3` | `x = x * 3` | 30 |
| `x /= 3` | `x = x / 3` | 3 |
| `x %= 3` | `x = x % 3` | 1 |
| `x++` | `x = x + 1` | 11 |

Read `=` as **“now gets”**, never as “is equal to”. In algebra, *x = x + 1* is nonsense. In Java it is Monday morning: the new stock is the old stock plus one.

## Trace like a cashier

Draw one column for each variable. Cross out the old value; do not erase it. You will want to see where you went wrong.

```java
int a = 8;
int b = 3;
a += b;
b = a / b;
a %= 4;
System.out.println(a + " " + b);
---
3 3
```

After line 3, `a` is 11. Then `b` becomes 11 / 3, which is 3. At last `a` becomes 11 % 4, which is 3.

## Names that help

`int d;` tells nobody anything. `int daysUntilPayday;` needs no comment. Java programmers write variables with a small first letter and a capital at each new word. A name cannot begin with a digit and cannot contain a space, and `Total` and `total` are two different boxes.

## Try it at home

Open a notebook from a real store, a school canteen or your own allowance. Write a declaration for ten entries. Which type did you need most? And one trap: is a cellphone number an `int`? No. It starts with 0, it is never added to anything, and it is too long. It is text.
