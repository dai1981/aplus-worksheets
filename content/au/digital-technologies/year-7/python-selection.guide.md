## The reef guide decides

Before the boat goes out to the reef, the guide looks at the wind. Under 20 knots: out we go. 20 to 29: only the inner reef. From 30: everybody stays in the harbour.

```py
wind = 24
if wind < 20:
    print("Outer reef")
elif wind < 30:
    print("Inner reef")
else:
    print("Stay in harbour")
---
Inner reef
```

Why isn't it *elif wind >= 20 and wind < 30*? Because anyone who gets as far as the elif **already has** 20 or more. The ladder remembers what's been ruled out.

::: What comes out?
? wind is a) 19 b) 20 c) 30
= a) Outer reef b) Inner reef c) Stay in harbour
:::

## Colon, indent, done

After the condition there's a **colon**. What belongs to it is **indented** (four spaces). As soon as you go back to the left, it's for everybody again.

::: How often does "Bring a hat" appear?
```py
wind = 35
if wind >= 30:
    print("Cancelled")
print("Bring a hat")
---
Cancelled
Bring a hat
```
= Always. It isn't indented. Perhaps the author wanted something else!
:::

## One = and two ==

*wind = 20* **makes** it 20. *wind == 20* **asks**. After an *if* there's always a question.

| | |
| == | the same |
| != | not the same |
| <= | at most |
| >= | at least |

::: Translate
? a) *at least 12 years old* b) *not from Queensland* c) *under 45 kg*
= a) *age >= 12* b) *state != "Qld"* c) *weight < 45*
:::

## Two conditions

```py
age = 11
swims = True
adult = False
if swims and (age >= 12 or adult):
    print("Snorkelling")
else:
    print("Glass-bottom boat")
---
Glass-bottom boat
```

::: Why?
? *swims* is True. *age >= 12 or adult*: False or False.
= The bracket is False, so the whole thing's False
:::

A classic slip: *if day == "Sat" or "Sun":* is **always** true. Python reads: *(day == "Sat")* or *("Sun")*, and a piece of text that isn't empty counts as true. Right: *day == "Sat" or day == "Sun"*.

## elif or if again?

::: What's printed for *wind = 10*?
```py
wind = 10
if wind < 20:
    print("A")
if wind < 30:
    print("B")
else:
    print("C")
---
A
B
```
= Two separate questions, so two answers. With *elif* it would only be A
:::

Rule of thumb: **one** result wanted → if/elif/else. **Several** may apply → separate ifs.

## Capital letters

*"Yes"*, *"yes"* and *"YES"* are three different texts. *answer.lower() == "yes"* catches them all.

## Be the guide

Choose something with at least four levels and one additional condition: a surf school, a climbing gym, a playground slide in the heat. Draw a number line first and mark the edges. Then the program, and then a test table with **every** edge and one below it. Who finds a wind that your program has forgotten?
