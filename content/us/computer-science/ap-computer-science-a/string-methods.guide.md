## The index stands before the letter

!cells P R O G R A M | The index begins at 0. length() is 7, and the last index is 6.

Imagine the indexes as *cuts between* the letters: `substring(2, 5)` cuts at 2 and at 5, and you take what is in between. So 5 itself is not included.

- Number of characters: **b − a**
- `substring(2)`: from 2 to the end
- `substring(3, 3)`: the empty String "", no error
- `substring(0, 8)` with 7 letters: **StringIndexOutOfBoundsException**

::: Cut
? s = "PROGRAM": `substring(0, 1)`, `substring(3, 7)`, `substring(6)`, `substring(7)`
= "P", "GRAM", "M", "" (7 = length is just allowed as a starting point)
:::

::: The last three letters, whatever the length
? How?
Start: length minus 3
= `s.substring(s.length() - 3)`
:::

## indexOf

Gives the index of the **first** place where it is found, or **−1**.

```java
String s = "banana";
System.out.println(s.indexOf("an"));
System.out.println(s.indexOf("n"));
System.out.println(s.indexOf("x"));
System.out.println(s.indexOf("B"));
---
1
2
-1
-1
```

Capital and small letters are different! And "Is it in there?" is asked in this way: `s.indexOf("nan") >= 0` (not > 0: it could be right at the front).

::: Take a name apart
? `String full = "Garcia, Ana";` Get the first name and the last name.
`int k = full.indexOf(",");` gives 6
Last name: 0 to k. First name: two further, because of the comma *and* the space.
= `full.substring(0, k)` and `full.substring(k + 2)`
:::

## equals, not ==

```java
String a = new String("java");
String b = new String("java");
System.out.println(a == b);
System.out.println(a.equals(b));
System.out.println(a.equals("Java"));
---
false
true
false
```

`==` asks "the same object?" `equals` asks "the same text?" You nearly always mean the second one. (With texts that stand directly in the code, == is sometimes true by chance. Do not rely on it.)

## compareTo: who comes first in the dictionary?

- negative: the **left** one comes first
- 0: equal
- positive: the right one comes first

::: Only the sign counts
? "apple".compareTo("bat"), "cat".compareTo("car"), "Zoo".compareTo("ant")
a before b. t after r. Capital letters come *before* all small letters!
= negative, positive, negative
:::

You do not have to know the exact number. On the exam only the sign matters: `if (a.compareTo(b) < 0)`.

## Joining with +

From left to right. As soon as **one** side is a String, + joins.

| Expression | Steps | Result |
| `1 + 2 + "3"` | 3, then "33" | "33" |
| `"1" + 2 + 3` | "12", then "123" | "123" |
| `"1" + (2 + 3)` | 5, then "15" | "15" |
| `"1" + 2 * 3` | 6 first, then "16" | "16" |

::: A mixed one
? `4 + 5 + "a" + 6 + 7`
9, then "9a", "9a6", "9a67"
= "9a67"
:::

Special characters: `\"` a quotation mark, `\\` a backslash, `\n` a new line. Each counts as *one* character.

## Strings never change

```java
String s = "hello";
s.substring(1);
System.out.println(s);
s = s.substring(1);
System.out.println(s);
---
hello
ello
```

A String is **immutable**. Methods return a *new* one. If you do not store it, it is gone. This is a really frequent mistake in free-response solutions.

::: Replace one letter
? s = "cat" is to become "cut".
Front part + new letter + back part
= `s = s.substring(0, 1) + "u" + s.substring(2);`
:::

## What is on the reference sheet

length, two versions of substring, indexOf, equals, compareTo. (Also *split*, which cuts a String into an array: `"a,b,c".split(",")` gives {"a", "b", "c"}.) You may use other methods such as charAt or toUpperCase in free responses, but you never *need* them.

::: Is the first letter equal to the last one?
? Write the expression for a word w with at least one letter.
= `w.substring(0, 1).equals(w.substring(w.length() - 1))`
:::

**Riddle:** make a user name: first letter of the first name + the last name + the number of letters of the whole name. "Ana Garcia" → "AGarcia10" (with the space). Write it with indexOf(" ") in at most four lines.
