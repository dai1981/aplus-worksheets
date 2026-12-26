## The birth certificate and the telephone book

Two things lie in the drawer at home. The birth certificate: name, date, place, in a fixed order, and nobody may change it. The old telephone book: you do not look for “entry number 57”, you look for *Khan, electrician*. The first is a **tuple**, the second a **dictionary**.

| | List | Tuple | Dictionary |
| Written | `[1, 2]` | `(1, 2)` | `{"a": 1}` |
| Found by | index | index | key |
| Mutable? | yes | no | yes |

## Tuples: the comma makes them

```py
a = (5)
b = (5,)
c = 5, 6
print(type(a))
print(type(b))
print(type(c))
---
<class 'int'>
<class 'tuple'>
<class 'tuple'>
```

Round brackets alone are just brackets, as in mathematics. Only the comma makes a tuple. Forget it, and the program fails much later in a place where nobody looks.

**Packing and unpacking**

```py
city = ("Leh", 3500, "Ladakh")
name, height, area = city
print(height)
x, y = 7, 9
x, y = y, x
print(x, y)
---
3500
9 7
```

The number of names on the left must match. `a, b = (1, 2, 3)` gives a ValueError.

Indexing, slices, `+`, `*`, `in`, `len`, `max`, `min`, `sum`, `sorted`, `count` and `index` work as with lists. `append`, `sort` and `remove` do not exist. And `sorted(t)` returns a **list**.

::: Is it really unchangeable?
? `t = (1, [2, 3])`. What happens with `t[1].append(4)` and with `t[0] = 9`?
The tuple holds a list. It must keep *this* list, but the list may grow.
Replacing an element is forbidden.
= the first works: (1, [2, 3, 4]); the second is a TypeError
:::

Why use tuples at all? They are quicker, they protect against accidents, and they may serve as keys of a dictionary.

## Dictionaries: ask for the key

```py
rain = {"Kochi": 3000, "Agra": 600}
rain["Leh"] = 100
rain["Agra"] = 650
print(rain)
print("Kochi" in rain, 3000 in rain)
print(len(rain))
---
{'Kochi': 3000, 'Agra': 650, 'Leh': 100}
True False
3
```

The same form of line *adds* if the key is new and *changes* if it exists. Every key exists only once; if it is written twice in the braces, the last one wins. `in` looks among the keys, not among the values.

**Keys must be immutable**: a string, a number or a tuple. A list as a key gives a TypeError. Values may be anything.

## Missing key: crash or answer?

| Line | If the key is missing |
| `d["Puri"]` | KeyError, the program stops |
| `d.get("Puri")` | None |
| `d.get("Puri", 0)` | 0 |
| `d.pop("Puri", 0)` | 0; otherwise the value, and the entry is gone |
| `del d["Puri"]` | KeyError |

::: The most useful line of all
? Count how often each letter occurs in “banana” with `get`.
At the beginning the box is empty: `d = {}`.
For each letter: `d[ch] = d.get(ch, 0) + 1`. If it is new, get says 0.
= {'b': 1, 'a': 3, 'n': 2}
:::

## Going through

```py
d = {"Asha": 72, "Vijay": 58, "Noor": 91}
for k in d:
    print(k, end=" ")
print()
for k, v in d.items():
    if v > 60:
        print(k, v)
print(max(d.values()))
---
Asha Vijay Noor 
Asha 72
Noor 91
91
```

A plain `for` delivers the **keys**. `items()` delivers pairs, `keys()` and `values()` the columns.

Who has the most? The largest value is not enough, one wants the name:

```py
d = {"Asha": 72, "Vijay": 58, "Noor": 91}
best = ""
for k in d:
    if best == "" or d[k] > d[best]:
        best = k
print(best)
---
Noor
```

## More methods, in a sentence each

- `update(e)` pours another dictionary in; for equal keys the new value counts.
- `setdefault(k, x)` returns the value and enters x if k was missing.
- `popitem()` takes out the pair that was entered last.
- `fromkeys(["a", "b"], 0)` makes a dictionary with the same value for all.
- `clear()` empties, `del d` removes the whole thing including the name.
- `copy()` makes a second book. `e = d` only makes a second name for the same one.

::: Which one is it?
? You need (a) the coordinates of Vijayawada, (b) the prices of 40 medicines, (c) the runs of an innings, ball by ball. List, tuple or dictionary?
(a) two values that belong together for ever.
(b) you look up by name. (c) an order that grows.
= (a) tuple, (b) dictionary, (c) list
:::

## Order of the entries

Since Python 3.7 a dictionary keeps the order in which the entries were made. Still, there is no index: `d[0]` looks for the *key* 0. For an alphabetical list write `for k in sorted(d):`.

## The village as a dictionary

Make a small telephone book of your neighbourhood, with people who agree: name as the key, a tuple of trade and house number as the value. Write a menu: enter, search, change, delete, show all electricians. For the last you must go through the values, since the book is sorted by name and not by trade. Think about how you would turn the book round so that the trade becomes the key, and what then happens with two electricians.
