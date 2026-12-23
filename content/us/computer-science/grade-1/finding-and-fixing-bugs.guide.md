## Even experts make mistakes

Every programmer makes mistakes every day. A mistake in a program is called a **bug**. Finding and fixing it is called **debugging**.

!pics computerbug=a_bug globe=look flashlight=find sun=fixed! | A bug is a riddle, not a disaster.

*Why "bug"?* In 1947 a big computer stopped working. The people looked inside and found a real moth! They taped it into their notebook. The word was older, but this is its most famous story.

## Four steps to catch a bug

1. **Say** what *should* happen.
2. **Run** it and see what *does* happen.
3. **Find** the first place where the two are different.
4. **Fix** only that place and run it again.

## Watch a bug being caught

The robot should go to the star.

!robot 5 4 1,3,R R R D goal=4,1 | The program is → → ↓ ↑ ↑. Here are the first three steps.

::: Find the first wrong step
? The star is 3 to the right and 2 up. The program is → → ↓ ↑ ↑. Which arrow is wrong?
First arrow: right. Good. Second arrow: right. Good.
Third arrow: down! Now the robot goes away from the star.
= The 3rd arrow. It should be →.
:::

Now test it again: → → → ↑ ↑. Three to the right, two up. Star!

**Do not change the other arrows.** They were fine. If you change everything, you may put in new bugs.

## Three kinds of bugs

| Bug | Example | What helps |
| a **wrong** step | ← where → should be | go through it with your finger |
| a **missing** step | pour in the cereal, eat (where is the milk?) | ask "Do I have everything now?" |
| two **swapped** steps | dry your hands, then rinse them | ask "Can I do this yet?" |

There is a fourth one: **one too many**. The robot should go 3 squares and goes 4. Count the jumps again.

::: What kind of bug?
? A program for a birthday card: 1. Fold the paper. 2. Put the card in the envelope. 3. Write "Happy Birthday!"
Can you write in a card that is already in the envelope?
= Steps 2 and 3 are swapped.
:::

::: And this one?
? A robot should draw a square. A square has 4 sides. The program says "repeat 3 times: draw a line, turn." What does it draw?
Count the lines: 3. One side is open.
= The number is wrong. It must be "repeat 4 times."
:::

## Tell it to the duck

Many programmers have a rubber duck on their desk. When they cannot find a bug, they explain the program to the duck, one line at a time. Often they find the mistake in the middle of talking!

Try it with your teddy bear: "First it goes right. Then it goes … oh!"

## Be a bug maker

Write a program with five arrows that works. Then change **one** arrow and give it to a friend. Can your friend find the bug? Swap roles.

## Good words for a bad moment

- Not "I can't do it," but "It does not work *yet*."
- Not "It's broken," but "*Which step* goes wrong?"
- Not "Who did that?" but "What do we learn from it?"

A bug that you found yourself is something you will not forget.
