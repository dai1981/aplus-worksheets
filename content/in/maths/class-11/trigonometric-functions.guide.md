## Out of the triangle

In Class 10 an angle was at most 90°, because it had to fit in a right triangle. Now an angle is an amount of **turning**, and the pointer of a fan may turn 765° or −120°. The triangle is too small for that, so the definition moves to a circle of radius 1: turn by x from the positive x-axis, and the point you reach is **(cos x, sin x)**.

!fn -1.5 1.5 -1.3 1.3 1 1 c:cos(t);sin(t)@0:2*pi c:t*cos(pi/3);t*sin(pi/3)@0:1 P,0.5,0.866 | The unit circle: the coordinates of P are the cosine and the sine

One picture settles many facts. The point is at distance 1 from O, so cos² x + sin² x = 1. No coordinate can leave [−1, 1], so sin x = 1.2 is impossible. And after 2π the point is back, so everything repeats.

## Radian: the radius bent along the circle

Cut a thread as long as the radius and lay it on the rim. The angle it covers is 1 radian, about 57° 16′. The whole rim is 2πr, so 2π threads fit, and that is why 2π radian = 360° and **π radian = 180°**.

| Degrees | 30° | 45° | 60° | 90° | 180° |
| Radians | π/6 | π/4 | π/3 | π/2 | π |

With θ threads of length r, the arc is l = rθ. The formula is true **only** in radians.

::: Two circles
? Arcs of the same length subtend 65° and 110° at the centres of two circles. Find the ratio of the radii.
r₁ × 65 = r₂ × 110, since the change to radians is the same factor on both sides
r₁ : r₂ = 110 : 65
= 22 : 13
:::

## Signs, and any angle at all

The signs come straight from the coordinates. In the second quadrant x is negative and y positive: so cos is minus and sin is plus. “All, Sin, Tan, Cos” is just this fact in a sentence.

For a big or strange angle, work in three moves: remove full turns, note the quadrant, use the acute reference angle.

::: sin (−11π/3)
? Find the value
Add 2π twice: −11π/3 + 4π = π/3
π/3 is in the first quadrant
= sin (π/3) = √3/2
:::

::: All six from one
? cos x = −3/5 and x lies in the third quadrant
sin² x = 1 − 9/25 = 16/25
Third quadrant: sin x is negative, sin x = −4/5
tan x = (−4/5) ÷ (−3/5) = 4/3
= sec x = −5/3, cosec x = −5/4, cot x = 3/4
:::

The minus sign is the whole difficulty. A square root gives ±, and only the quadrant decides.

## Where does cos(x + y) come from?

The proof is worth one careful reading; all the other identities hang on it.

Put P₁ at angle x, P₂ at angle x + y and P₃ at angle −y on the unit circle, and let P₄ = (1, 0). From P₁ to P₃ the turn is x + y, and from P₂ to P₄ it is x + y as well. Equal turns, equal chords: P₁P₃ = P₂P₄. Now use the distance formula.

::: The two chords squared
? P₁ = (cos x, sin x), P₃ = (cos y, −sin y)
P₁P₃² = (cos x − cos y)² + (sin x + sin y)²
= 2 − 2(cos x cos y − sin x sin y) <!--wrong-->
P₂P₄² = (1 − cos(x + y))² + sin²(x + y)
= 2 − 2 cos(x + y) <!--wrong-->
= cos(x + y) = cos x cos y − sin x sin y
:::

From here it runs by itself. Replace y by −y for cos(x − y). Write sin(x + y) as cos(π/2 − x − y) for the sine formula. Divide sine by cosine for tan(x + y). Put y = x for the double angles. Put 2x and x for the triple ones.

::: sin 75° without a table
? 75° = 45° + 30°
sin 45° cos 30° + cos 45° sin 30°
(1/√2)(√3/2) + (1/√2)(1/2)
= (√3 + 1)/(2√2)
:::

## A family tree for the formulas

| Start | Do this | You get |
| cos(x + y) | y = x | cos 2x = cos² x − sin² x |
| cos 2x | use cos² x = 1 − sin² x | cos 2x = 1 − 2 sin² x |
| sin(2x + x) | expand and tidy | sin 3x = 3 sin x − 4 sin³ x |
| cos(2x + x) | expand and tidy | cos 3x = 4 cos³ x − 3 cos x |
| sin(A + B) + sin(A − B) | A + B = x, A − B = y | sin x + sin y = 2 sin((x + y)/2) cos((x − y)/2) |

A student who can walk down this tree does not have to fear forgetting one line in the examination hall.

## Reading the graphs

!fn 0 2*pi -1 1 pi/2 1 sin(x) cos(x) | sin x (green) and cos x (orange): the same wave, π/2 apart

sin and cos have domain R and range [−1, 1]. tan x breaks at π/2, 3π/2 and so on, where cos x = 0; its range is R and it repeats after π, not 2π. sec x and cosec x never take a value between −1 and 1.

General solutions, such as x = nπ + (−1)ⁿ y for sin x = sin y, are kept for formative work in the CBSE curriculum of 2026–27. For JEE you will want them.

## Aryabhata’s half-chord

Around the year 499 Aryabhata made a table of *ardha-jya*, half-chords, in steps of 3° 45′. That half-chord is our sine. The word *jya* travelled as *jiba* into Arabic, was misread as *jaib*, a fold, and was translated into Latin as *sinus*. So the word on your calculator began in India, and it took a wrong turn on the way.

**Tonight’s ten minutes.** Draw a circle of radius 10 cm on graph paper. Mark the points at 0°, 15°, 30° … 90°, and read each height. Divided by 10 they are your own table of sines. How close is 15° to (√3 − 1)/(2√2) ≈ 0.259?
