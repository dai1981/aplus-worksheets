## A function is a promise

“Give me two numbers and I’ll give you one back.” Whoever uses the function doesn’t need to know how it works inside. That is why ICS3U calls functions *subprograms*: small programs with a name.

```py
def fare(age, trips):
    price = 3.30
    if age <= 12:
        price = 0
    return price * trips

print(fare(35, 2))
print(fare(8, 2))
---
6.6
0
```

| Word | Here |
| function definition | the five lines that begin with def |
| parameters | age and trips, the names in the brackets |
| arguments | 35 and 2, the real values in the call |
| local variable | price: it exists only while the function runs |
| return value | 6.6 |

*Parameter* or *argument*? The **p**arameter is the **p**lace. The **a**rgument is the **a**ctual value.

## return or print?

This is the mistake that costs the most time in Grade 11.

```py
def add_tax(p):
    print(p * 1.13)

bill = add_tax(100)
print(bill)
---
112.99999999999999
None
```

The function *showed* a number, but it handed nothing back, so bill is None. A function that calculates should **return**. Let the main program decide whether to print.

By the way, 112.99999999999999 isn’t a typing error. Many decimals have no exact form in binary. Use round(p * 1.13, 2) for money.

## What comes out of a function dies in the function

```py
snow = 5

def storm():
    snow = 40
    return snow

storm()
print(snow)
---
5
```

There are two variables called snow. The one inside is local and disappears at the end of the call. If the main program should notice the storm, it has to store the answer: `snow = storm()`.

::: Trace it
? def step(n): return n * 2 − 1. What is step(step(4))?
Work from the inside out
step(4) = 7
step(7) = 13
= 13
:::

## Random, but fair

| You want | Write | It can give |
| one die | random.randint(1, 6) | 1, 2, 3, 4, 5, 6 |
| an index for a list of 6 | random.randrange(6) | 0, 1, 2, 3, 4, 5 |
| a name from a list | random.choice(names) | any item |
| a decimal | random.random() | 0 up to, but not including, 1 |

randint includes **both** ends. Nearly everything else in Python leaves out the last value.

A function that uses random numbers is hard to test, because it answers differently every time. There are two ways out. Test the *limits*: roll 10 000 times and check that nothing is below 1 or above 6. Or fix the start with random.seed(7), and you get the same “random” numbers on each run.

```py
import random
low = 6
high = 1
for i in range(10000):
    r = random.randint(1, 6)
    low = min(low, r)
    high = max(high, r)
print(low, high)
---
1 6
```

## Comments that help

In ICS3U your code is read by people as well. A short docstring tells them what goes in and what comes out:

`"""Return the price in dollars for trips at the given age."""`

Don’t explain what Python does (“add 1 to n”). Explain **what the function is for**.

## Build it: a draw for the arena

A minor hockey club sells 200 tickets for a draw. Write three functions: one that draws a winning number, one that checks whether a ticket has won, and one that prints the message. Then ask: what happens if the club wants *two* winners and the same number comes up twice? One of your three functions has to change. The others stay as they are, and that is the whole point of functions.
