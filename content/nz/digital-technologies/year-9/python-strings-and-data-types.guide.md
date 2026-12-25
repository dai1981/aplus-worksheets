## The macron problem

A computer program for a school list turned *Wānaka* into *W?naka*, and *Pākehā* into *P?keh?*. Whoever wrote it had thought that there are only 26 letters. In Python 3, text is **Unicode**, and a macron is simply part of a letter.

```py
town = "Wānaka"
print(len(town))
print(town[1])
print(town.upper())
---
6
ā
WĀNAKA
```

## Counting between the letters

!cells W ā n a k a | The index stands under each letter

A **slice** *[start:stop]* takes from *start* up to **just before** *stop*. It helps to imagine that you cut **between** the letters.

::: Cut it
? What are town[0:2], town[2:], town[:3] and town[-1]?
= Wā. naka. Wān. a
? How long is town[1:5]?
= 5 − 1 = 4. Stop minus start is always the length
:::

## Text does not change

::: A line that does nothing
? *name = "hemi"*, *name.upper()*, *print(name)*. What do you see?
= hemi. The new text was made and thrown away. You have to keep it: *name = name.upper()*
:::

And *name[0] = "H"* does not work at all: *TypeError*. Strings are fixed. You build a new one: *"H" + name[1:]*.

## Four types and how to get from one to the other

| From | To | Write | Get |
| "42" | int | int("42") | 42 |
| "3.5" | float | float("3.5") | 3.5 |
| 42 | str | str(42) | "42" |
| 3.9 | int | int(3.9) | 3 |

::: Careful
? What is *int(3.9)*? And *int("3.9")*?
= 3: it cuts off and does not round. The second one crashes with a *ValueError*, because "3.9" is not a whole number. *int(float("3.9"))* works
? What do `"5" + "3"` and `"5" * 3` give?
= "53" and "555"
:::

## A phone number is not a number

::: Which type?
? *Phone number 021 555 0142. Postcode 0632. Price. Number of sheep. "Has paid".*
= str, because of the 0 at the front, and because nobody ever adds phone numbers. str, for the same reason: as an int, 0632 becomes 632 and that is another place. float. int. bool
:::

A rule: **if you would never do sums with it, it is text**.

## Check before you trust

```py
code = "0632"
if code.isdigit() and len(code) == 4:
    print("Looks like a postcode")
else:
    print("Try again")
---
Looks like a postcode
```

It *looks* like one. Whether it exists, only a list can tell. The first is called **validation** and the second needs **verification**, for instance a parcel that arrives.

## Going through a word

```py
word = "whakawhanaungatanga"
vowels = 0
for letter in word:
    if letter in "aeiou":
        vowels = vowels + 1
print(len(word), vowels)
---
19 8
```

::: Spot the gap
? For which te reo words does this program count wrongly?
= For those with ā, ē, ī, ō, ū. Add them: *"aeiouāēīōū"*. And capital letters: use *letter.lower()*
:::

## Neat output

```py
name = "Mere"
price = 7.5
print(f"{name} owes ${price:.2f}")
---
Mere owes $7.50
```

The *f* in front lets you put variables in curly brackets. *:.2f* means two places after the point.

## At home

Is there a form or an app that cannot cope with your name, or with the name of your street, marae or school? Macrons, hyphens, one-letter names, very long names? Write to them, politely, and say which data type they should have used. This is a real bug and it is about real people.

## Try it yourself

1. Is a word the same backwards? *(word == word[::-1])* Try it with *ara* and *kea*.
2. From "Smith, Aroha" make "Aroha Smith". (Look up *split*.)
3. Count the words in a sentence. What does your program do with two spaces in a row?
