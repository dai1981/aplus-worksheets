## The app that nobody wanted

A group builds an app for the parish: news, mass times, a calendar. They work for eight months and show it at the end. The first person who tries it says: “It is lovely. But we only wanted to book the hall.” All the code was right. The mistake lay before the first line.

How you *organise* the work matters as much as how you program. The Leaving Certificate describes it as a circle: investigate, plan, design, create, evaluate, write down, and round again.

!cycle Investigate and plan ; Design ; Create ; Evaluate ; Document | After *evaluate* you usually go back, with better questions.

## Five ways of working

| Method | Idea | Good if | Risk |
| waterfall | one stage after another, no way back | everything is known beforehand and hardly changes | errors are found late and are dear |
| agile | small finished pieces every couple of weeks | the customer is learning what he wants | nobody knows exactly when it will end |
| extreme programming | agile, plus two people at one keyboard | quality matters most | costs two salaries at a time |
| spiral | in each round look at the *greatest danger* first | large, risky projects | needs experts for risk |
| RAD | quick prototypes, shown again and again | the user interface matters most | untidy code inside |

::: Choose, and say why
? Which method?
Software for a heart monitor, with fixed legal rules: *waterfall*, or the spiral model. The requirements are clear, and each step has to be proved.
A new game by four friends: *agile*. They will only find out while playing what is fun.
A ticket machine for older people: *RAD*. Without prototypes nobody can say whether they can use it.
= The reason is worth more than the name.
:::

For your own coursework something agile is best. You have a deadline, and a small thing that runs is better than a big one that almost does. Write down in your report what you *changed* after each test. That is precisely what the examiners want to see.

## Roles in a team

In a group of three or four it helps to share out the hats: one looks after the plan, one writes, one tests, one keeps the documents. And then **swap**. If only one person understands the code, you have a problem on the day when she is ill.

Tools for it: a shared folder with *version control* such as Git, so that you can go back to yesterday, and a list with three columns, *to do, doing, done*.

## Alpha, beta, black, white

- **Alpha test:** inside the team. **Beta test:** a small number of real users outside.
- **White box:** you know the code and test every path through it. **Black box:** you know only what goes in and what should come out.

Have a black-box test made by someone who did *not* write the program. The author treats it far too gently.

## Paradigms: ways of thinking

A paradigm is a style in which a problem is described. Here is the same little task four times: *add the squares of the even numbers.*

```py
numbers = [1, 2, 3, 4, 5, 6]

total = 0
for n in numbers:
  if n % 2 == 0:
    total = total + n * n
print(total)

print(sum(n * n for n in numbers if n % 2 == 0))
---
56
56
```

- **Procedural** (the first): a list of orders. *Do this, then that.*
- **Functional** (nearly the second): values flow through functions, and nothing is changed on the way.
- **Object-oriented:** things that know something and can do something. A `Basket` has `items` and a method `total()`.
- **Declarative:** you say only what you want. In SQL: `SELECT SUM(n * n) FROM numbers WHERE n % 2 = 0`. How the database finds it is its own business.

Assembly language stands apart: there you tell the processor every single step.

No paradigm is the right one for everything. Python lets you mix. A game likes objects, a table of measurements likes the functional style, a script of ten lines is best simply procedural.

## Whose voice is missing?

Before you design, write down all who are affected and not only those who pay. For the hall-booking app: the secretary, the drama group, the caretaker with his old phone, the visitor in a wheelchair who wants to know whether there is a ramp. Talk to at least two of them. It takes an hour, and it would have saved eight months.

## Check yourself

1. In which method do you first ask in each round what could go most wrong?
2. Is SQL procedural or declarative?
3. Someone who does not know the code tests a program. Black box or white box?

*Answers: 1. The spiral model. 2. Declarative. 3. Black box.*
