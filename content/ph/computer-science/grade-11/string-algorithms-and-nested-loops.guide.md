## Is “kayak” the same backward?

A program does not see a word. It sees a row of letters, and it has a finger: the index `i`. Everything in this unit is a finger that walks along a row.

```java
String s = "kayak";
String back = "";
for (int i = 0; i < s.length(); i++) {
  back = s.substring(i, i + 1) + back;
}
System.out.println(back.equals(s));
---
true
```

The small trick is the order: the new letter goes **in front** of the old text. With `back + letter` you would only get a copy.

## Three jobs, one skeleton

| Job | Before the loop | In the loop |
| count | `int c = 0;` | if it fits, `c++` |
| build | `String r = "";` | `r += letter` |
| find | `int pos = -1;` | if it fits, keep `i` and stop |

Learn the skeleton once: start value, walk, do something when a letter fits, use the result after the loop.

```java
String text = "Bahay kubo, kahit munti";
String vowels = "aeiouAEIOU";
int n = 0;
for (int i = 0; i < text.length(); i++) {
  if (vowels.indexOf(text.substring(i, i + 1)) >= 0) n++;
}
System.out.println(n);
---
8
```

Notice the clever question: instead of ten comparisons, the letter is looked up in a String of vowels. If `indexOf` gives −1, it is no vowel.

## A clock inside a clock

A nested loop is like the hands of a clock. The minute hand (inner loop) must go all the way round before the hour hand (outer loop) moves one step.

```java
for (int r = 1; r <= 4; r++) {
  for (int c = 1; c <= r; c++) {
    System.out.print("*");
  }
  System.out.println();
}
---
*
**
***
****
```

The inner loop depends on `r`. That is why the lines grow. With `c <= 4` you would get a square.

## How often does it run?

If the loops do not depend on each other, **multiply**. Five rounds outside and seven inside make 5 × 7 = 35. If the inner one grows, **add up**: 1 + 2 + 3 + 4 = 10 stars.

::: Everybody shakes hands
? 6 people. Each pair shakes hands once. The loops are `for i from 0 to 5` and `for j from i + 1 to 5`.
the inner loop runs 5, 4, 3, 2, 1, 0 times
5 + 4 + 3 + 2 + 1 = 15
= 15 handshakes
:::

## Why anybody counts this

With 10 names, a pair-by-pair comparison needs 45 steps. With 1,000 names it needs 499,500. A hundred times more names, about ten thousand times more work. For a class list nobody notices. For a city register you need a better idea. That is the beginning of the **analysis of algorithms**, a topic in the first quarter of the curriculum guide.

## Where it breaks

- `i <= s.length()` goes one step too far: **StringIndexOutOfBoundsException**.
- The start value stands inside the loop. Then it is reset in every round.
- Inner and outer loop use the same variable. Give them different names, best with a meaning: `row`, `seat`.

## Three small programs

1. Count the words in a sentence. Count spaces, and add one. When does that go wrong?
2. Write a text without vowels. Can your friend still read it?
3. Print the multiplication table from 1 to 9 in neat columns. The tab character `\t` helps.
