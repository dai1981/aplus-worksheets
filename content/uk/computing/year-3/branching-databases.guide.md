## The tree that knows birds

Birdwatchers carry a small book. They do not leaf through all 200 pages. The book asks: *Has it a red breast? Is it bigger than a sparrow?* After a few answers you are there. That is a branching database, printed on paper.

!tree Is_it_on_the_water?(Has_it_a_long_neck?(Swan,Duck),Has_it_a_red_breast?(Robin,Is_it_black?(Crow,Sparrow))) yn | Yes goes left, no goes right.

::: Follow the branches
? A bird on the lawn, no red, brown and small.
water: no; red breast: no; black: no
= sparrow
:::

::: And backwards!
? What do you know about the *crow*, just from its place in the tree?
= It is not on the water, has no red breast, and is black. The way is a description
:::

## What makes a good question?

It has to pass **four** tests:

1. Is the answer only **yes** or **no**?
2. Would **everybody** give the same answer?
3. Does it **split** the group? (Not all yes, not all no)
4. Is it still true **tomorrow**?

::: Test them
? a) *Is it big?* b) *Is it bigger than a loaf of bread?* c) *Is it flying just now?* d) *Has it feathers?* (for ten birds)
= a) fails 2: big for whom? b) good c) fails 4 d) fails 3: all ten say yes
:::

## Twenty questions, a million things

Each good question cuts the group in half.

| Questions | You can tell apart |
| 1 | 2 |
| 2 | 4 |
| 3 | 8 |
| 4 | 16 |
| 10 | 1,024 |
| 20 | more than a million! |

::: How many questions?
? There are 32 children in the class. How many good questions do you need, at the least?
32 → 16 → 8 → 4 → 2 → 1
= 5
:::

Now you see why the game *Twenty Questions* works.

## A slim tree and a bushy tree

You have 8 sweets. **Slim tree**: *Is it the mint? Is it the toffee? Is it the …?* Perhaps you must ask 7 times. **Bushy tree**: *Is it chewy?* 4 and 4. Then 2 and 2. Three questions, and you are done.

::: Which first question?
? Shapes: square, rectangle, triangle, circle. a) *Is it a circle?* b) *Has it four sides?*
= b): two and two
:::

## Build it: 5 steps

!flow collect_things ; write_down_what_you_know ; find_a_halving_question ; do_it_again_for_each_half | Go on until there is only one thing at the end of each branch.

::: Try with
? *bicycle, car, train, rowing boat*
= For example: *Has it an engine?* Yes → *Does it run on rails?* (train / car). No → *Does it go on water?* (rowing boat / bicycle)
:::

## A stranger arrives

What if you follow the branches with a **penguin** in the bird tree? *On the water?* Well, sometimes. *Long neck?* No. The tree says: duck!

::: What has gone wrong?
= The tree only knows five birds. It always gives you an answer, even when there is no right one. You would have to add a question: *Can it fly?*
:::

Remember this. A computer can be quite sure, and quite wrong.
