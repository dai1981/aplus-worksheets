## Data contains air

"I'll cm tmrrw at fv" – you could read this. Many letters of a text are not really needed. The same is true for pictures: in a blue sky, one pixel looks nearly like the next. Compression looks for such **redundancy** and throws the air out.

*What for?* Less storage, faster sending, lower costs. A streaming service that makes its videos 10% smaller saves millions.

## Method 1: run-length encoding

::: Pack
? RRRGRRRRGGGG and 01111000000111
Count each run.
= 3R 1G 4R 4G and 10 41 60 31 (that is: one 0, four 1s, six 0s, three 1s)
:::

Did it pay off?

::: In bits
? A row of 16 pixels with 1 bit each: 0000000000111111. For each run we store 4 bits for the length and 1 bit for the color. How many bits do we save?
Before: 16. Afterward: two runs, 2 × 5 = 10.
= 6 bits. With the row 0101010101010101 there would be 16 runs: 80 bits instead of 16!
:::

```py
def rle(s):
    out, n = "", 1
    for i in range(1, len(s) + 1):
        if i < len(s) and s[i] == s[i - 1]:
            n += 1
        else:
            out += str(n) + s[i - 1]
            n = 1
    return out

print(rle("RRRGRRRRGGGG"))
print(rle("ABC"))
---
3R1G4R4G
1A1B1C
```

## Method 2: short codes for what comes often

In Morse code E is a single dot, and Q is dash-dash-dot-dash. Clever: E is common, Q is rare. **Huffman coding** does the same with bits.

Take the word *BANANA*: A three times, N twice, B once.

!tree 6(A_×3,3(N_×2,B_×1)) | Left is 0, right is 1. A = 0, N = 10, B = 11.

::: Count the bits
? ASCII needs 8 bits per letter. And Huffman?
ASCII: 6 × 8 = 48
Huffman: A 3 × 1, N 2 × 2, B 1 × 2, together 3 + 4 + 2
= 9 instead of 48. (But the table of codes has to be sent along.)
:::

::: Decode
? 1 1 0 1 0 0 1 0 0 – read it with the tree.
11 → B, 0 → A, 10 → N, 0 → A, 10 → N, 0 → A
= BANANA. No spaces are needed, because no code is the beginning of another one.
:::

## Method 3: "see above"

"*the cat sat on the mat, the cat …*" Instead of writing a piece a second time, you write: *go back 24 characters and copy 7.* This is how ZIP and PNG work, together with Huffman.

## Lossy: what you will not miss

- **JPEG:** our eyes see differences in *brightness* well, and in *color* badly. So color is stored more coarsely. Fine details are rounded.
- **MP3:** a quiet tone right beside a loud one cannot be heard. Out with it.
- **Video:** the wall behind the speaker does not change. So only the *difference* from the last picture is stored.

| | Lossless | Lossy |
| back to the original? | exactly | never again |
| how small? | about half | a tenth or less |
| examples | ZIP, PNG, FLAC | JPEG, MP3, H.264 |
| for | programs, text, X-rays | photos, music, films |

::: Choose and give a reason
? (a) the source code of a game (b) vacation photos for the family chat (c) an X-ray for the doctor (d) a logo with three colors
= (a) lossless, one wrong character and it does not run. (b) lossy, small and quick. (c) lossless, a lost detail could be the fracture. (d) PNG: large even areas; a JPEG would put gray crumbs around the edges.
:::

## Compression ratio

::: Three ways to say it
? A file of 60 MB becomes 15 MB.
60 ÷ 15 = 4, so the ratio is 4 : 1
15 is {1/4} of 60: it now has 25% of its size
100% − 25% = 75% is saved
= Read exactly whether the question asks for "of" or "saved"!
:::

::: Is it worth it?
? Sending 60 MB takes 48 seconds. Packing takes 5, unpacking 2 seconds. And with the 15 MB file?
48 ÷ 4 = 12 s to send, 12 + 5 + 2 = 19
= 19 instead of 48 seconds
:::

## Why can I not zip a ZIP?

Once the air is out, nothing more can be pressed out. A photo.jpg in a ZIP hardly gets any smaller. And there can be *no* program that makes **every** file smaller:

- There are 8 different files with 3 bits. But there are only 7 shorter ones (4 with two bits, 2 with one, 1 empty).
- So at least two of them would have to become the *same* file, and then you could not unpack them any more.

Whoever sells you a program that shrinks everything by half again and again is a cheat.

**Try it out:** make a text file with 10,000 times the letter A, and one with 10,000 letters typed at random. Zip both and compare. Then zip one of your own photos. Can you explain all three results?
