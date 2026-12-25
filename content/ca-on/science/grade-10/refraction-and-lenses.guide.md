## The fish isn’t where you see it

Ask someone who spears fish: aim **below** the fish. Light from it bends as it leaves the water, but your brain believes that light always comes straight. So the fish seems higher than it is. For the same reason a pool looks shallower than it is.

## Why it bends

Light slows down in water and glass. Imagine a lawn mower rolling from pavement onto grass at an angle. One wheel hits the grass first and slows, and the mower turns.

- into a **slower** medium: bends **towards** the normal
- into a **faster** medium: bends **away** from the normal
- straight on (0°): slows down, but doesn’t bend

!draw 360 170 ; r 0 85 360 85 #cfe6f3 ; ~ 180,10 180,160 K 2 ; > 90,20 178,84 #d99a00 ; > 181,86 228,158 #d99a00 ; ~ 180,85 262,145 S 2 ; t 40 30 "air" 14 K ; t 40 150 "water" 14 K ; t 212 24 "normal" 13 K ; t 290 118 "without bending" 12 K ; t 156 44 "larger" 12 K ; t 158 146 "smaller" 12 K | From air into water, the ray turns towards the normal.

## A number for “how slow”

**n = c ÷ v**, with c = 3.00 × 10⁸ m/s

| Medium | n |
| vacuum, air | 1.00 |
| ice | 1.31 |
| water | 1.33 |
| crown glass | 1.52 |
| diamond | 2.42 |

::: How fast in diamond?
? Find the speed of light in diamond.
v = c ÷ n = 3.00 × 10⁸ ÷ 2.42
= About 1.24 × 10⁸ m/s, less than half
:::

n is never below 1, because nothing beats light in a vacuum. If you get 0.66, you divided the wrong way round.

::: Who bends more?
? Light enters water and diamond at the same angle. In which one does it end up closer to the normal?
The larger n, the slower, the more it turns.
= Diamond
:::

## Trapped light

From water into air, light bends *away* from the normal. Tilt it more and more, and the refracted ray lies flat on the surface. That’s the **critical angle**. One degree more, and nothing gets out: **total internal reflection**.

Two conditions, always both:

1. Light goes from **slower to faster** (from larger n to smaller n).
2. The angle is **larger** than the critical angle.

| From … into air | Critical angle |
| water | 49° |
| glass | about 41° |
| diamond | 24° |

::: Out or not?
? A ray in glass hits the surface at 45°. What happens? And in water at 45°?
glass: 45 > 41, so it’s totally reflected.
water: 45 < 49, so most of it gets out.
= Trapped in glass, free in water
:::

Diamond traps light so easily that it bounces around inside many times before it leaves: that’s the sparkle. **Optical fibres** use the same effect to carry the internet along railway lines and under the lakes.

On a hot day, the road ahead looks wet. Air near the pavement is hot and faster for light. Light from the sky curves up into your eyes: a **mirage**. You’re looking at sky, not water.

## Lenses in one minute

| | **Converging** | **Diverging** |
| shape | thicker in the middle | thinner in the middle |
| parallel rays | meet at F | spread, as if from F |
| f | + | − |
| image | many kinds | always small, upright, virtual |

**Three rays** for a converging lens:

1. Parallel to the axis → through the far **F′**.
2. Through the **centre** → straight on.
3. Through the near **F** → leaves parallel.

!draw 360 165 ; - 10,85 350,85 K 1 ; e 160 85 9 62 #cfe6f3+B 0 ; o 110 85 4 K ; o 210 85 4 K ; t 110 104 "F" 14 K ; t 214 104 "F′" 14 K ; > 40,85 40,45 G ; t 40 38 "object" 12 K ; - 40,45 160,45 #d99a00 2 ; > 160,45 268,131 #d99a00 ; > 40,45 268,121 R ; > 246,85 246,112 P ; t 262 150 "image" 13 K | The object is farther away than 2F. The image is smaller, inverted and real, as in a camera or your eye.

| Object | Image | Used in |
| beyond 2F′ | smaller, inverted, real | camera, eye |
| at 2F′ | same size, inverted, real | copier |
| between 2F′ and F′ | larger, inverted, real | projector |
| at F′ | none | spotlight |
| inside F′ | larger, upright, virtual, same side | magnifying glass |

## The thin lens equation

**1/f = 1/d₀ + 1/dᵢ**  and  **M = −dᵢ/d₀**

For lenses, dᵢ is **+** on the *far* side (real) and **−** on the object’s own side (virtual).

::: A projector
? A lens has f = 12 cm. The slide is 15 cm away. Where’s the image, and how large?
1/dᵢ = 1/12 − 1/15 = 5/60 − 4/60 = 1/60
dᵢ = 60 cm
M = −60 ÷ 15 = −4
= 60 cm on the other side, 4 times larger, inverted. So the slide has to go in upside down!
:::

::: A magnifying glass
? The same lens, but a stamp is only 8 cm away.
1/dᵢ = 1/12 − 1/8 = 2/24 − 3/24 = −1/24
dᵢ = −24 cm
M = 24 ÷ 8 = 3
= 3 times larger, upright, virtual, on the stamp’s side
:::

Only the *place* of the object changed. One lens can do both jobs.

## Your eye, and its glasses

The **cornea** does most of the bending. The **lens** does the fine focus: small muscles make it rounder for near things. The image falls on the **retina**, upside down, and your brain turns it round.

| | Near-sighted (myopia) | Far-sighted (hyperopia) |
| blurry | far things: the board | near things: a book |
| the image forms | **in front of** the retina | **behind** it |
| because | the eyeball is too long | it’s too short |
| fixed by | **diverging** lens (−) | **converging** lens (+) |

::: Read a prescription
? A student’s glasses say −2.50. What’s her problem, and what’s the focal length? (Power in dioptres = 1 ÷ f in metres.)
Minus means diverging: she’s near-sighted.
f = 1 ÷ (−2.50)
= −0.40 m, so 40 cm
:::

After about 45, the lens gets stiff, and most people need reading glasses. That’s *presbyopia*. Studies find that children who spend more time outdoors become near-sighted less often.

Many people don’t know that OHIP pays for a full eye exam once a year for everyone under 20. If the board looks blurry, that’s a good start.

## Two lenses are better

A **telescope** has a long-f lens to gather light and a short-f one to magnify. A **microscope** has a very short-f objective close to the object. In both, the first lens makes a real image, and the second is a magnifying glass for it.

::: Which one is stronger?
? A telescope magnifies by f(objective) ÷ f(eyepiece). It has 900 mm and an eyepiece of 25 mm. You change to 10 mm. What happens?
900 ÷ 25 = 36
900 ÷ 10 = 90
= From 36 to 90 times. A *shorter* eyepiece magnifies more. But the image gets dimmer, so large isn’t always better.
:::

Donna Strickland from Guelph, a professor at Waterloo, won the Nobel Prize in Physics in 2018. Her way of making very short, very strong laser pulses is now used to reshape corneas, so that some people don’t need glasses at all.

## For the course

Make a sign card: *converging f +, diverging f −; real dᵢ +, virtual dᵢ −; upright M +, inverted M −.* Then every problem is three steps: **list** what you know with signs, **solve** for 1/dᵢ and flip, **say** it in SALT words. A number without words loses marks.
