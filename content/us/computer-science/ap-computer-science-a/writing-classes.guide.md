## The blueprint, in a fixed order

```java
class Account {
    // 1. instance variables
    private String owner;
    private int cents;

    // 2. constructor
    public Account(String owner, int c) {
        this.owner = owner;
        cents = c;
    }

    // 3. accessor
    public int getCents() {
        return cents;
    }

    // 4. mutator
    public void deposit(int amount) {
        if (amount > 0) {
            cents += amount;
        }
    }
}
// main
Account a = new Account("Mia", 500);
a.deposit(250);
a.deposit(-9999);
System.out.println(a.getCents());
---
750
```

| Part | Return type | Task |
| constructor | none, *not even void* | give each instance variable a value |
| accessor | type of the value | give information, change nothing |
| mutator | mostly void | change the state |

## Why private?

If cents were public, anyone could write `a.cents = -9999;`. So however carefully deposit checks, it would be useless. With private there is only one way in, and the class itself decides what is allowed. This is **encapsulation**. It has a second advantage: later you can store something else inside, and the programs that use the class do not notice.

On the exam: **instance variables always private, constructors and requested methods public.** Public variables cost a point.

## Default values

What the constructor does not set gets 0, 0.0, false, or null. *Local* variables, on the other hand, have no default value at all: using them without a value is a compiler error.

::: Find the mistake
? The counter always begins at 0. Why?
```java norun
private int count;
public Clicker(int start) {
    int count = start;
}
```
What does getCount() give after new Clicker(5)?
*int count* creates a new, local variable, which disappears at the end of the constructor. The instance variable remains 0.
= 0. Leave out the word int. This is one of the most frequent errors of all in the class question.
:::

## this

`this` is the object that is just being worked on. You need it when a parameter has the *same name* as the instance variable:

- `owner = owner;` stores the parameter in itself: useless
- `this.owner = owner;` right

Or you give the parameter another name (`o`). Both are fine.

`this` can also be handed on: `other.add(this);` or `return this;`.

## From the text to the class: FRQ 2

> # The task
> A StepTracker records the steps of a person. When it is created, it gets the daily goal. addDay(steps) records one day. activeDays() tells how many days reached the goal. average() gives the average per day as a double, or 0.0 if no day has been recorded.

**Step 1: what must the object remember?** Go through the methods.

| Method | needs |
| addDay | changes the memory |
| activeDays | goal, number of active days |
| average | sum, number of days |

So four variables: goal, active, total, days. Not needed: the steps of each single day.

**Step 2: headings.** Copy names, types, and order exactly from the task.

**Step 3: the contents.**

```java
class StepTracker {
    private int goal;
    private int active;
    private int total;
    private int days;

    public StepTracker(int g) {
        goal = g;
    }

    public void addDay(int steps) {
        total += steps;
        days++;
        if (steps >= goal) {
            active++;
        }
    }

    public int activeDays() {
        return active;
    }

    public double average() {
        if (days == 0) {
            return 0.0;
        }
        return (double) total / days;
    }
}
// main
StepTracker t = new StepTracker(10000);
System.out.println(t.average());
t.addDay(9000);
t.addDay(10000);
t.addDay(12500);
System.out.println(t.activeDays());
System.out.println(t.average());
---
0.0
2
10500.0
```

## Checklist for the points

1. class heading with *public class Name*
2. instance variables private, right types
3. constructor: heading right, all variables set
4. methods public, with exactly the required heading
5. *return* instead of System.out.println (printing is not returning!)
6. cast for the average, special case 0
7. the example in the task: go through it by hand

::: Print or return?
? The task says: "returns the number of active days." Someone writes System.out.println(active); in the method. How many points?
= The point for the return is gone. And with int as the return type, it does not even compile.
:::

::: Objects in objects
? A class Team has a private Account cash. How do you write a method in Team that pays in 100 cents?
Team cannot reach cash.cents. It must use the public method.
= `cash.deposit(100);`
:::

**Train:** the class *Parking* (number of places; `enter()` returns true if there was room, otherwise false; `leave()`; `free()`). Which variables do you need? Two are enough. Then invent a test in which it is full.
