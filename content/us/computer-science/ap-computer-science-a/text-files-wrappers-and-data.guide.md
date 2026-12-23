## Reading a file: always the same frame

```java norun
File f = new File("temps.txt");
Scanner in = new Scanner(f);
while (in.hasNext()) {
    double t = in.nextDouble();
    // … do something with t
}
in.close();
```

- needs `import java.io.*;` and `import java.util.*;`
- the method must say `throws IOException`, since the file could be missing
- **hasNext** asks, **next…** fetches *and moves on*

Try it with a text instead of a file. The Scanner does not care:

```java
Scanner in = new Scanner("68 71 80 59");
int n = 0;
double sum = 0;
while (in.hasNextInt()) {
    sum += in.nextInt();
    n++;
}
System.out.println(n + " " + sum / n);
---
4 69.5
```

| Method | gives |
| `nextInt()` | the next integer |
| `nextDouble()` | the next decimal |
| `next()` | the next *word* |
| `nextLine()` | everything up to the end of the line |

::: Twice in one trip
? All numbers over 50 are to be added. The file contains 60 10 70 20. What does this add?
```java norun
while (in.hasNextInt()) {
    if (in.nextInt() > 50) {
        sum += in.nextInt();
    }
}
```
60 is over 50, but the 10 is added. 70 is over 50, but the 20 is added.
= 30 instead of 130. Each nextInt() takes a *new* number. Fetch once and store: `int x = in.nextInt();`
:::

## Taking lines apart: split

Tables are often saved as text with commas (CSV).

```java
String line = "Ohio,1803,11.9";
String[] p = line.split(",");
int year = Integer.parseInt(p[1]);
double pop = Double.parseDouble(p[2]);
System.out.println(p[0] + " " + (year + 1));
System.out.println(p.length + " " + pop);
---
Ohio 1804
3 11.9
```

p[1] is the *text* "1803". Without parseInt, `p[1] + 1` would be "18031".

::: What goes wrong?
? `Integer.parseInt("12.5")`, `Integer.parseInt(" 7")`, `Integer.parseInt("7")`
The point and the space are not allowed.
= twice NumberFormatException, then 7
:::

!flow line of text ; split: String[] ; parseInt: numbers ; new object | From a file to objects

A typical program makes *one object per line* and puts it into an ArrayList. After that you work only with objects.

## Wrapper classes

`Integer` and `Double` wrap a primitive value into an object, so that it can go into an ArrayList.

```java
Integer a = 5;
int b = a + 2;
Integer c = Integer.valueOf("30");
System.out.println(b + c);
System.out.println(Integer.MIN_VALUE);
---
37
-2147483648
```

::: null again
? `Integer x = null; int y = x;`
Unpacking an empty box
= NullPointerException, although no dot is to be seen
:::

## First look at the data, then calculate

Real files are never clean. Before you compute an average:

| Problem | Example | What to do |
| missing | `Lee,,34` | skip and count them |
| impossible | age 214 | check at the source |
| different ways of writing | "NY", "N.Y.", "New York" | make them uniform |
| twice | the same line | keep one |
| other units | 68 °F next to 20 °C | convert |

::: An average with holes
? 72, 80, (missing), 88. Someone enters 0 for the missing one. What happens?
With 0: 240 ÷ 4 = 60. Without: 240 ÷ 3 = 80
= The average falls by 20. A missing value is not zero.
:::

## Whom does the data set show?

An app wants to predict which students need tutoring. It learns from data of *one* school with 900 students.

- **Who is missing?** Other schools, other ages.
- **What was measured?** Absences are easy to count, the reasons are not in the table.
- **What happens if it is wrong?** Someone does not get help. Someone else gets a label.

More data from the *same* source does not remove this bias. It only makes you more certain of a skewed result.

## Protecting people in data

1. Collect only what you need.
2. Take out names and addresses. But take care: date of birth + zip code + gender together are often enough to recognize a person.
3. Say what the data are for, and ask for consent.
4. Decide when they will be deleted.

::: Judge
? A class project collects the ways to school: name, address, minutes, means of transport. The question is whether bus riders take longer.
Needed: minutes and means of transport.
= Leave out name and address completely. What you do not have cannot be stolen from you.
:::

Programs and data also have *owners*: look at the license before using someone else's code or data set.

**Mini project:** write down for a week how long you sleep, one line per day: `Mon,7.5`. Read the file, take each line apart, and print the average and the shortest night. Then add a faulty line, `Thu,seven`. How should your program react?
