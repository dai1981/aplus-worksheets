## Cut between the letters

Imagine the numbers not *on* the letters, but **between** them, like the marks on a ruler.

!draw 440 116 ; r 50 30 56 46 L+K 0 ; r 106 30 56 46 L+K 0 ; r 162 30 56 46 Y+K 0 ; r 218 30 56 46 Y+K 0 ; r 274 30 56 46 Y+K 0 ; r 330 30 56 46 L+K 0 ; t 78 61 "S" 22 ; t 134 61 "K" 22 ; t 190 61 "Y" 22 ; t 246 61 "L" 22 ; t 302 61 "I" 22 ; t 358 61 "N" 22 ; t 50 98 "0" 15 ; t 106 98 "1" 15 ; t 162 98 "2" 15 R ; t 218 98 "3" 15 ; t 274 98 "4" 15 ; t 330 98 "5" 15 R ; t 386 98 "6" 15 | [2:5] cuts at mark 2 and at mark 5. What lies between them is YLI.

```py
w = "SKYLIN"
print(w[2:5])
print(w[:3])
print(w[3:])
print(w[-2:])
print(w[::-1])
---
YLI
SKY
LIN
IN
NILYKS
```

::: How long is a slice?
? `w[a:b]` has how many letters?
= b − a. Check: 5 − 2 = 3
:::

::: Get out the year
? `d = "24/12/2026"`. How do you get "2026", and how the month?
= `d[6:]` or `d[-4:]`, and `d[3:5]`
:::

## Strings can’t be changed

```text
name = "Bill"
name[0] = "W"      → TypeError
```

You have to build a **new** one: `name = "W" + name[1:]`. That is why `name.upper()` on its own has no effect: you have to keep the result.

::: What does it print?
? `s = "hi"`, `s.upper()`, `print(s)`
= hi. Right: `s = s.upper()`
:::

## The most useful tools

| | On "  Tea, please " | Gives |
| `.strip()` | removes spaces at the edges | "Tea, please" |
| `.lower()` / `.upper()` | | "  tea, please " / "  TEA, PLEASE " |
| `.replace("Tea", "Milk")` | | "  Milk, please " |
| `.split(",")` | a list | ["  Tea", " please "] |
| `.find("a")` | the first place, or −1 | 4 |

```py
answer = "  yes "
if answer.strip().lower() in ["yes", "y"]:
    print("OK")
line = "Leeds,Hull,York"
towns = line.split(",")
print(towns[1], len(towns))
print("-".join(towns))
---
OK
Hull 3
Leeds-Hull-York
```

## Through a string with a loop

```py
text = "Wigan Pier"
vowels = 0
for ch in text.lower():
    if ch in "aeiou":
        vowels = vowels + 1
print(vowels)

back = ""
for ch in "stressed":
    back = ch + back
print(back)
---
4
desserts
```

::: Why does the word turn round?
? What is in *back* after three letters?
s; ts; rts
= Each new letter is put in **front**
:::

## Types: three classics that go wrong

::: What does it print, or why does it crash?
? a) `print("2" + "2")` b) `print("2" * 3)` c) `print("Age: " + 13)`
= a) 22 b) 222 c) TypeError: text + number. Use `"Age: " + str(13)`, or a comma
:::

| Casting | Works | Crashes |
| `int("42")` | 42 | `int("4.2")`, `int("four")` |
| `float("4.2")` | 4.2 | `float("4,2")` |
| `str(42)` | "42" | never |
| `int(4.9)` | 4: it *cuts off* | |

::: From "4.2" to 4?
= `int(float("4.2"))`: from the inside out
:::

```py
print(type(3), type(3.0), type("3"), type(3 > 2))
print(10 / 5, 10 // 5)
print("10" < "9", 10 < 9)
---
<class 'int'> <class 'float'> <class 'str'> <class 'bool'>
2.0 2
True False
```

::: Why is "10" smaller than "9"?
= As text it is compared like in a dictionary: letter by letter, and "1" comes before "9"
:::

## f-strings: neat output

```py
name = "Nia"
cost = 7.5
print(f"{name} owes £{cost:.2f}")
print(f"{3:02d}:{7:02d}")
---
Nia owes £7.50
03:07
```

`.2f` means two decimal places, `02d` two digits, filled up with noughts.

## Check a postcode

::: Think first
? A rough test for *LS1 4DY*: 6 to 8 characters, the last three are digit, letter, letter. How do you test this?
= `p[-3].isdigit() and p[-2:].isalpha()`, plus the length
:::

```py
def looks_ok(p):
    p = p.strip().upper()
    return 6 <= len(p) <= 8 and p[-3].isdigit() and p[-2:].isalpha()

print(looks_ok("ls1 4dy"), looks_ok("12345"), looks_ok("M1 1AE"))
---
True False True
```

::: Does "looks OK" mean that it exists?
= No. **Validation** only checks whether it is *sensible*. Whether it is *true* would have to be looked up
:::
