## Five customers, five ways

::: Which would you advise? Decide first, read afterwards
? A) The software for a pacemaker. B) A start-up with an app idea that changes every week. C) A new control centre for the ambulances of an entire region: huge, expensive, and nobody has ever done it. D) A bakery that wants an order form by Friday, but "I’ll know it when I see it". E) A bank, whose code must be free of errors, with the customer sitting in the team.
= A) waterfall B) agile C) spiral D) RAD E) extreme programming
:::

| | Idea | Strong | Weak |
| **waterfall** | one stage after the other, each signed off | clear, well documented; good when everything is known beforehand | the customer sees something only at the end; changes are dear |
| **agile** | short rounds of 1 to 4 weeks, always something that runs | reacts to changes | little documentation; the end is hard to foresee |
| **extreme programming** | agile taken to extremes: pairs, tests first, no overtime | very good code | needs two people for each keyboard, and a customer on the spot |
| **spiral** | plan → *analyse the risk* → build → assess, round and round | for big, risky projects | risk analysis is expensive, and needs experts |
| **RAD** | build a prototype, show it, improve it | the user gets what they want | not for big ones; the code can be untidy |

In 1992 the **London Ambulance Service** switched over to a new computer system overnight. It had been tested too little, and nobody had practised with the crews. Within hours ambulances were sent twice, or not at all. After a day and a half they went back to paper.

::: What would the spiral model have done differently?
= Asked at the beginning "What is the worst that can happen?", then tried out *that* part first: one district, a trial with the old system still running
:::

## The stages

!cycle feasibility ; analysis ; design ; build_and_test ; evaluate | Whatever the method is called: these jobs turn up in all of them. Only the order and the size of the rounds differ.

**Feasibility**: *Can it be done* technically? Is it worth the money? Is it legal? Will it be finished in time?

::: Alpha, beta, acceptance
? Who tests?
= **Alpha**: people within the firm. **Beta**: selected outsiders, under real conditions. **Acceptance**: the customer, comparing with the contract. White box = you know the code, and test every path. Black box = you only see inputs and outputs
:::

## Paradigms: one task, four ways of thinking

*From a list of ages: how many are 18 or over?*

**Procedural:** do this, then that.

```py
ages = [12, 18, 40, 17, 22]
count = 0
for a in ages:
    if a >= 18:
        count += 1
print(count)
---
3
```

**Functional:** what comes out of what? No variable is changed.

```py
ages = [12, 18, 40, 17, 22]
print(len(list(filter(lambda a: a >= 18, ages))))
---
3
```

**Declarative (SQL):** *what* do I want? How is your problem.

```text
SELECT COUNT(*) FROM People WHERE Age >= 18
```

**Object-oriented:** ask the thing itself: `club.count_adults()`

::: Which paradigm?
? a) `parent(ann, bob).` `parent(bob, cy).` `grandparent(X, Z) :- parent(X, Y), parent(Y, Z).` b) `BRZ end` c) `class Car inherits Vehicle`
= a) declarative (logic, Prolog) b) low-level, assembly c) object-oriented
:::

::: Ask Prolog
? `grandparent(ann, Who).` What does it say?
Ann is parent of Bob, Bob is parent of Cy
= Who = cy. We have never said *how* to look for it
:::

## Low level: four ways of saying where

LDA 6, with address 6 containing 9, address 9 containing 30, index register 3

| Addressing | Meaning | Loads |
| immediate | the number itself | 6 |
| direct | what is at 6 | 9 |
| indirect | what is at the address which is at 6 | 30 |
| indexed | what is at 6 + index register | (6 + 3 → address 9) 30 |

::: What is indexed addressing good for?
= Arrays: keep the start address, and count up the index register
:::

::: Give a judgement, 9 marks
? *"Agile has made waterfall superfluous."* Discuss.
= No: with fixed requirements, legal inspection (medicine, aviation) and fixed-price contracts the clear stages and documents are an advantage. For apps and websites agile wins, since wishes change. Many firms mix. Say *what it depends on*: size, risk, how clear the requirements are, how available the customer is
:::
