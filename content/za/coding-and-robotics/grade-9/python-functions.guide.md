## Teach the computer a new word

Python knows `print` and `len`. It does not know *celsius* or *turn_around*. With **def** you teach it a word, and from then on you may use it as if it had always been there.

```py
def double(n):
    return n * 2

print(double(7))
print(double(double(3)))
---
14
12
```

Three pieces: the **name** (double), the **parameter** (n, an empty chair), the **return** (what comes back). When you call it with 7, the 7 sits down on the chair.

::: From the inside outwards
? What is `double(double(3))`? Which one is worked out first?
double(3) is 6, then double(6)
= 12; the inner one first
:::

## def does nothing

This surprises everyone. If you *only* write `def`, nothing happens at all. The computer merely remembers the recipe. It cooks only when somebody **calls**: `double(7)`.

::: Why does the screen stay empty?
? `def greet():` and below, indented, `print("Molweni")`. Nothing else.
= The call is missing: `greet()`
:::

## return is not print

`print` *shows* something to a person. `return` *hands* it to the program, so that it can go on calculating.

```py
def add(a, b):
    print(a + b)

result = add(2, 3)
print(result)
---
5
None
```

The 5 was shown, but nobody handed it over. So *result* is **None**, nothing. With `return a + b` it would be 5.

And: after `return` the function is over. Whatever stands below it is never reached.

## Several parameters

```py
def taxi(people, price):
    return people * price

print(taxi(4, 18))
print(taxi(18, 4))
---
72
72
```

Here the order happens not to matter. With `drive(speed, time)` it usually does. Give the names if you are not sure: `taxi(price=18, people=4)`.

## What happens in the function stays in the function

A variable that is created inside is **local**. Outside nobody knows it.

::: What goes wrong?
? In a function there is `total = 5`. Outside, later on, `print(total)`.
= NameError. Hand it over with *return*.
:::

This is not a nuisance but a protection: forty people can each have their own *total* in their functions without getting in each other’s way.

## Functions make a robot readable

```py
log = []

def forward(cm):
    log.append("F" + str(cm))

def right(degrees):
    log.append("R" + str(degrees))

def square(side):
    for i in range(4):
        forward(side)
        right(90)

square(30)
print(log)
---
['F30', 'R90', 'F30', 'R90', 'F30', 'R90', 'F30', 'R90']
```

*square(30)*: anybody understands that, even without Python. How exactly the motors turn is hidden one level lower. That is **abstraction**, and in a team it allows one person to write *forward* while another already uses it.

::: Change one thing
? All right turns are 5 degrees too short. Where do you repair it?
= in *right*, once. Without a function you would have to look for every place.
:::

## Test each word on its own

Before you put it all together: try *forward* alone, *right* alone. Give a function a value whose answer you know. For *celsius(212)* it must be 100. A mistake in ten lines is found quickly, one in two hundred spoils your weekend.

```py
def celsius(f):
    return (f - 32) * 5 / 9

print(celsius(212), celsius(32))
---
100.0 0.0
```

## The dictionary of a dancer

Choose a dance you know: gumboot, amapiano, sokkie. Cut it up into moves, each a function: `def stamp(times)`, `def turn(direction)`. Each one simply prints what is to be done. From these build larger functions: *verse()*, *chorus()*, and finally *dance()*, which has no more than six lines. Swap with another group: they must dance what your program prints. Wherever they stumble a parameter was missing.
