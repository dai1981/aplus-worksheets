## A form that nobody can fill in

A club asks for name, date of birth, member number and fee. On the first evening it goes wrong four times: *O'Connor* is refused, *007* becomes 7, *12/03* could be March or December, and $12,50 crashes the program. All four are questions of **data types**.

| Field | Type | Why |
| name | str | any letters, macrons, ', - |
| member number | str | zeros at the front have to stay |
| fee | float, or cents as int | you do sums with it |
| has paid | bool | only yes or no |
| number of children | int | half a child does not turn up |

::: Dates
? In which order do you store dates as text so that they sort correctly by themselves?
= Year, month, day: 2026-03-12. With the day in front, 01-12 would come before 02-01
:::

## Casting

```py
print("7" + "4", int("7") + int("4"))
print(str(7) * 3)
print(int(8.99), round(8.99))
print(bool(0), bool("0"))
---
74 11
777
8 9
False True
```

::: The last line
? Why is *bool("0")* true?
= Every text that is not empty counts as true, even the text "0". Never turn an answer into bool like this. Compare: *answer == "yes"*
:::

## Money and the missing cent

```py
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
cents = 10 + 20
print(cents == 30)
---
0.30000000000000004
False
True
```

A float cannot hold 0.1 exactly, just as you cannot write one third exactly as a decimal. So count money in **cents** as int, and put the point in only when you show it.

## Slices, seen as cuts

!cells k e r e r ū | Six letters, seven places where you can cut

::: Cut
? word = "kererū". What are word[1:4], word[:2], word[-2:], word[::2]?
= ere. ke. rū. krr (every second one)
? What does word[2:2] give?
= Nothing: the empty text "". No error
? And word[9]? word[2:9]?
= *IndexError*. But the slice is forgiving: rerū
:::

## The tools

| Write | "  Te Anau " gives |
| s.strip() | "Te Anau" |
| s.lower() | "  te anau " |
| s.replace(" ", "") | "TeAnau" |
| s.split() | ["Te", "Anau"] |
| s.find("A") | 5 |

They give back something **new**. If you want to keep it, put it into a variable.

## Take a row apart

```py
row = "2026-01-14;Te Anau;18.5"
day, place, temp = row.split(";")
month = int(day[5:7])
print(place.upper(), month, float(temp) + 1)
---
TE ANAU 1 19.5
```

This is how most measurements arrive: as text. Reading it in is half the program.

## Letters are numbers

```py
code = "K7Q"
total = 0
for ch in code:
    if ch.isdigit():
        total = total + int(ch)
    else:
        total = total + ord(ch) - 64
print(total, total % 10)
---
35 5
```

K is the 11th letter, Q the 17th: 11 + 7 + 17 = 35. The last figure can be hung on as a **check digit**: K7Q-5. Whoever types K7O-5 is found out, because O is 15, and the sum is 33.

::: Does it find everything?
? What if somebody types Q7K-5?
= The same sum, so it is not noticed. To catch swaps, multiply by the place: 1st × 1, 2nd × 2, 3rd × 3
:::

## At home

Which forms refuse somebody in your family? What happens with a macron, a space, a name of only one letter, two family names? Collect three examples and say for each what the programmer took for granted.

## Try it yourself

1. Turn "14/01/2026" into "2026-01-14".
2. Find out whether a text is the same backwards, ignoring spaces and capitals.
3. Write *is_valid_time("23:59")*. How many tests do you need before you believe it?
