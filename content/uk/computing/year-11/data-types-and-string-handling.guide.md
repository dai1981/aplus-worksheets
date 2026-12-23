## Which box for which thing?

| Type | Holds | Example |
| integer | whole number | 27 |
| real (float) | number with a decimal point | 1.75 |
| Boolean | True or False | True |
| character | one sign | "F" |
| string | text | "SW1A 1AA" |

::: Choose, and say why
? a) number of goals b) height in metres c) has paid? d) phone number e) first letter of the surname
= a) integer b) real c) Boolean d) **string**, since you never calculate with it, and an integer would lose the 0 at the front e) character
:::

::: The favourite trap: 07700 900123 as an integer
= 7700900123. The number is ruined
:::

## The exam language and Python side by side

`word = "LIGHTHOUSE"`

!cells L I G H T H O U S E | Count from 0

| OCR | Python | Result |
| `word.length` | `len(word)` | 10 |
| `word.upper` | `word.upper()` | "LIGHTHOUSE" |
| `word.substring(5, 5)` | `word[5:10]` | "HOUSE" |
| `word.left(5)` | `word[:5]` | "LIGHT" |
| `word.right(3)` | `word[-3:]` | "USE" |
| `word[2]` | `word[2]` | "G" |

**The most important difference:** in OCR `substring(5, 5)` means *from 5, five characters*. In Python `[5:10]` means *from 5 up to before 10*. Mixing them up is the slip of the year, every year.

::: Your turn, with OCR
? `word.substring(1, 3)`, `word.substring(9, 1)`, `word.left(1) + word.right(1)`
= "IGH", "E", "LE"
:::

## Cut something useful

A school makes usernames out of the first three letters of the surname, the first letter of the first name and the last two digits of the year of joining, all in small letters.

```py
def username(first, last, year):
    return (last[:3] + first[0] + str(year)[-2:]).lower()

print(username("Amara", "Okafor", 2024))
print(username("Li", "Wu", 2025))
---
okaa24
wul25
```

::: What do you notice about the second one?
= "Wu" has only two letters, so the name is shorter. No crash, but is that intended? And two pupils called Okafor, A., would get the same name. Always test with awkward cases!
:::

In the exam language:

```text
u = last.left(3) + first.left(1) + str(year).right(2)
u = u.lower
```

## Casting: changing the type

::: Predict
? a) `"12" + "30"` b) `int("12") + int("30")` c) `str(12) + "p"` d) `int(3.99)` e) `real("2.5") * 2`
= a) "1230" b) 42 c) "12p" d) 3 e) 5.0
:::

::: Why does this go wrong?
```text
age = input("Age?")
if age >= 18 then
```
= *input* always gives a string. Text can’t be compared with a number: `age = int(input("Age?"))`
:::

## Turn letters into numbers and back

`ASC("B")` gives 66, `CHR(66)` gives "B" (in Python `ord` and `chr`).

::: Without a table
? `CHR(ASC("P") + 2)`; `ASC("G") − ASC("A")`
= "R"; 6: the place in the alphabet, counted from 0
:::

## Go through character by character

```py
code = "Gate7B"
digits = 0
capitals = 0
for i in range(len(code)):
    ch = code[i]
    if ch >= "0" and ch <= "9":
        digits = digits + 1
    elif ch >= "A" and ch <= "Z":
        capitals = capitals + 1
print(digits, capitals)
---
1 2
```

::: Why can you write `ch >= "A"`?
= Characters are compared by their codes, and in ASCII the capitals lie one after another
:::

::: A palindrome? 5 marks
? A word that is the same read backwards, such as LEVEL. Say how, before you write.
= Compare place 0 with the last, 1 with the last but one, … If a pair differs: no. Or build the reversed string and compare. Go only to the middle, and you save half the work
:::

::: And how does it look?
```text
same = True
for i = 0 to word.length DIV 2 - 1
    if word[i] != word[word.length - 1 - i] then
        same = False
    endif
next i
```
= The `− 1` is there because the last index is length − 1
:::
