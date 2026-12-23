## Two languages for the same thing

A **finite state machine** is a drawing with circles and arrows. A **regular expression** is a line of characters. In the 1950s Stephen Kleene proved something surprising: they can do *exactly the same*. Whatever one can describe, the other can as well.

## A turnstile

!draw 440 170 ; o 120 85 38 L+K ; o 320 85 38 Y+K ; t 120 91 "locked" 14 ; t 320 91 "open" 14 ; c K 2 "M150 60 Q220 20 290 60" ; > 280,54 292,62 K ; c K 2 "M290 112 Q220 152 150 112" ; > 160,118 148,110 K ; t 220 30 "ticket" 14 G ; t 220 154 "push" 14 R ; c K 2 "M98 53 C70 0 30 50 82 78" ; > 74,74 84,79 K ; t 42 22 "push" 14 R ; c K 2 "M342 53 C370 0 410 50 358 78" ; > 366,74 356,79 K ; t 398 22 "ticket" 14 G ; > 30,110 80,95 K ; t 30 130 "start" 13 | Two states, two inputs, four transitions

| State | Input | Next state |
| locked | push | locked |
| locked | ticket | open |
| open | push | locked |
| open | ticket | open |

::: How many rows must a complete table have?
2 × 2 = 4
= States times inputs. If one is missing, the machine doesn’t know what to do
:::

::: Follow: push, ticket, ticket, push, push
locked → open → open → locked → locked
= locked
:::

## Regular expressions: read them like a shopping list

| Sign | Means |
| `*` | none, one or many |
| `+` | at least one |
| `?` | none or one |
| `\|` | either … or |
| `( )` | belongs together |
| `[a-z]` | one of these |

**A sign applies only to what stands *directly* in front of it.**

::: What is the difference?
? `ab+` and `(ab)+`
= ab, abb, abbb … and ab, abab, ababab …
:::

::: In or out?
? `c(a|o)*t`: a) ct b) cat c) coat d) cot e) caat f) cut
= a to e fit (even *ct*!). f doesn’t
:::

::: Read aloud
? a) `10*1` b) `(0|1)*0` c) `colou?r` d) `[A-Z][0-9]+`
= a) 1, any number of noughts, 1 b) binary numbers ending in 0: the even ones c) both spellings d) a capital and at least one digit: a road such as M25
:::

```py
import re
def match(pattern, text):
    return re.fullmatch(pattern, text) is not None

print([w for w in ["ct", "cat", "coat", "cut"] if match("c(a|o)*t", w)])
print(match("[A-Z]{1,2}[0-9][A-Z0-9]? [0-9][A-Z]{2}", "LS1 4DY"))
print(match("(0|1)*0", "10110"), match("(0|1)*0", "101"))
---
['ct', 'cat', 'coat']
True
True False
```

::: Write one
? a) a’s, any number, then exactly one b b) starts and ends with 1 (at least two digits) c) an even number of a’s, nothing else d) a price like £4.50
= a) `a*b` b) `1(0|1)*1` c) `(aa)*` d) `£[0-9]+\.[0-9][0-9]` (the full stop needs a backslash, as otherwise it stands for *any* character)
:::

## From the expression to the machine

`a(b|c)*d`

1. From S0 with *a* to S1.
2. In S1 loops for *b* and *c*.
3. With *d* to S2. S2 is accepting: a **double circle**.
4. Everything else goes to a "dead" state, or it says "rejected".

::: Test abcbd and abda
abcbd: S0 S1 S1 S1 S1 S2 ✓. abda: S0 S1 S1 S2, then *a*: no arrow
= accepted; rejected. **All** the input has to be read, and the end must lie in the double circle
:::

## Machines that count: parity

::: Which strings of 0 and 1 have an even number of 1s?
? Draw it with two states.
= *Even* (start, accepting) and *odd*. With 1 you change over, with 0 you stay. This little machine checks parity bits
:::

::: Divisible by 3?
? Three states, for remainder 0, 1, 2. After each binary digit d: new remainder = (2 × old + d) MOD 3. Run 1001 through.
0 → 1 → 2 → 1 → 0
= Remainder 0: 9 is divisible by 3
:::

## What they cannot do

::: Same number of a’s and b’s: ab, aabb, aaabbb …
? Why is there no machine for it?
= It would have to remember how many a’s there were, but it has only a *finite* number of states. With 1,000 states it gets confused at 1,001 a’s at the latest. For this you need a stack, and with it you get to **context-free languages**, which are described in **Backus–Naur Form**
:::

::: Brackets in BNF
```text
<bracket> ::= "" | "(" <bracket> ")"
```
= Defined by itself: recursion again. In this way the grammar of nearly every programming language is written down
:::

## Where you meet them

Search and replace in an editor, forms on websites, the lexical analysis in a compiler; and as machines: lifts, traffic lights, vending machines, opponents in games ("patrol – chase – flee").

::: Design
? An enemy in a game: *patrol*, *chase*, *flee*. Inputs: sees player, loses player, weak, healthy. Write at least four transitions.
= patrol + sees → chase; chase + loses → patrol; chase + weak → flee; flee + healthy → patrol
:::
