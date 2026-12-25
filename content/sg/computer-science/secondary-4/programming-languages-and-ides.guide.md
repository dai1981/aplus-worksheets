## Where this unit stands

Translators and low-level languages are not on the K349 list. What it does expect is that you can *work* in a programming environment: Paper 2 is written in JupyterLab. So use this page for the big picture, and read the second half with your own keyboard in front of you.

## From "print" to electricity

The processor understands only machine code, long rows of bits such as 10110000 01100001. Nobody wants to write that. So there are levels:

| Language | Looks like | Close to |
| machine code | 10110000 | the processor |
| assembly | MOV AL, 97 | the processor |
| high-level | letter = "a" | the person |

One line in Python may become dozens of machine instructions. High-level programs are shorter, easier to correct and run on different machines. Low-level programs can squeeze the last bit of speed out of one particular chip, for example in a hearing aid.

## Two kinds of translator, two kinds of cook

You have a recipe in a language you cannot read.

- A **compiler** translates the whole book first. That takes a while, but afterwards you cook without any help. The result is an *executable file*. Mistakes are reported after the translation.
- An **interpreter** stands beside you and translates one step, you do it, then the next step. You can start at once. But you need the helper every time, and a mistake in step 9 is discovered in step 9.

An **assembler** translates assembly language into machine code.

::: Which translator would you choose?
? A company sells a game to millions of players and wants to keep its source code secret.
players should not need a translator
it must run fast
an executable hides the source
= A compiler
:::

## A small experiment

This program has a mistake in its last line. What appears on the screen before it stops?

```py
print("Boarding")
print("Doors closing")
try:
  print(10 / 0)
except ZeroDivisionError:
  print("stopped here")
---
Boarding
Doors closing
stopped here
```

The first two lines were carried out, although a later one is impossible. That is what working step by step feels like. (`try` only catches the crash so that we can look at it. You do not need it for K349.)

There is one exception, and you have met it: a *syntax* error, like a missing bracket. Python reads the whole file before it begins, so then not even "Boarding" appears.

## The IDE: a workbench for programs

An **integrated development environment** puts the tools in one window.

- **Editor**: colours the words, indents, counts lines, closes brackets
- **Run-time environment**: starts the program and shows the output
- **Error diagnostics**: tell you the line and the kind of error
- **Debugger**: stops at a *breakpoint*, goes on step by step and shows the variables

::: Read an error message
? Line 4: NameError: name 'totl’ is not defined
Line 4: where Python noticed it
NameError: a name is unknown
'totl': the name in question
= A typing mistake, it should be total
:::

Read the **last** line of a message first. It says what happened. The number of the line is a hint, not a verdict: a missing bracket in line 6 is often reported for line 7.

## JupyterLab without surprises

A notebook is made of **cells**. You run them one by one with Shift + Enter, and this is where people get caught.

1. Cells remember. A variable stays alive after you deleted the line that made it.
2. The number in brackets, like `[7]`, shows the *order* of running, not the order on the page.
3. Before you hand in: **Restart kernel and run all cells**. If it works then, it really works.
4. Save under the file name the question demands, letter by letter.

## Check yourself

1. Why can the same Python program run on a Mac and on a PC, but not the same machine code?
2. Your program prints nothing at all, only an error. Was it probably a syntax error or a run-time error?
3. Set a breakpoint in a loop of your own and watch one variable for three rounds.
