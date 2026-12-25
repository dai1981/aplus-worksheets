## How long does it take to collect all the cards?

A cereal has one of six cards in each box. How many boxes will you need for the whole set? Six if you are lucky. More likely it is far more. You could buy cereal for a year. Or you could write a **simulation**, and one of the applied tasks of the Leaving Certificate is just that: modelling something and seeing what comes out.

We need two tools: chance, and functions that keep the program readable.

```text
import random

def new_card(kinds):
    return random.randint(1, kinds)

def boxes_needed(kinds):
    seen = []
    boxes = 0
    while len(seen) < kinds:
        card = new_card(kinds)
        boxes = boxes + 1
        if card not in seen:
            seen.append(card)
    return boxes

def average(kinds, tries):
    total = 0
    for i in range(tries):
        total = total + boxes_needed(kinds)
    return total / tries

print(average(6, 10000))
```

Run it and you get something close to **14.7**, a little different each time. Mathematics agrees: the exact value is 6/6 + 6/5 + 6/4 + 6/3 + 6/2 + 6/1, which is 14.7.

Read the three functions once more. Each does *one* thing and has a name that says what. `average` does not know how a card is drawn. `new_card` does not know what it is for. This is **abstraction** at work, and you can test each on its own.

## randint includes both ends

`random.randint(1, 6)` can give 1 and also 6. But `range(1, 6)` stops at 5. Two rules in one language, and you simply have to learn it.

How many different values are there? *Last minus first plus one.* For `randint(5, 20)` it is 20 − 5 + 1 = 16.

| Wanted | Write |
| a die | random.randint(1, 6) |
| heads or tails | random.choice(["heads", "tails"]) |
| something that happens in 30% of cases | random.random() < 0.3 |
| the same "chance" again, for testing | random.seed(7) at the beginning |

The last line gives the secret away. The computer does not throw dice. It calculates a series that *looks* random from a start value. That is why it is called **pseudo-random**. For a game it is good enough. For passwords you take the module `secrets`.

## Inside and outside

```py
price = 10

def reduce(price):
  price = price - 3
  return price

print(reduce(price))
print(price)
---
7
10
```

There are two boxes labelled *price* here. The one inside is **local**, a copy that vanishes when the function ends. The one outside has not been touched. If you want the new value, you have to catch it: `price = reduce(price)`.

A *global* variable can be read inside a function. Changing it from there (with the word `global`) is possible, and it is mostly a bad idea. Later nobody knows who changed what.

There is an exception that catches many: a **list** that you pass in is *not* copied. If the function appends to it, the list outside grows too.

## Parameter, argument, return value

::: Name the parts
? def area(width, height): return width * height   …   a = area(4, 6)
*width* and *height* are the parameters.
4 and 6 are the arguments.
24 is the return value.
*a* catches it.
= Without return, a would be None.
:::

A subprogram that hands back a value is a **function**. One that only does something is called a **procedure**. Python uses *def* for both.

You can give parameters a value for the case that nothing is said: `def average(kinds, tries=1000)`. Then `average(6)` works too.

## Trace a call within a call

```py
def f(n):
  return n * 2 + 1

print(f(f(3)) + f(0))
---
16
```

Inside first: f(3) is 7. Then f(7) is 15. Then f(0) is 1. And 15 + 1 = 16.

## Questions to your model

A simulation is worth as much as its assumptions. Here we assumed that every card is equally common. What if the firm prints one of them rarely? Change `new_card` and nothing else. That is the reward for having made it a function of its own.

Then go further: how large must *tries* be until the first decimal place stops jumping? Try 10, 100, 1,000 and 100,000.

## Check yourself

1. How many values can `random.randint(10, 15)` give?
2. def g(x): return x - 2. What is g(g(g(10)))?
3. A function changes its own variable *score*, but the score on the screen stays the same. Why?

*Answers: 1. Six. 2. 4. 3. The variable is local. Return it and store it outside.*
