## Calculus in one sentence

You want the gradient *at a point*, but for a gradient you need two points. So take a second one at the distance h and let h become as small as you like.

f′(x) = lim (h → 0) {f(x + h) − f(x)//h}

!fn -1 4 -1 8 1 1 x^2/2 A,1,0.5 B,3,4.5 2*x-1.5 x-0.5 | The line through A and B turns towards the tangent at A when B slides down to A.

## Limits

First put the number in. If you get a value, that is the limit. If you get {0/0}, factorise.

lim (x → 5) {x² − 25//x − 5} = lim (x + 5) = 10. The function does not exist at x = 5, but it *approaches* 10. That is what a limit says.

Keep writing "lim" until you have put the number in. Leaving it out costs a mark, for x + 5 is not equal to 10.

## First principles

::: f(x) = −2x² + 4x − 3
? Calculate f(x + h) by itself first.
f(x + h) = −2(x² + 2xh + h²) + 4x + 4h − 3
f(x + h) − f(x) = −4xh − 2h² + 4h
divide by h: −4x − 2h + 4
let h go to 0
= f′(x) = −4x + 4
:::

All terms *without* h must vanish in the subtraction. If one remains, you have forgotten a sign. Every remaining term contains an h, so h can be taken out.

## The three stumbling stones

- (x + h)² = x² + **2xh** + h².
- Minus f(x) means minus *every* term. Bracket!
- Do not put h = 0 before you have cancelled.

## With a fraction

f(x) = {a//x}: {a//x + h} − {a//x} = {−ah//x(x + h)}. Divide by h, h → 0: −{a//x²}. For cubes you need (x + h)³ = x³ + 3x²h + 3xh² + h³.

## In the exam

"Determine f′(x) **from first principles**", 5 or 6 marks, every year. The rule gives you the answer in advance as a control. But the rule alone earns nothing here.

## Speed trap

A taxi drives past. Mark two lines on the pavement 20 m apart and stop the time for five cars. That is an *average* speed. Now 10 m, 5 m. Each time you come nearer to the speed at one place, but your reaction time spoils it more and more. Calculate the possible error of 0,2 s for each distance. So physics cannot reach h = 0, mathematics can. Find out how the two official systems do it: a camera with lines in the road, and "average speed over distance" on some of our highways (for example on the N3 or the R61). Which one measures an f′ and which a gradient between two points?
