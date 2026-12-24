## The message in a bottle

In 1886 a bottle was thrown overboard from a German ship in the Indian Ocean. In 2018 a woman found it on a beach in Western Australia: 132 years later, the paper was still readable. On the form there was a gap for each thing: the ship, the date, the position. Whoever filled it in had to know what belonged into which gap: a **number**, a **text**, a **date**. A computer's just the same.

| Entry | Type | Because |
| "Paula" | str | text |
| 1886 | int | you calculate with it: 2018 − 1886 = 132 |
| −32.5 | float | degrees with a decimal point |
| found | bool | yes or no |

::: What type should it be?
? a) 0412 345 678 b) price c) number of tickets d) flight QF1 e) window seat?
= a) str: the 0, the spaces, and nobody adds phone numbers b) float (banks prefer whole cents as int) c) int d) str e) bool
:::

## Everything typed in is text

```py
year = "1886"          # as if it came from input()
print(year + "132")
print(int(year) + 132)
print(year * 2)
---
1886132
2018
18861886
```

No error in line one! It's just wrong. That's why you **cast** straight away, at the input.

## The surprise with floats

```py
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(round(0.1 + 0.2, 2) == 0.3)
---
0.30000000000000004
False
True
```

In binary, 0.1 never ends, like one third in decimal. Never compare floats with ==.

## Cut the text to size

!cells P A U L A - 1 8 8 6 | Ten characters, the last index is 9.

```py
s = "PAULA-1886"
print(s[0], s[5], s[-1])
print(s[:5], s[6:])
print(len(s), s.find("-"))
print(s[0] + s[1:5].lower())
---
P - 6
PAULA 1886
10 5
Paula
```

::: Say it without a computer
? *s = "PAULA-1886"*: a) *s[2:4]* b) *s[7:9]* c) *s[-4:]* d) *s[len(s)]*
= a) UL b) 88 c) 1886 d) IndexError: the last one is len − 1
:::

::: The names have different lengths. How do you get the part in front of the dash?
= *s[:s.find("-")]* or *s.split("-")[0]*. Never count by hand
:::

## Letter by letter

```py
word = "MURRUMBIDGEE"
vowels = 0
for ch in word:
    if ch in "AEIOU":
        vowels += 1
print(vowels, "vowels,", len(word) - vowels, "others")
---
5 vowels, 7 others
```

::: Is it a palindrome?
? *GLENELG* (a suburb of Adelaide)
= *word == word[::-1]* → True
:::

## Is the entry sensible?

```py
def date_ok(d):
    p = d.split("/")
    if len(p) != 3:
        return False
    if not (p[0].isdigit() and p[1].isdigit() and p[2].isdigit()):
        return False
    return 1 <= int(p[0]) <= 31 and 1 <= int(p[1]) <= 12

print(date_ok("12/06/1886"), date_ok("6/13/1886"), date_ok("today"))
---
True False False
```

::: What does it let through all the same?
= 31/02/2025. So there's still something to do
:::

## Your bottle post

Pack a message into **one** string: name, position, date, number of people on board, separated by a sign you choose. Write a program that packs, and one that unpacks and says a proper sentence. What happens if someone uses your separating sign in their name? Find a solution.
