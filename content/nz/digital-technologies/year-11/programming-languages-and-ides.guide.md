## The interpreter at the hui

Two ways to give a speech to people who speak another language. Either somebody translates the whole of it beforehand and hands it out in print. Or somebody stands beside you and says it sentence by sentence. The first is a **compiler**, the second an **interpreter**.

| | Compiler | Interpreter |
| when | everything before | line by line, while it runs |
| errors | a list of all of them | stops at the first |
| speed when running | fast | slower |
| what you hand on | a finished program | the source, and they need the interpreter too |
| on another kind of computer | compile again | works if there is an interpreter |

::: What would you choose?
? *You are trying things out and change something every minute. / You sell a game and do not want anybody to read the code. / A sensor with hardly any memory.*
= Interpreter. Compiler. Compiler: there is no room for an interpreter as well
:::

An **assembler** translates assembly language, one line for one instruction.

## High and low

```text
Python        total = price + freight
Assembly      LOAD  price
              ADD   freight
              STORE total
Machine       00010101  00100110  00110111
```

**High-level** is close to people: one line does a lot and it runs on many computers. **Low-level** is close to the machine: every step by itself, only for this CPU, but with full control.

::: Who still writes low-level?
? Give two cases.
= Drivers that talk straight to hardware, and tiny devices in which every byte counts. For everything else, people's time costs more than the computer's
:::

## Truth is a bit in between

Python first turns your program into **bytecode**, and then an interpreter runs that. Many languages do something of the kind. If an exam asks "compiled or interpreted?", then Python is on the interpreter's side. If you have a sentence to spare, say that the border is not sharp.

## The workshop

An **IDE** is not a language. It is a workshop with everything on the wall.

| Tool | Good for |
| editor | colours, suggestions, folding away |
| error diagnostics | underlines before you even start |
| run-time environment | runs it, shows the output |
| translator | compiler or interpreter |
| debugger | stop, look, go on one step |

::: Which tool?
? *A bracket is missing. / The total is wrong and you do not know since when. / You want to call a variable by another name in forty places.*
= Diagnostics. The debugger: put a **breakpoint** in the loop and watch the total. The editor (rename, not find-and-replace, which also changes the inside of other words)
:::

## Three kinds of error, once more

```py
def average(a, b):
    return a + b / 2

print(average(4, 8))
---
8.0
```

::: Will the IDE underline it?
? The average should be 6.
= No. It is a **logic error**: the language allows it. b is halved before the plus. *(a + b) / 2*
:::

## When the editor writes along

Many editors today suggest whole blocks of code with the help of AI. It can save time and teach you things. It can also be wrong in a very convincing way, use a function that does not exist, or bring in a hole in the security.

- Can you explain **every line**? If not, it does not go in.
- Did you test it as hard as your own?
- Are you **allowed** to? For NCEA the work has to be your own, and your teacher tells you what may be used and how you have to declare it. Ask before and not after.

## Which language should I learn?

The one with which you can build what you want. Loops, conditions, lists and functions are the same in all of them. The second language takes a tenth of the time of the first.

::: Match them
? *Style of a web page. Asking a database. Making a web page do something. Data and learning to program.*
= CSS. SQL. JavaScript. Python
:::

## At home

Choose *View source* on a page that you like and find out how many languages are on it. Then open the console (F12) and type *2 + 2*. You have been carrying an interpreter around with you all this time.

## Try it yourself

1. Put a breakpoint into an old program of yours, go through it step by step, and write down the variables. Compare them with your trace table.
2. Put one syntax error and one logic error into a friend's program. Which one do they find first, and with which tool?
