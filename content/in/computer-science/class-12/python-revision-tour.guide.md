## The luggage check before Class XII

Whoever goes trekking in Uttarakhand unpacks the rucksack once more at home. Unit I of Class XII has 40 marks, and nearly every question in it presumes what you learnt last year. The syllabus says so in its first line: *Revision of Python topics covered in Class XI*. Here is the check, in ten pieces. For each there is a small question; if you miss it, go back to that page.

## What type is it?

`7 / 2` is 3.5, `7 // 2` is 3, `7 % 2` is 1. `"7" * 2` is `"77"`. `input()` always gives a string.

::: Check
? What are `-7 // 2`, `-7 % 2` and `2 ** 3 ** 0`?
Down from −3.5 is −4. And −4 × 2 + 1 = −7, so the remainder is 1.
Powers from the right: `3 ** 0` is 1, `2 ** 1` is 2.
= −4, 1 and 2
:::

## Who can be changed?

| Mutable | Immutable |
| list, dict | int, float, bool, str, tuple |

Everything about functions, copies and `is` in Class XII hangs on this little table.

## Slices

`x[start:stop:step]`, stop outside. It works for strings, lists and tuples.

```py
s = "Himalaya"
print(s[1:5], s[-3:], s[::-2])
L = [5, 6, 7, 8]
print(L[:2] + L[3:])
---
imal aya aaai
[5, 6, 8]
```

Take `s[::-2]` slowly: places 7, 5, 3, 1 are a, a, a, i.

## Loops

`range(a, b, c)` never reaches b. `break` leaves, `continue` skips the rest of the round.

::: Check
? `for i in range(10, 2, -3): print(i, end=" ")`
10, 7, 4; the next would be 1, beyond the 2.
= 10 7 4
:::

## Methods: new thing or changed thing?

Strings: always a new one. Lists: `append`, `sort`, `reverse`, `insert`, `remove` change the old one and return `None`. `sorted` and slices make a new one.

```py
L = [3, 1, 2]
print(L.sort())
print(sorted("dcba"))
print("a-b-c".split("-"))
---
None
['a', 'b', 'c', 'd']
['a', 'b', 'c']
```

## Dictionaries

`d[k] = v` adds or changes. `in` looks among the keys. `d.get(k, 0)` avoids a KeyError. `d.items()` gives pairs.

```py
d = {}
for w in "ab ba ab".split():
    d[w] = d.get(w, 0) + 1
print(d)
---
{'ab': 2, 'ba': 1}
```

This counting pattern will return in the chapter on text files.

## Tuples

`(4,)` is a tuple, `(4)` is not. `a, b = b, a` swaps. Functions that return several values return a tuple.

## Order of the operators

Power, sign, `* / // %`, `+ -`, comparisons, `not`, `and`, `or`.

::: Check
? `print(5 > 3 and not 2 == 2 or 4 < 6)`
First the comparisons: True, True, True. Then not: False.
True and False is False. False or True.
= True
:::

## Module random

`randint(1, 6)` includes the 6, `randrange(1, 6)` does not. `random.random()` lies from 0 up to, but not including, 1. Multiple-choice questions on this want the *possible* outputs.

## Two names for one list

```py
a = [1, 2]
b = a
b += [3]
c = a
c = c + [4]
print(a, c)
---
[1, 2, 3] [1, 2, 3, 4]
```

`+=` lengthens the common list. `c + [4]` builds a new one.

## Find the errors

The paper usually has one question in which you are to rewrite a program and underline the corrections. Here is one to practise with.

```text
Def total(n)
    s = 0
    for i in Range(1, n + 1)
        s =+ i
    return S
print("Sum: " + total(5))
```

Look for yourself before you read on.

- `Def` → `def`; keywords are written in small letters.
- The colon is missing after `total(n)` and after the `for` line.
- `Range` → `range`.
- `s =+ i` → `s += i`. The first form is legal and simply sets s to +i, so it is a logical error.
- `S` → `s`.
- A string and a number cannot be joined: `"Sum: " + str(total(5))` or a comma.

A good order for the search: colons, brackets, quotes, spelling of the names, indentation, types.

## A timetable for one week

| Day | Topic |
| Monday | operators and types |
| Tuesday | strings |
| Wednesday | lists |
| Thursday | tuples and dictionaries |
| Friday | loops and patterns |
| Saturday | random, errors, a mixed paper |

Twenty minutes each, always first with a pencil and only then with the computer. Whoever lets the computer calculate learns that it can calculate.

## The ladder of three

Take a program from last year’s report file. First: read it aloud, line by line, to somebody who does not know Python. Second: close it and write it again. Third: change what it is for, say from marks to monthly electricity bills. If all three succeed, the rucksack is packed, and you may turn to functions, files and stacks without looking back.
