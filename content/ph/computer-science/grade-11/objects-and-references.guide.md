## The plan and the jeep

On paper there is **one** plan for a jeepney: it has a route, a number of seats, and it can pick up passengers. On the road there are thousands of jeeps, each with its own route and its own passengers. The plan is the **class**. Each jeep is an **object**.

```java
class Jeepney {
  private int free;
  public Jeepney(int seats) { free = seats; }
  public void ride(int people) { free -= people; }
  public int getFree() { return free; }
}
// main
Jeepney a = new Jeepney(22);
Jeepney b = new Jeepney(18);
a.ride(5);
System.out.println(a.getFree() + " " + b.getFree());
---
17 18
```

Five people got into jeep `a`. Jeep `b` did not notice. Each object keeps its own data.

## What `new` really does

1. It finds a place in memory for the object.
2. It runs the **constructor**, which sets the first values.
3. It hands back a **reference**: the address where the object lives.

So the variable `a` does not contain a jeep. It contains the way to a jeep. If this sounds like hair-splitting, look at the next program.

## One jeep, two drivers

```java
class Jeepney {
  private int free;
  public Jeepney(int seats) { free = seats; }
  public void ride(int people) { free -= people; }
  public int getFree() { return free; }
}
// main
Jeepney a = new Jeepney(22);
Jeepney b = a;
b.ride(4);
System.out.println(a.getFree());
---
18
```

`b = a` copies the **address**, not the jeep. Two people now have a key to the same vehicle. Whatever one does, the other will find. Compare this with numbers: after `int y = x;` the two variables go separate ways.

::: Count the objects
? `Jeepney a = new Jeepney(22); Jeepney b = new Jeepney(22); Jeepney c = b;` How many jeeps?
count the word `new`, not the variables
= two jeeps, three variables
:::

## The empty hand

`Jeepney c = null;` means: this variable refers to nothing. That is allowed, and often useful. What is not allowed is asking nothing to do something. `c.ride(1)` stops the program with a **NullPointerException**, the most common exception in the life of a Java programmer.

When you meet it, do not stare at the line and ask “What is wrong with ride?” Ask: *Which variable before the dot is empty, and where should it have been filled?*

## void and not void

| Method | Asks or orders? | How you use it |
| `getFree()` | asks, gives an `int` | inside something: `int f = a.getFree();` |
| `ride(4)` | orders, `void` | alone on a line: `a.ride(4);` |

`int f = a.ride(4);` does not compile: an order has no answer.

## Words your teacher will use

**Attribute** or instance variable: what an object knows. **Behavior** or method: what it can do. **Instance**: another word for object. **Instantiate**: make one with `new`. Say one sentence with each of them about a thing in your room.

## Play it with paper

Give three classmates a slip that says `a`, `b`, `c`, and put two chairs in front as objects. Read lines such as `b = a;` or `c = new Jeepney(10);` aloud. After each line everybody points at a chair. Is anyone pointing at nothing? Then you have found a `null`. Is nobody pointing at a chair any more? Java’s garbage collector will take it away.
