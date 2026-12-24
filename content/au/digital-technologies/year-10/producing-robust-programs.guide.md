## Building for cyclones

After Cyclone Tracy had destroyed most of Darwin in 1974, new building rules came in: every roof's tied down right through to the foundations. The houses aren't built for a nice day, but for the worst one. Programs should be too. There's no such thing as *But nobody types that in!*

## Three strong ropes

**1. Check what comes in (validation)**

```py
def age_ok(text):
    if text == "":
        return "empty"              # presence check
    if not text.isdigit():
        return "digits only"        # type check
    if not 11 <= int(text) <= 18:
        return "11 to 18"           # range check
    return "ok"

for t in ["14", "", "abc", "25", "18", "-3"]:
    print(repr(t), age_ok(t))
---
'14' ok
'' empty
'abc' digits only
'25' 11 to 18
'18' ok
'-3' digits only
```

::: Which check for what?
? a) password with at least 8 characters b) postcode with four digits c) the class exists in the list
= a) length b) format c) lookup
:::

::: She's 14, but she types 15. Does validation find that?
= No! It only checks if it's **sensible**, not if it's **true**
:::

**2. Check who comes in (authentication):** password, code, fingerprint. Three wrong tries, then a break.

**3. Write it so that others understand it:** names like *price_total* instead of *x2*, comments for the **why**, small functions, indentation.

::: Improve it
? *def f(a, b): return a * b * 1.1 # times 1.1*
= *GST = 1.1* at the top, then *def price_with_gst(price, number): return price * number * GST*. The comment only said what everybody can see
:::

## Four kinds of test data

The task: marks from 0 to 100 are accepted.

| Kind | Example | Expected |
| **normal** | 57 | accepted |
| **boundary** | 0, 100 | accepted |
| **invalid** | 101, −1 | turned down |
| **erroneous** | "abc" | turned down |

Mistakes sit at the edges: somebody's written < where it should be <=.

::: Which test finds this mistake?
? *if mark > 0 and mark <= 100*
= Only the 0. With 57 and 100 everything looks perfect
:::

::: What kind is it?
? Temperature between −10 and 50 allowed: a) 50 b) 51 c) "warm" d) 22 e) −10
= a) boundary b) invalid c) erroneous d) normal e) boundary
:::

## Two kinds of mistakes

**Syntax error:** Python doesn't understand it and doesn't even start. It's the nice one. **Logic error:** it runs and gives rubbish.

::: Which one?
? a) *print("Hi"* b) *average = a + b / 2* c) *whlie x < 5:* d) *for i in range(1, 10)* – it should have been ten times, and the : is missing
= a) syntax b) logic: brackets round a + b c) syntax d) both!
:::

## While you're building, or at the end

**Iterative:** you test each part as soon as it's finished. **Final (terminal):** you test the whole thing before you hand it over. If you only do the second, you'll have 300 lines and one bug somewhere.

## Before it crashes

```py
def ask(values):
    for v in values:              # instead of input()
        try:
            n = int(v)
            if 1 <= n <= 5:
                return n
            print("1 to 5, please")
        except ValueError:
            print("a number, please")

print(ask(["x", "9", "3"]))
---
a number, please
1 to 5, please
3
```

::: What makes a good error message?
= It says what was wrong **and** what to do. *Error 417* helps nobody
:::

## Cyclone test

Write a program with three inputs (for instance: book a campsite: name, number of nights 1 to 14, date). With it a **test plan** with at least 12 lines: input, kind, expected, really happened. Then swap: the other person is a cyclone and has five minutes. For everything that blows off you add a test **first**, and only then repair it.
