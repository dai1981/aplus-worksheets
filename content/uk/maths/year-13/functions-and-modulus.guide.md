## A function is a machine with rules

For each input there’s **exactly one** output. That’s all. But at A level you also have to say which inputs are allowed.

- **Domain**: what may go in.
- **Range**: what can come out.

::: Read the range off a sketch
? f(x) = (x − 3)² + 2, for x ≥ 5. What’s its range?
The turning point is at x = 3, and that isn’t in the domain.
From x = 5 the curve only rises. f(5) = 6.
= f(x) ≥ 6
:::

If you’d just read "+ 2" from the completed square, you’d have said f(x) ≥ 2, and lost the mark. The domain decides.

## One after the other

fg(x) means f(g(x)): **the one next to x starts**. And the output of g has to fit into f.

::: Does it fit?
? f(x) = ln x (x > 0) and g(x) = 9 − x². For which x does fg(x) exist?
9 − x² must be positive.
= −3 < x < 3
:::

f²(x) is f(f(x)). But sin²x is (sin x)², and f⁻¹(x) is the inverse, *not* {1//f(x)}. The notation isn’t fair. You have to know it.

## Undoing

Only a **one-to-one** function has an inverse: each output comes from only one input. x² has none, because 9 comes from 3 *and* from −3. If you restrict it to x ≥ 0, it has.

::: x on both sides
? Find the inverse of f(x) = {2x + 5//x − 3}, for x ≠ 3.
y(x − 3) = 2x + 5
xy − 2x = 3y + 5
x(y − 2) = 3y + 5
= f⁻¹(x) = {3x + 5//x − 2}, for x ≠ 2
:::

"For x ≠ 2" belongs to the answer. And you get a gift from it: the domain of f⁻¹ is the range of f. So f can never give the answer 2.

The graph of f⁻¹ is the mirror image of f in **y = x**. Therefore an increasing f meets its inverse only *on* that line.

::: A shortcut
? f(x) = √(x + 6), for x ≥ −6. Where does it meet its inverse?
On y = x: √(x + 6) = x
x² − x − 6 = 0, so x = 3 or −2. But a root isn’t negative.
= (3, 3)
:::

## The modulus: how far from 0?

|x| throws the minus away. |x − 4| is the **distance** from x to 4. With that you can solve some equations by just looking.

- |x − 4| = 3: three steps from 4. So 1 and 7.
- |x − 4| < 3: *less* than three steps. 1 < x < 7.
- |x − 1| = |x − 9|: just as far from 1 as from 9. The middle: 5.

::: With x on the other side
? |2x − 5| = x + 1
2x − 5 = x + 1, so x = 6. Test: 7 = 7 ✓
2x − 5 = −(x + 1), so x = {4/3}. Test: {7/3} = {7/3} ✓
= x = 6 or x = {4/3}
:::

Test *every* solution. With |2x − 5| = x − 4 you’d get x = 1 and x = 3. Both make the right side negative. So there’s no solution at all!

!fn -1 8 -2 9 1 1 ~x-4 x+1 2*x-5@2.5:7 5-2*x@-1:2.5 | The V meets x + 1 twice. The dashed x − 4 passes underneath.

## Two modulus graphs that look alike

| You see | You do |
| y = \|f(x)\| | fold up everything that’s below the x-axis |
| y = f(\|x\|) | rub out the left side, and mirror the right one |

::: Count the solutions
? How many solutions has |x² − 4| = 3? And |x² − 4| = 5?
The folded-up middle part reaches a height of 4.
A line at 3 cuts it four times, a line at 5 only twice.
= Four and two
:::

A sketch is worth more than any algebra here.

## Tolerance

An engineer who writes |d − 20| ≤ 0.05 means: "The bolt has to have a diameter of 20 mm, and 0.05 mm more or less doesn’t matter." One short line instead of 19.95 ≤ d ≤ 20.05. That’s what the modulus is for in real life: *how far off* is what counts, not on which side.

## The machine that was its own inverse

A function with f(f(x)) = x is called **self-inverse**. {1//x} is one, and 7 − x is another.

The German Enigma machine was also one. If you typed A and got Q, then with the same setting Q gave you A. So coding and decoding could be done with the same machine: very practical. But because of the way it was built, it had a side effect: a letter could *never* be turned into itself. No fixed points!

At Bletchley Park they made good use of it. They guessed a word that would certainly be in the message, *Wetterbericht* (weather report), for instance, and pushed it along under the coded text. Wherever a letter stood above the same letter, that position was impossible. So most places dropped out at once, and Alan Turing’s machines tested the rest. A small property of a function helped to shorten a war.

