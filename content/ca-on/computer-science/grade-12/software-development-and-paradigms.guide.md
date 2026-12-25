## The software was finished. Nobody could get paid.

In 2016 the federal government moved the pay of about 300 000 employees to a new system called Phoenix. The program ran. But thousands of people were paid too little, too much or nothing at all, and repairing it took years and far more money than the project itself. Later reports named no single bug. They named decisions: testing was cut short, functions were left out to stay on budget, and warnings from the people who knew the old system weren’t heard.

That is why ICS4U spends so much time on *how* software is made. The code is only one part.

## Which method fits?

| Method | How it goes | Choose it when | Weak spot |
| waterfall | one stage after the other, each one signed off | the rules are fixed and safety counts | a late surprise is expensive |
| agile | small pieces that work, every two weeks or so | the client will change their mind | the end date is hard to promise |
| extreme programming | agile, plus pair programming and constant testing | the code has to be excellent | needs a client who has time |
| spiral | each round begins with “What is our biggest risk?” | large and risky projects | needs experts on risk |
| RAD | a quick prototype, feedback, a better prototype | the screens matter most | not for a huge system |

!cycle Plan ; Build ; Test ; Show the client | One agile round. After the last step, it starts again.

::: Choose and give a reason
? A robotics club wants an app for its members. They have ideas, but they change every week.
The requirements will change
A mistake costs little
= Agile. Every two weeks the club tries a version and says what comes next.
:::

A good answer names the method **and** the fact in the text that led you there.

## Your ICS4U project: who does what?

| Role | On Monday they ask |
| project manager | What stops you, and who can help? |
| designer | What does the user see first? |
| programmer | Which part can I finish today? |
| tester | How can I break it? |

Keep one list with three columns: *to do*, *doing*, *done*. If somebody has five things in *doing*, nothing is getting done. And use version control. A commit message should finish the sentence “This change will …”: *add a search by name*, not *stuff*.

## Four styles of thinking

The same task, adding up the even numbers, in two paradigms:

```py
nums = [4, 7, 10, 3, 6]

total = 0
for n in nums:
    if n % 2 == 0:
        total += n
print(total)

print(sum(filter(lambda n: n % 2 == 0, nums)))
---
20
20
```

The first is **procedural**: do this, then this. The second is **functional**: pass the data through functions and change nothing.

| Paradigm | You describe | Example |
| procedural | the steps | Python functions, C |
| object-oriented | things that have data and abilities | Java classes |
| functional | how one value becomes another | Haskell, map and filter |
| declarative | what you want, not how | SQL, HTML |
| assembly | what the hardware does | device drivers |

## Tests, from small to large

- **Unit test:** one function on its own.
- **Integration test:** do two parts fit together?
- **System test:** the whole thing, as in real life.
- **Beta test:** real people, who do what you never thought of.
- **Regression test:** the old tests again, after each change.

White-box testing looks into the code and tries every branch. Black-box testing sees only the outside, as a user does. You need both.

## After the project: write it down

A short **retrospective** is worth more than a long apology. Three questions: What went well? What cost us time? What will we do differently, starting on Monday? Employers and universities will ask you about a project that went wrong. The answer they hope for isn’t “nothing did”. It’s what you learned.
