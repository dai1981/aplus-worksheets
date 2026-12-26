## Every letter has a house number

Computers do not know letters. So people agreed on a list: A lives at 65, B at 66 and so on up to Z at 90. The small ones begin at 97. A space also has a number: 32. The list is called **ASCII**.

::: Count on
? A = 65. What is K?
A B C D E F G H I J K: ten steps
= 75
:::

::: Small letters
? a = 97. What is e?
= 101
:::

Between a capital and its small letter there are always 32. That is one single bit!

```py
print(ord("K"), ord("k"))
print(chr(74) + chr(79) + chr(90) + chr(73))
---
75 107
JOZI
```

## Eleven written official languages, one list?

ASCII comes from the USA and has only 128 places. No room for the *š* in Sepedi, the *ṱ* in Tshivenḓa, the *ê* in Afrikaans. For the clicks in isiXhosa and isiZulu, on the other hand, the ordinary letters c, q and x were chosen. **Unicode** has solved the problem: far more than a hundred thousand signs, all the scripts of the world, and the smileys too.

::: ASCII or Unicode?
? (a) “Qongqothwane” (b) “Môre, hoe gaan dit?”
= (a) ASCII is enough (b) needs Unicode, because of the ô
:::

## How big is a text?

In 8-bit code each sign needs one byte. Count *all* the signs, spaces and full stops too.

::: Work it out
? “HELLO ROBOT”: how many bits?
5 + 1 + 5 = 11 signs; 11 × 8
= 88 bits
:::

| Up the ladder ÷ 1 000 | |
| 8 bits | 1 byte |
| 1 000 bytes | 1 KB |
| 1 000 KB | 1 MB |
| 1 000 MB | 1 GB |
| 1 000 GB | 1 TB |

Only the first step is × 8. All the others × 1 000.

::: Two steps
? 2 KB: how many bits?
2 000 bytes; 2 000 × 8
= 16 000 bits
:::

## Make it smaller

A robot on Mars or a buoy in the Atlantic sends slowly and pays for each bit with battery. So it pays to **compress**.

**Lossless**: everything can be got back again. **Lossy**: something is left out that hardly anyone misses. A photo of the sunset may be lossy. A program may not: one bit too few and it crashes.

**Run-length encoding** counts equal neighbours:

::: Pack
? WWWWBBWWW
4 white, 2 black, 3 white
= 4W 2B 3W
:::

::: And this one?
? WBWBWB
= 1W 1B 1W 1B 1W 1B: longer than before! Without repetition it does not help.
:::

```py
def pack(text):
    out, count = "", 1
    for i in range(1, len(text) + 1):
        if i < len(text) and text[i] == text[i - 1]:
            count = count + 1
        else:
            out = out + str(count) + text[i - 1]
            count = 1
    return out

print(pack("WWWWBBWWW"))
---
4W2B3W
```

## Look at the numbers with 0 and 1

In the questions *000100* becomes *30 11 20*. Read it as “three zeros, one one, two zeros”. First the count, then the sign. This is easily mixed up when the signs are digits themselves.

::: Unpack
? 40 21
= 000011
:::

## How long does the sending take?

A sensor writes 200 signs per minute. By radio 100 bits per second get through.

200 × 8 = 1 600 bits per minute; 1 600 ÷ 100 = 16 seconds. It works. But if it wants to send a photo of 1 MB it needs 80 000 seconds: nearly a whole day. So it sends the *result* (“3 elephants”) and not the picture. **Thinking on the spot** is the best compression.

## A telegram from the Drakensberg

You are on a hike, the signal is thin, each sign costs R1. Write a message with everything important: who, where, what has happened, what you need. First in 200 signs, then in 100, then in 50. Which information did you give up first? Is that lossy or lossless? Read out the shortest version to someone who does not know the first one. Could they send help to the right place? If not, one sign too many was saved.
