## The fire danger sign

At the side of the road in summer there's a sign like half a clock. The hand points to *Moderate, High, Extreme* or *Catastrophic*. Behind it is a program that does **two** things, always in the same order: first work out the number, **then** decide.

```blocks
set danger to 20
change danger by 15
if danger > 23 then
  say "High"
else
  say "Moderate"
| First change, then ask. (The numbers here are simplified.)
```

::: What does it say?
? At the start 20, that's under 24!
20 + 15 = 35. Is 35 more than 23? Yes.
= *High*. Whoever checks with the **old** value gives a false all-clear
:::

## Several levels: a ladder

```blocks
if danger > 99 then
  say "Catastrophic"
else
  if danger > 49 then
    say "Extreme"
  else
    if danger > 23 then
      say "High"
    else
      say "Moderate"
| Top down: the first question that's true wins.
```

::: Go down the ladder
? a) 100 b) 50 c) 23 d) 99
= a) Catastrophic b) Extreme c) Moderate d) Extreme
:::

## The wrong way round

::: Find the bug
? Somebody has written the ladder from the bottom up: first *if danger > 23 → "High"*, only then *> 49*, then *> 99*. The value is 120.
120 is more than 23, so it stops straight away.
= It says *High* on the most dangerous day of the year. The **strictest** question belongs at the top
:::

## Separate ifs aren't a ladder

Three *ifs* one below the other, each on its own: then **all** are asked. At 120 the sign says *High*, *Extreme* and *Catastrophic*, one after another. Sometimes you want that (a list of all warnings). For a sign you don't.

## Test table before you publish

| Test | Expect | Why this number? |
| 23 | Moderate | just below |
| 24 | High | just over |
| 49, 50 | High, Extreme | next edge |
| 99, 100 | Extreme, Catastrophic | last edge |

Fill in *Expect* **before** you run it. Otherwise you'll believe whatever the machine says.

::: And what's missing here?
= What happens with −5, or if the sensor sends nothing? A careful programmer thinks of that, too
:::

## Asking and answering

*ask "How many litres of water have you got?"* → *answer*. In summer: *if answer < 3 then say "Take more!"*

::: And if someone types *two*?
= The program can't compare a word with 3. It needs a check: is it a number?
:::

## Design your own sign

Take something from your surroundings with at least **four** levels: the river height at the bridge, the UV index, the noise in the classroom, the number of jumpers in lost property. Write the ladder, the test table with all edges, and then swap with somebody. Can they find a number for which your sign says something silly?
