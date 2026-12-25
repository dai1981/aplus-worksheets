## A phone number is not a number

You would never add two phone numbers or work out their average. That is the test: **if maths on it makes no sense, store it as a string**.

| Value | Type | Why |
| 416-555-0142 | str | nobody calculates with it, and it has hyphens |
| P0T 2E0 (a postal code) | str | letters and digits, and a space |
| 007, a locker | str | as an int it would become 7 |
| 28 students | int | you can’t have half a student |
| −31.5 °C | float | it has decimals |
| Is the bus late? | bool | only True or False |

## The bug that everybody meets once

```py
# input: 4
# input: 3
home = input("Home goals: ")
away = input("Away goals: ")
print(home + away)
print(int(home) + int(away))
---
43
7
```

input() always hands you text, even when the user types digits. With text, + means *join*. Convert it as soon as it comes in, and you won’t have to think about it again:

`goals = int(input("Goals: "))`

| Cast | Result | Careful |
| int("12") | 12 | int("12.5") crashes |
| float("12.5") | 12.5 | float("12,5") crashes: no comma |
| int(7.9) | 7 | it cuts, it doesn’t round |
| str(2026) | "2026" | now you can join it to other text |

## Take a postal code apart

The first letter of a Canadian postal code tells you the region. K, L, M, N and P are the ones in Ontario.

!cells P 0 T ␣ 2 E 0 | The fourth place holds a space. It counts, too.

```py
code = "P0T 2E0"
print(code[0])
print(code[0:3])
print(code[4:])
print(len(code))
print(code[0] in "KLMNP")
---
P
P0T
2E0
7
True
```

Think of the index as **the number of steps from the start**. The first character is 0 steps away. In code[0:3] the 3 says where to *stop*, so you get the places 0, 1 and 2. A quick check: 3 − 0 = 3 characters.

::: Count before you slice
? place = "Moosonee". What is place[2:5]?
M is 0, o is 1, o is 2, s is 3, o is 4
Take 2, 3 and 4, and stop before 5
= oso
:::

## Tidy up what people type

One person writes “ p0t2e0 ”, another “P0T 2E0”. To a computer they are different.

```py
typed = "  p0t2e0 "
c = typed.strip().upper()
if len(c) == 6:
    c = c[:3] + " " + c[3:]
print(c)
print("Québec" == "Quebec")
---
P0T 2E0
False
```

The last line is worth a thought. In a bilingual country, é is not an e with a decoration. If your program removes the accents from names such as *Zoé* or *Benoît*, it has changed somebody’s name.

## Strings don’t change

```py
team = "marlies"
team.upper()
print(team)
team = team.upper()
print(team)
---
marlies
MARLIES
```

team.upper() makes a **new** string. If you don’t store it, it’s gone.

## Challenge

Ask for a full name and print the initials: “Nadia Okpik” → N.O. You need the first character, find(" ") to look for the space, and one more index. Then test it with a name in three parts. Does it still do the right thing? If not, who would be annoyed by your program?
