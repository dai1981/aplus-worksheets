## The bubble tea problem

"Write a program for a bubble tea shop." If this sentence makes you open the editor at once, you are likely to get stuck in line 5. The syllabus wants you to begin on paper, with a **problem analysis**. It has three questions.

1. What goes **in**, and what must it look like to be accepted?
2. What must come **out**?
3. What has to happen in between?

::: One drink
? A cup is $3.20 (medium) or $4.00 (large). Each topping is 60 cents, 3 toppings at most. Show the price.
inputs: size, number of toppings
valid sizes: M or L
valid toppings: a whole number from 0 to 3
output: the price
process: base price + toppings × 0.60
= For L with 2 toppings: 4.00 + 2 × 0.60 = $5.20
:::

Look at the lines that start with "valid". Students often forget them, yet Paper 1 asks for *validity requirements* by name. Give a type, a range or a list of allowed values. "It must be correct" says nothing.

## The four thinking tools, in one kitchen

- **Decomposition**: split the job. *Take the order, make the tea, add toppings, take the money.*
- **Abstraction**: leave out what does not matter. The program needs the size, not the colour of the straw.
- **Pattern recognition**: notice that every drink follows the same steps.
- **Algorithm design**: write those steps so clearly that a machine could follow them.

::: Abstraction or decomposition?
? The MRT map draws lines straight and leaves out all roads.
nothing was split into parts
details were taken away
= Abstraction
:::

A handy test: after decomposition you have *more pieces*, after abstraction you have *less detail*.

## Drawing a flowchart

There are four shapes. The wrong shape costs marks even when the logic is right.

| Shape | Use |
| rounded box | Start, Stop |
| slanted box | input, output |
| rectangle | process: a calculation or an assignment |
| diamond | decision: a question with Yes and No |

!chart Start ; /INPUT_size ; ?size_=_"L" => price_=_4.00 => price_=_3.20 ; /INPUT_toppings ; price_=_price_+_toppings_×_0.60 ; /OUTPUT_price ; End | The analysis from above as a flowchart

Before you leave a flowchart, check:

- every diamond has exactly **two** ways out, both labelled
- every arrow has a head
- you can reach Stop from every place

## The same thing in Python

```py
size = "L"
toppings = 2
if size == "L":
  price = 4.00
else:
  price = 3.20
price = price + toppings * 0.60
print(round(price, 2))
---
5.2
```

Each shape became one or two lines. That is the reward for planning first: the coding is nearly a translation.

## Three ways to find an algorithm when you have no idea

The syllabus calls these *techniques*, and they really help.

**Solve it by hand first (generalise).** Find the largest of 4, 9, 2 with your finger. What did you remember while you moved on? One number, "the best so far". That is your variable.

**Start tiny, then grow (incremental).** Make it work for one drink. Then for one drink with toppings. Then for a whole order.

**Reuse a pattern.** Adding up prices, counting visitors and finding an average share the same skeleton: *set to 0, go through all, change it each time.*

```py
prices = [5.20, 3.20, 4.60]
total = 0
for p in prices:
  total = total + p
print(round(total, 2))
---
13.0
```

## What the finished program goes through

Real software is made in **stages**: collect the requirements, design, write the code, test, deploy. And then the circle starts again, because users ask for changes. Developing in rounds like this is called *iterative*.

## Your turn

Choose one of these and write only the analysis: inputs with their valid values, outputs, processes.

- a lift that decides which floor to visit next
- a locker at the swimming complex with a 4-digit code
- a program that tells you whether you can finish your homework before the match
