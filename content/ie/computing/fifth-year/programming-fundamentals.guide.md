## A ferry with sixty places

A car ferry carries 60 cars. On a fine Sunday 230 are waiting. How many full trips are there, and how many cars are left for the last one? Two operators answer both questions.

```py
PLACES = 60
cars = 230
full = cars // PLACES
rest = cars % PLACES
print(full, "full trips and", rest, "cars left over")
print(cars / PLACES)
---
3 full trips and 50 cars left over
3.8333333333333335
```

The ordinary division gives 3.83 trips, and no captain sails 0.83 of a trip. `//` tells you how often it fits. `%` tells you what remains. You will need `%` far more often than you think: is a number even, which day is it in 100 days, whose turn is it in a game with four players?

`PLACES` is written in capitals. This is an agreement between programmers and means **constant**: please do not change it further down. Python would not stop you.

## Three shapes, no more

Every algorithm can be built from three constructs. The Leaving Certificate asks you to recognise them and to use them.

| Construct | Question behind it | In Python |
| sequence | what comes next? | one line under the other |
| selection | which way? | if, elif, else |
| iteration | again? | for, while |

**Selection** looks harmless and is full of traps. Python goes from top to bottom and takes the *first* branch that is true. The rest is not even read.

```py
def ticket(age):
  if age >= 66:
    return "free"
  elif age >= 18:
    return "adult"
  elif age >= 5:
    return "child"
  else:
    return "free"

print(ticket(70), ticket(18), ticket(17), ticket(4))
---
free adult child free
```

Now turn the order round in your mind, with `age >= 5` at the top. Then everybody from 5 to 105 would be a child.

## for or while?

- **for**: you know beforehand how often, or you go through a collection.
- **while**: you know only what has to happen before it stops.

```py
def read_places():
  number = -1
  while number < 1:
    text = input("How many places? ")
    if text.isdigit():
      number = int(text)
  return number
```

A *while* needs three things: a start value, a condition, and something inside that changes. If the third is missing, it runs for ever. Ctrl + C gets you out.

`range(2, 7)` gives 2, 3, 4, 5, 6. The stop value is a fence and not the last sheep. There are 7 − 2 = 5 of them.

::: Loops inside loops
? How many lines are printed?
for row in range(4):, and inside it for seat in range(6): print(row, seat)
The inner loop runs completely, 6 times, for each of the 4 rows.
4 × 6 = 24
= 24 lines
:::

## Comparing and joining

`=` gives a value. `==` asks a question. That slip is the most frequent in the whole language, and inside an *if* Python at least complains.

With **and** both parts have to be true, with **or** one is enough. A classic error:

```py
colour = "red"
if colour == "blue" or "green":
  print("sea")
---
sea
```

Why does it print *sea* for red? Because Python reads `(colour == "blue") or ("green")`, and a text that is not empty counts as true. You have to write the question out in full: `colour == "blue" or colour == "green"`.

## Order of the operators

First brackets, then `**`, then `*  /  //  %`, then `+  -`, then comparisons, then `not`, `and`, `or`. If you have to think about it, put brackets. They cost nothing, and the next reader will thank you.

## In the exam room

The Leaving Certificate paper is sat at a computer, and in the programming section you change and extend a given program. So practise **reading** foreign code as much as writing your own. Run it first, exactly as it is. Then change *one* thing, run it again, and save before you go on. A small step that works earns more than a big one that does not start.

## Check yourself

1. What do `47 // 6` and `47 % 6` give?
2. What is printed by `for i in range(10, 0, -3): print(i)`?
3. Today is Tuesday. Which day is it in 100 days, and which operator tells you?

*Answers: 1. 7 and 5. 2. 10, 7, 4, 1. 3. Thursday: 100 % 7 leaves 2.*
