## Beads on a thread

In a jasmine garland each flower has its place. You can look at the third, cut out a piece or count the flowers. But pull out one in the middle, and the thread is broken. A Python string is like this: ordered, readable everywhere, and **immutable**. Whoever wants a different one threads a new one.

## Two number lines

!cells M A L G U D I | 0 to 6 from the left; −7 to −1 from the right

```py
s = "MALGUDI"
print(s[2], s[-2])
print(s[1:5])
print(s[-4:-1])
print(s[5:2])
print(s[6:0:-2])
---
L D
ALGU
GUD

IUL
```

The fourth line is empty: with a positive step one never gets from 5 to 2. In the last one the walk goes backwards from 6 in steps of two, 6, 4, 2, and stops before 0.

::: Give the slice
? How does one get “DUG” out of s?
D is at 5, U at 4, G at 3: backwards.
The stop is one further on, that is 2.
= s[5:2:-1]
:::

## Four operators

`+` joins, `*` repeats, `in` asks, and `<` compares. In comparisons the first letter that differs decides, by its Unicode number.

```py
print("Rama" < "Ramu", "Z" < "a")
print("mal" in "MALGUDI")
print("-" * 5 + "OK")
---
True True
False
-----OK
```

## Methods, sorted by what comes back

| Returns a new string | Returns a number | Returns True or False |
| `upper()` `lower()` `title()` | `find(x)` | `isalpha()` |
| `capitalize()` | `index(x)` | `isdigit()` |
| `replace(a, b)` | `count(x)` | `isalnum()` `isspace()` |
| `strip()` `lstrip()` `rstrip()` | `len(s)` (a function) | `startswith(x)` `endswith(x)` |

Three return something else: `split()` a **list**, `partition()` a **tuple** of three, `join()` makes a string out of a list.

```py
t = "tea, coffee, milk"
print(t.split(", "))
print(t.partition(", "))
print("-".join(["28", "02", "2027"]))
print("  Agra ".strip() + "!")
---
['tea', 'coffee', 'milk']
('tea', ', ', 'coffee, milk')
28-02-2027
Agra!
```

`split` cuts everywhere, `partition` only at the first place and keeps the separator. That is a popular question.

::: find or index?
? What do `"Kochi".find("z")` and `"Kochi".index("z")` do?
Both look for the first place at which z stands. There is none.
find answers politely with a number that cannot be a place.
= find gives −1; index stops with a ValueError
:::

`count` counts pieces that do not overlap: `"aaaa".count("aa")` is 2.

`title()` makes each word begin with a capital, `capitalize()` only the first one, and turns the rest into small letters: `"new DELHI".capitalize()` is New delhi.

## Programs that belong in every report file

**Vowels, consonants, digits, others**

```py
s = "Room 42, Block B"
v = c = d = o = 0
for ch in s:
    if ch.lower() in "aeiou":
        v += 1
    elif ch.isalpha():
        c += 1
    elif ch.isdigit():
        d += 1
    else:
        o += 1
print(v, c, d, o)
---
3 7 2 4
```

The order matters. If you ask `isalpha()` first, the vowels vanish among the consonants. Add up: 3 + 7 + 2 + 4 = 16 = `len(s)`. Such a check costs one line.

**Palindrome, but a kind one**

```py
s = "Never odd or even"
t = ""
for ch in s:
    if ch.isalpha():
        t += ch.lower()
print(t, t == t[::-1])
---
neveroddoreven True
```

**Change of case, letter by letter**

```py
s = "iPhone"
r = ""
for ch in s:
    if ch.isupper():
        r += ch.lower()
    else:
        r += ch.upper()
print(r)
---
IpHONE
```

`s.swapcase()` does this in one word. The board nevertheless wants to see the loop.

All three have the same skeleton: an empty string, a loop, one piece added in each round. It is the only way, since the old string cannot be changed.

::: Why does nothing happen?
? `s = "delhi"`, `s.upper()`, `print(s)`. What is printed?
upper() makes a new string, DELHI.
Nobody picks it up.
= delhi; it has to be s = s.upper()
:::

## Escape characters

`\n` begins a new line and `\t` jumps to the next tab. Each counts as **one** character: `len("a\nb")` is 3. If you need a backslash itself, write two. A Windows path such as `C:\new` is a classic accident, for `\n` hides in it. An r before the quotes, `r"C:\new"`, switches the magic off.

## Error clinic

| Line | Error | Remedy |
| `s[0] = "B"` | TypeError | `s = "B" + s[1:]` |
| `s[len(s)]` | IndexError | `s[len(s) - 1]` or `s[-1]` |
| `"Age " + 16` | TypeError | `"Age " + str(16)` |

## Secret language of the back bench

Children in many Indian towns have a language in which a syllable is pushed into each word. Write a program that puts “pa” after every vowel: “kal” becomes “kapal”. Then write the way back, and that is the harder part. How does the program know which “pa” was there before? Think about it on paper first. If a word exists for which it fails, you have learnt something about codes that is not in any syllabus.
