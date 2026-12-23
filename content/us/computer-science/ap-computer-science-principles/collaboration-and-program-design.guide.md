## Purpose or function? The exam loves this pair

- **Purpose** = *why* the program exists. The problem, the people, the idea.
- **Function** = *what* it does while it runs. Inputs go in, something happens, outputs come out.

::: Sort the sentences
? A bus app. (a) "Riders should not stand in the rain for nothing." (b) "The user picks a stop, and the app lists the next three buses."
(a) names a problem of people. (b) names an input and an output.
= (a) purpose, (b) function
:::

In the written part of the **Create performance task** you must describe both. A quick test: if your sentence would still be true for a *paper* solution, it is the purpose.

## Inputs and events

An **event** is an action the program reacts to: a tap, a key, a timer, a message arriving. In an *event-driven* program, nobody can say in advance in which order the lines run. The user decides that.

| Input comes from | Example |
| a person | tap, typing, voice |
| a sensor | tilt, light, GPS |
| a file or a database | list of bus stops |
| another program | weather service |

::: Name all of them
? A fitness watch buzzes when you have been sitting for an hour. What are the input, the event, and the output?
= Input: data from the motion sensor. Event: the 60-minute timer runs out. Output: the vibration (*tactile* output). Outputs can be seen, heard, or felt.
:::

## Iterative and incremental are not the same

!cells incremental: A* A+B* A+B+C* noidx / iterative: draft~ better! good* | Incremental adds piece by piece. Iterative goes around again and improves the whole.

- **Incremental:** finish a small piece, test it, then add the next one.
- **Iterative:** build a version, get feedback, *improve* it, and go around again.

Most teams do both. On the exam, look for the signal word: *"adds the next feature"* → incremental. *"after feedback, revises"* → iterative.

::: Why test each piece?
? Lee writes 300 lines and tests at the end. Zoe tests after each 20 lines. Both have one error. Who finds it faster?
Lee must search 300 lines, Zoe only the last 20.
= Zoe. In addition, her earlier pieces are known to work.
:::

## Design starts with people

Before a single line is written, teams **investigate**: surveys, interviews, watching users, testing other apps. Then come plans:

- **storyboards:** sketches of the screens in order
- **diagrams** of the parts and how they pass data to each other
- **a testing plan** for each part

::: Whom would you ask?
? Four 17-year-old boys design an app for ordering lunch at a hospital. What could they easily miss?
= Patients with weak eyesight, food allergies, other languages, one free hand, no smartphone. That is why **diverse** teams and early users make programs better, not only "nicer."
:::

## Working in pairs

In **pair programming** one person types (*driver*), and the other reads along, thinks ahead, and asks questions (*navigator*). Every 15 minutes you switch. It feels slower, but fewer errors survive.

Good collaboration needs skills that have nothing to do with code: listening, explaining, finding a compromise, and keeping promises.

## Documentation: for whom?

```csp
// counts the scores of at least limit
PROCEDURE countHigh(scores, limit) {
  n ← 0
  FOR EACH s IN scores {
    IF (s ≥ limit) {
      n ← n + 1
    }
  }
  RETURN(n)
}
DISPLAY(countHigh([90, 71, 88, 95], 88))
---
3
```

The comment changes nothing for the computer. It is for the next person who reads the code. (In three months that will be you.) Write comments *while* you are programming, not at the end.

## Code from others: allowed, if you say so

You may use code from a friend, a website, or an AI tool in the Create task only within the rules, and you must **acknowledge** it, usually in a comment: what it is, who made it, where you got it. And you have to be able to explain every line. Without the acknowledgment it is plagiarism.

::: What is missing?
? // from the internet
= Everything that helps: *which* page, *who* wrote it, and *which part* of the code it is.
:::

## Checklist for these questions

1. Do they ask *why* (purpose) or *how it behaves* (function)?
2. Is it about adding (incremental) or improving (iterative)?
3. Does an answer contain "only," "always," or "never"? Then be careful. Development is hardly ever so strict.
4. "Comments make the program run faster": always wrong.

**Practice with your phone:** choose three apps. For each write one sentence for the purpose, one for the function, two inputs, one event, and one output. In five minutes you have trained for a good part of Big Idea 1.
