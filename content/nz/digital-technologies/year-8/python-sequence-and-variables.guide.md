## The hāngī list

Tama plans the food. For each person he counts 3 potatoes, and he has a spare 10.

```py
people = 24
potatoes = people * 3 + 10
print("Potatoes:", potatoes)
people = 30
print("Potatoes:", potatoes)
---
Potatoes: 82
Potatoes: 82
```

Six more people have come, and it still says 82! A variable is **not** a cell in a spreadsheet. Python worked it out once, in line 2, and put the *result* into the box. If you want a new number, you have to work it out again after line 4.

## = means "becomes"

In maths, *x = x + 1* is nonsense. In Python it is the most normal line in the world: take what is in x, add 1, and put it back in x.

::: Right first, then left
? *a = 5, b = 2, a = a + b, b = a * b.* What are a and b?
= a = 5 + 2 = 7. Then b = 7 × 2 = 14, because a is 7 by now
:::

## Swapping two mugs

::: The classic
? *a = "tea", b = "Milo", a = b, b = a.* What is in them?
= Milo and Milo. The tea was tipped out in the third line
? How do you do it properly?
= With a third mug: *spare = a, a = b, b = spare*. Or Python's own way: *a, b = b, a*
:::

## Three ways to divide

| Write | Gives | Good for |
| 50 / 8 | 6.25 | sharing exactly |
| 50 // 8 | 6 | how many full ones? |
| 50 % 8 | 2 | what is left over? |

::: Vans to camp
? 50 students, 8 in a van. How many vans?
= 50 // 8 = 6 full ones, 50 % 8 = 2 students left on the footpath. So 7. The answer is not the answer of the calculation!
:::

```py
minutes = 135
print(minutes // 60, "h", minutes % 60, "min")
---
2 h 15 min
```

## What kind of thing is it?

| Type | Example |
| int | 24 |
| float | 3.5 |
| str | "24" |
| bool | True |

*input()* always gives a **str**, even if somebody types a number.

::: 77 candles
? *age = input("Age?")*, and somebody types 7. What does *print(age * 2)* show? And *print(age + 1)*?
= 77, the text twice. The second one stops with a *TypeError*
? How do you repair it?
= *age = int(input("Age?"))*
:::

## Which mistake is it?

| Kind | Example | What happens |
| syntax error | print("Hi" | does not even start |
| runtime error | 10 / 0 | starts, then crashes |
| logic error | area = length + width | runs, and is wrong |

::: The nastiest one
? Which of the three is the most dangerous?
= The logic error. Nobody complains. You find it only if you know the right answer to one example **before** you run it
:::

## Names

*potatoes_per_person* is long and clear. *p* is short and a riddle. No spaces, no digit at the front, and capitals count: *People* and *people* are two boxes.

## At home

Make a program for a recipe of your family. Ask how many are coming, and print every amount. How do you round 2.3 eggs? Up, down, or "bring an egg"? A decision like that is not maths. It is up to you.

## Try it yourself

1. Turn 200 seconds into minutes and seconds.
2. Work out the change from $20 for three pies at $4.80. Did you get 5.6 or 5.600000000000001? Look up *round*.
3. Break your program in all three ways, one after the other, and read what Python tells you.
