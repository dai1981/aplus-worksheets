## One sum, three languages

You want to add 5 and 7. Here is the same job at three heights:

| Level | It looks like | Who reads it easily |
| high-level, Python | total = 5 + 7 | you |
| assembly | MOV R0, #5 and ADD R0, R0, #7 | a specialist, with a manual |
| machine code | 11100011101000000000000000000101 (that’s only the MOV line) | the CPU, and only one family of CPUs |

The higher you go, the more one line does. The lower you go, the more control you have over the hardware. A weather site is written in a high-level language. The first lines that run in a pacemaker or a car’s brake controller may not be.

**Portable** means that the same source code runs on different machines. High-level code is portable. Machine code isn’t, because each family of processors has its own instructions.

## Two ways to translate a menu

A restaurant in Ottawa needs its French menu in English.

- A **compiler** translates the whole menu first and prints it. It takes a while. After that, guests read it at full speed and don’t need the translator.
- An **interpreter** stands at the table and translates line by line. You can start at once, but the translator has to be there every time.

| | Compiler | Interpreter |
| Result | an executable file | none: it runs the program directly |
| Errors | a list, before it runs | it stops at the first one it reaches |
| You need the translator to run it | no | yes |
| Handy when | you hand out finished software | you try things out |

An **assembler** is the third translator. It turns assembly language into machine code, about one instruction for each line.

Python is a little of both: it is turned into *bytecode* first, and an interpreter runs that. For a test in ICS3U, “interpreted” is the answer they’re looking for.

## Your workshop: the IDE

A text editor would do. An integrated development environment saves you hours.

| Tool | It helps you to |
| editor with colours | see an open quotation mark at a glance |
| auto-complete | spell a name the same way each time |
| error diagnostics | find the line with the mistake |
| run-time environment | run the program without leaving the window |
| debugger | stop at a line and look into the variables |

## Read the error message from the bottom

```py
def average(a):
    return sum(a) / len(a)

try:
    print(average([]))
except ZeroDivisionError as e:
    print("ZeroDivisionError:", e)
---
ZeroDivisionError: division by zero
```

Without the try, Python prints several lines. Beginners read the first one. Read the **last** one first: it tells you *what* went wrong. Then go up one step: that is *where*.

| The last line says | Look for |
| NameError | a spelling mistake, or a name used too early |
| TypeError | text plus a number |
| IndexError | a list that is shorter than you thought |
| IndentationError | mixed spaces, or a missing tab |
| SyntaxError | the line before may be the guilty one: an open bracket |

## A debugger in five steps

!flow Set a breakpoint ; Start debug mode ; Step line by line ; Watch a value

Say *before each step* what you expect. The moment the screen disagrees with you, you’ve found the bug, or a mistake in your thinking. Either is worth finding.

If there’s no debugger, `print("loop", i, total)` does the same job. Take the lines out again before you hand it in.

## Which language should you learn next?

There is no single best one. Ask what you want to build: Swift or Kotlin for phones, JavaScript for web pages, C or C++ for games and robots, Python for data. Ontario colleges and universities often start with Python, Java or C. The good news is that loops, conditions and functions look much the same in all of them. You’re not learning Python this year. You’re learning to program, *in* Python.
