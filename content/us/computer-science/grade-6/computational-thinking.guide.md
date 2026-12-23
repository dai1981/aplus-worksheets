## Four tools, one problem

Your class wants to hold a talent show. Where do you begin? Let us put the four tools to work, one after the other.

### 1. Decomposition: cut it up

"Organize a show" is too big to start. But these pieces are not:

- *Acts:* who performs, how long, in what order?
- *Room:* chairs, stage, microphone
- *Audience:* invitations, tickets, snacks

Cut again until each piece is a job for one person: "Make 40 tickets."

### 2. Pattern recognition: have I seen this before?

Each act needs the same five things: name, title, minutes, music, props. So you make **one** form and use it for everybody. Last year's bake sale also had tickets, so you copy that part.

### 3. Abstraction: leave out what does not matter

For the running order you need the *minutes* of an act. You do not need the color of the costume. For the costume box it is exactly the other way around. What you may leave out depends on the **question**.

### 4. Algorithm: write the steps down

1. Put the shortest act first. 2. Put a loud one after a quiet one. 3. Add the minutes. 4. If the sum is over 60, ask for shorter acts and go back to 3.

Now anyone can plan the show, even if you are ill.

## Do not mix up the two D/A words

| | Question that you ask | Before | After |
| **decomposition** | What are its parts? | a bicycle | wheels, frame, brakes, chain |
| **abstraction** | What can I leave out? | a street with trees, cars, dogs | a line on a map |

With decomposition *nothing* gets lost; you only have it in pieces. With abstraction something **is** gone, on purpose.

::: Which tool?
? (a) A weather app shows a small cloud instead of the full measurements. (b) A game is split into menu, level, and high-score list. (c) "Every room in this house has a lamp, a door, and a heater." (d) A recipe.
= (a) abstraction; (b) decomposition; (c) pattern recognition; (d) algorithm
:::

## How good is your abstraction?

Look at a subway map. The lines are straight, and the distances are wrong. For the question "Where do I change trains?" it is perfect. For the question "Can I walk from here to there?" it can fool you: two stations far apart on the map may be 300 feet from each other.

::: What stays in?
? You model the traffic at a crossing to find out how long the light should be green. Which facts do you keep: number of cars per minute, colors of the cars, speed, names of the drivers, length of the cars?
Ask for each one: would the result change if it were different?
= Keep the number per minute, speed, and length. Leave out colors and names.
:::

## An algorithm must pass three tests

- **Clear:** each step means one thing only. "Bake until it is done" fails. "Bake 25 minutes at 350 degrees" passes.
- **In order:** what happens if you swap two steps?
- **It ends:** "Stir until it is smooth" ends. "Stir" does not.

::: Repair the algorithm
? To find a name in a paper phone book: "Look at a page. If it is not there, look at another page."
Which other page? The same one again? When do I stop if the name is not in the book?
= For example: Open it in the middle. If the name comes earlier in the alphabet, go on with the front half, otherwise with the back half. Repeat until one page is left.
:::

An *algorithm* is the plan. A *program* is the plan written in a language that a computer can read. One algorithm can become a program in Python, in Java, or in blocks.

## Evaluate: is it a good solution?

Solutions can all be right and still not be equally good. A path through a maze can be found by trying everything or by always keeping one hand on the wall. Ask: Does it always work? How many steps does it need? Is it easy to understand?

::: Shake hands
? 6 people shake hands, each one with each other. How many handshakes? Find a pattern with small numbers.
2 people: 1. 3 people: 3. 4 people: 6. 5 people: 10.
The jumps are 2, 3, 4, so the next jump is 5.
= 15. You solved a big problem by first solving small ones: decomposition *and* pattern.
:::

## Where you already do it

Packing for a trip (list by body part: head, top, feet), solving a word problem (cross out what is not needed), learning a piece of music (bar by bar; the refrain comes back). A computer scientist does nothing else. She only does it more on purpose.

**Your task:** choose "cleaning my room." Write one sentence for each of the four tools. Which one saves the most time?
