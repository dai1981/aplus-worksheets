## An alkansya with a door

A clay alkansya has a slit. You can put coins in; you cannot reach in and take some out, and you cannot turn it into minus fifty pesos. A good class is built like that: the money is **private**, and there are a few **public** slits.

```java
class Alkansya {
  private int centavos;
  public Alkansya() { centavos = 0; }
  public void add(int c) { if (c > 0) centavos += c; }
  public boolean take(int c) {
    if (c <= 0 || c > centavos) return false;
    centavos -= c;
    return true;
  }
  public int getCentavos() { return centavos; }
}
// main
Alkansya a = new Alkansya();
a.add(5000);
a.add(-9999);
System.out.println(a.take(8000));
System.out.println(a.getCentavos());
---
false
5000
```

Nobody could cheat: not with a negative deposit, not with a withdrawal that is too large. This is **encapsulation**, the first of the four principles of object-oriented programming in your curriculum guide.

## The order in a class file

1. **Instance variables**, private: what every object knows
2. **Constructor**: same name as the class, no return type, not even `void`
3. **Accessors**: `getCentavos`, `isEmpty`. They answer and change nothing.
4. **Mutators**: `add`, `take`. They change something, but they check first.

## this: the object talks about itself

```java
class Learner {
  private String name;
  public Learner(String name) { this.name = name; }
  public String getName() { return name; }
}
// main
System.out.println(new Learner("Tala").getName());
---
Tala
```

The parameter and the instance variable have the same name. `this.name` is the one that belongs to the object; plain `name` is the parameter. Without `this`, the parameter is set to itself, and the object keeps `null`.

## Design before typing

Write a sentence about the thing. **Nouns** tend to become variables, **verbs** tend to become methods.

> A *library card* has a *number* and can *borrow* up to three *books*. It *returns* a book. It can tell *how many* are out.

::: From sentence to class
? What are the variables and methods of `LibraryCard`?
nouns: number, books out
verbs: borrow, return, how many
= `private int number, out;` and `borrow()`, `giveBack()`, `getOut()`; borrow must check `out < 3`
:::

`return` is a word of the language, so the method needs another name.

## A family of classes

In Quarter 3 the guide goes on with **inheritance** and **polymorphism**. A small taste:

```java
class Fare {
  protected int base = 13;
  public double price() { return base; }
}
class DiscountFare extends Fare {
  public double price() { return base * 0.8; }
}
// main
Fare[] line = { new Fare(), new DiscountFare() };
for (Fare f : line) System.out.println(f.price());
---
13.0
10.4
```

`DiscountFare` *is a* Fare. It inherits `base` and answers `price()` in its own way. The loop does not ask who is who. That is polymorphism: the same question, each object with its own answer. Our practice questions stay with single classes.

## Questions a reviewer will ask

- Can I break your object from outside?
- Does every constructor leave it in a sensible state?
- Is there a method that prints? Better let it **return** the text, and print outside.

## Build it

Write a class `LoadCard` for a prepaid phone: a balance, a method `topUp`, and a method `text` that costs one peso and refuses if the balance is empty. Then give it to a classmate with one task: *break it.*
