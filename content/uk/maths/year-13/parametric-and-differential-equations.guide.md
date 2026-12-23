## Two topics, one idea: change

In the first half **time** t draws a curve. In the second a rule tells you how fast something changes, and you find out what it *is*.

## Part 1: get rid of t

| x and y are … | Do this |
| simple in t | make t the subject and put it in |
| with sin t and cos t | sin² + cos² = 1 |
| with tan t and sec t | 1 + tan² = sec² |
| sin t and cos 2t | cos 2t = 1 − 2sin² t |

::: An ellipse
? x = 3 + 2cos t, y = 5 sin t
cos t = {x − 3//2}, sin t = {y/5}
= {(x − 3)²//4} + {y²//25} = 1
:::

::: Mind the ends
? x = sin t, y = cos 2t, for all t. What’s the curve?
y = 1 − 2x²
But sin t only goes from −1 to 1!
= A piece of a parabola, with −1 ≤ x ≤ 1
:::

The Cartesian equation doesn’t know this limit. *You* have to write it down.

## Area

∫ y dx becomes ∫ y {dx//dt} dt, with the limits for **t**.

::: From t to t
? x = t², y = 2t. What’s the area under the curve from t = 0 to t = 3?
{dx//dt} = 2t
∫ 2t × 2t dt = [{4/3}t³] from 0 to 3
= 36
:::

## The curve of the bicycle reflector

Stick a dot on the tyre and ride past somebody in the dark. The dot draws arches: x = r(t − sin t), y = r(1 − cos t). It’s called a **cycloid**.

When the dot touches the road, t = 0, and both {dx//dt} = r(1 − cos t) and {dy//dt} = r sin t are 0. So for a moment the dot stands completely *still*, however fast you ride! And at the top it goes twice as fast as you do.

How long is one arch? For many years nobody could say. In 1658 an Englishman found it: exactly **8r**. No π! He was an astronomer of 25, and later he built St Paul’s Cathedral. His name was Christopher Wren.

## Part 2: from words to an equation

| Words | Equation |
| "The rate at which P grows is proportional to P." | {dP//dt} = kP |
| "Its temperature falls at a rate proportional to the difference from the room (20°)." | {dT//dt} = −k(T − 20) |
| "The depth falls at a rate proportional to its square root." | {dh//dt} = −k√h |

"Rate" is the derivative with respect to t. "Falls" is a minus. "Proportional" is k.

## Separate, then integrate

All the y on the side of the dy, all the x on the side of the dx.

::: With a condition
? {dy//dx} = xy², and y = 1 when x = 0
∫ y⁻² dy = ∫ x dx
−{1//y} = {1/2}x² + c, and c = −1
{1//y} = 1 − {1/2}x²
= y = {2//2 − x²}
:::

- **One** c is enough, and it has to come *when you integrate*. If you add it at the end, it’s in the wrong place.
- Put in the condition as early as possible.
- With ln y = … + c the c becomes a factor in front: y = A × e to the …, because e^c is just another constant.

## The bath that empties

::: Two halves aren’t equal
? A tank is 4 m deep in water. {dh//dt} = −k√h. After 10 minutes only 1 m is left. When is it empty?
∫ h^(−1/2) dh = −∫ k dt: 2√h = −kt + c
t = 0, h = 4: c = 4
t = 10, h = 1: 2 = 4 − 10k, so k = 0.2
h = 0: 0 = 4 − 0.2t
= After 20 minutes
:::

Three metres in the first ten minutes, and for the last *one* it needs ten more. The less water, the less pressure.

## Growth with a limit

{dP//dt} = kP would let every population explode. In reality food and space run out. A better model has a brake in it.

::: The beavers are back
? In a river valley there’s room for 10 (hundred) beavers. {dP//dt} = {1/20}P(10 − P), and at first P = 2. When is it half full?
∫ {1//P(10 − P)} dP = ∫ {1/20} dt
Partial fractions: {1/10}[ln P − ln(10 − P)] = {t/20} + c
ln({P//10 − P}) = {t/2} + d, and at t = 0: d = ln {2/8} = ln {1/4}
P = 5: ln 1 = {t/2} + ln {1/4}
= t = 2 ln 4, about 2.8 years
:::

Beavers were hunted to extinction in Britain in about the 16th century. Since 2009 they’ve been living in Scotland again, and later in Devon. They follow such an S-shaped curve: slow at first, then fast, then slow again.

## "Comment on the model"

Three marks that many people give away. What may you write?

- What happens for large t? Does that make sense? (Does the temperature really go to 20°?)
- What was treated as constant although it isn’t? (Weather, illness, food.)
- Is P a whole number? There’s no such thing as 3.7 beavers. For large numbers it doesn’t matter.
