## Only four things can happen in a column

Adding in binary needs no tables. In any column you count the ones, the carry included, and there are just four results.

| Ones in the column | Write | Carry |
| none | 0 | 0 |
| one | 1 | 0 |
| two | 0 | 1 |
| three | 1 | 1 |

Learn the last line best. It is the one people forget, because it needs a carry *and* two ones.

!cells noidx carry: 0 1~ 1~ 1~ 1~ 0 0 0 / 60: 0 0 1 1 1 1 0 0 / 44: 0 0 1 0 1 1 0 0 / sum: 0 1* 1* 0* 1* 0* 0* 0* | 60 + 44 = 104. In the column for 8 there are three ones: write 1, carry 1.

Check yourself in decimal every time. 01101000 is 64 + 32 + 8 = 104. It takes five seconds and it catches nearly every slip.

## When eight boxes are not enough

The biggest number in 8 bits is 255. If a sum is larger, a ninth bit falls out on the left. That is **overflow**.

::: Does it fit?
? Add 11001000 and 01100100.
200 + 100 = 300, and 300 is more than 255
in nine bits the answer is 1 0010 1100
if only eight bits are kept, 0010 1100 is left, and that is 44
= Overflow: the computer would say 44.
:::

The missing amount is always 256, the value of the lost ninth bit: 300 − 256 = 44.

You can *see* this fault. In a photo each colour is one byte, from 0 (dark) to 255 (bright). A careless program that adds 100 to every pixel turns a pale sky at 200 into a dark 44. Good programs test first and stop at 255.

```py
def brighter(value, extra):
  total = value + extra
  if total > 255:
    total = 255
  return total

print(brighter(200, 100), brighter(30, 100))
print((200 + 100) % 256)
---
255 130
44
```

Python itself does not overflow, since its whole numbers may grow as long as they like. The last line imitates a byte.

## Moving instead of multiplying

What do you do to multiply by ten in decimal? You move everything one place to the left. In binary the same step multiplies by **two**.

!cells noidx 13: 0 0 0 0 1* 1* 0* 1* / left_1: 0 0 0 1* 1* 0* 1* 0 / left_2: 0 0 1* 1* 0* 1* 0 0 | 13 becomes 26 and then 52. The empty places on the right are filled with 0.

| Shift | Effect |
| left by 1, 2, 3 | × 2, × 4, × 8 |
| right by 1, 2, 3 | ÷ 2, ÷ 4, ÷ 8, rounded down |

Three places means 2 × 2 × 2, that is × 8. It does **not** mean × 6.

## The bit that drops off

Shift 13 (00001101) one place to the right. The last 1 falls away and 00000110 is left, which is 6. The half is lost for good. If you now shift left again you get 12, not 13. So a right shift followed by a left shift does not always bring you home.

The same happens on the other side. Shift 200 (11001000) one place left: a 1 falls out of the byte and 10010000 remains. That is 144 and not 400.

In Python the signs are `<<` and `>>`.

```py
print(13 << 2, 13 >> 1, 100 >> 3)
---
52 6 12
```

Why does anyone care? For a processor a shift is among the cheapest jobs there are. Games, sound and pictures double and halve millions of numbers a second.

## Two puzzles

1. Multiply by 10 with nothing but shifts and one addition. (Hint: 10 = 8 + 2. So shift the number by 3, shift it again from the start by 1, and add.)
2. How can you tell from the last bit alone whether a number is odd?

## Check yourself

1. Add 00011011 and 00010110.
2. Shift 00100110 one place to the right. Give the result in decimal.
3. 170 + 90: is there an overflow in 8 bits, and what would be left?

*Answers: 1. 00110001, that is 27 + 22 = 49. 2. 19. 3. Yes. The total is 260, and 4 would be left.*
