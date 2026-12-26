## A carinderia with one cook

The cook has a list of orders on the wall. She looks at the next line, reads it, understands what is meant, cooks it, looks at the next line. She does this all day. If she could do it three billion times a second, she would be a processor.

| In the kitchen | In the CPU |
| finger on the next line | program counter (PC) |
| the line she is reaching for | memory address register (MAR) |
| the order slip in her hand | memory data register (MDR) |
| understanding the order | control unit (CU) |
| cooking | arithmetic logic unit (ALU) |
| the plate in front of her | accumulator (ACC) |

## One round, very slowly

1. The address in the **PC** is copied into the **MAR**.
2. The PC goes up by one. The finger is already on the next line.
3. RAM sends what is stored there, and it lands in the **MDR**.
4. The **CU** decodes it: *add, and the number is in box 40.*
5. The **ALU** adds, and the result waits in the **ACC**.

Fetch, decode, execute. Then again. In a **von Neumann** computer, orders and ingredients lie on the same shelf: programs and data share one memory. That is why you can install a new program without a soldering iron.

::: Address or content?
? The MAR holds 40 and the MDR holds 7. What does this mean?
M**A**R: A as in *address*: box number 40
M**D**R: D as in *data*: what was in the box
= in box 40 there is a 7
:::

## Faster, but how?

- **Clock speed.** 3 GHz means three billion ticks a second. More ticks, more heat.
- **Cores.** Four cooks. Wonderful for forty different orders, useless for one single egg. Not every program can share its work.
- **Cache.** The salt stands beside the stove and not in the storeroom. What is used often is kept close.

Two processors with the same GHz are not equally fast. A newer one gets more done per tick. So compare tests, not only the number on the sticker.

## The word on the box

“i5”, “Ryzen 5”: these names are families, not grades. An i5 from ten years ago loses to a small one of today. In a shop, look up the **exact model**, and check three things before you order a CPU for a customer: the socket of the board, the list of supported processors, and whether the cooler can carry off the heat.

## Heat, the quiet thief

!flow Dust in the fan ; CPU gets hot ; CPU slows down ; “My PC is slow” | A slow computer may only need a brush.

A processor protects itself. If it becomes too hot, it lowers its clock: **thermal throttling**. If that does not help, it switches off. In a warm country without air-conditioning, a clogged cooler shows itself quickly. Cleaning and fresh paste can give back the speed for which the customer has already paid.

The curriculum asks for a **stress test** after an assembly: let the CPU work fully for some time and watch the temperature. If it climbs and climbs, the cooler does not sit well.

## Look inside without a screwdriver

On Windows, press Ctrl + Shift + Esc and open *Performance*. You see the model, the cores, the present clock speed. Open a video, then ten tabs. Which number moves first: CPU, memory or disk? Write the answer down. This is how a diagnosis begins.
