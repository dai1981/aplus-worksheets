## Fire danger today

At the edge of the forest stands a big half circle with a needle: low, moderate, high, very high, extreme. Behind it is a number and a row of questions. Here is a simple one:

```py
index = 27
if index >= 38:
    print("very high")
elif index >= 24:
    print("high")
elif index >= 10:
    print("moderate")
else:
    print("low")
---
high
```

(The real limits depend on what is growing there.)

27 is also ≥ 10. All the same, *moderate* is not printed. Python goes down from the top and takes **the first door that opens**. The others are not even looked at.

::: Three days
? What comes out for 38, 37 and 9?
= very high (because of the = in >=). high. low
:::

## Wrong way round

::: What is wrong here?
? *if index >= 10: moderate, elif index >= 24: high, elif index >= 38: very high.* Test it with 50.
= 50 >= 10 is true at once: "moderate". On the most dangerous day of the year! With >= the biggest limit must come first
:::

## elif is not "another if"

```py
points = 80
if points >= 50:
    print("passed")
if points >= 75:
    print("with merit")
---
passed
with merit
```

Two separate questions, so both can be true. With *elif* you would only see "passed".

::: Which do you need?
? *A ferry ticket: baby, child, adult.* / *Badges: "10 books", "a book over 300 pages", "a book in te reo".*
= elif: everybody has exactly one ticket. Separate ifs: one person can earn all three
:::

## One = or two?

| Write | Means |
| size = 5 | put 5 into size |
| size == 5 | is size 5? |
| size != 5 | is size something else? |

## and, or, not

```py
age = 14
has_adult = True
if age >= 16 or (age >= 12 and has_adult):
    print("May go in the kayak")
else:
    print("Not today")
---
May go in the kayak
```

::: Four people
? 16 alone. 12 alone. 11 with an adult. 15 with an adult.
= Yes. No. No. Yes
:::

To ask whether something is between two numbers, write *10 <= x < 24*. Python can do that; many other languages cannot.

## Text is picky

```py
answer = "Yes "
if answer.strip().lower() == "yes":
    print("Great")
else:
    print("OK, not then")
---
Great
```

Without *strip* (removes spaces at the ends) and *lower* (all small letters), "Yes " is not the same as "yes". People type how they like. A good program can cope.

## Choose your tests

For each limit take three numbers: just below, exactly on it, just above.

::: How many tests?
? The fire program has the limits 10, 24 and 38. Which numbers do you try?
= 9, 10, 11, 23, 24, 25, 37, 38, 39. If all nine are right, you can rely on it
:::

And also something silly: −5, or the word *hot*. What **should** happen then? Deciding that is part of the job.

## At home

Write a program that says whether to put the washing out: chance of rain, wind, daylight. Let your family set the limits. As soon as two people disagree over a number, you know why it should stand at the top as a variable and not hidden in the *if*.

## Try it yourself

Ask for the height of a wave in metres and say *flat, small, good, too big for me*. Choose the limits yourself. Then give the program to a friend, who has to try to make it say something wrong.
