## Hidden is not the same as encrypted

A letter in invisible ink is *hidden*. Whoever finds it can read it. An **encrypted** letter may lie open on the table: without the key it is nonsense.

!flow plaintext: MEET AT 5 ; encrypt with the key ; ciphertext: PHHW DW 5 ; decrypt with the key | On the way everybody can see it, and nobody understands it.

- **Plaintext:** what you want to say
- **Ciphertext:** what goes through the net
- **Algorithm:** how it is done (everybody may know it)
- **Key:** the secret (only the two may know it)

*That surprises many people:* good encryption does not depend on a secret method. The lock on your door is sold in every hardware store. Only your key is secret.

## The Caesar cipher, forward and back

Write the alphabet with numbers. A = 0, B = 1 … Z = 25.<!--wrong-->

- *Encrypt:* + key
- *Decrypt:* − key
- Over 25? Minus 26. Under 0? Plus 26.

::: Around the corner
? Encrypt XYLO with key 5.
X 23 + 5 = 28 − 26 = 2 → C<!--wrong-->
Y 24 + 5 = 29 − 26 = 3 → D<!--wrong-->
L 11 + 5 = 16 → Q
O 14 + 5 = 19 → T
= CDQT
:::

```py
def caesar(text, key):
    out = ""
    for ch in text:
        if ch.isalpha():
            n = (ord(ch) - 65 + key) % 26
            out = out + chr(n + 65)
        else:
            out = out + ch
    return out

print(caesar("MEET AT 5", 3))
print(caesar("PHHW DW 5", -3))
---
PHHW DW 5
MEET AT 5
```

`% 26` does the jump from Z to A for us. And the same function decrypts, too: with the *negative* key.

::: Find the key
? H became O. What is the key? And what does P decrypt to?
H 7, O 14: 14 − 7 = 7. P 15 − 7 = 8
= key 7; P → I
:::

## Three ways to break it

1. **Try all keys.** There are only 25. (Key 26 changes nothing.) A computer needs less than a thousandth of a second.
2. **Count the letters.** In English E is the most common letter. If V is the most common one in the ciphertext, the key is probably 21 − 4 = 17.
3. **Guess a word.** Single letters are mostly A or I. Three letters are often THE.

::: Break it
? L ORYH FDWV
The single L could be I or A. If I (8) → L (11), the key is 3.
ORYH → LOVE, FDWV → CATS
= I LOVE CATS
:::

**Better: a different key for each letter.** With the key word DOG the first letter is moved by 3, the second by 14, the third by 6, and then again from the front. Now E does not always become the same letter, and counting no longer helps so easily. This *Vigenère cipher* was unbroken for about 300 years.

**Modern: AES.** It has at least 2^128 keys: a number with 39 digits. If a billion computers each tried a billion keys per second, they would need many times the age of the universe.

## The problem with the key

You and your friend in Japan want to write secretly. Both need the same key. How do you send it to him, when everybody is listening?

- **Symmetric:** one key for both directions. Fast, but how do you hand it over?
- **Asymmetric:** two keys that belong together. The *public* key may be known to everybody: it can only **lock**. The *private* key stays at home: only it can **unlock**.

*Picture it:* you send your friend an open padlock. He puts his letter in a box and snaps the lock shut. Now even he cannot open it. Only you have the key, and it has never traveled!

::: Who uses which key?
? Mia wants to send Leo a secret message with asymmetric encryption.
It should be something that only Leo can open.
= Mia locks with **Leo's public** key. Leo unlocks with **his private** key.
:::

## What happens behind the little lock?

With HTTPS your browser does both: it uses the slow asymmetric way only to agree on a fresh key. After that everything goes with the fast symmetric way.

**What HTTPS protects:** nobody on the way (in the café Wi-Fi, for example) can read or change what you send.

**What it does not protect:** you from the *other side*. A swindler can also have a page with a lock. The lock says, "Nobody is listening." It does not say, "This shop is honest."

## Passwords are not encrypted

A good website does not know your password! It saves only a **hash**: a kind of fingerprint, which cannot be turned back. When you log in, it makes the fingerprint again and compares. *So:* if a site can send you your old password by email, it has done something wrong.

::: Encrypt or hash?
? (a) chat messages (b) passwords on a server (c) a backup on a stick
What must be readable again?
= (a) encrypt (b) hash (c) encrypt
:::

**A secret for two:** make a cipher wheel from two paper disks with the alphabet on each of them. Agree on a key word with a friend, and write to each other for a week. Can a third person break it, if you always begin with "HELLO"? *(Yes, this is just what helped to break the German Enigma machine: words that came every day.)*
