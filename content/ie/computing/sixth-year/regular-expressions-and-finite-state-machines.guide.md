## Find every car from Kerry

Irish number plates look like this: two or three digits for the time, one or two letters for the county, then a number. `191-KY-2045`, `08-C-311`. You have a text file with ten thousand plates and want only those from Kerry. You could write twenty lines of *if*. Or this:

```text
[0-9]+-KY-[0-9]+
```

This is a **regular expression**: a pattern that describes a whole *set* of texts. Read it aloud: *one or more digits, a hyphen, KY, a hyphen, one or more digits.*

It is not part of the Leaving Certificate, but in the *analytics* task it can save you hours when you clean up data.

## The signs

| Sign | Means | Example | Fits | Does not fit |
| * | none, one or many of what stands before it | go*d | gd, god, good | gad |
| + | at least one | go+d | god, good | gd |
| ? | none or one | Ma?cCarthy | McCarthy, MacCarthy | MaacCarthy |
| \| | or | cat\|cow | cat, cow | catcow |
| ( ) | belong together | (ha)+ | ha, haha | hah |
| [ ] | exactly one of these | [aeiou] | a, e | ae |

The sign refers only to **the one thing directly before it**. In `ab+` only the b is repeated. If you want *ab* again and again, write `(ab)+`.

::: Which of them fit a(b|c)*d ?
? ad, abcd, abbd, acbd, abcbd, a, bd, abed
begins with a, ends with d, between them any number of b and c, also none
fit: ad, abcd, abbd, acbd, abcbd
do not: a (no d), bd (no a), abed (the e is not allowed)
= Five of the eight
:::

Always test the **shortest** possible text first. With `*` that is the case in which the part is missing altogether.

## In Python

```py
import re
plates = ["191-KY-2045", "08-C-311", "KY-12", "12-KY-9", "222-KY-"]
for p in plates:
  if re.fullmatch("[0-9]+-KY-[0-9]+", p):
    print(p)
---
191-KY-2045
12-KY-9
```

`fullmatch` demands that the *whole* text fits. `re.search` is content if the pattern is found somewhere inside. That difference is behind most of the surprises.

## The machine behind it

How does a computer check it? With a **finite state machine**: a few *states*, and rules for how to pass from one to the next.

Think of a turnstile at a match. It has two states, *locked* and *open*. A ticket opens it. Pushing locks it again behind you. Pushing when it is locked does nothing. That is a complete machine.

| State | ticket | push |
| locked | open | locked |
| open | open | locked |

Now one that reads bits and accepts a text if it has an **even** number of ones:

!draw 400 170 ; o 110 85 34 H+G ; o 110 85 28 W+G ; o 290 85 34 H+G ; t 110 91 "even" 14 K ; t 290 91 "odd" 14 K ; c K 2 "M138 64 Q200 28 258 62" ; > 250,57 262,65 K ; c K 2 "M262 106 Q200 142 142 108" ; > 150,113 138,105 K ; t 200 34 "1" 16 B ; t 200 146 "1" 16 B ; > 20,85 74,85 K ; t 44 74 "start" 12 K ; c K 2 "M94 54 C70 8 150 8 126 54" ; t 110 14 "0" 16 B ; c K 2 "M274 54 C250 8 330 8 306 54" ; t 290 14 "0" 16 B | The double circle marks the accepting state. A 0 leaves you where you are.

::: Run it on 1 0 1 1
? Where does it end?
start: even
1: odd
0: odd
1: even
1: odd
= It ends in *odd*, and that is not an accepting state. The text is refused.
:::

Go on to the **last** sign. That you passed through the accepting state on the way does not count. Only where you *stand at the end* counts.

What about the empty text? The machine begins in *even* and stays there. Accepted: no ones at all is an even number.

## Two sides of one coin

For every regular expression there is a finite state machine that accepts exactly the same texts, and the other way round. For “even number of ones” one expression is `0*(10*10*)*`.

And there is a limit. A finite state machine has no memory except its state. It cannot **count** without an upper limit. *As many a’s as b’s*, or brackets nested as deep as you like: that is beyond it. For brackets you need a stack.

## Where machines like this are at work

In traffic lights, lifts, ticket machines, in the enemies of computer games (*sleeping, searching, chasing*), and in every compiler when it cuts your code into words. If a project of yours has a tangle of *if* lines with variables such as `is_waiting` and `was_pressed`, draw the states. Often there are only four.

## Check yourself

1. Does `x?y+` fit the text *xyy*? And *xxy*?
2. Write an expression for texts of one or more digits that end in 5.
3. The machine above reads 1 1 0 0. Accepted?

*Answers: 1. Yes. No, only one x is allowed. 2. `[0-9]*5`. 3. Yes, there are two ones.*
