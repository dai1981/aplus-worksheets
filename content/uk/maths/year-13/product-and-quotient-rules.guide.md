## Even Leibniz got it wrong at first

What’s the derivative of u × v? In November 1675 Gottfried Leibniz noted that it might be u′ × v′. Ten days later he saw that it was wrong. So if you’ve ever written that, you’re in the best company.

One example is enough: x × x = x². u′v′ would give 1 × 1 = 1. But the derivative is 2x.

## The rectangle that grows

!draw 430 190 ; r 30 30 200 100 H+G ; r 230 30 30 100 F+O ; r 30 130 200 22 L+B ; r 230 130 30 22 I+K ; t 130 84 "uv" 18 ; t 130 146 "u × δv" 13 ; t 245 84 "v×δu" 11 ; t 130 22 "u" 15 ; t 18 84 "v" 15 ; t 350 70 "new area:" 14 ; t 350 92 "two strips" 14 ; t 350 114 "and a crumb" 14 | The crumb is tiny × tiny.

If u grows a little and v grows a little, the area gets two strips: v × δu and u × δv. The small corner δu × δv is so tiny that it disappears in the limit. So

**(uv)′ = u′v + uv′**

*"One at a time, and leave the other alone."*

::: The same, properly
? δ(uv) = (u + δu)(v + δv) − uv = v δu + u δv + δu δv
Divide by δx: v{δu//δx} + u{δv//δx} + δu{δv//δx}
δx → 0: the last one goes to 0 × v′.
= u′v + uv′ ∎
:::

## Four boxes

Write them down *before* you start. It takes ten seconds and saves most mistakes.

::: With a chain inside
? y = x²(2x − 5)⁴
u = x², u′ = 2x
v = (2x − 5)⁴, v′ = 8(2x − 5)³
2x(2x − 5)⁴ + 8x²(2x − 5)³
Take out 2x(2x − 5)³: what’s left is (2x − 5) + 4x
= 2x(2x − 5)³(6x − 5)
:::

Taking out the common factor isn’t decoration. Now you can see where y′ = 0: at 0, {5/2} and {5/6}. In the long form you’d never find that.

## The quotient rule comes from the product rule

::: Derive it
? y = {u//v}, so u = yv.
u′ = y′v + yv′
y′ = {u′ − yv′//v}. Now y = {u//v} again, and multiply top and bottom by v.
= y′ = {vu′ − uv′//v²} ∎
:::

On top there’s a **minus**, so the order matters. "Bottom times the derivative of the top" comes first. If you mix it up, the sign is wrong.

::: Three more for your collection
? y = tan x = {sin x//cos x}
{cos x × cos x − sin x × (−sin x)//cos²x} = {1//cos²x}
= sec²x
:::

In the same way: cot x gives −cosec²x, and sec x gives sec x tan x. "Show that …" with one of these is a favourite. They want to see the quotient rule in it.

## When do you need neither?

| Function | Better |
| (x + 1)(x − 4) | multiply out |
| {x³ + 5//x} | divide: x² + 5x⁻¹ |
| {4//(3x + 1)²} | 4(3x + 1)⁻² and the chain rule |
| ln(x²√(x + 1)) | log laws first: 2 ln x + {1/2}ln(x + 1) |

Look for a second before you fire the big gun.

## A medicine in the blood

::: When is it strongest?
? After you take a tablet, the amount in the blood is C = 12t e^(−t/2) mg per litre after t hours. When is it at its highest?
u = 12t, u′ = 12. v = e^(−t/2), v′ = −{1/2}e^(−t/2)
C′ = 12e^(−t/2) − 6t e^(−t/2) = 6e^(−t/2)(2 − t)
e to any power is never 0. So t = 2.
C(2) = 24e⁻¹
= After 2 hours, about 8.8 mg per litre
:::

::: And when does it fall fastest?
? There C″ = 0.
C′ = (12 − 6t)e^(−t/2)
C″ = −6e^(−t/2) − (6 − 3t)e^(−t/2) = (3t − 12)e^(−t/2)
= After 4 hours
:::

That’s a point of inflexion. t pulls the curve up, e^(−t/2) pulls it down, and the exponential always wins in the end.

## Price × number

A baker sells n loaves at a price p. Income: pn. Now he raises the price a little. The income changes by p′n (each loaf brings in more) *plus* pn′ (but he sells fewer, so that’s negative). Whether it’s worth it depends on which of the two is larger.

::: A calculation
? A loaf costs £2 and 300 are sold a day. The price rises by 5p a month, and the number falls by 6 a month. What happens to the income?
0.05 × 300 + 2 × (−6) = 15 − 12
= It rises, by about £3 a day each month
:::

After five months the price is £2.25, and the gain is exactly 0: then stop. In economics they’ve filled whole books with this rule and call it "elasticity". But it’s only u′v + uv′.
