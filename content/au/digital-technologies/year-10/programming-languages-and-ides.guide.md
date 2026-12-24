## Order at the bush bakery

You say: *A meat pie with sauce, please.* You don't say: *Lift your right hand 30 cm, open five fingers ...* You speak a **high-level** language: near to people, far from the muscles. The baker's muscles only understand the other one. The CPU's like the muscles: it only knows very small commands.

| | Looks like | Who likes it |
| **high-level** (Python, Java) | *total = a + b* | people |
| **assembly** | *LDA 30 / ADD 31 / STA 32* | specialists |
| **machine code** | *0001 11110* ... | the CPU, nobody else |

::: One line of Python, how many machine commands?
= often dozens. One line of assembly: exactly **one**
:::

::: High or low?
? a) runs on Windows, Mac and Linux without changes b) uses every beat of a heart pacemaker c) quick to write d) you have to know the registers
= a) high (portable) b) low c) high d) low
:::

## Who translates?

::: Two ways to a Greek recipe
? You can't read Greek. a) You have the whole book translated, and then cook as often as you like. b) A friend stands next to you and says every line just when you need it.
= a) **compiler** b) **interpreter**
:::

| | Compiler | Interpreter |
| translates | everything before it starts | line by line as it runs |
| you get | an executable file | nothing to take away |
| errors | a list at the end | stops at the first one |
| speed when running | fast | slower |
| the customer needs | only the file | the interpreter **and** your code |

An **assembler** turns assembly into machine code.

::: What does an interpreter show?
```text
print("one")
print("two"
print("three")
```
= Python reads the whole file first and complains straight away about the bracket. But with *print(1/0)* in line 2, *one* comes first, and only then the error. (In exam questions, "stops at the first error" is enough.)
:::

::: Which one fits?
? a) a game's going to be sold b) you're trying things out in class c) nobody should see your source code d) the same script on five different systems
= a) compiler b) interpreter c) compiler d) interpreter
:::

## In real life it's mixed

Java's compiled to **bytecode**, and that's then interpreted by a virtual machine. Python does something similar behind the scenes. Browsers compile JavaScript while it's running. The two words are the ends of a scale.

## The workshop: IDE

- **Editor:** colours, indents by itself, completes words, numbers the lines.
- **Error diagnostics:** wavy line, line number, message.
- **Debugger:** breakpoint, step by step, watch the variables.
- **Run-time environment:** start it and see the output without leaving the program.
- **Translator:** built in.

::: Which tool helps?
? a) *I've typed pirnt.* b) *The loop runs, but the total's wrong.* c) *Where does this bracket end?*
= a) diagnostics b) debugger: stop it in the loop and look at the total c) editor: it shows the partner
:::

::: Read the message
```text
File "pie.py", line 7
    total = total + price
NameError: name 'price' is not defined
```
= Line 7, *price* doesn't exist (yet). Mistyped further up? Defined only later? Always read the **last** line first
:::

## The bakery test

Build a tiny language for a robot with only five commands (*UP, DOWN, LEFT, RIGHT, GRAB*). Write *make a sandwich* in it: how many lines? Then invent three "high-level" words (such as *FETCH bread*) and translate each into the five. One of you is a compiler (everything first on paper), another one an interpreter (says it line by line). Hide a mistake in line 6. What's different about the two?
