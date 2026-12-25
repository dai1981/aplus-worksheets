## Be the computer

A program gives the wrong answer, and you have looked at it ten times. The trouble is that you read what you *meant*. A **trace table** forces you to read what is *there*. You take a pencil and play a machine that knows nothing and does each line exactly.

Here somebody wants the largest number in a list of temperatures.

```py
temps = [-4, -9, -2, -7]
largest = 0
for t in temps:
  if t > largest:
    largest = t
print(largest)
---
0
```

Zero was never measured. Where is the mistake?

| Step | t | t > largest? | largest |
| start | | | 0 |
| 1 | −4 | no | 0 |
| 2 | −9 | no | 0 |
| 3 | −2 | no | 0 |
| 4 | −7 | no | 0 |

The last column never moves. So the comparison is right, and the *start value* is wrong. `largest = temps[0]` repairs it. With temperatures from July the program would have worked for years, and that is what makes logic errors so nasty.

## Rules for a clean table

1. One column for each variable, one for the output, and if you like one for the condition.
2. A new row for each time round the loop.
3. Write a value only **when the line that changes it** has been carried out.
4. Never do two lines in your head at once.

Order matters. Compare these two loops, which differ only in the order of two lines:

::: Same lines, different result
? Start with a = 1, b = 1 and go round 3 times.
First version: a = a + b, then b = b + 1
a: 2, 4, 7 and b: 2, 3, 4
Second version: b = b + 1, then a = a + b
b: 2, 3, 4 and a: 3, 6, 10
= The first ends with a = 7, the second with a = 10.
:::

## Pseudocode: think before you type

Pseudocode is a plan in ordinary words, with the shape of a program. No computer reads it, so there are no strict rules and no commas to forget. You should still show clearly **where a loop begins and ends**.

```text
SET count TO 0
READ the first word
WHILE the word is not "stop"
    IF the word begins with a capital letter
        ADD 1 TO count
    READ the next word
PRINT count
```

Would this plan work in Python? In JavaScript? Both. That is the reason for writing it: the *idea* is separate from the *language*. In your coursework report a few lines of pseudocode explain more than two pages of prose.

From plan to program:

```py
def count_capitals(words):
  count = 0
  for word in words:
    if word == "stop":
      break
    if word[0].isupper():
      count = count + 1
  return count

print(count_capitals(["Dublin", "sea", "Galway", "stop"]))
---
2
```

## Or as a picture

A **flowchart** shows the same thing. Rounded box: start and end. Slanted box: input and output. Rectangle: do something. Diamond: a question with exactly two ways out.

!chart Start ; /Read n ; n = n // 2 ; ?n > 10 => Print big => Print small ; End

Trace it with n = 23. After the rectangle, n is 11. Is 11 greater than 10? Yes, so it prints *big*. With n = 21, n becomes 10, and 10 is not greater than 10: *small*. These two values, just either side of the border, tell you more about the program than a hundred others.

## A trace that finds a purpose

What does this do? Do not guess from the names. Trace it with n = 18.

```py
n = 18
d = 2
while n > 1:
  if n % d == 0:
    print(d)
    n = n // d
  else:
    d = d + 1
---
2
3
3
```

| n | d | Does d divide n? | Output |
| 18 | 2 | yes | 2 |
| 9 | 2 | no | |
| 9 | 3 | yes | 3 |
| 3 | 3 | yes | 3 |
| 1 | 3 | the loop ends | |

2 × 3 × 3 = 18. It breaks a number into its prime factors. Now you could give *n*, *d* and the whole thing better names, and that is a genuine exam question.

## Check yourself

1. t = 1, then for i in range(1, 5): t = t * i. What values does t take?
2. In a table a variable does not change for five rows. What can that tell you?
3. Why do you test a flowchart with values close to the border of its question?

*Answers: 1. 1, 2, 6, 24. 2. Perhaps its line is never reached, or its start value is wrong. 3. Because < and <= differ only there.*
