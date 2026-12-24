## All the points 5 away

Which points are exactly 5 units from the origin? (5, 0), sure. (0, 5). And (3, 4), because 9 + 16 = 25. Also (4, 3), (−3, 4), (4, −3)... All of them together make a circle.

For any point (x, y) on it, walk x across and y up. That's a right triangle with hypotenuse r. So Pythagoras *is* the equation:

**x² + y² = r²**

You've just developed it. There's nothing else to it.

!draw 480 260 ; - 110,130 370,130 #888888 2 ; - 240,8 240,252 #888888 2 ; o 240 130 110 none+#006633 3 ; - 240,130 306,42 #d98a1f 3 ; - 306,42 306,130 #2b2b2b 2.4 ; - 240,130 306,130 #2b2b2b 2.4 ; o 306 42 5 #d98a1f+#d98a1f 0 ; t 345 36 "(3, 4)" 18 #d98a1f ; t 262 78 "5" 20 #d98a1f ; t 273 152 "3" 20 #2b2b2b ; t 320 95 "4" 20 #2b2b2b | x² + y² = 25. The radius is 5, not 25!

## Take the root

x² + y² = 49 has radius 7. x² + y² = 20 has radius √20, about 4.47. The number on the right is the radius *squared*. The mistake "radius 49" happens to everybody once.

::: Through a point
? A circle around the origin goes through (−6, 2).
36 + 4 = 40
= x² + y² = 40
:::

Three lines, and no radius needed.

## Inside, on, outside

Put the point in and compare with r². For x² + y² = 50:

- (1, 7): 1 + 49 = 50. *On* the circle.
- (5, 4): 25 + 16 = 41. Less, so *inside*.
- (−6, 5): 36 + 25 = 61. More, so *outside*.

::: Can you hear it?
? A radio tower at the origin reaches 60 km. Your cottage is 45 km east and 38 km north of it.
2025 + 1444 = 3469
60 squared is 3600
= yes, just inside
:::

## If the centre moves

In MPM2D the centre is usually the origin. Moving it is a short step further: a centre at (h, k) means you walk x − h across and y − k up.

(x − h)^(2) + (y − k)^(2) = r^(2)

(x − 2)² + (y + 3)² = 16: centre (2, −3), radius 4. The signs look *turned around*. Ask, "Which x makes the bracket zero?" 2. That's the centre.

::: Hidden circle
? x² + y² − 6x + 4y = 12
x² − 6x needs 9, y² + 4y needs 4. Add both on both sides!
(x − 3)² + (y + 2)² = 25
= centre (3, −2), radius 5
:::

That's completing the square, done twice.

## From a diameter

The ends are (−3, −4) and (3, 4). Centre: the midpoint, (0, 0). Radius: from the centre to an end, 5. If you use the whole length, 10, your circle is twice as wide.

## A tangent touches once

At (3, 4) on x² + y² = 25 you lay a ruler that only touches. It's perpendicular to the radius. Radius slope {4/3}, so the tangent has −{3/4}: y = −{3/4}x + {25/4}. That's how a stone flies off a slingshot when you let go.

## Where did it happen?

An earthquake is felt by three stations. Each one knows only its *distance*, not the direction. So each draws a circle on the map. Where all three cross, there it was. Try it: stations at (0, 0), (10, 0), (0, 10), distances 5, √65 and √45. The point has whole numbers. (It's (3, 4).) Now hide a "quake" for a friend, and give only the three distances. GPS works nearly like that.

## For grown-ups in Ontario

In MPM2D students "develop the equation for a circle with centre (0, 0) and radius r, by applying the formula for the length of a line segment." The moved centre and completing the square are extra here. They're a help for Grade 11 and 12, but not what the Grade 10 test starts with.
