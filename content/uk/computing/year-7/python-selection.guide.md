## The colon and the step to the right

```py
temp = 3
if temp < 5:
    print("Gloves!")
print("Off to school")
---
Gloves!
Off to school
```

Two things decide everything: the **colon** at the end of the *if* line, and the **indentation**. What is indented belongs to the *if*. What is not is done in any case.

::: Change one number
? What appears when temp is 12?
= Only *Off to school*
:::

## One = or two?

- `=` **gives**: temp = 3 means "put 3 into temp".
- `==` **asks**: temp == 3 means "is it 3?" The answer is True or False.

```py
lives = 0
print(lives == 0)
print(lives != 0)
print(lives >= 0)
---
True
False
True
```

::: Read aloud
? How do you say `!=` and `<=`?
= "is not equal to" and "is at most"
:::

## The staircase: if, elif, else

A leisure centre: under 5 free, under 16 £2.50, from 65 on £3, all others £4.80.

```py
age = 14
if age < 5:
    price = 0
elif age < 16:
    price = 2.50
elif age >= 65:
    price = 3
else:
    price = 4.80
print(price)
---
2.5
```

Python goes down the stairs, and gets off at the **first** door that is open. That’s why the second line does not need to say "from 5 on *and* under 16". Whoever is under 5 has long since got off.

::: Who pays what?
? 4, 5, 16, 65
4 < 5; 5 < 16; 16: neither, so else; 65 ≥ 65
= 0, 2.5, 4.8, 3
:::

::: Doors in the wrong order
? What if `age < 16` stands at the top, before `age < 5`?
= A three-year-old pays £2.50. The door for under-fives is never reached
:::

## elif or a new if?

```py
mark = 85
if mark >= 80:
    print("Excellent")
if mark >= 60:
    print("Pass")
---
Excellent
Pass
```

::: Why are there two lines?
= Two separate questions, two answers. With `elif` instead of the second `if` only *Excellent* would appear
:::

## and, or, not

```py
day = "Sat"
rain = False
if (day == "Sat" or day == "Sun") and not rain:
    print("Car boot sale is on")
else:
    print("No sale")
---
Car boot sale is on
```

::: The mistake that nearly everybody makes once
? `if day == "Sat" or "Sun":` What is wrong with it?
= Python reads it as *(day == "Sat") or ("Sun")*. A text that is not empty counts as true, so the condition is **always** true. You must write *day ==* twice
:::

## input gives you text

```py
# input: 9
guess = int(input("Number? "))
if guess == 9:
    print("Found it!")
elif guess < 9:
    print("Too low")
else:
    print("Too high")
---
Found it!
```

::: Without int
? What would `guess == 9` be if you typed 9, but had left out `int(…)`?
= False: "9" is a text, 9 is a number
:::

## Build it: rock, paper, scissors

There are nine combinations. Do you need nine ifs?

```py
a = "rock"
b = "scissors"
if a == b:
    print("Draw")
elif (a == "rock" and b == "scissors") or (a == "scissors" and b == "paper") or (a == "paper" and b == "rock"):
    print("A wins")
else:
    print("B wins")
---
A wins
```

::: Why are three cases enough?
= First we get rid of all the draws. Then we list only the three ways in which A wins. Everything that is left over must be B
:::

::: Test plan
? Which combinations do you try at the least?
= One draw, all three wins for A, and one win for B
:::
