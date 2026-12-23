## Yes or no?

Do you know the guessing game? "Is it an animal?" "Yes." "Can it fly?" "No." After a few questions you know the answer.

A **branching tree** is this game on paper. It has questions, and at the ends it has answers.

!tree Can_it_fly?(Does_it_make_honey?(bee,bird),Does_it_live_in_water?(fish,cat)) yn | Start on top. Yes goes to the left, No goes to the right.

::: Walk down the tree
? Think of a fish. Which way do you go?
Can it fly? No, go right. Does it live in water? Yes, go left.
= No, then Yes: fish
:::

::: Walk up the tree
? Which answers lead to the bee?
Put your finger on the bee and go up. You came from Yes. Above that also Yes.
= Yes, Yes
:::

## What is a good question?

A good question has only **two** answers: yes or no. And it splits the group into two parts.

| Question for: dog, duck, frog, cat | Good? | Why? |
| Does it have feathers? | yes | the duck goes one way, the others go the other way |
| What color is it? | no | that is not yes or no |
| Is it an animal? | no | all say yes; nothing is split |
| Is it cute? | no | everybody thinks something different |
| Does it have fur? | very good | dog and cat here, duck and frog there |

The best questions cut the group **in the middle**.

## Make your own tree

Take four toys: a ball, a teddy bear, a car, a book.

1. Find a question that makes two groups. "Can it roll?" Yes: ball, car. No: teddy, book.
2. Take the first group. "Does it have doors?" Yes: car. No: ball.
3. Take the second group. "Can you read it?" Yes: book. No: teddy.

!tree Can_it_roll?(Does_it_have_doors?(car,ball),Can_you_read_it?(book,teddy)) yn | Four toys, three questions.

## Sorting is not only for trees

You can show the same things in different ways. Here are the pets of a class.

| Pet | How many? |
| dog | 5 |
| cat | 4 |
| fish | 2 |
| no pet | 3 |

!graph 1 5 dog:5 cat:4 fish:2 none:3 | The same numbers as bars. The tallest one jumps into your eyes!

::: Read the bars
? Which is more: dogs, or cats and fish together?
Cats and fish: 4 + 2 = 6. Dogs: 5.
= Cats and fish together
:::

**Which one is better?** The table tells you the exact number. The bars show you at once which is the most. That is why computers can switch from one to the other with one click.

## One thing, many groups

A red car can go to the *red* things or to the things *with wheels*. Both are right! It depends on your question. So first say your **rule**: "I sort by color." Then sort.

::: Guess my rule
? In group A: sock, glove, hat. In group B: apple, bread, cheese. What is the rule?
= Things that you wear and things that you eat
:::

## Play tonight

Think of a person in your family. The others may ask only questions with yes or no. Can they find out who it is with **three** questions? A clever first question is not "Is it Grandpa?" but "Is it a child?" Do you see why?
