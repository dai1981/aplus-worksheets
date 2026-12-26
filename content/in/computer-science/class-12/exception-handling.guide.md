## What the ferry does when a rope breaks

On the Brahmaputra a ferryman does not hope that every rope holds. He has thought beforehand: *if* it breaks, this is what we do, and in any case the passengers are counted at the end. A program without such a plan stops in the middle of the river, with a red message.

An **exception** is an error that arises while the program is running, although the grammar is correct. A **syntax error** is something else: the ferry has not been built properly and never leaves the bank.

## Try, except, finally

```py
def share(total, n):
    try:
        r = total / n
        print("each", r)
    except ZeroDivisionError:
        print("nobody there")
    finally:
        print("counted")
share(90, 4)
share(90, 0)
---
each 22.5
counted
nobody there
counted
```

| Block | Runs … |
| `try` | always, until the first error |
| `except` | only if a matching exception occurred |
| `finally` | always, with or without an error |

Read the second call slowly. The division fails, and so the `print("each", r)` below it is **skipped**. Nobody goes back to it afterwards. This is what the output questions aim at.

::: Which letters?
? `try: print("P"); x = int("7a"); print("Q")`, then `except ValueError: print("R")`, `finally: print("S")`. What is printed?
P comes before the error. int("7a") raises a ValueError.
Q is left out. R, since the kind matches. S in any case.
= P R S
:::

If no `except` matches, `finally` still runs, and only then does the program stop with the message.

## Know them by their faces

| Exception | A line that causes it |
| ZeroDivisionError | `5 % 0` |
| ValueError | `int("4.5")` |
| TypeError | `"4" + 5` |
| IndexError | `[1, 2][2]` |
| KeyError | `{"a": 1}["b"]` |
| NameError | `print(totl)` |
| FileNotFoundError | `open("nothere.txt")` |
| EOFError | `pickle.load(f)` at the end of the file |
| ImportError | `import maths` |

ValueError and TypeError are often confused. **TypeError**: the wrong *kind* of thing, such as a text where a number has to be. **ValueError**: the right kind, but a value that will not do. `int("abc")` gets a text, which is allowed; only this text is unsuitable.

::: Type or value?
? `int([3])`, `int("three")`, `len(5)`
A list is not a kind that int accepts. A string is, but not this one.
A number has no length at all.
= TypeError, ValueError, TypeError
:::

## Several nets

```py
def f(L, i):
    try:
        return 100 // int(L[i])
    except IndexError:
        return "no such place"
    except ValueError:
        return "no number"
    except ZeroDivisionError:
        return "a zero"
L = ["8", "0", "x"]
for i in range(4):
    print(f(L, i))
---
12
a zero
no number
no such place
```

The nets are tried from above, and only the first that fits is used. Two kinds can share a net: `except (ValueError, TypeError):`. An `except:` without a name catches everything. It must stand last, and it is better avoided: it also swallows your own typing mistakes.

With `as` you get hold of the message: `except ValueError as e: print(e)`.

## Asking again until it is right

```py
# input: ten
# input: 10
while True:
    try:
        n = int(input())
        break
    except ValueError:
        print("Digits, please")
print(n * 2)
---
Digits, please
20
```

If the conversion works, `break` leaves the loop. If it fails, `break` is not reached, and the question is put again. This is the most useful pattern of the chapter, and it fits into every project.

## How much belongs into the try?

As little as possible. If thirty lines stand in it, you do not know which one failed. Put in the one risky line, and what depends on it.

And do not use it to hide things. `except: pass` is like taking out the bulb of a warning lamp.

## What is in the paper, and what is not

The present CBSE syllabus names three words: **try, except, finally**. In the questions above you will also meet two that Python has besides:

- `else` after the excepts runs only if there was *no* error.
- `raise ValueError("too old")` triggers an exception yourself.

It does no harm to know them, and you may use them in your project. For the board paper practise the first three.

::: With else
? `try: x = 6 / 3`, `except ZeroDivisionError: print("A")`, `else: print("B")`, `finally: print("C")`. What is printed?
No error, so not A.
= B C
:::

## Where it returns

Exceptions are not a chapter that one ticks off. Reading a binary file ends with an EOFError. Opening a file can fail because the name is wrong. The connection to MySQL can break down because the server is asleep. Each time the same three words are waiting.

## The tester’s medal

Write a small calculator for an autorickshaw fare: distance, waiting minutes, number of passengers who share. Then give it to three people of different ages and ask them to crash it. Note what they type: letters, a comma, nothing, minus five, a zero. For each crash add exactly one `except` or one question before it. When nobody manages any more, print your list of attempts. In the viva it is worth more than the program.
