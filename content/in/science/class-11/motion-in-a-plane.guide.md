## One idea carries the chapter

A boat crosses the Hooghly while the river pushes it seaward. A stone flies towards a mango. In both cases there are two motions *at the same time that do not disturb each other*. Split them, treat each as a straight-line problem, and join them through the one thing they share: **time**.

## Vectors: add by components

The triangle is for understanding, the components for calculating.

> Aₓ = A cos θ, A_y = A sin θ
>
> R² = A² + B² + 2AB cos θ

::: What is the smallest, what the largest?
? Two forces of 7 N and 3 N act on a point. Between which limits does the resultant lie? At what angle is it √(7² + 3²)?
7 + 3 = 10
7 − 3 = 4
At 90° the cosine is 0.
= From 4 N to 10 N; at 90° it is about 7.6 N. An answer such as 3 N or 11 N in an MCQ can be struck out at once.
:::

The board may ask for a *derivation of the parallelogram law*: extend the base, drop the perpendicular, Pythagoras, then tan α = B sin θ ÷ (A + B cos θ).

## Crossing the river

::: Shortest time or shortest way?
? A river 120 m wide flows at 3 m/s. A boat makes 5 m/s in still water. (a) How long does the quickest crossing take, and where does it land? (b) How long does it take to land exactly opposite?
(a) Steer straight across: 120 ÷ 5 = 24 s, drift 3 × 24 = 72 m
(b) Steer upstream; across remain √(5² − 3²) = 4 m/s
120 ÷ 4 = 30
= (a) 24 s, 72 m downstream. (b) 30 s. The river has *no* influence on the quickest time.
:::

The same with rain: the umbrella is tilted towards the *relative* velocity, tan θ = your speed ÷ speed of the rain.

## The projectile

Horizontally: no force, so constant velocity. Vertically: free fall.

!draw 340 160 ; - 20,140 330,140 K 2 ; c O 3 "M30,140 Q170,-60 310,140" ; > 30,140 82,68 B "u" ; > 170,40 226,40 G "" ; t 200 28 "u cos θ" 12 G ; > 170,42 170,82 R "" ; t 184 80 "g" 13 R ; t 170 156 "range" 12 K ; t 66 132 "θ" 13 K | At the top only the horizontal part is left. g never changes.

The derivation in four lines:

> x = u cos θ · t
>
> y = u sin θ · t − ½gt²
>
> put t = x ÷ (u cos θ) into the second line
>
> **y = x tan θ − gx² ÷ (2u² cos² θ)**, a parabola

From y = 0 follow T = 2u sin θ ÷ g and R = u² sin 2θ ÷ g. From v_y = 0 follows H = u² sin² θ ÷ 2g.

::: Neeraj’s javelin, simplified
? A javelin leaves the hand at 29 m/s at 36°. How far would it fly without air and from ground level? (g = 9.8, sin 72° = 0.951)
29² = 841
841 × 0.951 ÷ 9.8 is about 81.6
= About 82 m. The real throws of almost 90 m need more speed, a release above the ground, and a javelin that *glides* on the air. A model is a beginning, no judgement.
:::

Because sin 2θ = sin(180° − 2θ), the angles θ and 90° − θ give the *same* range. 45° gives the largest, but only if start and landing are at the same height.

::: From a cliff
? A stone is thrown *horizontally* at 15 m/s from a height of 80 m. Where and with what velocity does it land? (g = 10)
80 = 5t², so t = 4 s
x = 15 × 4 = 60 m
v_y = 40 m/s, v = √(15² + 40²), about 42.7
= 60 m away, at about 43 m/s and at an angle of about 69° below the horizontal. A stone merely dropped would need the same 4 s.
:::

## Round in a circle

Constant speed, but a new direction each moment. So there is an acceleration towards the centre.

> a = v²/r = ω²r = 4π²r/T²

Derivation idea: the triangle of positions (r, r, Δr) and the triangle of velocities (v, v, Δv) are *similar*. So Δv/v = Δr/r. Divide by Δt.

::: On the giant wheel
? A wheel of radius 10 m turns once in 20 s. What are speed and acceleration?
2 × 3.14 × 10 ÷ 20 = 3.14 m/s
3.14² ÷ 10 is about 0.99
= 3.1 m/s, about 1 m/s², a tenth of g. At the top you feel lighter by a tenth, at the bottom heavier by the same.
:::

## Traps

- At the top of the path v is *not* zero (only v_y is).
- Put the calculator in degrees.
- R uses sin **2θ**, H uses sin² θ. For 45°: H = R ÷ 4.

**Write it yourself:** a water hose with constant pressure. Measure the range for 15°, 30°, 45°, 60°, 75° with a protractor and a plumb line. Plot R against sin 2θ. A straight line? What does its slope tell you about the speed of the water?
