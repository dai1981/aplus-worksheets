## A goal kick from 40 metres

The ball stands on its tee. 40 metres to the posts, crossbar 3.0 m up. The boot gives it 22 m/s at 40°. Does it go over?

While 30 000 people hold their breath, only *one* force acts on it (we leave out the air): its weight. Straight down. **Nothing pushes it forward any more.** That is the whole secret.

## Two motions that know nothing of each other

| | Across | Up and down |
| force | none | mg down |
| acceleration | 0 | −9.8 m/s² |
| speed | v cos θ, constant | v sin θ − 9.8t |
| place | x = v cos θ × t | y = v sin θ × t − 4.9t² |

They share only one thing: the **time**.

::: Over the bar?
? 22 m/s, 40°, 40 m
Across: 22 × cos 40°, about 16.85 m/s
Up: 22 × sin 40°, about 14.14 m/s
Time to the posts: 40 ÷ 16.85, about 2.37 s
Height: 14.14 × 2.37 − 4.9 × 2.37², about 33.5 − 27.5
= About 6.0 m. Three metres to spare. Kick!
:::

!trend 0 2 12 0:0 5:3.8 10:6.7 15:8.7 20:9.9 25:10.2 30:9.7 35:8.3 40:6 | Height (m) against distance (m). The arch is a parabola.

At the top the *vertical* speed is 0, the horizontal one is still 16.85 m/s. The acceleration there? Still 9.8 down.

### Three standard situations

1. **Thrown level from a height**: vertical start speed 0. t from h = ½gt².
2. **Up and back to the same height**: t = 2v sin θ ÷ g; range = v² sin 2θ ÷ g, largest at **45°**. 30° and 60° go equally far.
3. **Lands higher or lower**: quadratic equation for t.

*Dame Valerie Adams* put the shot 21.24 m. Her hand let go at about 2 m above the ground. Because it falls further than it rose, the best angle is *below* 45°, and since the body can push harder at a flat angle, really about 36°.

## Round in a circle

At a constant 20 m/s round the bend: no acceleration? Yes there is! The *direction* changes. So the velocity changes, so there is acceleration, so there is force: **towards the centre**.

> a = {v² // r}, F = {mv² // r}, v = {2πr // T}

**Centripetal force is not a new force.** It is a *job*. Always ask: *who does it here?*

| Situation | Who |
| car in a flat bend | friction |
| satellite | gravity |
| hammer throw | tension |
| bend on a velodrome | part of the support force |
| swing at the lowest point | tension **minus** weight |

::: Wet road
? 1200 kg, bend with r = 50 m. Friction can give at most 0.40 × mg when wet. Top speed?
{mv² // r} = 0.40 × mg → v² = 0.40 × 9.8 × 50 = 196
= 14 m/s, 50 km/h. The mass has cancelled out: a truck has no advantage
:::

Dry (0.80): v² doubles, v is only 1.4 times as great. Double the speed needs *four* times the friction.

### Why you feel pushed outwards

You are not. You want to go straight on (Newton 1), and the car door comes towards you. "Centrifugal force" has no place in a drawing made from outside.

## Banked: the velodrome in Cambridge

In the bends the track stands at about **43°**. Who rides slowly slides down. Is it so steep for show?

!draw 460 230 ; p T+K 60,200 330,200 330,40 ; o 214 96 16 R+K ; > 214,96 160,24 B "" ; > 214,96 214,184 R "" ; ~ 214,96 160,96 G 3 ; > 176,96 160,96 G "" ; ~ 160,96 160,30 S 2 ; t 118 24 "support N" 14 B ; t 240 176 "mg" 14 R ; t 92 92 "to the centre" 14 G ; t 92 194 "θ" 15 | The sideways part of the support force turns the rider, without any friction.

Upwards: N cos θ = mg. Inwards: N sin θ = {mv² // r}. Divide the second by the first:

> tan θ = {v² // rg}

::: How fast without friction?
? θ = 43°, r = 23 m
v² = 23 × 9.8 × tan 43°, about 210
= About 14.5 m/s, 52 km/h: just the pace of a team pursuit
:::

(In fact riders lean as well, and tyres help. So both slower and faster are possible.)

## Up and over

Loop of a roller coaster, at the top: weight *and* support both point down, to the centre.

> N + mg = {mv² // r}

Slowest speed: N = 0 → v = √(rg). With r = 5.0 m that is 7.0 m/s. Slower, and you leave the rails.

At the *bottom*: N − mg = {mv² // r}. You are heavier there.

Swinging a bucket of water: the same. Energy joins in: ½mv² at the bottom = ½mv² at the top + mg × 2r.

## Also in AS 91524

- **Rotation**: ω, α, torque τ = Iα, L = Iω. Pull in your arms on the ice: I smaller → ω greater.
- **Simple harmonic motion**: a = −ω²x. T = 2π√(L ÷ g) for the pendulum, 2π√(m ÷ k) for the spring.

## Lost marks

- "At the top all speed is zero."
- cos and sin swapped: is the angle from the *horizontal*?
- diameter instead of radius
- "It moves in a circle, so forces are balanced." They are *not*.

## For families

Flick one coin off the table with a ruler while another drops from the ruler's end. Listen: *one* click. Try it from higher up, flick harder. Still one click. Most adults do not believe it until they hear it.
