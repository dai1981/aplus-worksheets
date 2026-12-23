## What the compiler does with one line

`total = price * 3 // three for the family`

**1 Lexical analysis.** Out with comments and spaces. The rest becomes **tokens**: `<id,1> <=> <id,2> <*> <num,3>`. Names go into the **symbol table**.

**2 Syntax analysis.** Do the tokens follow the rules of the language? It builds an **abstract syntax tree**. Here `price * * 3` would be found out. Afterwards types are checked too: text × number?

!tree =(total,×(price,3)) | The tree says: first multiply, then store

**3 Code generation.** Out of the tree comes object code.

**4 Optimisation.** Same result, less work.

::: Optimise by hand
```text
x = 4 * 60
for i = 1 to 1000
    y = a * b
    print(i + y)
next i
z = 5
```
? z is never used again.
= x = 240 straight away; take `y = a * b` *out* of the loop; throw away z
:::

::: Which stage reports this?
? a) `whlie x < 3` b) a missing bracket c) `5 / 0` in a branch that is hardly ever reached
= a) It turns it into an identifier; syntax analysis stumbles over it b) syntax analysis c) none: it shows up only at run time
:::

**Linker**: joins your object code with libraries. *Static*: everything in one file, big but independent. *Dynamic*: loaded at run time, small, and an update of the library helps all, but if it is missing nothing works. **Loader**: brings it into RAM.

## Little Man Computer

In a room with 100 pigeonholes sits a little man with a calculator (the accumulator), an in-tray and an out-tray. He can read eleven sorts of instruction.

| INP, OUT | in-tray → ACC, ACC → out-tray |
| LDA n, STA n | pigeonhole → ACC, ACC → pigeonhole (always a *copy*) |
| ADD n, SUB n | with ACC |
| BRA n | always jump |
| BRZ n | jump if ACC is 0 |
| BRP n | jump if ACC is 0 **or** positive |
| HLT, DAT | stop; reserve a pigeonhole |

### The larger of two

```text
        INP
        STA first
        INP
        STA second
        SUB first
        BRP other
        LDA first
        BRA show
other   LDA second
show    OUT
        HLT
first   DAT
second  DAT
```

::: Trace with 12 and 7
first 12, second 7; ACC: 7 − 12 = −5
BRP: negative, so no jump; LDA first: 12; BRA show
= Output 12
:::

::: With 9 and 9?
9 − 9 = 0: BRP *does* jump
= Output 9: right in either case. Always test the case "equal"!
:::

### There is no "times": build it

Multiply = add again and again.

```text
        INP
        STA a
        INP
        STA b
loop    LDA b
        BRZ end
        SUB one
        STA b
        LDA sum
        ADD a
        STA sum
        BRA loop
end     LDA sum
        OUT
        HLT
a       DAT
b       DAT
sum     DAT 0
one     DAT 1
```

::: Trace: a = 6, b = 3
b: 3 → 2 → 1 → 0
sum: 0 → 6 → 12 → 18
= 18
:::

::: How do you recognise a *while* loop in assembly?
= A test at the top with a jump *out* (BRZ end), and at the bottom an unconditional jump *back* (BRA loop)
:::

::: Make it faster
? For a = 2 and b = 90 it goes round 90 times.
= Swap the two if b is larger. Then only twice. Even with eleven instructions there are good and bad algorithms
:::

## Why does anybody still learn this?

::: Three reasons that count in the exam
= Device drivers and embedded systems, where every byte and every tick counts. Direct access to registers. And: whoever has written a loop with BRZ and BRA knows for ever what a *while* really is
:::

::: Translate
```text
if x == 0 then
    print(1)
else
    print(2)
endif
```
= `LDA x`, `BRZ yes`, `LDA two`, `BRA out`, `yes LDA one`, `out OUT`, `HLT`, and the DATs. The *else* comes first, because that is where you land if you don’t jump
:::
