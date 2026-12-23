## A moth in the machine

In 1947 a huge computer in America stopped working. The people opened it up. They found a **moth**, stuck in one of the switches! They taped it into their notebook and wrote: *First actual case of bug being found.* You can still see it in a museum.

People had said "bug" for a fault before that. But from then on, everybody loved the word.

## Be a detective: 4 steps

!flow What_should_happen? ; What_did_happen? ; Where_is_the_first_wrong_step? ; Fix_it._Test_again. | Detectives do not guess. They look for clues.

## Case 1: the robot in the wrong place

It should reach the star. This is what it does:

!robot 5 3 1,3,U R R R U goal=3,2 | The star is at 3 along. The robot went 4 along!

::: Find the first wrong step
Say it slowly: right – good. right – good. right – too far!
? How do you fix it?
= Take out one **right**. Now it is right, right, up.
:::

## Case 2: the tooth robot

> 1 Take the brush. /
> 2 Brush for two minutes. /
> 3 Put toothpaste on. /
> 4 Rinse.

::: What is the bug?
= Step 3 is too late. It should come before step 2.
:::

## Case 3: it works … sometimes!

A machine gives out ice cream. *Press the button, and get a cone.* On Monday it works. On Tuesday people press, and nothing comes.

::: What did nobody think of?
= The box is empty! A good program needs a step for that: *If there is no ice cream, show EMPTY.*
:::

## Only change one thing

Lily’s robot goes wrong. She changes four arrows at once. Now it goes wrong in a new way.

::: Why was that not clever?
= Now she does not know which change was good and which was bad. Change **one**, test, look. Then the next.
:::

## Talk to a duck

Real programmers do this! They put a rubber duck on the desk. When they are stuck, they tell the duck what each line does. Often they find the bug before the duck has said a word.

::: Try it
? Tell a toy how to get from your bed to the bathroom, step by step. Did you leave out a door?
= Most people do!
:::

## Bugs are not bad

A bug does not mean that you are not clever. *Every* program in the world has had bugs. The clever part is that you do not give up. Say: "It doesn’t work … **yet**."

::: Last case
? *Draw a snail: draw a spiral. Draw a long body. Draw the eyes under the body.*
= The eyes are in the wrong place. *Draw the eyes on two stalks, at the front, on top.*
:::
