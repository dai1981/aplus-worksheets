## Class and object

A class is the *form*, an object is a filled-in form. `Dog` says that each dog has a name and an age. `rex` and `luna` are two dogs with their own values.

```java
class Dog {
    private String name;
    private int age;
    public Dog(String n, int a) {
        name = n;
        age = a;
    }
    public void birthday() { age++; }
    public int getAge() { return age; }
}
// main
Dog rex = new Dog("Rex", 3);
Dog luna = new Dog("Luna", 3);
rex.birthday();
System.out.println(rex.getAge());
System.out.println(luna.getAge());
---
4
3
```

`new Dog("Rex", 3)` does two things: it reserves memory, and calls the **constructor**. The constructor has the same name as the class.

## The variable holds an arrow, not the dog

!draw 360 150 ; r 10 15 70 34 #eaf4ec+G 6 ; t 45 37 "a" 17 ; r 10 95 70 34 #eaf4ec+G 6 ; t 45 117 "b" 17 ; r 220 42 125 62 #cfe8fb+B 8 ; t 282 68 "Counter" 15 ; t 282 91 "count: 7" 15 ; > 82,32 216,62 O ; > 82,112 216,84 O | After b = a there are two variables but only one object.

```java
class Counter {
    private int count;
    public Counter(int s) { count = s; }
    public void add(int n) { count += n; }
    public int getCount() { return count; }
}
// main
Counter a = new Counter(5);
Counter b = a;
b.add(2);
System.out.println(a.getCount());
Counter c = new Counter(7);
System.out.println(a == b);
System.out.println(a == c);
---
7
true
false
```

`==` compares the *arrows*: do both point to the same object? c has the same number inside, but it is a different object.

**Rule:** count the word *new*. So many objects there are. The assignment `b = a` never makes a new one.

::: Draw it
? What is q.getCount() at the end?
```java norun
Counter p = new Counter(1);
Counter q = new Counter(1);
q = p;
p.add(4);
```
And what has become of the second object?
q now points to the first one. 1 + 4 = 5
= 5. Nobody points to the second object any more; Java clears it away by itself (*garbage collection*).
:::

Compare this with numbers: `int y = x;` copies the value. **Primitive: copy. Object: a second arrow.**

## null: an arrow to nowhere

```java
class Counter {
    private int count;
    public void add(int n) { count += n; }
}
// main
Counter c = null;
System.out.println(c == null);
c.add(1);
---
true
NullPointerException
```

It compiles without complaint and crashes only while running. Protection: `if (c != null) { c.add(1); }`

## Calling a method

| Kind | Call |
| instance method | `rex.birthday()`: the object *in front of the dot* does it |
| class method (static) | `Math.sqrt(9)`: the class in front of the dot |

::: Which of these is right?
? (a) `Dog.birthday();` (b) `rex.birthday();` (c) `int x = rex.birthday();`
(a) which dog? (c) the method is *void*: there is nothing to store.
= only (b)
:::

::: Several constructors
? A class has Rect(), Rect(int side), and Rect(int w, int h). Which one does new Rect(4) call? And new Rect(4, 5.0)?
Java looks at the number and the types.
= The second one. For (4, 5.0) none fits: 5.0 is no int. Compiler error.
:::

## Parameters are copies, too

If you give an object to a method, it gets a *copy of the arrow*. So it can change the object itself:

```java
class Counter {
    private int count;
    public void add(int n) { count += n; }
    public int getCount() { return count; }
}
class Tool {
    static void boost(Counter k, int n) {
        k.add(100);
        n = n + 100;
    }
}
// main
Counter c = new Counter();
int x = 1;
Tool.boost(c, x);
System.out.println(c.getCount());
System.out.println(x);
---
100
1
```

The counter has changed, and the int x has not. This is one of the favorite questions of the exam.

## Drawing beats thinking

For every question with references: draw a box for each *variable* and one for each *object*. With `=` move an arrow. With a method change a number in the object. It takes 20 seconds, and you will hardly ever make a mistake again.

::: Final exercise
? What do a, b, and c show?
```java norun
Counter a = new Counter(1);
Counter b = new Counter(2);
Counter c = a;
a = b;
c.add(10);
b.add(5);
```
c points to object 1, a and b to object 2. Object 1: 11. Object 2: 7.
= a 7, b 7, c 11
:::
