## “Wrong password.” But it was right!

```java
Scanner in = new Scanner("2580");
String typed = in.nextLine();
String saved = "2580";
System.out.println(typed == saved);
System.out.println(typed.equals(saved));
---
false
true
```

A String is an **object**. With `==` you ask “Is it the same object?” With `equals` you ask “Does it say the same?” For text you nearly always want the second question. This one line has cost learners more evenings than any other in Java.

## Numbers on the letters

Write the index under each letter. It takes ten seconds and saves the exercise.

| | |
| letters | B a y a n i h a n |
| index | 0 1 2 3 4 5 6 7 8 |

`"Bayanihan".length()` is 9, and the last index is 8. The last index is **always one less** than the length.

## substring: from here, up to but without there

```java
String w = "Bayanihan";
System.out.println(w.substring(0, 5));
System.out.println(w.substring(5));
System.out.println(w.substring(3, 4));
---
Bayan
ihan
a
```

Two checks that find most mistakes:

- The length of the result is **second minus first**: `substring(3, 7)` has 7 − 3 = 4 letters.
- `substring(i, i + 1)` is exactly one letter.

## indexOf: where does it start?

`"Bayanihan".indexOf("an")` is 3, the first place. If it is not there, you get **−1**, not an error. So −1 is Java’s way to say “wala”.

::: The part before the @
? `String mail = "liza.cruz@school.example";` How do you get `liza.cruz`?
find the sign: `int at = mail.indexOf("@");`
take everything before it: `mail.substring(0, at)`
= it works for every address, however long the name is
:::

## Strings never change

```java
String city = "cebu";
city.toUpperCase();
System.out.println(city);
city = city.toUpperCase();
System.out.println(city);
---
cebu
CEBU
```

`toUpperCase` makes a **new** String and leaves the old one alone. If you do not catch the result, it is gone. The same goes for `trim`, `replace` and `substring`.

## Plus is two different things

```java
System.out.println(2 + 3 + " kilos");
System.out.println("kilos: " + 2 + 3);
System.out.println("kilos: " + (2 + 3));
---
5 kilos
kilos: 23
kilos: 5
```

Java goes from left to right. As long as it has seen only numbers, it adds. After the first String, it glues.

## compareTo: who comes first in the class list?

`"Abad".compareTo("Bautista")` is negative: Abad comes before. Zero means equal, positive means after. Capital letters come before **all** small ones, so “Zamora” is before “abad”. Compare names after `toLowerCase()` if you want the order of a phone book.

## Clean what people type

People type “ Liza ”, “LIZA” and “liza”. Before you compare, wash it: `name.trim().toLowerCase()`. Then `equals`. Or use `equalsIgnoreCase`, if only the capitals are the problem.

## A small tool to build

Ask for a full name and print the initials: *Maria Clara Santos* becomes *MCS*. You need `indexOf(" ")`, `substring` and a loop. What does your program do with *Juan dela Cruz*? Is JdC right, or JDC? Ask three people. Real programs begin with such questions.
