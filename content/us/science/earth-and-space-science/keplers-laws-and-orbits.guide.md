## Eight minutes of arc

Around 1600 the Danish astronomer Tycho Brahe measured the positions of Mars for 20 years, without a telescope, with an accuracy nobody had reached before. His assistant Johannes Kepler tried to fit a circle through the data. After years of calculating, only one tiny difference was left: 8 minutes of arc, about a quarter of the width of the Moon. Anyone else would have said, "Close enough!" Kepler trusted the data and threw the circle away, after 2,000 years. "These eight minutes," he wrote, showed the way to a new astronomy.

## Law 1: Ellipses

!draw 360 210 ; e 180 98 150 82 none+B ; o 90 98 13 Y+O ; o 270 98 3 S+D ; o 30 98 7 L+B ; o 330 98 7 L+B ; > 30,88 30,46 G "" 4 ; > 330,108 330,128 G "" 4 ; <> 38,150 322,150 S "" 2 ; t 90 130 "Sun" 13 ; t 270 88 "empty" 12 ; t 54 70 "fast" 13 G ; t 300 116 "slow" 13 G ; t 180 144 "2a" 14 ; t 30 202 "perihelion" 12 ; t 326 202 "aphelion" 12 | The Sun is in one focus and not in the center. (Drawn far too flat for a planet.)

- **a** = half of the longest diameter = average distance
- **eccentricity e** = distance from center to focus ÷ a. 0 is a circle, close to 1 is a long cigar.

| Body | e | Closest (AU) | Farthest (AU) |
| Earth | 0.017 | 0.983 | 1.017 |
| Mars | 0.093 | 1.38 | 1.67 |
| Pluto | 0.25 | 29.7 | 49.3 |
| Halley's Comet | 0.967 | 0.59 | 35.1 |

::: From the ends to a and e
? Find a and e for Halley.
a = (0.59 + 35.1) ÷ 2 ≈ 17.8. e = (35.1 − 0.59) ÷ (35.1 + 0.59) ≈ 0.967
= 17.8 AU and 0.967
:::

**Make an ellipse:** two pins, a loop of string, a pencil. Move the pins closer together: rounder.

::: The seasons
? Earth is closest to the Sun around January 3. What does this tell you about the cause of winter?
= Distance is not the cause (the difference is only 3%). It is the tilt of the axis.
:::

## Law 2: Equal areas in equal times

The line from the Sun to the planet sweeps the same area each month. Close to the Sun the piece of cake is short, so it must be *wide*: the planet is fast.

At the two ends of the orbit: **r₁ × v₁ = r₂ × v₂**

::: Halley races
? At perihelion (0.59 AU) it has 54.6 km/s. How fast is it at aphelion (35.1 AU)?
0.59 × 54.6 ÷ 35.1 ≈ 0.92
= 0.92 km/s. The comet spends most of its 75 years far out in the dark, and just a few months close to us.
:::

In terms of energy: falling toward the Sun, PE becomes KE.

## Law 3: T² = a³

T in years, a in AU, for everything that orbits **the Sun**.

| Planet | a (AU) | a³ | T (years) | T² |
| Venus | 0.723 | 0.378 | 0.615 | 0.378 |
| Earth | 1 | 1 | 1 | 1 |
| Mars | 1.524 | 3.54 | 1.881 | 3.54 |
| Jupiter | 5.20 | 141 | 11.86 | 141 |

::: Period from distance
? The dwarf planet Ceres is at 2.77 AU. How long is its year?
2.77³ ≈ 21.3. √21.3 ≈ 4.6
= 4.6 years
:::

::: Distance from period
? A comet returns every 64 years. How large is a?
64² = 4,096. The cube root is 16, because 16 × 16 × 16 = 4,096
= 16 AU
:::

::: Does Halley obey, too?
? a = 17.8 AU. Calculate T.
17.8³ ≈ 5,640. √5,640 ≈ 75.1
= 75 years. The law counts only a, no matter how flat the ellipse is.
:::

**Why?** Newton could show it. For a circle: gravity supplies the pull toward the center.

GMm ÷ r² = mv² ÷ r, with v = 2πr ÷ T

Put v in and solve for T²: **T² = (4π² ÷ GM) × r³**

The mass m of the planet cancels. M is the mass in the center. So for satellites of Earth the law has the same form but another number.

## Speeds

v = 2πr ÷ T

::: Earth and Neptune
? r = 1.496 × 10⁸ km, T = 3.156 × 10⁷ s. Neptune: 30.1 times as far, 165 times as long. How fast are they?
2π × 1.496 × 10⁸ ÷ (3.156 × 10⁷) ≈ 29.8. 29.8 × 30.1 ÷ 165 ≈ 5.4
= 29.8 km/s and 5.4 km/s. Farther out: a longer way *and* slower.
:::

::: Geostationary
? The ISS orbits at r = 6,780 km in 92.7 min. At which r does a satellite need 1,436 min (one turn of the Earth)?
(1,436 ÷ 92.7)² ≈ 240. The cube root of 240 ≈ 6.21. 6,780 × 6.21
= About 42,100 km from the center of the Earth. There, TV satellites seem to stand still.
:::

::: Weigh a planet
? Jupiter's moon Io: r = 4.22 × 10⁸ m, T = 1.53 × 10⁵ s. Find the mass of Jupiter: M = 4π²r³ ÷ (GT²).
39.5 × 7.52 × 10²⁵ ÷ (6.67 × 10⁻¹¹ × 2.34 × 10¹⁰) ≈ 1.9 × 10²⁷
= 1.9 × 10²⁷ kg, 318 Earths. That is how we know masses that nobody can put on a scale.
:::

## Let the computer predict

An orbit on the screen needs just four lines that are repeated:

`a = -G*M*r / (d*d*d)` `v = v + a*dt` `r = r + v*dt` `t = t + dt`

(r and v are vectors, d is the distance.) Start with the values of Earth and dt = 1 hour. Then change **one** thing:

| Change | What you see |
| start speed 10% higher | ellipse, longer year |
| start speed × 1.42 | no return: escape |
| start speed 0 | it falls into the Sun in about 65 days |
| dt = 20 days | the orbit gets jagged and wrong: a flaw of the *simulation* |

::: Check your simulation
? How do you notice whether your program is right?
= Test it with planets whose T is known, or check that T² ÷ a³ is always 1
:::

## Typical mistakes

- T = a³ without the square, or the root forgotten
- days or km in T² = a³ (only years and AU, and only around the Sun)
- the Sun in the center of the ellipse
- "A heavier planet orbits faster." Its mass does not matter.

