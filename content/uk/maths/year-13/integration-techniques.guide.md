## Which tool?

Differentiating is a craft: with the rules you always get there. Integrating is more like a puzzle. So first *look*.

| You see | Try |
| something from the list | write it down, ÷ k |
| {f′//f} | ln\|f\| |
| a function and, next to it, the derivative of its inside | substitution (or guess and check) |
| x × something, or ln x | by parts |
| a fraction with brackets below | partial fractions |
| sin²x or cos²x | double angle |

## The list, backwards

e^(kx) → {1//k}e^(kx), cos kx → {1//k}sin kx, sin kx → **−**{1//k}cos kx, sec²kx → {1//k}tan kx, {1//x} → ln|x|.

You *divide* by k here. When you differentiate you multiply. If you aren’t sure, differentiate your answer. Takes three seconds.

::: Guess and check
? ∫ x(x² + 3)⁵ dx
Guess (x² + 3)⁶. Its derivative is 12x(x² + 3)⁵: 12 times too much.
= {1/12}(x² + 3)⁶ + c
:::

::: Top and bottom
? ∫ {x//x² + 1} dx
The derivative of the bottom is 2x. On top there’s half of it.
= {1/2}ln(x² + 1) + c
:::

## Squares of sin and cos

There’s no rule for sin²x. But cos 2x = 1 − 2 sin²x, so sin²x = {1/2}(1 − cos 2x).

::: Half a rectangle
? ∫ sin²x dx from 0 to π
{1/2}[x − {1/2}sin 2x] from 0 to π
= {π/2}
:::

A rectangle of π by 1 would have the area π. sin² fills *exactly* half of it. That’s why the "230 volts" from the socket really swing between about +325 and −325: 325² × {1/2} is about 230².

## Substitution: the chain rule backwards

1. Choose u (they usually tell you).
2. Replace **dx**: {du//dx} = … 
3. Replace *everything*. No x may be left.
4. With limits: change them too. Then you needn’t go back.

::: With limits
? ∫ x√(x + 1) dx from 0 to 3, with u = x + 1
dx = du. x = u − 1. Limits: 1 and 4.
∫ (u − 1)√u du = ∫ (u^(3/2) − u^(1/2)) du
[{2/5}u^(5/2) − {2/3}u^(3/2)] from 1 to 4
({64/5} − {16/3}) − ({2/5} − {2/3})
= {116/15}
:::

If you forget to change the dx, everything after it is worthless. It’s the most expensive mistake in this chapter.

## By parts: the product rule backwards

::: Where it comes from
? (uv)′ = u′v + uv′
Integrate both sides: uv = ∫ u′v dx + ∫ uv′ dx
= ∫ uv′ dx = uv − ∫ u′v dx ∎
:::

You swap one integral for another, and hope that it’s *easier*. So u should become simpler when you differentiate it. The order: **L A T E**. Logs, algebra (x, x²), trig, exponentials. Whatever comes first is u.

::: x and cos
? ∫ x cos 2x dx
u = x, v′ = cos 2x. u′ = 1, v = {1/2}sin 2x
{1/2}x sin 2x − ∫ {1/2}sin 2x dx
= {1/2}x sin 2x + {1/4}cos 2x + c
:::

::: The trick with the invisible 1
? ∫ ln x dx = ∫ 1 × ln x dx
u = ln x, v′ = 1. u′ = {1//x}, v = x
x ln x − ∫ 1 dx
= x ln x − x + c
:::

With x²eˣ you have to do it twice. With eˣ sin x too, and then something funny happens: the integral you started with comes back. Call it I, and solve for I like an ordinary equation: 2I = eˣ(sin x − cos x).

## Fractions

::: Take them apart first
? ∫ {7x − 1//(x − 3)(x + 1)} dx from 4 to 7
{5//x − 3} + {2//x + 1}
[5 ln|x − 3| + 2 ln|x + 1|] from 4 to 7
5 ln 4 + 2 ln 8 − 0 − 2 ln 5
10 ln 2 + 6 ln 2 − 2 ln 5
= 16 ln 2 − 2 ln 5
:::

Careful: {1//(x − 3)²} doesn’t give a log. It’s (x − 3)⁻², so −(x − 3)⁻¹. A *log only comes from the power −1*.

## Areas between two curves

∫ (upper − lower) dx, from one meeting point to the next. Whether part of it lies below the axis doesn’t matter any more: the difference is positive anyway.

::: A leaf
? How large is the leaf between y = √x and y = x²?
They meet at 0 and 1.
[{2/3}x^(3/2) − {1/3}x³] from 0 to 1
= {1/3}
:::

## Some have no answer

e^(−x²) looks harmless. It’s the famous bell curve. But there’s **no** formula for its integral out of the functions you know. Not "nobody has found one yet": it was *proved*, in the 19th century, by Joseph Liouville. So the values for the normal distribution are calculated numerically, by your calculator, too. If you ever sit in front of an integral and nothing works, it might not be your fault. (In the exam, however, it is.)
