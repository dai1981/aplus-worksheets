## Your cousin gets hold of the keyboard

You wrote a program that asks for a quantity. You type 3 and it works. Your cousin types "three", then −2, then nothing at all, then 9999999. A **robust** program survives your cousin. This unit is about two things: refusing nonsense (*validation*) and looking for mistakes before others do (*testing*).

## Six checks from the syllabus

| Check | Asks | Example |
| presence | is there anything at all? | the name may not be empty |
| length | right number of characters? | a mobile number has 8 |
| range | between the limits? | a month from 1 to 12 |
| format | right pattern? | S1234567D: letter, 7 digits, letter |
| existence | is it known? | the class is in the class list |
| check digit | does the last sign fit? | barcode, NRIC letter |

You often need more than one, and the **order** counts. Test presence first and the range last, since you can only compare a number after you know that it is one.

```py
def check_month(text):
  if text == "":
    return "nothing entered"
  for ch in text:
    if ch not in "0123456789":
      return "digits only"
  if int(text) < 1 or int(text) > 12:
    return "from 1 to 12"
  return "ok"

for t in ("", "May", "13", "7"):
  print(t, "->", check_month(t))
---
 -> nothing entered
May -> digits only
13 -> from 1 to 12
7 -> ok
```

A message like "from 1 to 12" helps the person. "Invalid input" does not.

Validation cannot know whether something is **true**. If you were born in July and type 8, every check is passed.

## Choosing test data

K349 names three kinds:

- **normal**: ordinary data that must be accepted
- **error**: data that must be refused
- **boundary**: data at the edge of what is allowed

The questions above split the second kind once more: *invalid* means the right type but outside the range, *erroneous* means the wrong type. In a K349 answer both are "error" data.

::: A mark from 0 to 10
? Suggest test data and say what should happen.
normal: 6, accepted
boundary: 0 and 10, accepted
error: 11, −1 and "ten", refused
= Three kinds, each with an expected result
:::

Always write down what you **expect** before you run the test. Otherwise any result looks plausible.

Why do boundaries deserve so much attention? Because of one tiny sign.

```py
def accept_a(n):
  return n > 0 and n < 10

def accept_b(n):
  return n >= 0 and n <= 10

for n in (6, 0, 10, 11):
  print(n, accept_a(n), accept_b(n))
---
6 True True
0 False True
10 False True
11 False False
```

With 6 and 11 alone you would never notice that version a is wrong.

## Three kinds of errors

- **Syntax error**: Python cannot read the line, for example a missing colon. The program does not start.
- **Run-time error**: it starts and then crashes, for example when dividing by 0.
- **Logic error**: it runs to the end and gives a wrong answer. Python says nothing. Only testing finds it.

## Finding the place

The syllabus lists ways to hunt a bug. They fit together like this:

1. **Print inspection**: put `print(total)` in the loop and watch.
2. **Backtracking**: start at the wrong output and walk back to the line where the value was still right.
3. **Comment out** a part with `#`. Is the error gone? Then it was there.
4. **Incremental testing**: write five lines, test, write five more. Then the bug can only be in the last five.

A trace table does the same on paper.

## Written for people

A program is read more often than written. Meaningful names, comments that say *why*, functions with one job each, and an indentation that shows the structure make the next change easy. The next reader is often you, in three months.

## Break it on purpose

Swap programs with a friend. You win a point for each input that makes the other program crash or accept nonsense. Then write the check that would have saved it.
