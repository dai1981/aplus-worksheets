## From your line to the machine, station by station

What does a compiler do with `cost = price + 3`? It goes through four stations. (For the Leaving Certificate it is enough to know what compilers and interpreters are. This page looks inside. It is beyond the course, and fun.)

::: The journey of one line
? cost = price + 3
**Lexical analysis.** Spaces and comments go. The rest is cut into *tokens*: name(cost), sign(=), name(price), sign(+), number(3). The names go into a *symbol table*.
**Syntax analysis.** Do the tokens make a proper sentence? A tree is built: *assign* to cost the *sum* of price and 3.
**Code generation.** The tree becomes object code: load price, add 3, store it in cost.
**Optimisation.** Can it be done with less? Double work is removed.
= At the end the instructions are there, but not yet the finished program.
:::

A *spelling* mistake such as `3price` is noticed in the first station, a *grammar* mistake such as `cost = + * 3` in the second. That the result is nonsense is noticed by none of them.

Two more helpers come at the end. The **linker** joins your code with **libraries**: tested pieces that others have written. With *static* linking they are copied in, which makes the file large but independent. With *dynamic* linking they are fetched when the program runs. The **loader** puts everything into memory and starts it.

## Little Man Computer

To see what is left at the bottom, there is a toy computer with 100 boxes, one accumulator and about ten instructions. Imagine a little man in a room with a calculator. He can fetch a number from a box, put one in, add, subtract, and look at a list to see what to do next.

| Instruction | He does |
| INP | takes a number from the in-tray into the calculator |
| OUT | puts the number from the calculator into the out-tray |
| LDA x | copies box x into the calculator |
| STA x | copies the calculator into box x |
| ADD x, SUB x | adds or subtracts what is in box x |
| BRA x | goes on at x, always |
| BRZ x | goes on at x if the calculator shows 0 |
| BRP x | goes on at x if it shows 0 **or more** |
| HLT | stops |
| DAT | keeps a box free for data |

LDA and STA are easily mixed up. **L**oad: *into* the calculator. **St**ore: *into* the box.

## Follow a program

Two numbers go in. What comes out?

```text
        INP
        STA a
        INP
        STA b
        SUB a
        BRP second
        LDA a
        OUT
        HLT
second  LDA b
        OUT
        HLT
a       DAT
b       DAT
```

| Line | Calculator | a | b |
| INP (12) | 12 | | |
| STA a | 12 | 12 | |
| INP (7) | 7 | 12 | |
| STA b | 7 | 12 | 7 |
| SUB a | −5 | 12 | 7 |
| BRP second | −5: no jump | 12 | 7 |
| LDA a | 12 | 12 | 7 |
| OUT | prints 12 | | |

Do it again with 4 and 9. After SUB the calculator shows 5, so it jumps, and out comes 9. The program prints the **larger** number. And if both are equal? Then it shows 0, BRP jumps as well, and one of the two equal numbers is printed. Correct.

## A loop out of two jumps

There is no *while*, only going back. This counts down from the number you type to 1:

```text
        INP
again   OUT
        SUB one
        BRZ end
        BRA again
end     HLT
one     DAT 1
```

With 3 it prints 3, 2, 1. When the calculator shows 0, BRZ leaves the loop. In Python it would be:

```py
n = 3
while n != 0:
  print(n)
  n = n - 1
---
3
2
1
```

One line of a high-level language becomes several lines at the bottom. That is the reason why we have compilers. Notice too what happens if somebody types 0: the first subtraction gives −1, BRZ does not jump, and it runs on. How would you repair it?

## Four ways to say where

When an instruction names a number, that number can mean different things.

- **Immediate:** the number itself. *Add 5.*
- **Direct:** the number of the box. *Add what is in box 5.*
- **Indirect:** in box 5 is the *number of another box*, and there lies the value. Like a note: “The key is at number 12.”
- **Indexed:** 5 plus the contents of an index register. That is how you walk through a list.

## Check yourself

1. In which stage are comments removed?
2. The calculator shows 0. Does BRP jump? Does BRZ?
3. Box 6 holds 9, box 9 holds 40. What does *load 6* bring with direct, and what with indirect addressing?

*Answers: 1. Lexical analysis. 2. Both jump. 3. Direct: 9. Indirect: 40.*
