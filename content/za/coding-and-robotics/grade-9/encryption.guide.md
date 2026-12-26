## The note under the desk

*“Meet at the tree after school.”* The note passes through four hands. Everyone reads it. Now you write: *Phhw dw wkh wuhh.* Four people look at it and shrug. Only your friend knows: go **three back**.

That is encryption: **plain text** plus **key** gives **cipher text**.

::: Encrypt
? ROBOT with a shift of 3
R → U, O → R, B → E, O → R, T → W
= URERW
:::

Write the letters one under the other and not side by side. When one hurries two of them easily change places, and then even your friend cannot read it.

## Round the corner

After Z comes A again. With a shift of 5, X becomes C: Y, Z, A, B, C. In programming one takes the remainder:

```py
def shift(letter, key):
    place = ord(letter) - 65
    return chr((place + key) % 26 + 65)

print(shift("X", 5))
print(shift("C", -5))
---
C
X
```

`ord` turns a letter into its number (A is 65), `chr` turns it back. And with a *negative* key you decrypt. One function for both directions.

## A whole word

```py
def shift(letter, key):
    return chr((ord(letter) - 65 + key) % 26 + 65)

secret = ""
for letter in "ROBOT":
    secret = secret + shift(letter, 3)
print(secret)
---
URERW
```

## Break it by machine

You do not know the key? There are only 25. Let the computer print them all and look which line makes sense.

```py
def shift(letter, key):
    return chr((ord(letter) - 65 + key) % 26 + 65)

for key in range(1, 5):
    print(key, "".join(shift(c, -key) for c in "TWHBWJ"))
---
1 SVGAVI
2 RUFZUH
3 QTEYTG
4 PSDXSF
```

::: How many lines at most?
= 25, for with a shift of 26 you are back at the beginning
:::

What does the word mean? Go on with the program until you find it. (It does not take long.)

## Why real encryption holds

Caesar has 25 keys. The encryption in your browser has so many that a number with 38 digits is needed to write them down. So a thief does not try the keys. He tries **you**: *“Just read me the code.”*

::: Which attack?
? A message is encrypted perfectly. The criminal still reads it, because he looked over your shoulder.
= No calculation at all, but watching. Encryption does not protect against that.
:::

## Encrypt your robot’s orders

If a drone receives “land!” by radio *without* encryption, any other transmitter can send “land!” too. With a shared key the drone checks: does this message come from the person with the right key? So encryption is not only for secrets but also for **genuineness**.

::: Think
? Why does an old recording of “gate open” work with some cheap remote controls?
The signal is always the same.
= Because it does not change. Better ones send a different code each time.
:::

## Not everything that is strange is encrypted

- Morse code, binary, a QR code: that is **encoding**. Everybody can look up the table. There is no key.
- A ZIP file is **compressed**, not locked, unless it has a password.

::: Encrypted or only encoded?
? 01001000 01001001
= only encoded: ASCII for HI
:::

## The cipher café

Set up four tables in the classroom, each with a message in a different cipher: Caesar with an unknown key, letters written backwards, a pattern of a grid (write in rows, read in columns), and one of your own invention. Teams go round, five minutes per table. They note not only the solution but also **how** they found it: guessing, frequent letters, short words. In the end vote for the best invention: difficult to break, easy to use. You will see how hard it is to get both at once.
