## Draw the body alone

Nearly every mistake in this chapter comes from *one* habit skipped: the **free body diagram**. Cut the body out of its world, and draw only the forces that act *on it*. Not the forces it exerts on others, not “ma”, not “centripetal force” as an extra arrow.

!draw 340 160 ; p S 20,140 260,140 260,30 ; p O 128,66 168,48 184,82 144,100 ; > 156,74 156,142 R "" ; > 156,74 128,16 G "" ; > 156,74 216,46 B "" ; t 170 136 "mg" 13 W ; t 112 24 "N" 13 G ; t 232 40 "" 12 B ; t 222 62 "f" 13 W ; t 60 134 "θ" 13 K | A block at rest on a slope: three forces and no more

For a slope take axes *along* and *across* it. Then mg splits into mg sin θ (down the slope) and mg cos θ (into it).

## The three laws again, sharper

1. No net force → constant velocity. Defines force *qualitatively*.
2. **F = dp/dt**. For constant mass, ma. For a rocket or a conveyor belt you need the full form.
3. Forces come in pairs, on *two* bodies, of the same kind.

From the third law comes the conservation of momentum: the force on A is the opposite of the force on B, so the two momenta change at opposite rates, and their sum stays constant.

::: Sand on the belt
? Sand falls at 2 kg/s on a belt that moves at 3 m/s. What force keeps the speed constant?
F = v × dm/dt
3 × 2 = 6
= 6 N, although *nothing accelerates* as a whole. Each new grain must be brought up to 3 m/s.
:::

**Impulse** J = FΔt = Δp is the area under the F–t graph.

## Strings, pulleys, lifts

::: Two blocks and a string
? 3 kg lies on a smooth table and is joined over a pulley to a hanging 2 kg. Find acceleration and tension. (g = 10)
Hanging: 20 − T = 2a
On the table: T = 3a
Add: 20 = 5a, so a = 4
3 × 4 = 12
= 4 m/s², T = 12 N. Note that T is *less* than 20 N. If it were 20 N, the block would not fall.
:::

In a lift: N = m(g + a) if a points upwards, m(g − a) if downwards. What counts is the direction of the *acceleration*, not of the motion. Going up and braking makes you lighter.

## Friction thinks along

Static friction is as large as necessary, up to **μₛN**. Once it slides: μₖN, a little less.

::: Push or pull?
? A trolley case of weight 200 N has μ = 0.3. You pull at 30° above the horizontal with 60 N. Does it slide? What if you *push* at 30° downwards? (cos 30° = 0.87, sin 30° = 0.5)
Pull: N = 200 − 30 = 170, limit 0.3 × 170 = 51 N, and forward 60 × 0.87 = 52.2 N
Push: N = 200 + 30 = 230, limit 0.3 × 230 = 69 N, forward 52.2 N
= Pulling: yes, just. Pushing: no. The same force! That is why cases have a pull handle.
:::

**Angle of repose:** the slope at which it just slides, tan θ = μₛ. The rice heap in the mandi shows its own friction angle.

## Curves

The centripetal force is no new force. It is a *job*, and gravity, tension, friction or N does it.

- Flat road: v² ≤ μₛ r g.
- Banked road, without friction: v² = r g tan θ.

::: The bend at 54 km/h
? A flat bend has r = 50 m. Dry road μ = 0.8, wet with oil μ = 0.3. Is 54 km/h safe? (g = 10)
54 ÷ 3.6 = 15 m/s, 15² = 225
Dry: 0.8 × 50 × 10 = 400
Wet: 0.3 × 50 × 10 = 150
= Dry yes, wet no. The mass does not matter: the truck slides as easily as the scooter.
:::

::: The bucket overhead
? A bucket of water swings in a vertical circle of radius 0.9 m. What is the least speed at the top so that nothing spills? (g = 10)
At the limit gravity alone does the job: mg = mv² ÷ r
v² = 0.9 × 10 = 9
= 3 m/s. The water *does* fall, but the bucket falls along with it.
:::

## What earns the marks

State the system. Draw the FBD with labels. Choose axes. One equation *for each body and direction*. Only then the numbers. Even with an arithmetical slip you keep most of the marks. The derivation of the banked road *with* friction is a standard five-marker: resolve N and f vertically and horizontally, divide.

**Write it yourself:** the CBSE list has two experiments: limiting friction against normal reaction, and the force along a slope against sin θ. Plot both. The slope of the first is μₛ. Then try the block on its narrow side. Does μ change? It should not. Why do most people expect it to?
