## A machine with a name

A function is a machine: one number in, exactly one number out. "f(x) = 3x − 5" means: this machine is called f, and it does "times 3, minus 5" to whatever you put in.

The brackets don’t mean "times". They’re the *opening* of the machine.

::: Whatever you put in
? f(x) = 3x − 5. Find f(4), f(−2), f(a) and f(2x + 1).
12 − 5 and −6 − 5
3a − 5
3(2x + 1) − 5
= 7, −11, 3a − 5 and 6x − 2
:::

Always put what goes in into brackets. Then nothing can go wrong with −2 or with 2x + 1.

::: The other way round
? f(x) = 3x − 5. For which x is f(x) = 16?
3x = 21
= 7
:::

f(16) and f(x) = 16 are two quite different questions! In the first, 16 goes in. In the second, it comes out.

## Two machines in a row

**fg(x)** means f(g(x)). The one nearest to the x gets it first: g, and then f.

!flow x ; do g ; then f ; fg(x) | Read it from the inside out.

It’s like socks and shoes: "shoes(socks(foot))". First the socks. And if you do it the other way round, the result isn’t the same.

::: Both ways
? f(x) = x² and g(x) = x + 3. Find fg(x) and gf(x).
fg: first + 3, then square: (x + 3)²
gf: first square, then + 3: x² + 3
= x² + 6x + 9 and x² + 3
:::

::: The same machine twice
? f(x) = 2x + 1. What is ff(x)?
2(2x + 1) + 1
= 4x + 3
:::

ff(x) isn’t (2x + 1)². It’s twice *through* the machine.

::: An equation
? f(x) = 4x − 1 and g(x) = x² + 2. Solve gf(x) = 27.
(4x − 1)² + 2 = 27
(4x − 1)² = 25, so 4x − 1 = 5 or −5
= x = 1.5 or x = −1
:::

## Backwards through the machine

f⁻¹ is the **inverse**: it undoes what f has done. If f turns 7 into 16, then f⁻¹ turns 16 into 7.

Careful: f⁻¹(x) is **not** {1//f(x)}. The −1 is only a name here. (Whoever invented that wasn’t thinking of students.)

**Way 1, in your head.** Write down the steps, turn round the order, and reverse each one.

f: × 3, − 5. Back: + 5, ÷ 3. So f⁻¹(x) = {x + 5//3}.

**Way 2, with algebra.** Always works, even if x appears twice.

::: Three lines
? f(x) = {2x − 7//4}. Find f⁻¹(x).
y = {2x − 7//4}
4y + 7 = 2x, so x = {4y + 7//2}
Swap the letters.
= f⁻¹(x) = {4x + 7//2}
:::

::: x twice
? f(x) = {x + 2//x − 1}. Find f⁻¹(x).
y(x − 1) = x + 2
yx − x = y + 2. Now take out x.
x(y − 1) = y + 2
= f⁻¹(x) = {x + 2//x − 1}
:::

This function is its *own* inverse. Test it: f(4) = {6/3} = 2, and f(2) = {4/1} = 4. Back again! f(x) = 10 − x and f(x) = {12//x} can do the same.

## A quick check

Send a number through both machines. If you put in 5 and don’t get 5 out again, there’s a mistake.

And if you know that f(4) = −11, then f⁻¹(−11) = 4 at once, *without* knowing the function. Exam questions like to hide such presents.

## In the picture

The graph of f⁻¹ is the graph of f, reflected in the line **y = x**. Of course: x and y have been swapped.

!fn -5 6 -5 6 1 1 2*x-2 x/2+1 ~x | y = 2x − 2 and its inverse y = 0.5x + 1. The mirror is dashed.

## Can you always go back?

f(x) = x² turns 5 into 25, and −5 into 25, too. So if 25 comes out: what went in? You can’t know. There’s no inverse, unless we agree to put in only numbers from 0 upwards. Then it’s √x.

That’s also why your phone can keep a secret. There are functions which are easy forwards, but practically impossible backwards. Your password goes through such a "one-way function", and only the result is saved. When you log in, the phone does it again and compares. Even if somebody steals the list, they can’t get back to your password.

## In real life

- Pounds → euros → yen: a composite function.
- Celsius → Fahrenheit: f(C) = 1.8C + 32. The inverse takes you back: {F − 32//1.8}.
- "20% off, and then £5 off" is not the same as "£5 off, and then 20% off".

::: Which is better for you?
? A jacket costs £60. f(x) = 0.8x and g(x) = x − 5. Compare gf(60) and fg(60).
gf: 48 − 5 = 43. fg: 0.8 × 55 = 44
= First the 20%, then the £5. You save £1 more.
:::
