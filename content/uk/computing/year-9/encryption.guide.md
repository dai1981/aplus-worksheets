## A letter that anyone may see

You send a postcard. The postman can read it. You can’t prevent that, but you can write it so that he understands nothing. That is encryption. It hides not the *message*, but its *meaning*.

## Caesar and his wheel

!draw 440 150 ; r 20 20 400 40 L+K 4 ; r 20 80 400 40 Y+K 4 ; t 60 46 "A" 18 ; t 105 46 "B" 18 ; t 150 46 "C" 18 ; t 195 46 "D" 18 ; t 240 46 "E" 18 ; t 285 46 "F" 18 ; t 330 46 "G" 18 ; t 380 46 "…" 18 ; t 60 106 "E" 18 ; t 105 106 "F" 18 ; t 150 106 "G" 18 ; t 195 106 "H" 18 ; t 240 106 "I" 18 ; t 285 106 "J" 18 ; t 330 106 "K" 18 ; t 380 106 "…" 18 ; > 60,62 60,78 R ; > 195,62 195,78 R ; > 330,62 330,78 R ; t 220 142 "key 4" 14 | Top: plain text. Bottom: cipher text.

::: Encrypt YORK with key 4
Y → C (Y, Z, A, B, C: after Z it starts again), O → S, R → V, K → O
= CSVO
:::

::: Decrypt with key 4
? LYPP
Go back: L → H, Y → U, P → L, P → L
= HULL
:::

In Python the "after Z it starts again" is a **% 26**:

```py
def caesar(text, key):
    result = ""
    for ch in text:
        if ch.isalpha():
            place = (ord(ch) - 65 + key) % 26
            result = result + chr(place + 65)
        else:
            result = result + ch
    return result

print(caesar("MEET AT NOON", 4))
print(caesar("QIIX EX RSSR", -4))
---
QIIX EX RSSR
MEET AT NOON
```

::: How safe is it?
? How many keys are there?
= 25 that change anything. A computer tries them out before you have blinked. This is **brute force**
:::

## Listening to the letters

Let’s take a jumbled alphabet in place of a shift. Now there are 403,291,461,126,605,635,584,000,000 keys (26 × 25 × 24 × … × 1). Nobody can try all of those. And yet it is weak!

For the language gives you away. In English **E** is by far the most frequent, then T, A, O. A single letter is A or I. Three letters that keep on coming are often THE.

::: Be the codebreaker
? `XLI GEX MR XLI LEX`
XLI twice: THE. So X = T, L = H, I = E. That is a shift of 4.
= THE CAT IN THE HAT
:::

Mary, Queen of Scots found that out to her cost. Her secret letters, hidden in beer barrels, were deciphered in 1586 by Thomas Phelippes, by counting signs. She was beheaded the year after.

## One key or two?

**Symmetric**: the same key locks and unlocks. Quick, but how do you get the key to your friend without its being stolen on the way?

**Asymmetric**: there are two that belong together.

- The **public key** is like an open padlock which you hand out to everyone. Anyone can snap it shut.
- The **private key** opens it, and never leaves your house.

::: Who uses which?
? Asha wants to write something secret to Ben.
= She locks it with **Ben’s public** key. Only Ben’s private key can open it. Not even Asha herself could!
:::

At GCHQ in Cheltenham **James Ellis**, **Clifford Cocks** and **Malcolm Williamson** discovered this in the early 1970s. They were not allowed to tell anyone. A few years later American researchers found the same, and became famous. The truth came out in 1997.

::: HTTPS uses both. Why?
= The asymmetric one is slow, but solves the problem of handing over the key. So the two sides use it to agree on a symmetric key, and then use that for everything else
:::

## What encryption can’t do

::: True or false?
? a) An encrypted file can’t be stolen. b) If you forget the key, the maker can help you. c) The padlock in the browser says that the shop is honest.
= All three false. a) It can be stolen, but not *read*. b) With good encryption nobody can. c) It only says that nobody is listening in
:::

::: A question to argue about
? Messengers use end-to-end encryption: not even the company can read along. The police would like a "back door". What speaks for it, what against?
= For: crimes could be solved, children protected. Against: a back door is open to thieves and spies as well, and people whose lives depend on secrecy would be in danger. There is no easy answer. Weigh both up
:::
