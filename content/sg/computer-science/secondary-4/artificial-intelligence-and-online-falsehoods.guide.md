## Rambutan or longan?

You could write a rule: "over 25 g means rambutan". But who tells you 25? And what about a small rambutan? With **machine learning** nobody writes the rule. You show the computer many labelled examples, and it works out the answer for a new case from them.

*Artificial intelligence* is the wide word for machines that do things we call intelligent: recognising faces, translating, playing chess. Machine learning is one way to get there.

## Nearest neighbour, step by step

The K349 method is easy to say: **find the most similar known example and copy its label.** "Similar" means *close*, if you draw each fruit as a point.

The distance comes from Pythagoras’ theorem. Mathematicians call it the Euclidean distance:

√((x₂ − x₁)² + (y₂ − y₁)²)

::: From (19, 8) to (31, 13)
? How far?
across: 31 − 19 = 12
up: 13 − 8 = 5
12 × 12 + 5 × 5 = 169
√169 = 13
= 13
:::

::: Classify the new fruit (18, 36)
? P (32, 39) rambutan, Q (11, 26) longan, R (10, 22) longan, S (33, 42) rambutan
P: 14 and 3, squares 196 + 9 = 205
Q: 7 and 10, squares 49 + 100 = 149
R: 8 and 14, squares 64 + 196 = 260
S: 15 and 6, squares 225 + 36 = 261
Q has the smallest sum
= longan, because of Q
:::

**A shortcut:** no roots are needed to find the *nearest*. If 149 is the smallest square, √149 is the smallest distance. Take the root only if the question asks for the distance.

**A trap:** the differences may be negative. After squaring that does not matter, but if you forget to square, it does.

```py
fruit = [[32, 39, "rambutan"], [11, 26, "longan"], [10, 22, "longan"]]
new = [18, 36]
best = None
label = ""
for f in fruit:
  d = (f[0] - new[0]) ** 2 + (f[1] - new[1]) ** 2
  if best == None or d < best:
    best = d
    label = f[2]
print(label, best)
---
longan 149
```

You have seen this loop before. It is "find the minimum" with a longer formula.

## When learning goes wrong

Look at the example again: is it a convincing longan? Four fruits are few. The method can only be as good as its examples.

- **Too little data**: one odd fruit decides everything.
- **One-sided data (bias)**: a program that learned faces from one group of people makes more mistakes with others. It is not mean. It never saw them.
- **Old prejudice**: if a firm mostly hired men in the past, a program trained on these decisions repeats them.

Questions about ethics want a danger *and* who is affected. "AI is bad" is no answer. "An applicant is refused, and nobody can explain why" is one.

| Risk | Who carries it? | What helps |
| unfair decisions | applicants, patients | balanced data, a person decides at the end |
| loss of privacy | people whose photos are used | consent, PDPA |
| nobody is responsible | everyone | clear rules, records of decisions |

## Why falsehoods travel so well

A feed does not show posts in the order of truth. It shows what people **react** to: likes, comments, seconds of watching. This is called engagement-based promotion. A calm correct report gets a nod. An outrageous false one gets a thousand angry comments, and each of them tells the machine: show it to more people.

!flow False post ; Many react ; Shown to more ; Even more react

Notice that angry comments *against* a falsehood push it as well.

## What Singapore’s law says

The **Protection from Online Falsehoods and Manipulation Act (POFMA)**, in force since 2019, deals with *false statements of fact* that harm the public interest. The usual tool is a **correction direction**: the post has to carry a notice with the facts. It can also be ordered that a post is taken down. **Opinions, criticism, satire and parody are not covered.**

::: Fact or opinion?
? A: "The library in Bedok closes for ever tomorrow." B: "The new library is ugly."
A can be checked: true or false
B is a matter of taste
= Only A could be a false statement of fact
:::

Pictures made by AI make checking harder. Look for the source, not for strange fingers: who published it first, and do other reliable media report it?

## Before you share

1. Who says so, and how do they know?
2. Does it make me angry? Then I wait.
3. Can I find it on the site of a ministry, a newspaper, or a fact-checker?
4. Would I say it aloud to the person it is about?
