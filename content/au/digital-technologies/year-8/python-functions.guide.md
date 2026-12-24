## A coffee van with three orders

*Flat white* is one word. Behind it there are eight steps: grind, tamp, brew, froth ... The customer doesn't have to know them. He says the name, perhaps adds *large* or *oat milk*, and gets a cup. A **function** works like that: a **name** for many steps, **extras** in brackets (parameters), something **comes out** (return).

```py
def coffee_price(size, extras):
    price = 4.50
    if size == "large":
        price = price + 1
    return price + 0.50 * extras

bill = coffee_price("large", 2) + coffee_price("small", 0)
print(bill)
---
11.0
```

::: Work out the first order
4.50 + 1 = 5.50, and 5.50 + 2 × 0.50
= 6.50
:::

## def isn't doing

With **def** you only write the recipe on the board. Nothing's brewed until somebody **calls** it: *coffee_price("small", 1)*.

::: What's printed?
```py
def hello():
    print("G'day")

print("Start")
hello()
hello()
---
Start
G'day
G'day
```
= First *Start*, although *def* stands above it
:::

## Hand it over, or shout it out?

**print** shouts something out for people. **return** puts something into the hand of the program.

```py
def a(n):
    print(n * 2)

def b(n):
    return n * 2

x = a(5)
y = b(5)
print(x, y)
---
10
None 10
```

::: Why is x *None*?
= *a* only shouted the 10. It didn't hand anything over. With *x + 1* you'd get a TypeError
:::

And **return** is also the exit: what comes after it in the function isn't carried out any more.

## From the inside out

::: What's f(g(3))?
? *f(n) = n + 10*, *g(n) = n × n*
First g(3) = 9, then f(9)
= 19. And g(f(3)) is 169!
:::

## What happens in the van stays in the van

```py
sugar = 1

def make():
    sugar = 5
    return sugar

print(make())
print(sugar)
---
5
1
```

::: Why's *sugar* outside still 1?
= The one inside is a **local** variable with the same name, a different jar. It's gone as soon as the function's finished
:::

## The order of the extras

*coffee_price(2, "large")*? Python hands them over in the order in which they come. *size* is now 2. No error message, just the wrong price for ever. Whoever wants to be sure writes *coffee_price(size="large", extras=2)*.

## What are they good for?

- **Write once, use twenty times.** Is coffee going up? One line.
- **Test it alone:** if *coffee_price("small", 0)* gives 4.5, that part's right.
- **Share the work:** you only have to agree on the name, what goes in and what comes out.

::: Spot the function
? Three times in your program there's *round(x * 1.1, 2)* (GST).
= *def with_gst(x): return round(x * 1.1, 2)*
:::

## Open your van

Write at least three functions for something you'd sell: a price, a discount (from 10 pieces on), a receipt with an f-string. No *print* in the first two! Under each one put two test lines with a comment on what should come out. Then somebody else is allowed to use your functions **without** seeing the inside. Do they manage?
