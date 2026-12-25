## The machine understands neither Python nor English

A processor knows only patterns of bits. `10110000 01100001` tells one particular type of chip to put the number 97 into one particular register. Nobody wants to write like that. So we write in languages that people can read, and have them translated.

| Level | Example | Close to |
| machine code | 10110000 01100001 | the chip |
| assembly | MOV AL, 97 | the chip, but with words |
| high-level | letter = "a" | people |

**High-level** languages (Python, JavaScript, Java) are quick to write, easy to correct, and *portable*: the same program runs on different machines.

**Low-level** languages are used where every byte or every microsecond matters, or where the hardware has to be spoken to directly: in a driver, in a pacemaker, in the first lines that run when a computer starts. The price: a new type of processor means writing it again.

The Leaving Certificate is examined in Python or JavaScript, and your school chooses. If you know one well, the other is a matter of weeks. The *ideas* stay the same.

## Three translators

Picture a cookery book in French.

**The compiler** translates the whole book, prints it and goes home. From then on you can cook without the translator, and quickly. But if a single sentence cannot be translated, you get no book at all, only a list of errors.

**The interpreter** stands beside you in the kitchen and reads out one line at a time. You can begin at once. If line 12 is wrong, you have already done eleven. And you need the interpreter *every* time.

**The assembler** is for assembly language only. It swaps each short word for its number, almost one to one.

| | Compiler | Interpreter |
| Translates | everything beforehand | line by line while running |
| Speed later | high | lower |
| Errors | all in one list | stops at the first |
| What do you hand on? | an executable, the source stays secret | the source code |
| Needed by the user | no | yes |
| Runs on another system? | compile it again for that one | yes, if an interpreter exists |

In reality it is often a mixture. Python first compiles your program into a compact *bytecode* and then interprets that. That is why a missing bracket at the *end* of a file stops it from running a single line, though “interpreted languages stop at the first error they reach”.

## A workshop, not just an editor

An **IDE** (integrated development environment) such as Thonny, IDLE, PyCharm or VS Code puts the tools in one place.

- **Editor** with colours, line numbers and automatic indents. If the colour of a word is wrong, you have probably forgotten a quotation mark.
- **Error diagnostics:** where, and what kind.
- **Run-time environment:** you run the program without leaving the window.
- **Debugger:** with *breakpoints* and *stepping*.
- **Translator:** built in or called by it.

## Learn the debugger. Really.

Most beginners look for an error by reading and hoping. Try this program, which should add up the money from a cake sale:

```py
sales = [3, 5, 2, 8]
total = 0
for i in range(1, len(sales)):
  total = total + sales[i]
print(total)
---
15
```

It should be 18. In the IDE:

1. Click beside the line with `total = total + …`. A red dot appears: the **breakpoint**.
2. Start with *Debug*. The program stops there.
3. Look at the window with the variables: i is **1**. But the first index is 0!

Found in half a minute, without reading the program ten times. `range(1, …)` leaves out the first entry. Without a debugger you can do the same with `print(i, total)` inside the loop.

## Three kinds of error, seen from the IDE

- **Syntax error:** the editor underlines it, or it appears before anything runs.
- **Run-time error:** the program stops, and you see a list of lines (the *traceback*). Read it from the **bottom**. In the last line stands what went wrong, above it where.
- **Logic error:** the IDE says nothing at all. The program does what you wrote and not what you meant. Here only tests and the debugger help.

## The robot at your elbow

Many editors now suggest whole lines. That is handy, and it is a risk. The suggestion may be wrong, outdated or somebody else’s code. The rule for school: use nothing that you could not explain to your teacher line by line. For coursework there are rules on how to name such help. Ask before you begin, not afterwards.

## Check yourself

1. A firm wants to sell a program without showing the source code. Compiler or interpreter?
2. What does an assembler do?
3. In which line of a traceback do you find the kind of error?

*Answers: 1. A compiler. 2. It turns assembly language into machine code. 3. In the last.*
