## The type decides what + means

```py
print(3 + 4)
print("3" + "4")
print(3 + 4.0)
print(True + True)
---
7
34
7.0
2
```

Four times the same sign, four different results. Before Python calculates, it looks at the **types**. You should do that, too.

| Mix | becomes |
| int and int | int (only `/` makes a float) |
| int and float | float |
| str and str with + | longer str |
| str and int with `*` | repeated str |
| str and int with + | **TypeError** |

Ask Python if you are not sure: `type(7 / 7)` answers *float*.

## Never trust a float completely

```py
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(round(0.1 + 0.2, 2) == 0.3)
---
0.30000000000000004
False
True
```

Is Python broken? No. In binary 0.1 has infinitely many digits, just as {1/3} has in decimal. The computer cuts it off somewhere. *Therefore:* do not compare floats with ==, and count money in **cents** as an int.

## Slices with steps

```py
s = "NETWORK"
print(s[3:5], s[:3], s[-4:])
print(s[::2], s[::-1])
---
WO NET WORK
NTOK KROWTEN
```

::: Without running it
? word = "COMPUTER". What are word[1:4], word[-3:], and word[len(word) - 1]?
C0 O1 M2 P3 U4 T5 E6 R7
= OMP, TER, R
:::

**An off-by-one classic:** `word[len(word)]` crashes, because the last index is len − 1. But the *slice* `word[5:100]` does not crash. It just stops at the end.

## Working with codes

```py
def shift(ch):
    return chr(ord(ch) + 1)

print(shift("A"), shift("m"))
print(ord("a") - ord("A"))
digit = "7"
print(ord(digit) - ord("0"))
---
B n
32
7
```

The letters are in alphabetical order in the table, and so you can *calculate* with them: "H" is 7 places after A: 65 + 7 = 72.

::: A capital by hand
? "k" has the code 107. What is the code of "K"?
107 − 32
= 75
:::

## Cut up an email address

Real programs hardly ever get clean data. Here is a typical job:

```py
mail = "  Ana.Diaz@School.org "
mail = mail.strip().lower()
at = mail.find("@")
user = mail[:at]
place = mail[at + 1:]
print(user)
print(place)
---
ana.diaz
school.org
```

Step by step: *strip* removes the spaces at both ends, *lower* makes everything small, *find* tells the place of the @, and two slices do the rest.

::: And without an @?
? What does find give if there is no @, and what happens then to user = mail[:at]?
find gives −1. mail[:−1] is everything except the last letter: nonsense without an error message!
= Always ask first: *if "@" in mail:*
:::

## Is this input a number?

```py
for text in ["42", "4.2", "-7", "six", ""]:
    print(repr(text), text.isdigit())
---
'42' True
'4.2' False
'-7' False
'six' False
'' False
```

*isdigit* is strict: a point or a minus sign already makes it False. A safer way is to simply **try** it:

```py
def to_number(text):
    try:
        return float(text)
    except ValueError:
        return None

print(to_number("-7"), to_number("seven"))
---
-7.0 None
```

## True, false, and "somehow empty"

In an *if*, Python treats these as false: `0`, `0.0`, `""`, `[]`, `None`. Everything else is true. **Even the string "False" is true**, because it is not empty!

::: Two traps
? What are bool("0") and bool(0)? What is int(True)?
= True (a string with a character in it), False, and 1
:::

## Which type would you take?

| Data | Type | Why |
| zip code 02134 | str | the zero in front must stay |
| temperature 36.6 | float | decimals |
| number of tickets | int | no half tickets |
| "newsletter yes/no" | bool | only two states |
| grades of a class | list of int | many of the same kind |
| price $19.99 | int, in cents | no rounding errors |

**Challenge:** write *initials(name)*, which turns "ada king lovelace" into "A.K.L." You need *split*, a loop, and *upper*. What should it do with two spaces between the names? Test that!
