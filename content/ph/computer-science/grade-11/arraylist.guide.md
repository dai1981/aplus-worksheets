## The line in front of the bakery

At six in the morning the pan de sal is hot and there is a line. People come, people leave, a grandmother is let in at the front. A row of fixed boxes cannot do that. An `ArrayList` can.

```java
ArrayList<String> pila = new ArrayList<String>();
pila.add("Ana");
pila.add("Ben");
pila.add("Cil");
pila.add(0, "Lola Ising");
pila.remove(2);
System.out.println(pila + " " + pila.size());
---
[Lola Ising, Ana, Cil] 3
```

Who was removed? Not Cil. After Lola came in, Ben had index 2. **Every add in front and every remove changes the indexes of all the people behind.** Draw the line again after each step.

## Dictionary: array to ArrayList

| Array | ArrayList |
| `a.length` | `list.size()` |
| `a[2]` | `list.get(2)` |
| `a[2] = 9;` | `list.set(2, 9);` |
| fixed size | grows and shrinks |
| `int[]` | `ArrayList<Integer>` |

The word in the pointed brackets says which kind of object is allowed. Primitive types are not objects, so `int` travels in a wrapper called `Integer`. Java wraps and unwraps by itself.

## The trap with numbers

`list.remove(5)` on a list of Integers removes the element **at index 5**, not the number 5. If you mean the number, write `list.remove(Integer.valueOf(5))`.

## Removing while walking

```java
ArrayList<Integer> scores = new ArrayList<Integer>(Arrays.asList(70, 60, 65, 90));
for (int i = 0; i < scores.size(); i++) {
  if (scores.get(i) < 75) scores.remove(i);
}
System.out.println(scores);
---
[60, 90]
```

The 60 has survived! When 70 left, 60 slipped to index 0. But the loop had already moved on to index 1.

::: Two cures
? How do you remove all without jumping over anyone?
walk **backward**: `for (int i = scores.size() - 1; i >= 0; i--)`
or go forward and write `i--` after a removal
= behind you, nothing can slip into your way
:::

In an enhanced for loop, removing is not allowed at all. You get a **ConcurrentModificationException**.

## Three relatives from the Collections Framework

The guide for Quarter 3 names more collections. This is when you want them:

| Collection | Its talent |
| `ArrayList` | keeps the order, finds number 3 fast |
| `HashSet` | refuses doubles: who was here at least once? |
| `HashMap` | finds a value by a key: price of suka? |

```java
HashMap<String, Integer> price = new HashMap<String, Integer>();
price.put("suka", 18);
price.put("toyo", 20);
price.put("suka", 19);
System.out.println(price.get("suka") + " " + price.size());
System.out.println(price.get("patis"));
---
19 2
null
```

One key, one value: the second `put` for suka replaces the first. And a key that does not exist gives `null`, no error. `TreeMap` and `TreeSet` do the same but keep everything sorted.

## Which one would you take?

Attendance with possible doubles; the words of a song and how often each occurs; the queue at the clinic; the set of barangays from which your classmates come. Say why. There is sometimes more than one good answer, and never a good answer without a reason.
