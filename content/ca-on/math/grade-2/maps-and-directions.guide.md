## Look down like a hawk

A hawk flies over your school. What does it see? No doors, no windows, no faces. It sees *tops*: the roof, the round top of a tree, the lines on the yard. A **map** shows a place from above.

So on a map a table isn't a thing with four legs. It's just a rectangle. A tree is a circle. That feels strange at first!

!gmap 6x5 Gate:A5 School:C1-E2 Tree:F4 Swings:B3 Bench:D4 | A simple map of a schoolyard.

## Say where it is

Use more than one word. "The bench is there" doesn't help anybody.

> "The bench is **below** the school, **to the left** of the tree and **far** from the swings' other side."

Hmm, that last part is confusing! Better: "It's **between** the swings and the tree, one row lower than the swings." Good directions are short *and* exact.

::: Which place is it?
? It's to the left of the bench. It's above the gate.
To the left of the bench there are two things: the gate and the swings.
Only the swings are above the gate.
= the swings
:::

## Draw the way

!gmap 6x5 Gate:A5 School:C1-E2 Tree:F4 Swings:B3 Bench:D4 *A5 A5>D5>D4 | From the gate: 3 right, then 1 up. You're at the bench.

Two rules for squares on a map:

- Don't count the square you're standing on.
- One arrow, one square.

Is there another way? 1 up first and then 3 right. You get there, too. How long is each way? Both are 4 moves.

## My left isn't always the map's left

On paper, left is left. But walk down a hallway, turn around and come back. The library was on your left. Now it's on your *right*! The library didn't move. You did.

::: Turn around
? Zoe walks to the gym. The office is on her right. She walks back the same way. Where is the office now?
She faces the other way.
= on her left
:::

If you hold a map while you walk, turn the paper so that it points the way you're going.

## Coding a walk

Write your path as code: `right 3, up 1`. In Grade 2, your code can do something new. Two things can happen **at the same time**! That's called a *concurrent* event.

- Beaver: right, right, up
- Loon: up, right, right

Both start on "Go!" and each makes one move on every clap. Where are they after 3 claps? Do they bump into each other on the way? Play it on a tiled floor with a friend, one move per clap.

If something goes wrong, find the bad line and change only that one. That's debugging.

## Map your room

Look at your room from the doorway. Now draw it from above: bed, desk, door, window. Hide a small thing and mark it with an X. Can your family find it with the map alone? If not, what's missing on your map?

## For grown-ups in Ontario

E1.4 is about making and reading simple maps of *familiar* places. E1.5 is about relative positions and movements. No letters and numbers on the grid are needed yet, but they help us talk. Coding expectation C3.1 adds sequential **and concurrent** events in Grade 2, and clapping it out on the floor counts as coding.
