## Three solids and one surprise

Take a cylinder that's exactly as high as it's wide. Into it you can fit a ball that touches everywhere, and also a cone with the same base and height. How do the three volumes compare?

**Cone : sphere : cylinder = 1 : 2 : 3**

Archimedes discovered that about 2250 years ago, and he was so proud of it that he wanted it on his gravestone. From these numbers you get all the formulas:

| Solid | Volume | Surface |
| Cylinder | πr^2h | 2πr^2 + 2πrh |
| Cone | {1/3}πr^2h | πr^2 + πrs |
| Sphere | {4/3}πr^3 | 4πr^2 |

Check it with h = 2r: the cylinder is 2πr^3, the cone {2/3}πr^3, the sphere {4/3}πr^3. Yes, 3 : 1 : 2.

## Where do they come from?

**The cone.** Fill a cone with water and pour it into a cylinder with the same base and height. It's full after exactly three goes. You can try it at home with rice and a cone made of paper.

**The curved side of a cone.** Cut it open and flatten it. You get a slice of a big circle whose radius is the *slant height* s. Its arc is as long as the edge of the base, 2πr, while the whole big circle would be 2πs around. So it's the fraction {r//s} of the circle, and {r//s} × πs^2 = **πrs**.

**The surface of a sphere.** Peel a mandarin in small bits, and draw around the mandarin four times. The peel fills up all four circles: 4πr^2.

**The volume of a sphere.** Think of the ball as thousands of thin pyramids whose tips meet in the centre. Each one has a volume of {1/3} × base × r. All the bases together are the surface, 4πr^2. So {1/3} × 4πr^2 × r = **{4/3}πr^3**.

## Slant height

s isn't h! s runs down the outside, h goes straight up in the middle. Together with r they make a right-angled triangle: s^2 = r^2 + h^2.

## Put together

Now for real things: they're nearly always made of several parts. For the **volume**, add up the parts (or take one away). For the **surface**, only count what you could *touch*. Where two parts are stuck together, there's no surface.

!geo A=0,2 B=6,2 C=6,9 D=0,9 E=3,11.6 -M=3,9 [ABCD] AB BC:8 AD CD DE CE:s ~EM:2 ~MD:3 | A grain silo: cylinder with a cone on top (not drawn to scale)

::: A grain silo: volume
? The cylinder has a radius of 3 m and is 8 m high. The roof is a cone, 2 m high. How much fits in?
Cylinder: π × 9 × 8 = 72π
Cone: {1/3} × π × 9 × 2 = 6π
78π = 245.04…
= about 245 m^3
:::

::: The same silo: paint
? How much has to be painted (sides and roof)?
s = √(9 + 4) = 3.605…
Roof: π × 3 × 3.606 = 33.98…
Side: 2 × π × 3 × 8 = 150.79…
= about 185 m^2
:::

The circle between the cylinder and the roof doesn't count, and neither does the floor. In Victoria, some silos along the Silo Art Trail have been painted with giant portraits. Now you know how to work out the paint.

::: A hollow ball
? A soccer ball has a radius of 11 cm on the outside, and its skin is 4 mm thick. How much material is that?
Inside: 11 − 0.4 = 10.6
{4/3} × π × (11^3 − 10.6^3) = 586.36…
= about 586 cm^3
:::

Take the difference of the *cubes*, not the cube of the difference. For a thin skin there's a clever shortcut: surface × thickness. 4 × π × 121 × 0.4 is about 608. Not bad!

## Leave π until the end

Write 72π + 6π = 78π and only then type it in. It's less typing and there are no rounding errors. "In terms of π" means that you stop at 78π.

::: Melted
? A cone is 12 cm deep with a radius of 3 cm. On top there's a full ball of ice cream with the same radius. If it all melts, will it fit in the cone?
Cone: {1/3} × π × 9 × 12 = 36π
Ball: {4/3} × π × 27 = 36π
= Exactly! (Melted ice cream has lost its air, so there'd even be room to spare.)
:::

::: Melting down
? A metal ball with a radius of 6 cm is recast as cones with r = 2 and h = 3. How many can you make?
Ball: 288π
One cone: {1/3} × π × 4 × 3 = 4π
288 ÷ 4
= 72 cones
:::

## Going backwards

::: How big is the ball?
? A ball should have a volume of 1000 cm^3. What's its radius?
r^3 = 1000 ÷ ({4/3} × π) = 238.7…
Cube root
= about 6.2 cm
:::

## Doubling and halving

Double the radius of a ball: the surface becomes 4 times and the volume 8 times as large. So a large ball has *less surface for each cubic centimetre*. That's why cats curl up when it's cold, why crushed ice melts faster than a block, and why a baby gets cold more quickly than an adult.

## Archimedes in the kitchen

Find the volume of something with a crooked shape: a potato. Fill a jug right up to the rim, lower the potato in and catch the water that overflows. 1 mL is 1 cm^3. Before that, *estimate* it by formula: treat it as a sphere, or as a cylinder with two half-spheres at the ends. Which model comes closer?

## For parents and carers

A scoop of ice cream in a cup or a cone, a pile of sand (that's a cone!), the tank in the garden: ask "Which solids is that made of?" Nobody needs to calculate anything. Being able to *see* the simple shapes in a complicated thing is the most important step in this topic.
