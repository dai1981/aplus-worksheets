## static: one for all

| | instance variable | static variable |
| How many are there? | one per object | one for the whole class |
| Belongs to | `mia` | `Student` |
| Example | name | number of students so far |

```java
class Ticket {
    private static int next = 100;
    private int number;
    public Ticket() {
        number = next;
        next++;
    }
    public int getNumber() {
        return number;
    }
    public static int sold() {
        return next - 100;
    }
}
// main
Ticket a = new Ticket();
Ticket b = new Ticket();
Ticket c = new Ticket();
System.out.println(b.getNumber());
System.out.println(Ticket.sold());
---
101
3
```

!draw 370 170 ; r 120 8 130 42 #fde3b8+O 8 ; t 185 35 "next: 103" 16 ; r 8 110 105 42 #cfe8fb+B 8 ; t 60 137 "number: 100" 14 ; r 132 110 105 42 #cfe8fb+B 8 ; t 184 137 "number: 101" 14 ; r 256 110 105 42 #cfe8fb+B 8 ; t 308 137 "number: 102" 14 ; > 80,108 150,54 S ; > 185,108 185,54 S ; > 290,108 222,54 S | Three objects with their own number, and all three look at the same next.

**A static method has no this.** It does not know which object is meant. So it must not use instance variables directly.

::: Which lines are not allowed?
? In the class Ticket: (a) static method uses next (b) static method uses number (c) instance method uses next (d) static method calls getNumber()
(b) and (d): *whose* number?
= (b) and (d). An instance method may do everything.
:::

This is also the reason for the famous message "non-static method cannot be referenced from a static context," when main calls a method without static.

## Scope: where does a name live?

A variable lives from its declaration to the closing brace `}` of its block.

::: Where does it go wrong?
? Why does the last line not compile?
```java norun
for (int i = 0; i < 5; i++) {
    int last = i;
}
System.out.println(last);
```
last and i live only within the loop.
= Compiler error. Declare last *before* the loop.
:::

If a local variable or a parameter has the same name as an instance variable, the **local one wins** (shadowing).

```java
class Box {
    private int n = 5;
    public void test(int n) {
        System.out.println(n);
        System.out.println(this.n);
    }
}
// main
Box b = new Box();
b.test(9);
---
9
5
```

## Parameters: the value is copied

```java
class Tool {
    static void twice(int n) {
        n = n * 2;
    }
    static int doubled(int n) {
        return n * 2;
    }
}
// main
int x = 7;
Tool.twice(x);
System.out.println(x);
x = Tool.doubled(x);
System.out.println(x);
---
7
14
```

*twice* works on its own copy. If something is to come out, you need `return`, and the caller must store it.

::: Swap?
? Can a method swap(int a, int b) exchange two variables of the caller?
= No. It only exchanges its copies. With two places of an *array* it works, since the arrow to the array is copied and both look at the same array.
:::

## Calls within calls

Work from the inside outward.

::: Two times process
? process halves an even number and adds 5 to an odd one. What is process(process(6))?
```java norun
process(6) → 3     // even
process(3) → 8     // odd
```
= 8
:::

::: Mind the order
? `int k = f(2) + f(3);`, where f prints its number and returns twice its number. What appears on the screen, and what is k?
From left to right: 2 and 3 are printed. 4 + 6
= "2", "3" and k = 10. The printing happens during the calculation, not afterward.
:::

## return ends the method at once

Code after a return in the same block does not compile. And a method with a return type must give something back on **every** path:

```java norun
static int sign(int n) {
    if (n > 0) return 1;
    if (n < 0) return -1;
}   // error: missing return for 0
```

You see that for 0 nothing comes. The compiler sees it, too.

## Preconditions

`/** Precondition: n > 0 */` means: the *caller* must see to it. You need not check it in the method, and on the exam you should not waste any time on it. The **postcondition** says what is true afterward: that is your job.

## Why methods at all?

- A name replaces a comment: `isLeapYear(y)`
- Written once, tested once, used ten times
- In FRQs, part (b) often says: *"You must use the method from part (a)."* Then call it! And even if your part (a) was wrong, you can get full points for (b).

**Exercise:** a class *Robot* that gives each robot a serial number, and counts how many were built in total. The method *newer(Robot r)* returns true if this robot is newer than r. Which parts are static? *(Only the counter and its getter.)*
