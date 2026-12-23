## How can a computer know a bird?

A park ranger has an app. You see a bird. The app asks you, "Is it bigger than a pigeon?" "Does it have a red breast?" After four taps it says, "American robin." It does not see the bird at all. It only asks **good questions**. This is a **branching database**.

!tree Does_it_have_legs?(Does_it_have_feathers?(owl,horse),Does_it_live_in_water?(shark,snake)) yn | Four animals, three questions.

## Going down and going up

**Down:** you know the animal, and you want to see if the tree works. Answer the questions truthfully.

::: Test the tree with a horse
? Legs? Feathers?
Yes, it has legs. No, it has no feathers.
= Yes, then No: horse. The tree is right.
:::

**Up:** you know the end and need the answers. Put your finger on the *snake*. You came along a No. Above it, another No. So: No, No. Write them down **from the top**.

## Build one step by step

You have four things: **apple, banana, carrot, tomato**.

**Step 1.** Look for something that is true for *some* and not for others.

| | apple | banana | carrot | tomato |
| Can it be red? | yes | no | no | yes |
| Does it grow under the ground? | no | no | yes | no |
| Do you peel it? | no | yes | often | no |

**Step 2.** Take the question that makes two and two. "Can it be red?" splits into *apple, tomato* and *banana, carrot*. "Under the ground?" splits off only one.

**Step 3.** Find a question for each pair.

!tree Can_it_be_red?(Does_it_grow_on_a_tree?(apple,tomato),Does_it_grow_under_the_ground?(carrot,banana)) yn | Test all four before you say "ready."

::: Why two and two?
? With 8 animals, how many questions do you need for one animal, if each question cuts the group in half?
8 → 4 → 2 → 1
= Only 3 questions! If each question took away just one animal, you could need 7.
:::

## Bad questions and how to repair them

| Bad | Why? | Better |
| What color is it? | not yes or no | Is it brown? |
| Is it big? | big next to what? | Is it bigger than a cat? |
| Is it nice? | people think differently | Does it have fur? |
| Is it alive? (for four animals) | all say yes | Does it lay eggs? |

::: Repair it
? "How many legs does it have?" Make a good question out of it for *spider, bee, dog, hen*.
8, 6, 4, and 2 legs.
= For example: "Does it have more than 4 legs?" Spider and bee: yes. Dog and hen: no.
:::

## Something new comes

You want to add a **penguin** to the first tree. Legs? Yes. Feathers? Yes. You arrive at *owl*. But it is no owl! So you need **one more question** at this place: "Can it fly?" Yes: owl. No: penguin.

A tree can grow. Each new animal needs one new question.

## Other ways to keep facts

You could write the same facts as cards or as a table:

| Name | Legs | Feathers | Lives in water |
| owl | 2 | yes | no |
| horse | 4 | no | no |
| shark | 0 | no | yes |

A **table** is good if you want to look up: "How many legs does a horse have?" A **tree** is good if you want to find out: "What is this animal?" Same facts, different questions.

## Try it outside

Collect four leaves. Look at them closely: smooth or with teeth at the edge? Long or round? One leaf or many small ones on a stem? Make a tree and let somebody else find the right leaf with it. If they end at the wrong leaf, which question was not clear?
