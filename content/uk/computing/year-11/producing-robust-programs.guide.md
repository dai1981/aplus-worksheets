## Three quarters of an hour

On the first of August 2012 a trading firm on Wall Street put new software onto eight servers. On one of them somebody forgot. The old code there started buying and selling shares as if mad. After 45 minutes the firm had lost some £280 million, and was finished.

::: What would have helped?
= Tests before the start, a check whether all servers have the same version, and an emergency stop. Robust programming isn’t being fussy: it’s insurance
:::

## Imagine the worst user in the world

He types "twelve", presses Enter without writing anything, and enters −3 for his age. Not because he is wicked. He’s in a hurry.

**Defensive design** = thinking of this beforehand: *anticipate misuse, authenticate, validate*.

| Check | Question | Example |
| range | within the limits? | 1 to 31 |
| length | right number of characters? | password from 8 |
| presence | is there anything at all? | surname |
| format | right pattern? | DD/MM/YYYY |
| type | is it a number? | quantity |
| look-up | is it on the list? | S, M, L, XL |

::: Which check?
? a) An exam mark can’t be 140. b) The email must contain an @. c) The box "I have read this" is empty. d) Shirt size "Q".
= a) range b) format c) presence d) look-up
:::

```py
# input:
# input: 250
# input: ten
# input: 10
while True:
    text = input("Tickets (1 to 20): ")
    if text == "":
        print("Please type something")
    elif not text.isdigit():
        print("Digits only")
    elif int(text) < 1 or int(text) > 20:
        print("From 1 to 20")
    else:
        break
print("Booked:", int(text))
---
Please type something
From 1 to 20
Digits only
Booked: 10
```

::: Why does the order matter?
= `int("ten")` would crash. So check first *whether* it is a number, and only then *how big*
:::

::: Validated, but wrong
? You are 15 and type 16.
= The program can’t notice. Validation asks "is it *possible*?", not "is it *true*?"
:::

## Authentication

*Who are you?* Username and password; two-factor; fingerprint. And: at most three attempts, otherwise brute force has an easy time.

## Maintainable: write for the you of six months from now

::: Say what the program does
```text
x = int(input())
if x > 17 then
print(x * 12.5)
else
print(x * 8)
endif
```
= Hard to say! With names it is clear at once:
:::

```text
// Works out the cost of a theatre group booking
const GROUP_PRICE = 8
```

**Four things that are asked about:** comments (*why*, not *what*), indentation, meaningful names, subprograms. And for each: *what is it good for?* "Meaningful names, so that another programmer understands what the variable holds without having to search."

## Tests: four sorts, one number line

Allowed: whole numbers from 1 to 20

!draw 440 110 ; - 20,60 420,60 K 2 ; r 110 48 220 24 H+K 0 ; o 110 60 8 Y+K ; o 330 60 8 Y+K ; o 220 60 7 G+K ; o 50 60 7 R+K ; o 390 60 7 R+K ; t 110 38 "1" 16 ; t 330 38 "20" 16 ; t 220 38 "9" 16 ; t 50 38 "−4" 16 ; t 390 38 "35" 16 ; t 220 98 "normal" 13 G ; t 110 98 "boundary" 13 ; t 330 98 "boundary" 13 ; t 40 98 "invalid" 13 R ; t 400 98 "invalid" 13 R | And "banana" isn’t on the line at all: erroneous

| Type | Example | What should happen |
| normal | 9 | accepted |
| boundary | 1, 20 (some boards want 0 and 21 as well) | 1 and 20 accepted |
| invalid | 35 | rejected |
| erroneous | "banana", 4.5 | rejected, without a crash |

::: Make a test plan
? Rule: the PIN must be exactly 4 digits. Give one for each sort.
= normal: 5821. Boundary: 0000 or 9999. Invalid: 123 or 12345. Erroneous: 12a4
:::

- **Iterative testing**: after each part, while you are writing.
- **Final (terminal) testing**: at the end, everything together.

## Syntax or logic?

::: Decide, and mend
? a) `if score > 50 print("Pass")` b) `average = a + b / 2` c) `for i = 1 to 10` ought to go eleven times d) `prnt("Hi")`
= a) syntax: *then* is missing. b) logic: (a + b) / 2. c) logic: 0 to 10. d) syntax (in Python it shows up only when running, as a NameError)
:::

A **syntax error** breaks the rules of the language: the program can’t be translated. A **logic error** runs through, and gives the wrong answer. The second is the more dangerous one, since nobody warns you.
