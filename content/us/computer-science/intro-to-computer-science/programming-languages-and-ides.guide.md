## The CPU understands no Python

A processor knows only bit patterns, for example 10111000 for "put a number into the register." All else must be translated. How far a language is away from these patterns is called its **level**.

The same task, x = 5 + 3, on three levels:

```py
x = 5 + 3
```

```text
MOV AX, 5      assembly:
ADD AX, 3      one line = one instruction
MOV [x], AX
```

```text
10111000 00000101   machine code
00000101 00000011   (simplified)
```

| | High-level | Low-level |
| Examples | Python, Java, JavaScript, C++ | assembly, machine code |
| Reads like | English and mathematics | instructions for one chip |
| One line is | many machine instructions | exactly one (assembly) |
| Runs on | many kinds of computers | only this kind of CPU |
| Used for | nearly everything | drivers, tiny devices, the last bit of speed |

::: Who would use what?
? (a) a website (b) the program in a pacemaker with 2 KB of memory (c) a science project
= (a) and (c) high-level. (b) Low-level (or C): every byte and every microsecond counts.
:::

## Translator, interpreter, assembler

Imagine a cookbook in Italian.

- A **compiler** is like a translator who translates the *whole book* and hands you a finished copy. That takes a while, but then you cook without him.
- An **interpreter** stands beside you in the kitchen and translates *sentence by sentence* while you are cooking. You start at once, but you need him every time.
- An **assembler** translates only assembly, one line to one instruction.

| | Compiler | Interpreter |
| translates | everything beforehand | line by line while it runs |
| result | an executable file | none |
| speed when running | fast | slower |
| errors | a list of all, before it starts | stops at the first one that it reaches |
| the user needs | only the finished file | the interpreter |
| the source code | can stay secret | is visible |
| after a change | compile again | just start again |

::: Will it start?
? Line 1 is print("Hello"), and line 50 is pritn("Bye"). What do you see (a) with an interpreter (b) with a compiler?
= (a) "Hello" appears, and then in line 50 comes the error. (b) Nothing runs. It reports the unknown name right away.
:::

::: Reasons, please
? A company sells a video game. Why does it compile?
= The game runs faster, the players need no additional program, and nobody can read or copy the source code so easily.
:::

**And in reality?** Often both. Java is compiled into *bytecode*, and a virtual machine runs it on any computer. Python does something similar behind the scenes. JavaScript in the browser is translated while it is running, at the places that are used most often. In your test, however, the pure forms count.

## The IDE: a workshop for code

You could write programs in a simple text editor. An **integrated development environment** has all the tools in one window.

| Tool | Helps you … |
| **editor** | write: colors, automatic indentation, line numbers |
| **auto-complete** | not to mistype long names |
| **error diagnostics** | with red wavy lines *before* you start |
| **run-time environment** | run it with one click |
| **debugger: breakpoint** | stop at one line |
| **debugger: stepping** | go on line by line |
| **variable watch** | see all the values while it is running |

::: Which tool?
? (a) The loop runs once too often, but why? (b) You typed *lenght*. (c) The program should stop only when it reaches line 80.
= (a) stepping and watching the variables (b) diagnostics and auto-complete (c) a breakpoint
:::

## How to read an error message

Do not close it in a panic. It is the best help you have. Read from the **bottom** up.

```text
Traceback (most recent call last):
  File "game.py", line 12, in <module>
    show(points)
  File "game.py", line 4, in show
    print("Score: " + p)
TypeError: can only concatenate str
(not "int") to str
```

1. **Last line:** *what* happened? Text plus number does not work.
2. **The line above:** *where* exactly? Line 4.
3. **Further up:** *how* did we get there? Called from line 12.

::: Repair it
? How?
= *print("Score: " + str(p))*, or with an f-string.
:::

## Why are there so many languages?

Because there are many jobs. JavaScript lives in the browser. SQL asks databases. Python is popular for data and AI. C is close to the hardware. Swift and Kotlin are for phones. But the *ideas* are nearly the same everywhere: variables, selection, loops, functions. Compare:

```java norun
for (int i = 0; i < 3; i++) {
    System.out.println(i);
}
```

You have never learned this language, and yet you know what comes out, don't you? *(0, 1, 2)* That is why the second language is so much easier than the first.

**Test your IDE:** set a breakpoint in one of your old programs and go through a loop step by step. Look for the shortcut keys for *run*, *step*, and *comment out*. Ten minutes that will save you hours.
