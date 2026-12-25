## Can the match go ahead?

The referee says yes only if **both** things are true: the pitch is safe *and* both teams have turned up. A match is called off if **one** of two things is true: the pitch is flooded *or* there is thunder. And “not flooded” turns a fact upside down.

And, or, not. That is all of Boolean logic, and the processor in a phone is built out of billions of tiny switches that do nothing else. The name comes from George Boole, who was the first professor of mathematics in Cork and published his *Laws of Thought* in 1854, long before there was a computer to use them.

!gate AND OR NOT | The three gates and their tables.

A sentence for each one:

- **AND** is strict. One 0 is enough to spoil it.
- **OR** is generous. One 1 is enough.
- **NOT** has a single input and says the opposite.

The everyday “or” can mean *one or the other, but not both*, as in “soup or salad”. The OR gate is different: with 1 and 1 it still gives 1.

## Going through a circuit

Write the value on every wire, from left to right. Never jump to the end.

::: Q = (A AND B) OR (NOT C), with A = 1, B = 0, C = 0
? What is Q?
A AND B: 1 AND 0 = 0
NOT C: the opposite of 0 is 1
0 OR 1 = 1
= Q = 1
:::

## A table with nothing left out

For two inputs there are four rows, for three there are eight, because every new input doubles the number. Write the rows as binary counting, 00, 01, 10, 11, and you cannot forget one.

Below is the table for “the buzzer in a car sounds if somebody is in the seat (S) and the belt is not closed (B)”: S AND NOT B.

| S | B | NOT B | S AND NOT B |
| 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 |
| 1 | 0 | 1 | **1** |
| 1 | 1 | 0 | 0 |

The extra column in the middle is not wasted time. It is where the thinking happens, and your teacher can see it.

## The same thing in Python

In a program the 1 and 0 are called `True` and `False`, and they often come out of a comparison.

```py
age = 13
has_ticket = True
print(age < 16 and has_ticket)
print(age > 16 or has_ticket)
print(not has_ticket)
---
True
True
False
```

Python does the comparisons first, then `not`, then `and`, and `or` last of all. If a line has both `and` and `or`, put in brackets, even where you do not need them. The next reader will thank you.

One trap catches everybody once:

```py
day = "Monday"
print(day == "Saturday" or "Sunday")
---
Sunday
```

That should have been False! Python reads it as *(day == "Saturday") or ("Sunday")*, and a piece of text counts as true. Write the whole comparison twice: `day == "Saturday" or day == "Sunday"`.

## Say the opposite correctly

What is the opposite of “cold **and** wet”? Not “warm and dry”. If it is warm but raining, it is still not “cold and wet”. The opposite is “not cold **or** not wet”. When NOT goes into a bracket, AND and OR change places.

## Check yourself

1. A = 0, B = 1, C = 1. What is (A OR B) AND C?
2. How many rows has a table with three inputs?
3. x = 7. Is `x > 5 and x < 7` True or False?

*Answers: 1. 1. 2. Eight. 3. False: 7 is not less than 7.*
