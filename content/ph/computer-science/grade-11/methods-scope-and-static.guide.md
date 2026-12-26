## “Pabili po ng yelo!”

You call at the store, say how much you want, and something comes back over the counter. You do not see how it is made. That is a method:

- the **name** you call
- the **parameters**: what you hand over
- the **return value**: what comes back

```java
static double discount(double price) {
  return price * 0.8;
}
// main
System.out.println(discount(50));
System.out.println(discount(discount(100)));
---
40.0
64.0
```

Look at the second call. The inner one runs first and gives 80.0, which goes straight into the outer one.

## return is not print

`return` hands the value to the caller. `println` shows it to a human. A method that prints cannot be used in a calculation: `int x = show(5);` fails if `show` is `void`. And `return` ends the method at once. Lines behind it never run.

## Java copies what you hand over

```java
static void raise(int wage) { wage += 100; }
// main
int wage = 610;
raise(wage);
System.out.println(wage);
---
610
```

No raise, sorry. The method got a **copy** of the number and worked on that. The original in `main` does not know anything about it. To really change it, the method must return the new value: `wage = raise(wage);`

## Scope: the four walls

A variable lives between the braces in which it was born.

| Kind | Born | Dies |
| local variable | at its declaration | at the closing brace |
| parameter | when the method is called | when the method ends |
| instance variable | with `new` | with the object |
| static variable | when the class is loaded | at the end of the program |

“cannot find symbol” often means: you are standing in another room. A variable declared in the head of a `for` loop is gone after the loop.

## static: one for everybody

At the clinic there is one machine that prints numbers. Each patient has an own ticket, but the machine is shared.

```java
class Ticket {
  private static int next = 1;
  private int no;
  public Ticket() { no = next; next++; }
  public int getNo() { return no; }
  public static int waiting() { return next - 1; }
}
// main
Ticket ana = new Ticket();
Ticket ben = new Ticket();
System.out.println(ben.getNo());
System.out.println(ana.getNo());
System.out.println(Ticket.waiting());
---
2
1
2
```

`next` exists once, for the class. `no` exists in every ticket. `waiting()` is static, so you ask the **class**: `Ticket.waiting()`.

::: Why can waiting() not use no?
? A static method runs without an object. Whose `no` should it take?
there may be a hundred tickets, or none
= Java refuses: “non-static variable cannot be referenced from a static context”
:::

Now you also know why `main` is static. When the program starts, there is no object yet.

## Overloading: same name, other goods

`Math.abs(-3)` gives an `int`, `Math.abs(-3.5)` a `double`. Two methods may share a name if their parameter lists differ. Java looks at what you hand over and picks the right one.

## Good methods are short

One method, one job, and a name that says it: `isLeapYear`, `countVowels`, `printReceipt`. If you need the word *and* to describe it, cut it in two.

## Detective work

Take a program you have written and mark every variable with a color: local, parameter, instance, static. Is there a static one that should belong to each object? Then all your customers share one bank account. It has happened to others.
