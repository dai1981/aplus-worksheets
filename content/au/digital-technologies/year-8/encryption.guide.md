## Goldfields, 1854

A miner wants to write to his brother that he's found gold. The letter passes through many hands. He could **hide** it. Or he could write it so that anyone may see it, but only his brother can read it. That's **encryption**.

- **plain text:** GOLD AT CREEK
- **key:** shift by 3
- **cipher text:** JROG DW FUHHN

::: Read the brother's answer
? VHQG KHOS, key 3
Go **back** 3: V→S, H→E, Q→N, G→D
= SEND HELP
:::

::: What becomes of Y with key 3?
? X, Y, Z and then start again
= B
:::

## In Python

```py
def shift(text, key):
    out = ""
    for ch in text:
        if ch.isalpha():
            n = (ord(ch) - 65 + key) % 26
            out += chr(n + 65)
        else:
            out += ch
    return out

secret = shift("GOLD AT CREEK", 3)
print(secret)
print(shift(secret, -3))
---
JROG DW FUHHN
GOLD AT CREEK
```

*% 26* is the "start again" after Z.

## Cracked before breakfast

There are only 25 useful keys. Try them all: finished. A table where every letter is swapped for **any** other has 26! possibilities, a number with 27 digits. Safe? No! In English **E** is the most frequent letter, *THE* the most frequent word, and a single letter is A or I.

::: What gives it away?
? *JROG DW FUHHN*: what do you notice?
= Two the same, HH, near the end. In English EE is likely. H → E: that's 3. Key found
:::

So it isn't enough to have many keys. The **pattern** has to disappear as well. Modern ciphers like AES do that: change one letter, and the whole block looks different.

## The problem with the key

How does the brother find out the 3? If you write it in the letter, everybody knows it.

**The solution, with padlocks:** the brother sends you his **open padlock** (public key). Anybody may have it. You put the letter into a box and snap it shut. Now not even you can open it any more. Only he has the little **key** for it (private key).

::: Who's allowed to know what?
? a) the public key b) the private key
= a) the whole world b) only the brother, really nobody else
:::

That's how your browser and a shop agree on a secret when you've never met: that's what the **S** in *https* does.

## What it does and what it doesn't

::: True or false?
? a) *If data's encrypted, it can't be stolen.* b) *A page with https is honest.* c) *If I forget the key, the maker will help me.*
= a) false: it can, but it can't be **read** b) false: only the **way** there is protected. A cheat can have https, too c) with good encryption false: nobody can
:::

End-to-end encryption means: only the two ends can read it, not even the company in the middle. That protects journalists, doctors, you, and criminals as well. In Australia there's been an argument about it for years: should the police be able to get in? A back door doesn't know who's coming through it.

## Your cipher

Invent a method that's better than Caesar: two keys taking turns, every second word backwards, numbers from a book you both own. Encrypt a sentence with at least 40 letters. Then give **the method, but not the key** to another group. They have ten minutes. Hold out? Then it's good. (Whoever says "But you know my method!" should know: a good cipher has to survive exactly that.)
