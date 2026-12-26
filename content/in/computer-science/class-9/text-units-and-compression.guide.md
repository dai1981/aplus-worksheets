## The computer has never seen a letter

Press the key with the A on it. No letter goes into the computer. A number does: 65. Somewhere it was agreed that 65 shall be drawn as A on the screen. Such an agreement is a **character code**.

| Characters | Codes in ASCII |
| 0 to 9 | 48 to 57 |
| A to Z | 65 to 90 |
| a to z | 97 to 122 |
| space | 32 |

You need to remember only two of them, A = 65 and a = 97. The rest is counting.

::: Count from the letter you know
? In ASCII the code of “a” is 97. What is the code of “k”?
a is 0 steps away, b is 1, c is 2; k is the eleventh letter, so it is 10 steps away.
97 + 10 = 107.
= 107
:::

The usual slip is to add 11, because k is number eleven. But a itself is number one and gets nothing added.

Capital and small letters are always 32 apart: 65 and 97, 66 and 98. Notice also that the digit “7” has the code 55. The sign 7 and the number 7 are two different things in a computer.

```py
print(ord("A"), ord("a"), ord("7"))
print(chr(75))
print(ord("क"))
---
65 97 55
K
2325
```

## 128 places were not enough

ASCII has 7 bits and therefore 2⁷ = 128 codes. That suffices for English. For नमस्ते, வணக்கம் or ਸਤ ਸ੍ਰੀ ਅਕਾਲ there was no room. India made a code of its own, **ISCII**, for its scripts. Today the whole world uses **Unicode**, which has a number for each character of nearly all scripts, including emojis. That is why you can write Tamil, Bengali and English in one message, and it arrives readable in Berlin.

## Bits, bytes and the ladder above

A **bit** is one 0 or 1. Eight bits are a **byte**. Then it goes up in steps.

!flow 8 bits: 1 byte ; 1024 bytes: 1 KB ; 1024 KB: 1 MB ; 1024 MB: 1 GB | In CBSE computer science the step is 1024, for 2¹⁰ = 1024. Sellers of disks count with 1000.

To go from bytes to bits, multiply by 8. To go from bits to bytes, divide by 8. Ask yourself first whether the number should become larger or smaller; bits are smaller things, so there are more of them.

::: How large is a message?
? How many bytes does a message of 54 characters need in a 16-bit encoding?
Each character takes 16 bits, and 16 ÷ 8 = 2 bytes.
54 × 2 = 108.
= 108 bytes, that is 864 bits
:::

Count spaces and full stops too. “I am.” has five characters: I, space, a, m, full stop.

## Squeezing without losing: run-length encoding

A tailor who plans a border does not write “red red red red gold gold red”. She writes 4 red, 2 gold, 1 red. **Run-length encoding** does precisely this with data.

| Row of a border | Encoded | Characters |
| RRRRRRGG | 6R 2G | 8 become 4 |
| RRRRRRRR | 8R | 8 become 2 |
| RGRGRGRG | 1R 1G 1R 1G 1R 1G 1R 1G | 8 become 16 |

The third row has grown. The method helps only where the same thing repeats often. It suits flags, logos and drawings, but hardly suits a photograph of a market.

For zeros and ones the pairs are written “how many, which”: 000111 is 30 31. Read it as “three 0, three 1”, not as thirty and thirty-one.

::: Decode it
? Which row does 5R 1G 2R stand for?
Five times R, once G, twice R.
Check: 5 + 1 + 2 = 8 squares.
= RRRRRGRR
:::

## Two kinds of small

- **Lossless**: everything comes back exactly. Needed for texts, programs, bank data and medical records. ZIP and PNG work in this way.
- **Lossy**: details are thrown away that eyes and ears hardly notice. JPEG, MP3 and the videos on your phone do this. What is gone is gone.

If you send a photo again and again through a messenger, it is compressed each time and becomes a little poorer. Send it as a file if quality matters.

Which kind suits a text? If one figure of an account number were lost because “nobody notices”, somebody would notice.

## What to carry into the examination

| Mistake | Better |
| “A MB has 8 KB” | 8 is only for bits in a byte |
| dividing by 7 in every ASCII question | read whether it says 7-bit or 8-bit |
| forgetting spaces | count every key that was pressed |

The Class IX paper asks for memory and storage; character codes come back in Class XI as “encoding schemes”, with ISCII and UTF-8.

## Write your name in numbers

Write your name in capital letters as ASCII codes. Then give the numbers to a friend, who must read the name without a table, only with A = 65. Afterwards look up the Unicode numbers of your name in your own script. How many bits would the largest of them need?
