## The great discovery

Draw a right-angled triangle with an angle of 35°. Draw a second one, much larger, also with 35°. Now measure in each one the side opposite the angle and the longest side, and divide.

| Triangle | Opposite | Hypotenuse | Ratio |
| small | 2.9 cm | 5 cm | 0.58 |
| large | 11.5 cm | 20 cm | 0.575 |

Practically the same! It can't be otherwise. Two right-angled triangles that both have a 35° angle are *similar*, so all of their sides are in the same ratio. The ratio depends only on the **angle**. That's why it's got a name: **sin 35°**. Your calculator knows it for every angle: 0.5736.

## Three sides, three names

Stand at the angle θ and look around.

!geo -A=0,0 -B=8,0 -C=8,5 [ABC] AB:A BC:O AC:H <ABC: <BAC:θ | Seen from θ: H is the hypotenuse, O the opposite side, A the adjacent side.

- **Hypotenuse**: opposite the right angle, always the longest.
- **Opposite**: the side you're looking at. It doesn't touch θ.
- **Adjacent**: the one next to you that isn't the hypotenuse.

If you go over to the *other* angle, opposite and adjacent swap. So don't label anything until you know which angle is meant.

| | |
| sin θ | opposite ÷ hypotenuse |
| cos θ | adjacent ÷ hypotenuse |
| tan θ | opposite ÷ adjacent |

Many remember it as SOH CAH TOA. Make up your own sentence! *Some Old Horses Can Always Hear Their Owners Approach* is an old one.

## A plan that always works

1. Sketch. Mark the angle. Write O, A and H on the sides.
2. Which side do you **know**? Which one do you **want**? Cross out the third.
3. Two letters are left. They tell you which ratio.
4. Put in the numbers and solve.

::: A side on top
? A kite string is 40 m long and makes an angle of 52° with the ground. How high is the kite?
Known: H. Wanted: O. So sin.
sin 52° = {h/40}
h = 40 × sin 52° = 31.52…
= about 31.5 m
:::

::: A side underneath
? A tree's top is seen at 34° from the ground, and the tree is 12 m high. How far away are you?
Known: O. Wanted: A. So tan.
tan 34° = {12/d}
d = 12 ÷ tan 34° = 17.79…
= about 17.8 m
:::

If the unknown is at the bottom, you *divide*. Multiply the equation by d, then divide by tan 34°, and you'll see why. And check: the hypotenuse must be the longest side.

## Finding the angle

Now you know the ratio, and you're asking which angle it belongs to. That's the reverse question, and there's a key for it: **sin^(−1)**. It has nothing to do with "one over". It means "which angle has this sine?"

::: How steep?
? A slide is 3.5 m long and 1.8 m high. What angle does it make with the ground?
O and H, so sin.
1.8 ÷ 3.5 = 0.5142…
sin^(−1)(0.5142…)
= about 30.9°
:::

Don't round the 0.5142 in between. Let the calculator keep it (Ans key).

Sin and cos can never be more than 1, because the hypotenuse is the longest side. If your calculator says "error" here, you've probably divided the wrong way round.

**First thing in every test:** type in sin 30. It has to be 0.5. If it says −0.988, your calculator's set to radians and not to degrees.

## Up and down

The **angle of elevation** is measured upwards from the horizontal, and the **angle of depression** downwards from the horizontal. Not from the cliff wall!

!geo T=0,6 G=0,0 B=9,0 -H=5,6 [TGB] TB TG:60 GB:d ~TH <HTB:25° <TBG:25° <TGB: | From the lighthouse to the boat: 25° down. At the boat it's 25° up (alternate angles).

::: The boat
? How far away is the boat?
tan 25° = {60/d}
d = 60 ÷ tan 25° = 128.6…
= about 129 m
:::

## Pythagoras or trig?

Pythagoras knows only sides. As soon as an angle (other than the right angle) is given or asked for, you'll need trig. Often you've got a choice, and then you can use the one to check the other.

::: Check
? A = 5 cm, O = 12 cm. Find H and θ.
H = √(25 + 144) = 13
θ = tan^(−1)(12 ÷ 5) = 67.38…
Check: 13 × cos 67.38° = 5
= 13 cm and about 67.4°
:::

## Values you can get by yourself

You don't need a calculator for some angles. Take an equilateral triangle with sides of 2 and cut it down the middle. You get angles of 30°, 60° and 90°, with sides 1, 2 and √3. Now read them off:

| θ | sin θ | cos θ | tan θ |
| 30° | {1/2} | {√3//2} | {1//√3} |
| 45° | {1//√2} | {1//√2} | 1 |
| 60° | {√3//2} | {1/2} | √3 |

For 45°, use half of a square with sides of 1. Did you spot that sin 30° = cos 60°? What's opposite for one of the angles is adjacent for the other. So sin 20° = cos 70°.

## Build a clinometer

Tape a straw to the straight edge of a protractor, and hang a small weight on a thread from its centre. Look through the straw at the top of a flagpole. The thread shows an angle, and the angle of elevation is the difference from 90°. Measure how far you are from the pole, use tan, and *add the height of your eyes*. Then do it again from another place. How close together are your two answers?

## For parents and carers

Is the sloping driveway too steep for a skateboard? Is the solar panel at a good angle? For Sydney, about 30° is good, roughly the latitude. With a tape measure and tan^(−1) your child can work out both in five minutes. It might be the first maths this year that has a practical use for *you*.
