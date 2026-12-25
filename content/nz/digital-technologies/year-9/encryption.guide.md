## A postcard and an envelope

A message on the internet passes through a dozen computers which belong to other people. Without encryption it is a postcard: everybody on the way can read it. With encryption, it is a steel box to which only two people have the key.

Notice what that does **not** do. The box can still be stolen. It just cannot be opened.

## Caesar, with a ruler

Write the alphabet on two strips of paper and push one along by 4.

!cells A B C D E F G H noidx / E F G H I J K L noidx | Shift 4: what you mean on top, what you write below

::: Both ways
? Encrypt HUIA with shift 4. Decrypt XYM with shift 4.
= LYME. For the second you go **back** by 4: TUI
? Z with shift 4?
= It starts again at the front: A, B, C, **D**
:::

```py
def caesar(text, shift):
    out = ""
    for ch in text:
        out = out + chr((ord(ch) - 65 + shift) % 26 + 65)
    return out

secret = caesar("HUIA", 4)
print(secret)
print(caesar(secret, -4))
---
LYME
HUIA
```

::: The same thing twice
? You encrypt with shift 4 and then again with shift 9. Is that safer?
= No. It is simply shift 13. Whoever tries all 25 shifts finds it just as quickly
:::

## How do you break it?

**Way 1: try everything.** 25 shifts, one minute.

**Way 2: count.** In English, E is the most common letter. If K is the most common one in the secret text, then the shift is probably 6.

A better cipher mixes the whole alphabet up. Then there are 26 × 25 × 24 × … keys, more than anybody can try. But way 2 still works, because E always turns into the same letter. **Many keys are necessary, but they are not enough.**

## XOR: how a computer does it

XOR compares two bits: 1 if they differ and 0 if they are the same.

```text
message   0 1 0 0 1 0 1 1
key       1 1 0 1 0 0 1 0
secret    1 0 0 1 1 0 0 1
key       1 1 0 1 0 0 1 0
message   0 1 0 0 1 0 1 1
```

::: A small miracle
? What happens when you use the same key a second time?
= The message comes back. Lock and key are the same step
:::

## The big question: how does the key get there?

You want to send a friend in Invercargill a locked box. She needs the key. If you post the key as well, the thief takes both.

The answer came only in the 1970s: a pair of keys. One is **public**: everybody may have it, and with it you can only lock. The other is **private** and never leaves her pocket. Only that one unlocks.

::: Which key?
? Isla wants to write to Rangi in secret. Which key does she lock with?
= Rangi's public one. Then only Rangi's private one can open it. Not even Isla can open it again
:::

A web page with **https** uses this to agree on a fresh key for just this visit. After that, everything runs with the quick shared key.

::: What does the little lock tell you?
? A shop has https and a lock in the address bar. Is it an honest shop?
= That is not what it says. The **way** to the shop is locked. A crook can have a locked line as well
:::

## Who should be able to read it?

Some messaging apps are encrypted from end to end: even the company cannot look inside. That protects journalists, patients and people who have run away from violence. It also protects criminals. Should the police have a second key? Those who say yes think of victims. Those who say no reply that a second key never stays with the good people only. There is no simple answer. You should be able to argue both sides.

## At home

Look at the settings of a phone together: is the storage encrypted? (Usually it is as soon as there is a screen lock.) What about the old laptop, or the USB stick in the drawer with the passport scans?

## Try it yourself

Crack this without being told the shift: **DL TLLA HA ALU**. Way 2 helps you: which letter is there most often, and what is the most common letter in English? *(L stands for E, so the shift is 7: WE MEET AT TEN.)* Then write one for a friend. Is it harder or easier to break if it is short?
