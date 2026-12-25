## Four facts are enough

In elementary school you learned a whole table of sums. Binary needs four lines:

| Column | Write | Carry |
| 0 + 0 | 0 | 0 |
| 0 + 1 | 1 | 0 |
| 1 + 1 | 0 | 1 |
| 1 + 1 + 1 | 1 | 1 |

Why does 1 + 1 give 10? For the same reason that 9 + 1 does: the column is full, so it goes back to zero and the next one moves on.

## A complete sum with its carries

Add 01011011 (91) and 00101110 (46).

!cells carry: 1 1 1 1 1 1 0 ·~ / 91: 0 1 0 1 1 0 1 1 / 46: 0 0 1 0 1 1 1 0 / sum: 1* 0* 0* 0* 1* 0* 0* 1* noidx | Start at the right. Each small 1 on top came from the column to its right.

::: Check it in decimal
? Is 10001001 the right answer?
128 + 8 + 1 = 137
91 + 46 = 137
= Yes
:::

That check takes ten seconds. Do it every time.

## When the number is too big for the box

An 8-bit register is like a car’s old odometer with too few wheels. After 255 comes 0.

```py
a = 200
b = 100
print(a + b)
print((a + b) % 256)
---
300
44
```

300 needs nine bits. The ninth falls off and 44 is left. That is an **overflow**. Python itself has no such limit for whole numbers, which is why we have to imitate it with % 256. Languages such as C and Java do have one.

Two quick signs of an overflow in unsigned 8-bit sums:

- there is a carry out of the leftmost column
- the answer is **smaller** than one of the numbers you added

## Shifts: multiplying by moving house

In decimal you multiply by 10 when you push the digits one place to the left. In binary the same move multiplies by 2.

| Shift | Same as | Example |
| left by 1 | × 2 | 00001101 → 00011010, 13 → 26 |
| left by 3 | × 8 | 00001101 → 01101000, 13 → 104 |
| right by 1 | // 2 | 00001101 → 00000110, 13 → 6 |
| right by 2 | // 4 | 00001101 → 00000011, 13 → 3 |

At the right-hand end, bits fall off. That is why 13 shifted right by 1 is 6 and not 6.5. If you shift left again, you get 12: **the lost bit doesn’t come back**.

```py
n = 13
print(n << 3, n >> 1, (n >> 1) << 1)
---
104 6 12
```

## Clever multiplying

A chip can shift in one step. Multiplying takes longer. So how do you get × 10 without multiplying?

::: 7 × 10 with shifts and one addition
? 10 = 8 + 2
7 shifted left by 3 gives 56
7 shifted left by 1 gives 14
56 + 14
= 70
:::

Try × 5 and × 12 in the same way. Then × 7: is there a way with a *subtraction*?

## Where it matters

| Place | What happens |
| a thermostat with an 8-bit sensor | the reading jumps from 255 to 0 if nobody thought of the limit |
| the colours of a photo | “brighter” must stop at 255, or white turns black |
| dates on older computers | seconds since 1970 no longer fit into 32 signed bits after January 2038 |

The last one is real work for programmers right now, much as the year 2000 was for the generation before.

## Race your neighbour

Write down two 6-bit numbers, swap papers and add. The one who is done first has to *prove* it in decimal. After five rounds, talk about where the mistakes were. In most classes it’s the same place: 1 + 1 + 1.
