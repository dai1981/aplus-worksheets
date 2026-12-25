## A self-help group plans its week

Twelve women in Madurai make papad and pickle. Per kilogram, papad needs 2 hours of rolling and 1 hour of packing; pickle needs 1 hour of rolling and 2 hours of packing. There are 100 hours for rolling and 110 for packing. Papad earns ₹60 a kilogram, pickle ₹50. What should they make?

“Only papad, it earns more!” That gives 50 kg and ₹3000, and 60 packing hours stay unused. There is a better plan, and it can be found with a ruler.

## From words to inequalities

Let x kg be papad and y kg pickle.

| Story | Mathematics |
| profit to be greatest | Maximise Z = 60x + 50y |
| rolling | 2x + y ≤ 100 |
| packing | x + 2y ≤ 110 |
| no negative kilograms | x ≥ 0, y ≥ 0 |

Say in words what x and y are, with the unit. “At most” and “not more than” mean ≤; “at least” and “minimum” mean ≥. And never leave out the last row.

## Draw the region

For each line find the two points on the axes: 2x + y = 100 through (50, 0) and (0, 100); x + 2y = 110 through (110, 0) and (0, 55). Which side? Test (0, 0): 0 ≤ 100 is true, so the side of the origin.

!fn 0 120 0 110 10 10 100-2*x (110-x)/2 <((110-x)/2)@0:30 <(100-2*x)@30:50 30,40 | Every point of the shaded region is a possible week

The region that fulfils **all** conditions is the *feasible region*. It has no dents, because each condition cuts it with one straight line.

## Why only the corners matter

All plans with Z = 1500 lie on the line 60x + 50y = 1500. All with Z = 3000 on a parallel line further out. Push a ruler outwards, parallel to itself. The last point of the region that it touches is a corner, or a whole edge, and then the two corners of that edge too.

::: The corner table
? Corners: (0, 0), (50, 0), the crossing, (0, 55)
Crossing: y = 100 − 2x, so x + 200 − 4x = 110, x = 30, y = 40
Z at (0, 0): 0
Z at (50, 0): 3000
Z at (30, 40): 1800 + 2000 = 3800
Z at (0, 55): 2750
= 30 kg papad and 40 kg pickle, ₹3800
:::

Calculate the crossing from the equations. Reading it from the drawing may give (31, 39) and lose the marks. Finish with a sentence in kilograms and rupees, not with “(30, 40)”.

## Many best answers

Suppose papad earned ₹40 and pickle ₹20: Z = 40x + 20y. At (50, 0) Z = 2000, and at (30, 40) Z = 1200 + 800 = 2000 as well. Then **every** point on the edge between them gives 2000. The objective line is parallel to that edge. The group can choose the plan that is more pleasant.

## When the region has no end

A cattle owner mixes two feeds. One unit of A has 2 of protein and 1 of fibre, a unit of B has 1 and 2. He needs *at least* 8 of protein and 10 of fibre. A costs ₹30, B ₹40.

::: Minimise Z = 30x + 40y
? 2x + y ≥ 8, x + 2y ≥ 10, x ≥ 0, y ≥ 0
Corners: (0, 8), (2, 4), (10, 0)
Z: 320, 60 + 160 = 220, 300
Smallest: 220. But the region is unbounded, so test 30x + 40y < 220
This open half plane has no point in common with the region
= Minimum ₹220, with 2 units of A and 4 of B
:::

!fn 0 12 0 10 1 1 8-2*x (10-x)/2 ~(220-30*x)/40 >(8-2*x)@0:2 >((10-x)/2)@2:10 >(0*x)@10:12 2,4 | The dashed line only touches the region above it: nothing cheaper is feasible

In an unbounded region the corner table alone is **not** a proof. If the open half plane does share points with the region, there is no minimum (or maximum). Here a *maximum* cost does not exist: he can always buy more.

| Region | Table gives | Extra test |
| bounded | the answer | none |
| unbounded | a candidate | open half plane |
| empty | nothing | no solution |

If the conditions contradict each other, as x + y ≤ 2 with x + y ≥ 5, the region is empty. Say so; it is a complete answer.

## Five marks, safely earned

The curriculum gives this unit 5 marks and limits the problems to two variables and at most three non-trivial constraints. The question is often long, and its order never changes: variables, objective, constraints, graph with shading, corner table, sentence.

The same idea, with thousands of variables and a computer, plans the crews of the railways and the lorries of milk co-operatives.

**Plan your own Sunday.** Two activities, a limit on hours, a limit on money, and points for how much you enjoy each. Draw the region. Does the best corner agree with what you actually do?
