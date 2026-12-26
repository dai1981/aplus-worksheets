## “You did not finish your rice and your vegetables!”

What exactly is Nanay complaining about? Is the rice left? The vegetables? Both? Her sentence is `!(rice && vegetables)`: it is **not true that both** are finished. One leftover spoon of vegetables is enough to make it true. So it means the same as `!rice || !vegetables`.

You have just used a law that carries the name of Augustus De Morgan.

## Two laws, one move

| With parentheses | Without |
| not (A and B) | not A **or** not B |
| not (A or B) | not A **and** not B |

The move: the *not* goes into the parentheses, sits down in front of **each** part, and turns the word between them around. And becomes or, or becomes and.

## Proof by table

For two variables there are only four cases, so you can check them all.

| A, B | `!(A && B)` | not A or not B |
| false, false | true | true |
| false, true | true | true |
| true, false | true | true |
| true, true | false | false |

Same column twice: equivalent. This is a real proof, not just an example, because there is no fifth case.

## Turning comparisons

A *not* in front of a comparison turns the comparison itself.

| Not … | is |
| `!(x > 5)` | `x <= 5` |
| `!(x >= 5)` | `x < 5` |
| `!(x == 5)` | `x != 5` |

The border changes sides. If 5 was outside before, it is inside now. The opposite of “more than five” is not “less than five”: it is “five or less”.

::: Without the outer not
? Simplify `!(age >= 60 || student)`.
turn the first part: `age < 60`
turn the second part: `!student`
or becomes and
= `age < 60 && !student`: the full-price customer
:::

## Why bother?

Because somebody has to read it. “Repeat while it is not the case that the user typed no or the list is empty” hurts. `while (!answer.equals("no") && !list.isEmpty())` can be read aloud. Conditions of loops are the place where De Morgan earns his money: you know when you want to **stop**, and `while` wants to know when to **go on**. Take the stop condition, put a *not* in front, and turn it.

## Same person, or same name?

There may be many people called Maria Santos. `==` asks whether two variables refer to **one and the same** person. `equals` asks whether two people match in what matters.

```java
String a = new String("Cebu");
String b = new String("Cebu");
String c = a;
System.out.println(a == b);
System.out.println(a.equals(b));
System.out.println(a == c);
---
false
true
true
```

For `int`, `double` and `boolean`, use `==`. For Strings and other objects, use `equals`. There is one exception: asking for nothing. `if (a == null)` is correct, because `null` has no methods.

## Your own equals

Java does not know when two of **your** objects are equal. If you say nothing, `equals` works like `==`. You must tell it, for example that two ID cards are equal if the numbers match.

```java
class Card {
  private int no;
  public Card(int n) { no = n; }
  public boolean same(Card other) { return no == other.no; }
}
// main
Card x = new Card(17);
Card y = new Card(17);
System.out.println(x == y);
System.out.println(x.same(y));
---
false
true
```

## Sentences to turn around

Say the opposite, first in Filipino or your home language, then in Java: *The store is open and has rice. The road is flooded or closed. Nobody under 18 without a parent.* The last one is a small mountain. Take it in steps.
