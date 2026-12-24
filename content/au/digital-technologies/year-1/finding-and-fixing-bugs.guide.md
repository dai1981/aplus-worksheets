## Who let the chooks out?

Every evening Tilly's little robot has a job: *go to the shed, shut the door*. Today the chooks are all over the garden! Something in the program is wrong. A mistake in a program is called a **bug**.

Is Tilly cross? No. She takes her magnifying glass. Bug hunters are never cross.

## The hunt

!flow look ; stop_at_the_wrong_step ; change_it ; try_again | Look slowly. One step at a time.

Here's the program: **→ → ↑ ↓**. The shed is two to the right and two up.

!robot 4 4 1,4,U R R U goal=3,2 | Up to here everything's right. And what should come now?

::: Catch the bug
? Which arrow is wrong?
= The fourth. It must be ↑, not ↓
:::

::: Now fix it
= → → ↑ ↑. Try again. The door is shut, the chooks are safe
:::

## Only one!

Tilly's brother changes **all** the arrows. Now the robot's in the pond, and nobody knows why. Change **one** thing. Then try.

## Three kinds of bugs

| Bug | Like this |
| **wrong step** | ↓ instead of ↑ |
| **missing step** | He never opens the lid of the lunch box |
| **swapped steps** | Shoes first, then socks |

::: Which kind?
? a) *Turn on the tap. Dry your hands. Rinse.* b) *Put bread in the toaster. Eat the toast.*
= a) swapped (and there's no soap!) b) missing: push down, and wait
:::

::: Which step is missing?
? *Pick up the ball. Kick it.*
= You're still holding it! *Drop the ball* is missing
:::

## What do I say when it doesn't work?

*"I can't do it"* → *"I haven't found the bug **yet**."*

## Bug in a song

Sing *Twinkle, twinkle* with one wrong word. Who hears it first? Who can fix it? Then somebody else hides a bug.

## For families

When something goes wrong, at Lego or in the kitchen, ask "Which step was the first one that didn't work?" It's calmer than "What have you done?", and it's exactly how programmers think.
