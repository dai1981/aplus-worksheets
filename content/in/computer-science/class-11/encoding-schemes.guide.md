## A telegram in two scripts

In the days of the telegraph, news from Lucknow to Kolkata had to be turned into dots and dashes. Sender and receiver had the same table. If the receiver used another one, the message was rubbish. Computers have kept the principle: a character is a number, and the table that both sides use is the **encoding scheme**. Whenever you see `à¤¨` on a page instead of न, somebody has read with the wrong table.

## ASCII: the oldest of the three

American Standard Code for Information Interchange: 7 bits, 2⁷ = 128 characters, numbers 0 to 127. The first 32 are commands such as “new line”. Three anchors are enough to find the rest.

| Anchor | Decimal | Binary |
| '0' | 48 | 0110000 |
| 'A’ | 65 | 1000001 |
| 'a’ | 97 | 1100001 |

::: Without a table
? What is the ASCII code of 'R', and which small letter has the code 114?
R is the 18th letter, 17 steps after A: 65 + 17 = 82.
114 − 97 = 17 steps after a.
= 82, and it is r
:::

Capital and small letter differ by 32, which is a single bit. In binary R is 1010010 and r is 1110010.

Beware of the digit: `ord('5')` is 53 and not 5. If a program wants to turn the sign into the number, it can subtract 48.

```py
print(ord('5') - 48)
print(chr(ord('R') + 32))
print([ord(c) for c in 'Go!'])
---
5
r
[71, 111, 33]
```

## ISCII: made in India

The Indian Script Code for Information Interchange was adopted by the Bureau of Indian Standards in 1991. It has 8 bits. The lower 128 places are ASCII, unchanged. The upper half holds the letters of the Indian scripts.

The idea behind it is beautiful. Devanagari, Bengali, Tamil, Telugu, Kannada, Malayalam and others descend from the same old script and have nearly the same order of sounds: ka, kha, ga … So ISCII gave the *sound* a number, not the shape. The same number appears as क, as ক or as க, according to the script that is chosen. A text can thus be shown in another script without being typed again.

The price: whoever has not been told which script is meant sees the wrong one. And two scripts in one line needed a special sign for switching.

## Unicode: one number for each character, for ever

Unicode gives every character of nearly every script a **code point**. One writes it as U+ and a hexadecimal number: A is U+0041, क is U+0915, க is U+0B95, ₹ is U+20B9. The rupee sign was designed in 2010 and got its place the same year.

Code point and bytes are not the same. The code point is the number. How it is stored as bytes is a second agreement, and here the syllabus names two.

| | UTF-8 | UTF-32 |
| Bytes for a character | 1 to 4 | always 4 |
| 'A’ | 1 | 4 |
| 'क' | 3 | 4 |
| an emoji | 4 | 4 |
| Good for | files, web pages | quick access to the nth character |

::: The size of a word
? How many bytes does the word “Ajay” need in UTF-8 and in UTF-32? And अजय?
Four English letters: 4 × 1 and 4 × 4.
Three Devanagari letters: 3 × 3 and 3 × 4.
= Ajay: 4 and 16 bytes; अजय: 9 and 12 bytes
:::

You can check it in the lab.

```py
for w in ["Ajay", "अजय"]:
    a = len(w.encode("utf-8"))
    b = len(w.encode("utf-32-le"))
    print(len(w), a, b)
---
4 4 16
3 9 12
```

Because the first 128 numbers are the same as in ASCII, every old ASCII file is a correct UTF-8 file. This is the chief reason why UTF-8 has won on the web.

## Which scheme for which job?

::: Choose
? A school in Imphal wants to print certificates with names in English and Meitei Mayek. ASCII, ISCII or Unicode?
ASCII has only English.
ISCII covers the larger Indian scripts, but Meitei Mayek is not among them.
= Unicode, which has had this script since 2009
:::

## Calculating with text sizes

The board likes small sums. In plain ASCII with 7 bits a text of 36 characters has 36 × 7 = 252 bits. Stored in whole bytes it takes 36 bytes. Read the question to the end: “7-bit ASCII” multiplies by 7, “how many bytes” divides by 8. Spaces, full stops and line ends count.

## Wrong and right

- “Unicode uses 16 bits.” It is a list of numbers; UTF-8, UTF-16 and UTF-32 are the ways of storing them.
- “UTF-8 can only show 256 characters.” The 8 means units of 8 bits, up to four of them.
- “ASCII stores A as the letter A.” It stores 1000001. The font does the drawing.
- “Unicode replaced binary.” The code points are stored in binary like everything else.

## Your family in code points

Collect the first names of your family in the scripts in which they are really written. Let Python show for each letter its code point with `hex(ord(c))`. Then sort the numbers. Letters of one script lie together like the houses of a village. In which range does yours live? If your family writes in two scripts, look at the same sound in both and at the last two digits. You will discover the old order that ISCII made use of.
