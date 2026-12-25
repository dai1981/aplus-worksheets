## The greenhouse that decides for itself

Three sensors sit in a school greenhouse. **D** is 1 when the soil is dry. **S** is 1 when the sun is strong. **T** is 1 when the tank is empty. The pump should water the plants if the soil is dry *and* there is no strong sun *and* the tank is not empty.

As an expression: **P = D AND (NOT S) AND (NOT T)**

This is Leaving Certificate material from two sides: logic gates belong to *computer systems*, and a sensor that switches a pump is an *embedded system*, one of the four applied tasks.

## The three gates

!gate AND OR NOT

Read them as sentences. AND: *all of them*. OR: *at least one, and both is fine as well*. NOT: *the opposite*.

In everyday English *or* often means *only one of the two*: “Tea or coffee?” The computer’s OR lets you have both. For “either, but not both” there is a gate of its own, **XOR**. And **NAND** is AND followed by NOT. It gives 0 only when both inputs are 1. From NAND gates alone you can build every other one, and that is one reason why chip makers love it.

## Truth tables without forgetting a row

With *n* inputs there are 2 to the power of *n* rows: 2 inputs, 4 rows. 3 inputs, 8 rows. To miss none, count in binary.

| D | S | T | NOT S | NOT T | P |
| 0 | 0 | 0 | 1 | 1 | 0 |
| 0 | 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 | **1** |
| 1 | 0 | 1 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 | 0 |

The right-hand input column changes in every row, the middle one after two rows, the left one after four. The **helping columns** for NOT S and NOT T look like extra work, and they save you from most mistakes.

The pump runs in one case out of eight. Does that fit what was asked? Dry, no strong sun, water in the tank. Yes.

## Brackets change everything

::: Two expressions, one difference
? A = 0, B = 1
NOT (A AND B): inside, 0 AND 1 is 0. Turned round: 1.
(NOT A) AND B: NOT A is 1. Then 1 AND 1 is 1.
Now A = 0, B = 0
NOT (A AND B): 1
(NOT A) AND B: 1 AND 0 is 0
= They agree in the first case and not in the second. One example is never proof.
:::

Without brackets NOT is done first, then AND, then OR.

## From a drawing to an expression

Begin at the **output** and go backwards. What is the last gate? An OR. So the expression is *something* OR *something*. What goes into its upper leg? An AND of A and B. Into its lower leg? NOT C. So Q = (A AND B) OR (NOT C).

If you have to give the value for certain inputs, do it the other way: write the 0s and 1s at the left and push them through, gate by gate, noting the value on every wire.

## In a program

```py
dry = True
sunny = False
tank_empty = False
if dry and not sunny and not tank_empty:
  print("pump on")
x = 12
print(x > 10 and x < 20, x < 5 or x == 12, not x > 10)
---
pump on
True True False
```

Python is lazy, and that is useful. In `a and b` it does not even look at *b* if *a* is false. So `if n != 0 and total / n > 5` is safe: with n = 0 it never divides.

## Two gates that can add

Put A and B into an XOR *and* into an AND.

| A | B | XOR (sum) | AND (carry) |
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

That is adding two bits. It is called a **half adder**. Line up enough of them and you have the calculating part of a processor, the ALU. Out of *yes* and *no* comes arithmetic.

## Your turn: an alarm

A freezer in a lab should ring if the door is open *or* the temperature is above −18 °C, but not while someone has pressed the pause button. Choose three letters, write the expression, and draw the table with eight rows. In how many rows does it ring? (Three.)

## Check yourself

1. How many rows has the table for four inputs?
2. A = 1, B = 0, C = 1. Find (A OR B) AND NOT C.
3. Which single gate is the same as NOT (A AND B)?

*Answers: 1. 16. 2. 0. 3. NAND.*
