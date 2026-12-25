## The bus is cancelled if…

A school board’s rule on a winter morning might be: “Buses are cancelled if there is freezing rain **or** (the snow is deeper than 15 cm **and** the plough hasn’t come).” You understand that without thinking. A computer needs the same sentence with the brackets in the right place.

| Word | True when | Everyday trap |
| AND | both are true | “Bring milk and eggs” sounds like adding, but AND is *stricter* |
| OR | at least one is true, or both | in daily life “soup or salad” means only one |
| NOT | the thing is false | “not all” isn’t “none” |

## The three gates

!gate AND OR NOT | The output is 1 when the gate “lets through”.

## A truth table without gaps

With two inputs there are 4 rows, with three inputs 8. Don’t collect the rows at random. **Count in binary** and none can go missing.

Freezing rain R, deep snow S, plough has come P. Cancelled = R OR (S AND NOT P).

| R | S | P | NOT P | S AND NOT P | Cancelled |
| 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 | **1** |
| 0 | 1 | 1 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 | **1** |
| 1 | 0 | 1 | 0 | 0 | **1** |
| 1 | 1 | 0 | 1 | 1 | **1** |
| 1 | 1 | 1 | 0 | 0 | **1** |

The two columns in the middle are the secret. Work out one small step in each column, and you never have to hold the whole expression in your head.

## The same rule in Python

```py
rain = False
snow = 22
plough = False
if rain or (snow > 15 and not plough):
    print("Buses are cancelled")
else:
    print("Buses are running")
---
Buses are cancelled
```

Without brackets Python does **not** first, then **and**, then **or**, a bit like × before +. Here you’d get the same result, but write the brackets anyway. The next reader will be thankful.

## A condition that is always true

```py
day = "Monday"
if day == "Saturday" or "Sunday":
    print("Sleep in!")
---
Sleep in!
```

On a Monday! Python reads it as (day == "Saturday") or ("Sunday"), and a piece of text that isn’t empty counts as True. Each side of *or* has to be a complete question: <!--wrong-->

`if day == "Saturday" or day == "Sunday":`

Shorter: `if day in ("Saturday", "Sunday"):`

## Turning a condition around

::: The opposite
? You may skate if (age >= 6 and helmet). Who may **not** skate?
Someone who is too young **or** has no helmet
AND becomes OR, and each part is turned around
= age < 6 or not helmet
:::

Test it with one child: 9 years old, no helmet. The first rule says no. The turned rule says yes, this child may not skate. They agree.

## From words to logic: a class set

Translate these three, and build a truth table for the last one.

1. A student may leave early with a note from home, or if they’re 18.
2. The furnace runs if it’s cold, but not while a window is open.
3. The alarm rings if the door opens while the alarm is on, unless the right code is typed.

Compare with a partner. If your tables differ, don’t argue about the symbols. Find the **row** where you disagree and ask what *should* happen there. That is how teams find gaps in a rule before it goes into the software.
