## From an idea to electricity

```text
Python            total = total + price
Assembly          LDA total
                  ADD price
                  STA total
Machine code      0101 0000 1100
                  0001 0000 1101
                  0011 0000 1100
```

One line, three lines, 36 noughts and ones. The higher up, the closer to people. The further down, the closer to the metal.

::: High or low level?
? a) One instruction does *one* tiny step. b) Runs on different types of computer, once translated. c) You decide yourself which register is used. d) Reads almost like English.
= a) low b) high c) low d) high
:::

| | High-level | Low-level |
| good for | almost everything | drivers, tiny devices, where every byte counts |
| speed of writing | fast | slow, and easy to go wrong |
| portable | yes | no: tied to one type of processor |
| control over the hardware | little | complete |

**Grace Hopper** wrote one of the first compilers in 1952. People told her that computers could only do sums, and couldn’t write programs. *"I had a running compiler,"* she said later, *"and nobody would touch it."*

## Translating a book, or interpreting a speech

- A **compiler** is like somebody who translates a novel. It takes a while, but then you have the finished book, and don’t need the translator any more.
- An **interpreter** stands beside you and passes on sentence after sentence. It starts at once, but has to be there each time.

| | Compiler | Interpreter |
| translates | everything at one go | line by line, while running |
| result | an executable file | none |
| speed of running | fast | slower |
| errors | a list at the end | stops at the first |
| is the source code passed on? | no | yes |
| best when | the program is finished | you are still trying things out |

::: Which one?
? a) A firm is selling a game, and nobody should be able to copy the code. b) You are looking for a mistake in line 12. c) It has to run on Windows, Mac and Linux without having to make three versions.
= a) compiler b) interpreter c) interpreter (each computer has its own; you pass on the source code)
:::

::: What is wrong here?
? "A compiler makes a program faster."
= Compared with what? "A compiled program *runs* faster than an interpreted one, because it doesn’t have to be translated any more while running"
:::

An **assembler** translates assembly language into machine code, one line for one instruction.

## The IDE: a workshop, not just a hammer

You can write a program in Notepad. But it’s like building a cupboard with a stone.

| Tool | What it does | What good it is |
| **editor** | colours keywords, completes words, indents | fewer typing errors |
| **error diagnostics** | shows line and type of the mistake | you don’t have to search |
| **run-time environment** | runs the program inside the IDE | try it out straight away |
| **breakpoint** | stops at a certain line | look at the variables at that point |
| **stepping** | one line at a time | see where it goes wrong |
| **variable watch** | shows values while it is running | a trace table for free |
| **translator** | compiler or interpreter built in | no other program needed |

::: Three marks each
? *Describe how an IDE can help to find a logic error.*
= Set a **breakpoint** in front of the suspicious place (1). Go on in **single steps** (1), and **watch** the variables to see at which line a value is not what you expect (1). Note: error diagnostics find *syntax* errors, but not logic errors!
:::

## What happens when you press Run?

::: Put in order (compiled language)
? executable file – source code – machine code in RAM – compiler – CPU
= source code → compiler → executable file → loaded into RAM as machine code → CPU carries it out
:::

::: A question that makes you think
? If a compiler is a program: what was the first compiler translated with?
= By hand, or by an assembler. Later people wrote compilers in their *own* language, and let the old version translate the new one. That is called **bootstrapping**
:::

## Why so many languages?

As with vehicles. Python: quick to write, good for data. JavaScript: runs in every browser. C: close to the machine, for operating systems. Scratch: for beginning. No one rides to Glasgow on a combine harvester.

::: Choose
? a) effects on a web page b) the program in a hearing aid c) an experiment with 10,000 measurements by tomorrow
= a) JavaScript b) C (or assembly) c) Python
:::
