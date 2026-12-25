## A bit flips in Bukit Panjang

You send 01000001, the letter A. On the way an electric motor disturbs the line and 01000011 arrives: the letter C. The receiver cannot see that anything happened, unless you send a little *extra*. All methods of this unit are different kinds of extra.

## Parity: make it even

Send 7 bits and add an eighth, so that the number of ones follows a rule. **Even parity**: the total is even. **Odd parity**: the total is odd.

::: Which bit is added?
? 0100101 with even parity
ones: there are 3 of them
3 is odd, one more makes 4
= Parity bit 1
:::

::: Same question, odd parity
? 0101010 with odd parity
there are 3 ones
3 is already odd
= Parity bit 0
:::

The receiver counts again. If the rule is broken, at least one bit is wrong.

**What it cannot see.** If two bits flip, the number of ones changes by 2 or stays the same, and the rule holds again. In general an *even* number of flips slips through. And even when parity does find a mistake, it cannot say *which* bit it was.

```py
def ones(bits):
  count = 0
  for b in bits:
    if b == "1":
      count = count + 1
  return count

for received in ("01001011", "01001010", "01001001"):
  if ones(received) % 2 == 0:
    print(received, "looks fine")
  else:
    print(received, "error")
---
01001011 looks fine
01001010 error
01001001 error
```

## Checksum: one number for the whole block

Parity looks at one byte. A checksum looks at a block. In the questions above it is the sum of the bytes, and when this is over 255 you keep the remainder after dividing by 256.

::: Checksum of 219, 59, 103, 141
? Add, then take the remainder.
219 + 59 + 103 + 141 = 522
2 × 256 = 512
522 − 512 = 10
= 10
:::

The sender transmits the bytes **and** the 10. The receiver adds the bytes again. A different result means that something in the block was damaged. A plain sum has a weak point as well: if two bytes change places, the sum is still the same.

## Echo check: send it back

The receiver returns everything it got, and the sender compares. It is simple and needs no arithmetic, but everything travels twice. And if the copies differ, you do not know whether the way there or the way back was to blame.

## ARQ: what happens next

Finding an error is only half of the job. With **automatic repeat request** the receiver answers each packet.

!flow Send packet ; Check it ; Say OK ; Next packet

If the check fails, it asks for the packet again. If no answer comes within a set time (*timeout*), the sender repeats the packet by itself. So a lost packet is noticed as well.

| Method | Extra data | Who notices? |
| parity | 1 bit for each byte | receiver |
| checksum | 1 number for each block | receiver |
| echo check | everything again | sender |

ARQ is not a rival of these methods. It is the reaction to them.

## Check digits: when people make the mistake

Machines flip bits, but people swap digits and hit the wrong key. A **check digit** at the end of a code catches this. In the syllabus it belongs to *validation* (Module 2).

Take a barcode with 13 digits. The first 12 are the code, the last one checks. Multiply the digits by 1, 3, 1, 3 and so on, and add. The check digit fills the sum up to the next ten.

::: 888123456789 and the missing last digit
? Barcodes that begin with 888 were given out in Singapore.
times 1: 8 + 8 + 2 + 4 + 6 + 8 = 36
other places: 8 + 1 + 3 + 5 + 7 + 9 = 33
33 × 3 = 99
36 + 99 = 135
the next ten is 140
= 140 − 135 = 5
:::

Test it with a packet of biscuits from the kitchen. One wrong digit is always found, and most swaps of neighbours too.

## Say precisely what you mean

- "Parity corrects errors." No. It *detects* some of them. <!--wrong-->
- A checksum is sent **with** the data, not instead of it.
- *Error detection* happens while data travel. *Validation* happens while somebody types.
