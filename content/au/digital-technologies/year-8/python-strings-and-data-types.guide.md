## Reading a number plate

A string is a row of beads. Every bead has a number, starting at **0**.

!cells W O O M E R A | "WOOMERA" has 7 letters, with the indexes 0 to 6.

```py
place = "WOOMERA"
print(place[0], place[6], place[-1])
print(place[0:3])
print(place[3:])
print(place[::-1])
print(len(place))
---
W A A
WOO
MERA
AREMOOW
7
```

**[a:b]** starts **at** a and stops **before** b. So b − a is the number of letters.

::: What do you get?
? *place = "WOOMERA"*: a) *place[1:4]* b) *place[4:6]* c) *place[2:2]*
= a) OOM b) ER c) nothing: an empty string
:::

::: How do you get at MER?
? M is 3, E is 4, R is 5
= *place[3:6]*
:::

## Beads can't be swapped

*place[0] = "B"* gives a *TypeError*. Strings never change. You thread a **new** chain: *"B" + place[1:]*.

::: Why does nothing happen here?
```py
town = "dubbo"
town.upper()
print(town)
---
dubbo
```
= *upper()* returned a new string, and nobody kept it. Right: *town = town.upper()*
:::

## Tools

| | "  Broken Hill " |
| .strip() | Broken Hill (spaces at the ends gone) |
| .lower() | small letters |
| .replace("Hill", "Bay") | swaps |
| .split() | a list: Broken, Hill |
| .count("l") | 2 |
| "Hill" in ... | True |

## Four kinds of value

| Type | Example | Think of |
| **int** | 42 | counting |
| **float** | 3.5 | measuring |
| **str** | "42" | reading aloud |
| **bool** | True | yes or no |

::: Which type?
? a) number of goals b) postcode c) height in m d) phone number e) has paid
= a) int b) str: Darwin has 0800, and as an int the 0 would be gone c) float d) str e) bool
:::

## + has two faces

```py
print(5 + 3)
print("5" + "3")
print("5" * 3)
print(int("5") + int("3"))
print("Total: " + str(5 + 3))
---
8
53
555
8
Total: 8
```

Turning one type into another is called **casting**.

::: What works, what doesn't?
? a) *int("12")* b) *int("12.5")* c) *float("12.5")* d) *int(12.9)*
= a) 12 b) ValueError c) 12.5 d) 12: it's cut off, not rounded!
:::

## f-strings: fill in the gaps

```py
name = "Mia"
km = 12.3456
print(f"{name} rode {km:.1f} km")
---
Mia rode 12.3 km
```

## Is it a valid postcode?

```py
def ok(code):
    return len(code) == 4 and code.isdigit()

print(ok("2000"), ok("200"), ok("2O00"))
---
True False False
```

::: Why's the last one false?
= It's the letter O, not a nought. *isdigit()* sees that at once, your eye perhaps not
:::

## Secret names

Make a username out of first name, surname and year of birth, but so that nobody can work out the year from it. Use at least *lower*, a slice and *str*. What happens with *Al* (too short for *[0:3]*?), with *O'Brien* and with *van der Berg*? Try all three, and only then say it's finished.
