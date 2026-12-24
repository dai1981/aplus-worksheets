## Rain at Birdsville

At many outback stations someone's gone out to the rain gauge every morning at nine for more than 100 years, and has written down one number. That's a **list** in a **file**: exactly what this unit's about.

```py
rain = [0.0, 12.4, 0.0, 3.6, 0.0, 0.0, 7.0]
print(rain[1], rain[-1], len(rain))
rain.append(1.2)
print(round(sum(rain), 1), max(rain))
wet = [r for r in rain if r > 0]
print(len(wet), "wet days")
---
12.4 7.0 7
24.2 12.4
4 wet days
```

::: Which index?
? a) the third entry b) the last one, two ways c) the first three
= a) *rain[2]* b) *rain[-1]* or *rain[len(rain) − 1]* c) *rain[:3]*
:::

::: On which day did most rain fall?
= *rain.index(max(rain)) + 1*: the 2nd day. The + 1 is because people start at 1
:::

## Change it while you count? No.

```py
a = [0, 0, 5, 0]
for x in a:
    if x == 0:
        a.remove(x)
print(a)
---
[5, 0]
```

One zero has survived! While you're walking through the list, it moves up under your feet. Build a **new** list instead, like *wet* above.

## Lists in a list

| | Mon | Tue | Wed |
| Birdsville | 0 | 12 | 3 |
| Bedourie | 5 | 0 | 0 |

```py
t = [[0, 12, 3], [5, 0, 0]]
print(t[0][1])
print([sum(row) for row in t])
print([t[0][c] + t[1][c] for c in range(3)])
---
12
[15, 5]
[5, 12, 3]
```

First the **row**, then the **column**.

::: What's what?
? a) *t[1][0]* b) *len(t)* c) *len(t[0])*
= a) 5: Bedourie on Monday b) 2 rows c) 3 columns
:::

## Off into the file

When the program ends, the list's gone. The file stays.

```py
f = open("rain.txt", "w")
for r in [0.0, 12.4, 3.6]:
    f.write(str(r) + "\n")
f.close()

total = 0
f = open("rain.txt", "r")
for line in f:
    total += float(line.strip())
f.close()
print(total)
---
16.0
```

| Mode | What happens |
| "r" | read; error if it doesn't exist |
| "w" | write; **what was in it before is deleted!** |
| "a" | append at the end |

::: Which mode?
? Every day one number's to be added.
= "a". With "w", 100 years of rain would be gone in a moment
:::

::: What are *str*, "\n", *strip* and *float* good for?
= A file only knows text. *str* on the way out, *float* on the way in. "\n" makes a new line, *strip* takes it off again
:::

## Close the gate

Without *close()* the last lines may still be in the buffer and never arrive. It's easier like this; it closes by itself, even after an error:

```py
with open("log.txt", "w") as f:
    f.write("9 am: 4 mm\n")
with open("log.txt", "a") as f:
    f.write("10 am: 0 mm\n")
with open("log.txt") as f:
    print(len(f.readlines()))
---
2
```

## Several things per line

*Birdsville,12,3* → *line.strip().split(",")* → a list of three texts. That's how CSV files work.

::: What goes wrong?
? *parts = "Birdsville,12,3".split(",")* and *parts[1] + parts[2]*
= "123": two texts. *int(...)* around each of them
:::

## Your rain gauge

Cut a bottle open, turn the top round as a funnel, stick a ruler on. Measure for two weeks and write a program that appends the day and the value, and when asked shows the total, the wettest day and the longest dry spell. Test it with an empty file and with a line where someone's written *a bit*.
