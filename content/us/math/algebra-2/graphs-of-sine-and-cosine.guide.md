## Four numbers describe a wave

Look at waves in a harbor. Four questions are enough to describe them.

- How high is the water **on average**? The midline, d.
- How far does it go up and down from there? The amplitude, \|a\|.
- How long does one full wave take? The period.
- When does it start? The shift, c.

y = a sin(b(x − c)) + d answers all of them. The period is the only one that you do not see directly.

!fn 0 2*pi -1 6 pi/2 1 2*sin(2*x)+3 ~3 pi/4,5 3*pi/4,1 | y = 2 sin(2x) + 3. The midline is 3, the amplitude is 2, and one wave takes π.

## Sine or cosine?

It is the same wave, only the start is different.

- sin x starts **in the middle** and goes up.
- cos x starts **at the top**.
- −sin x starts in the middle and goes down.
- −cos x starts at the bottom.

So when you write a model, first look at the starting point. Then choose the function that starts there, and you do not need any shift.

## Top and bottom are enough

::: From the highest and the lowest value
? A wave goes from a minimum of 4 to a maximum of 18. Find the midline and the amplitude.
The middle: (4 + 18) ÷ 2 = 11.
Half of the difference: (18 − 4) ÷ 2 = 7.
= midline y = 11, amplitude 7
:::

Check: 11 + 7 = 18 and 11 − 7 = 4. The amplitude is only **half** of the total height. That is the mistake that happens most often here.

The amplitude is never negative. In y = −5 cos x it is 5, and the minus means "flipped".

## The period

b tells how many waves fit into 2π. If b = 3, there are three, so each of them is only a third as long.

period = {2π/b} and backward b = {2π//period}

| Function | b | Period |
| sin 4x | 4 | {π/2} |
| cos {x/2} | {1/2} | 4π |
| sin πx | π | 2 |
| cos {πx/6} | {π/6} | 12 |

A larger b makes the wave **shorter**. When π is part of b, the period becomes a plain number. That is what you want for hours, days, or months.

## The shift

::: Factor out b first
? By how much is y = sin(2x − {π/3}) shifted?
2x − {π/3} = 2(x − {π/6}).
= {π/6} to the right
:::

The number that you see, {π/3}, is not the shift. You can also ask when the inside becomes zero: 2x = {π/3}, so x = {π/6}. There the wave begins.

As always inside a function, minus means right and plus means left.

## Draw it with five points

A full wave has five important points: start, quarter, half, three quarters, end. Divide the period by 4, and you know the steps.

::: Step by step
? Sketch one wave of y = −3 cos(πx) + 1.
Midline 1, amplitude 3: between −2 and 4.
Period: 2π ÷ π = 2. Steps of 0.5.
−cos: bottom, middle, top, middle, bottom.
= (0, −2), (0.5, 1), (1, 4), (1.5, 1), (2, −2)
:::

!fn 0 4 -3 5 0.5 1 -3*cos(pi*x)+1 ~1 0,-2 0.5,1 1,4 1.5,1 2,-2 | Mark the five points and connect them with a soft curve. Then repeat.

The curve is round at the top and at the bottom, and steepest at the midline. Do not draw a zigzag.

## From a story to a formula

::: The tide
? High tide is 10 ft at 2:00 a.m., and low tide is 2 ft at 8:00 a.m. Find a function for the depth t hours after midnight.
Midline 6, amplitude 4.
From high to low takes 6 hours. That is **half** a wave, so the period is 12.
b = {2π/12} = {π/6}.
It is at the top at t = 2, so take the cosine and shift it by 2.
= D = 4 cos({π/6}(t − 2)) + 6
:::

Test it with the second fact: at t = 8, cos({π/6} × 6) = cos π = −1, so D = −4 + 6 = 2. Good.

And how deep is it at 5:00 a.m.? cos({π/6} × 3) = cos {π/2} = 0, so D = 6 ft, exactly the midline. A captain whose ship needs 8 ft would ask for the times when D is at least 8.

## Things that swing

Your heart, the length of the days over a year, a guitar string, the voltage in the wall socket: all of them can be described with these four numbers. The note A has 440 waves in one second, so its period is {1/440} of a second. If you turn the volume up, only the amplitude changes, and the note stays the same. If you play a higher note, b gets larger. Your ear has been analyzing sine waves since you were born.
