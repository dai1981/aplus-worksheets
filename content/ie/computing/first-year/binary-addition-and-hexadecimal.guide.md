## Counting on two fingers

We count in tens because we have ten fingers. A computer has only two states, on and off, so it runs out of digits after 1. Then it does what you do after 9: it writes 0 and carries.

| Decimal | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| Binary | 1 | 10 | 11 | 100 | 101 | 110 | 111 | 1000 |

Look at 7 and 8. 111 is full, exactly like 999 is full, and one more makes a new column.

## Adding: four small sums are all you need

| Column | You write | You carry |
| 0 + 0 | 0 | 0 |
| 0 + 1 | 1 | 0 |
| 1 + 1 | 0 | 1 |
| 1 + 1 + 1 | 1 | 1 |

Start on the right, as in primary school.

!cells noidx carry: 1~ 1~ 0 0 0 / 13: 0 1 1 0 1 / 14: 0 1 1 1 0 / sum: 1* 1* 0* 1* 1* | 01101 + 01110 = 11011, which is 13 + 14 = 27.

**Always check in decimal.** It takes ten seconds: 16 + 8 + 2 + 1 = 27, and 13 + 14 is 27 too.

## When the box is too small

A byte has 8 bits and ends at 255. If the result needs a ninth bit, there is no room for it. That is **overflow**.

::: 200 + 100 in one byte
? What does the computer keep?
200 is 11001000 and 100 is 01100100
the full answer is 1 00101100, which has nine bits
the leading 1 is lost
= 00101100, which is 44. And 300 − 256 = 44.
:::

An old car does the same when the counter on the dashboard goes from 999999 to 000000. The car is not new again. The box was too small.

## Hexadecimal: shorthand for people

Long rows of 0 and 1 are hard to read aloud. So we cut them into groups of four bits and give each group one sign. Four bits make 16 patterns, but we only have ten digits, so letters help out.

| Binary | 1001 | 1010 | 1011 | 1100 | 1101 | 1110 | 1111 |
| Decimal | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| Hex | 9 | A | B | C | D | E | F |

The computer never uses hex. It is there for us, just as you say “double seven” when you read out a phone number.

**Binary to hex:** cut from the right into fours. 01101101 → 0110 | 1101 → **6D**.

**Hex to decimal:** the left digit counts sixteens. 6D = 6 × 16 + 13 = 109.

**Decimal to hex:** divide by 16. 16 goes into 200 twelve times, remainder 8. 12 is C, so 200 = **C8**.

## You have seen hex before

Colours on web pages are three hex pairs for red, green and blue. The green of the flag is often written as `#169B62`: little red (16), a lot of green (9B), some blue (62). In decimal that is 22, 155 and 98. The address of your Wi-Fi card is written in hex as well.

Python can check your homework, as long as you do it on paper first:

```py
print(bin(27))
print(hex(200))
print(int("6D", 16))
print(int("11011", 2))
---
0b11011
0xc8
109
27
```

The `0b` and `0x` at the front are not part of the number. They only say which kind it is.

## Typical slips

- Reading hex 10 as ten. It is one sixteen and no ones: 16.
- Writing 1 + 1 = 2 in a binary column. There is no digit 2.
- Forgetting the zero in front when you cut into fours: 10110 is 0001 0110, so 16 in hex.
- Taking 14 as two hex digits. Fourteen is a single digit, E.

In the Coding short course this belongs to Strand 2, where you find out how a computer keeps everything, words and pictures included, as 0 and 1.

## Check yourself

1. 0101 + 0111 = ? Check in decimal.
2. Write 1110 0011 in hex.
3. What is 3F in decimal?

*Answers: 1. 1100, because 5 + 7 = 12. 2. E3. 3. 3 × 16 + 15 = 63.*
