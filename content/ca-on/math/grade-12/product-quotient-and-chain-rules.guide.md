## Why (fg)′ isn't f′g′

x² × x³ = x⁵, with derivative 5x⁴. But 2x × 3x² = 6x³. Not even the exponent is right. So products need a rule of their own.

## The growing rectangle

A rectangle is f long and g wide. Both grow a little.

!draw 480 230 ; r 110 25 190 120 #dbefe2+#006633 0 ; r 300 25 40 120 #fdf0dd+#d98a1f 0 ; r 110 145 190 32 #fdf0dd+#d98a1f 0 ; r 300 145 40 32 #ffffff+#c0392b 0 ; t 205 92 "f × g" 24 #006633 ; t 392 90 "f′ × g" 20 #2b2b2b ; t 205 168 "f × g′" 20 #2b2b2b ; t 400 168 "tiny!" 18 #c0392b ; t 205 206 "length f" 18 #2b2b2b ; t 72 92 "width g" 18 #2b2b2b | Two strips are added: one because the length grows, one because the width grows. The corner is so small that it disappears in the limit.

**(fg)′ = f′g + fg′**

::: Product
? y = (x² + 1)(4x − 3)
2x(4x − 3) + (x² + 1) × 4
8x² − 6x + 4x² + 4
= 12x² − 6x + 4
:::

Expand to check: 4x³ − 3x² + 4x − 3 gives 12x² − 6x + 4. The same!

## Quotient

**({f/g})′ = {f′g − fg′//g²}**

The order counts here because of the minus: *top′ × bottom first*.

::: Quotient
? y = {2x + 1//x − 3}
{2(x − 3) − (2x + 1) × 1//(x − 3)²}
= −{7//(x − 3)²}
:::

Where does it come from? Let q = {f/g}, so f = qg. Product rule: f′ = q′g + qg′. Solve for q′: {f′ − qg′//g}. Put in q = {f/g} and tidy up. If you forget the rule, you can also write {f/g} as f × g^(−1).

## Chain: wheels in wheels

A turns 3 times as fast as B, and B 2 times as fast as C. So A turns 6 times as fast as C. Rates *multiply*.

**(f(g(x)))′ = f′(g(x)) × g′(x)**

"Outside first, leave the inside alone, times the derivative of the inside."

::: Chain
? y = (3x² − 1)⁵
Outside: 5(...)⁴. Inside: 6x.
= 30x(3x² − 1)⁴
:::

::: Root
? y = √(x² + 9) = (x² + 9)^({1/2})
{1/2}(x² + 9)^(−{1/2}) × 2x
= {x//√(x² + 9)}
:::

The factor at the end is what gets forgotten. Say it out loud: "... times the inside."

## All in one

::: Product and chain
? y = x²(2x − 1)³
2x(2x − 1)³ + x² × 3(2x − 1)² × 2
Common: 2x(2x − 1)² [ (2x − 1) + 3x ]
= 2x(2x − 1)²(5x − 1)
:::

Factoring at the end isn't cosmetics. Now you see at once where the slope is zero: 0, {1/2}, {1/5}.

## Which rule first?

Look for what you'd calculate *last*, if you put a number in. If it's a multiplication → product. A division → quotient. A power or a root → chain. For x²(2x − 1)³ the last step is ×, so product. For (x²(2x − 1))³ it's "cubed," so chain.

## The balloon

Air goes in at 100 cm³ per second. V = {4/3}πr³. How fast does the radius grow at r = 10? {dV//dt} = 4πr² × {dr//dt} (that's the chain rule). 100 = 400π × {dr//dt}, about 0.08 cm/s. At r = 5 it's four times as fast. Blow up a balloon with even breaths and measure the circumference after each: big jumps first, then hardly any. Now you know why.

## For the course

MCV4U: "*Verify* the product, quotient and chain rules ... numerically or symbolically." Testing them on examples you can also expand is exactly that. In the test, first ask: "Can I simplify before?" {x³ + 2x//x} is x² + 2. No quotient rule needed at all.
