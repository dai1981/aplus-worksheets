## Find the flat triangle

You can’t use Pythagoras in a room. But you can on a *sheet of glass* standing in it. Every 3D question is really a 2D one: somewhere there’s a right-angled triangle, and you have to find it, take it out and **draw it again, flat**.

!draw 430 200 ; p H+G 20,160 150,160 150,90 20,90 ; p W+G 20,90 70,50 200,50 150,90 ; p H+G 150,160 200,120 200,50 150,90 ; ~ 20,160 70,120 S 1.5 ; ~ 70,120 200,120 S 1.5 ; ~ 70,120 70,50 S 1.5 ; - 20,160 200,120 B 3 ; - 20,160 200,50 O 3 ; - 200,120 200,50 R 3 ; t 85 178 "8" 15 ; t 186 150 "6" 15 ; t 214 90 "h" 16 R ; p F+O 265,160 395,160 395,95 ; - 265,160 395,160 B 3 ; - 395,160 395,95 R 3 ; t 330 178 "10" 16 B ; t 408 132 "h" 16 R ; - 384,160 384,149 K 1.5 ; - 384,149 395,149 K 1.5 | The triangle in the box, and the same one laid flat.

## Two triangles, one after the other

First one on the *floor*. Then one that stands on it.

::: Fishing rod
? A box is 60 cm long, 40 cm wide and 30 cm high. Does a rod of 80 cm fit in?
Floor: 60² + 40² = 5,200
Then up: 5,200 + 30² = 6,100
√6100 = 78.1
= No, only just not
:::

Did you see that we never took the root of 5,200? We’d only have squared it again. That saves time and rounding errors.

## The angle with the floor

"The angle between the line and the plane" is the angle between the line and its **shadow**, when the sun is exactly overhead.

::: Three facts, one tan
? In a cuboid of 9 cm × 12 cm × 8 cm, what angle does the space diagonal make with the base?
Shadow: √(81 + 144) = 15
tan θ = {8/15}
= 28.1°
:::

If you chose √(81 + 144 + 64) = 17 and sin, you get the same: {8/17}. But tan needs less.

Popular mistake: taking the angle at the *top*. The right one is on the floor, where the line and its shadow meet.

## Pyramids

The top stands above the **centre** of the base. So from a corner to the centre is *half* the diagonal.

::: The Great Pyramid
? It’s about 230 m wide, and it was 147 m high. How long is an edge, and how steep is it?
Half the diagonal: √(115² + 115²) = 162.6
Edge: √(162.6² + 147²) = 219
tan θ = 147 ÷ 162.6
= About 219 m, and 42°
:::

And how steep is a *side face*? Now you need the way from the middle of an edge to the centre: 115 m. tan θ = 147 ÷ 115, so 52°. The faces are steeper than the edges. If you wanted to climb up, you’d choose an edge.

| You want | Go to the centre from | Distance (base a) |
| the slant edge | a corner | half the diagonal |
| the height of a face | the middle of a side | {a//2} |

## Outdoors

::: A mast and two observers
? A mast stands at M. A is south of it, B is east of it, both on flat ground. From A its top has an elevation of 30°, from B 45°. AB is 100 m. How high is it?
Height h. MB = h (45°). MA = h ÷ tan 30° = √3h
Right angle at M: h² + 3h² = 100²
4h² = 10,000
= 50 m
:::

The two triangles stand up, and the third one lies on the ground. The height connects them. That’s the hardest type at GCSE, and look how short it is!

## When there’s no right angle

::: Sine and cosine rules in space
? In a triangle on the ground, PQ = 80 m, angle P = 65° and angle Q = 50°. A tower stands at R. From P its top has an elevation of 22°. How high is it?
Angle R = 65°, so the triangle is isosceles: PQ = QR.
PR: {PR//sin 50°} = {80//sin 65°}, PR = 67.6
67.6 × tan 22°
= 27.3 m
:::

## How to draw it

1. Mark the points in the 3D picture that you need. Trace the triangle with your finger.
2. Draw it flat, *beside* it. Write the letters at the corners.
3. Where’s the right angle? "Vertical" and "horizontal" always make one, even if it doesn’t look like it in the picture.
4. Write in what you know.
5. Is a length missing? Then there’s another triangle, usually on the floor.

## Take a shoebox

Really. Stretch a string from a bottom corner to the opposite top corner. Put a ruler on the floor of the box under the string. *That* is the shadow. Measure all three sides and the angle, then calculate, and compare. After that you’ll never mix up the space diagonal with a face diagonal again.

## The shortest way for an ant

An ant sits in the bottom corner of a room of 4 m × 3 m, 2 m high. It wants to go to the opposite corner at the top. It can’t fly, so the space diagonal is no use. Fold the walls flat! Over two walls: √(7² + 2²) = √53, about 7.3 m. Over the floor and a wall: √(4² + 5²) = √41, about **6.4 m**, or √(6² + 3²) = √45, about 6.7 m. Who’d have thought that Pythagoras knows the way on a folded map?
