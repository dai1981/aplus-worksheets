## Array or ArrayList?

| | array | ArrayList |
| Size | fixed | grows and shrinks |
| Content | anything | only objects: `Integer`, not `int` |
| Read | `a[i]` | `list.get(i)` |
| Change | `a[i] = x` | `list.set(i, x)` |
| How many | `a.length` | `list.size()` |
| import | – | java.util.ArrayList |

```java
ArrayList<String> q = new ArrayList<>();
q.add("Ana");
q.add("Ben");
q.add(1, "Cleo");
System.out.println(q);
String old = q.set(0, "Dev");
System.out.println(old + " " + q);
String out = q.remove(1);
System.out.println(out + " " + q);
System.out.println(q.size());
---
[Ana, Cleo, Ben]
Ana [Dev, Cleo, Ben]
Cleo [Dev, Ben]
2
```

(You may write `<>` on the right side, since the type already stands on the left.)

Note: *set* and *remove* give back the **old** element. You can use this for swapping or moving.

- `add(i, x)`: everything from i moves right. i may be from 0 to size().
- `set(i, x)`: replaces. i only up to size() − 1.

::: Predict
? [5, 8, 2]: add(0, 9), then remove(2), then add(1, 7), then set(3, 4)
[9, 5, 8, 2] → [9, 5, 2] → [9, 7, 5, 2] → [9, 7, 5, 4]
= [9, 7, 5, 4]
:::

## int and Integer

Java packs and unpacks by itself (*autoboxing*, *unboxing*): `list.add(5)` and `int x = list.get(0)`.

**A trap:** with `ArrayList<Integer>`, `remove(2)` means "position 2," not "the number 2."

## Deleting while running

After remove(i) everything moves up. The next element is now at i, but the loop goes to i + 1.

!cells i_=_1: 4 6! 8 3 / after: 4 8! 3 | The 6 is removed. The 8 moves into its place and will be skipped.

```java
ArrayList<Integer> a = new ArrayList<>();
a.add(4); a.add(6); a.add(8); a.add(3);
for (int i = 0; i < a.size(); i++) {
    if (a.get(i) % 2 == 0) {
        a.remove(i);
    }
}
System.out.println(a);
---
[6, 3]
```

All even numbers were to go, and the 6 is still there! Two cures:

1. **From back to front:** `for (int i = a.size() - 1; i >= 0; i--)`. What moves up has already been checked.
2. **Go on only if nothing was removed:**

```java
ArrayList<Integer> a = new ArrayList<>();
a.add(4); a.add(6); a.add(8); a.add(3);
int i = 0;
while (i < a.size()) {
    if (a.get(i) % 2 == 0) {
        a.remove(i);
    } else {
        i++;
    }
}
System.out.println(a);
---
[3]
```

In a **for-each loop** you must not add or remove at all: *ConcurrentModificationException*.

## Inserting while running

::: An endless loop
? for i from 0 to < size(): if get(i) is "a", then add(i, "x"). What happens?
The "a" moves to i + 1. On the next trip it is found again.
= It never ends. After inserting, jump one further (i++), or run from the back.
:::

## Two lists into one

::: Merge alternately
? [1, 2, 3] and [7, 8] → [1, 7, 2, 8, 3]
Go up to the *longer* length. For each list check: i < size()?
= Two separate ifs in the loop, not if/else
:::

## FRQ 3: how such a task is built

> # The task
> A Club has an ArrayList of Member objects. Member has getName() and getPoints(). Write removeBelow(int min). It removes all members with fewer than min points and returns how many were removed.

```java
class Member {
    private String name;
    private int points;
    public Member(String n, int p) {
        name = n;
        points = p;
    }
    public int getPoints() {
        return points;
    }
}
class Club {
    private ArrayList<Member> list;
    public Club() {
        list = new ArrayList<Member>();
    }
    public void add(Member m) {
        list.add(m);
    }
    public int removeBelow(int min) {
        int n = 0;
        int i = list.size() - 1;
        while (i >= 0) {
            Member m = list.get(i);
            if (m.getPoints() < min) {
                list.remove(i);
                n++;
            }
            i--;
        }
        return n;
    }
}
// main
Club c = new Club();
c.add(new Member("A", 10));
c.add(new Member("B", 12));
c.add(new Member("C", 40));
System.out.println(c.removeBelow(20));
---
2
```

**Points are given for:** visiting all elements without an index error, calling getPoints() on the *element* (not on the list), the correct comparison, removing without skipping, counting, returning. Frequent mistakes: `list[i]`, `list.length`, `points` instead of getPoints().

::: Compile in your head
? What is wrong? (a) `ArrayList<int>` (b) `list.get(list.size())` (c) `list.set(0, 5)` with an empty list
= (a) must be Integer (b) and (c) IndexOutOfBoundsException
:::

**Go on:** write *moveToFront(String name)*. If the name is in the list, it goes to the front. One line with a remove within an add is enough: `list.add(0, list.remove(k));`. Why does it work even though everything moves twice?
