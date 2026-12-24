## The batting order

```py
team = ["Ash", "Beth", "Meg", "Ellyse"]
print(team[0])
print(team[3])
print(len(team))
---
Ash
Ellyse
4
```

Counting starts at **0**. The number says how many you have to **step over**: for the first one, none. That's why the last index is always **one less** than the length.

!cells Ash Beth Meg Ellyse | Below, or above: index 0, 1, 2, 3. There's no 4!

::: What happens with *team[4]*?
= *IndexError: list index out of range*. With *team[-1]* you get the last one, no matter how long the list is
:::

## Changes at the last minute

```py
team = ["Ash", "Beth", "Meg", "Ellyse"]
team.append("Alana")
team.remove("Beth")
team[1] = "Phoebe"
team.insert(0, "Tahlia")
print(team)
---
['Tahlia', 'Ash', 'Phoebe', 'Ellyse', 'Alana']
```

::: Go through it step by step
? After *append*: 5 names. After *remove*: Ash, Meg, Ellyse, Alana. *team[1]* is now ...
= Meg! So **Meg** is replaced by Phoebe. If something's taken out, everybody moves up
:::

## Runs: two ways through

**Only the values:**

```py
runs = [12, 45, 0, 33]
for r in runs:
    if r >= 30:
        print(r)
---
45
33
```

**With the number**, if you need to know **who**:

```py
team = ["Ash", "Beth", "Meg", "Ellyse"]
runs = [12, 45, 0, 33]
for i in range(len(runs)):
    if runs[i] >= 30:
        print(team[i], runs[i])
---
Beth 45
Ellyse 33
```

::: Why isn't *for r in runs* enough here?
= *r* is only 45. It doesn't tell you **which place** it came from
:::

## Best score, by hand

*max(runs)* does it. But you should know how:

```py
runs = [12, 45, 0, 33]
best = runs[0]
for r in runs:
    if r > best:
        best = r
print(best)
---
45
```

::: Why *best = runs[0]* and not *best = 0*?
? Imagine a list of temperatures in Thredbo: *[-3, -8, -1]*
= With 0 at the start nothing would be greater, and the answer would be 0, although it's not even in the list
:::

## What's the average?

*sum(runs) / len(runs)* → 22.5. And if nobody's batted yet? *len* is 0, and you mustn't divide by 0. So first: *if len(runs) > 0*.

## Is it in there?

```py
team = ["Ash", "Beth", "Meg"]
print("Meg" in team)
print("meg" in team)
---
True
False
```

::: Why False?
= Capital M. For Python they're two different names
:::

## Your scoreboard

Two lists: names and points in your favourite sport. Write a program that shows (1) everybody above the average, with names, (2) the best **name**, (3) how many got zero. Then test it with an empty list, with only one player and with two who have the same best score. What does it say in the last case, and is that fair?
