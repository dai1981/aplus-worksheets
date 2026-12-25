## Look it up, do not count

In a list you ask "what is at place 2?" In real life you ask "how much is the laksa?" A **dictionary** answers the second kind of question. It joins a **key** to a **value**.

```py
menu = {"laksa": 5.5, "satay": 9.0}
menu["ice kachang"] = 3.0
print(menu["laksa"])
menu["satay"] = 9.5
menu["popiah"] = 2.2
print(len(menu), "popiah" in menu, 9.5 in menu)
---
5.5
4 True False
```

- Square brackets with the key read the value.
- An assignment changes the value if the key exists. If not, it adds a new pair.
- `in` looks at the **keys** only. That is why the price 9.5 is "not in" the menu.
- A key that does not exist stops the program with a *KeyError*. Ask with `in` first.

Each key appears once. Two customers with the name Mei? Then the name is a bad key, take the member number.

## The pattern you will need most: counting

How often does each letter, vote or drink appear?

```py
votes = ["kopi", "teh", "kopi"]
votes = votes + ["milo", "teh", "kopi"]
count = {}
for v in votes:
  if v in count:
    count[v] = count[v] + 1
  else:
    count[v] = 1
for v in count:
  print(v, count[v])
---
kopi 3
teh 2
milo 1
```

The `else` is the important line. The first time a word appears, there is no old number to add to.

## Inside and outside a function

::: Which x?
? x = 4, then def f(n): return n + x, then x = 7. What is f(11)?
f does not make its own x, so it uses the global one
it looks when it is *called*, not when it is defined
at that moment x is 7
= 18
:::

::: With global
? x = 10. The function says global x and x = x + 9. It is called twice.
10 + 9 = 19
19 + 9 = 28
= x is 28
:::

Without the word `global`, the line `x = x + 9` in a function would even crash (*UnboundLocalError*). Python sees the assignment, decides that x is local, and finds no value in it.

## Text algorithms: one skeleton, many uses

The syllabus wants you to write these **without** the ready-made methods. That sounds like a lot, but it is always the same skeleton:

1. an empty result
2. a loop over the characters
3. a decision
4. add something to the result

| Goal | Start | In the loop |
| delete all "l" | "" | if ch != "l": out = out + ch |
| count the vowels | 0 | if ch in "aeiou": n = n + 1 |
| reverse | "" | out = ch + out |

Only one detail makes the last row special: the new letter goes to the **front**.

## Splitting a text yourself

"Mei,Ravi,Siti" should become a list. Collect letters in a pocket. When a comma comes, empty the pocket into the list.

```py
def split_at(text, mark):
  parts = []
  pocket = ""
  for ch in text:
    if ch == mark:
      parts.append(pocket)
      pocket = ""
    else:
      pocket = pocket + ch
  parts.append(pocket)
  return parts

print(split_at("Mei,Ravi,Siti", ","))
---
['Mei', 'Ravi', 'Siti']
```

Why the `append` after the loop? There is no comma behind Siti. Without this line she would stay in the pocket for ever. It is the most frequently forgotten line of the whole unit.

Notice as well that the function takes the separator as a parameter. The same code now splits "12:45" at the colon. The syllabus calls this step **generalisation**: from one solution to a family of problems.

## Searching inside a text

To find "an" in "banana", compare slices of the same length: `text[i:i+2] == "an"`. The last start is `len(text) - 2`. Try it on paper: it is found at 1 and at 3.

## Now you

Write `initials(name)`, so that "tan mei ling" gives "TML". Use `split_at` with a space and then the first character of each part. What does your function do with two spaces in a row?
