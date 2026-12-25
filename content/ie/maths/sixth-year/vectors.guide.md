## First of all: do you need this?

Vectors are not part of Leaving Certificate **Mathematics**. They are an everyday tool in **Applied Maths** and in **Physics**. If you take one of those, or want to do engineering or game design later, this page is for you. If not, spend your evening on the line and the circle.

## Two people and a barge

Before there were engines, barges on the Royal and Grand Canals were pulled from the bank. Imagine two people pulling one, on both banks, each with 300 N, and each rope at 20° to the direction of the canal.

!draw 360 200 ; r 10 20 340 160 L- 0 ; p W+K 40,80 120,80 145,100 120,120 40,120 ; > 145,100 285,49 G ; > 145,100 285,151 G ; > 145,100 330,100 O ; t 206 60 "300 N" 14 G ; t 206 148 "300 N" 14 G ; t 262 92 "564 N" 14 O | Two pulls and what they come to together

They do not add up to 600 N. Split each pull into two parts, one **along** the canal and one **across**.

::: Components
? Find the total force on the barge.
Along: 300 cos 20° each, about 281.9 N
Across: 300 sin 20° each, about 102.6 N, one to the left and one to the right
Across they cancel. Along they add.
= About 564 N straight ahead
:::

With longer ropes the angle is smaller and less is wasted. This one idea, split and add, does most of the work in mechanics.

## i and j

i is one step to the right, j one step up. 5i − 12j means the same as the column [[5; −12]].

- **Magnitude**: √(5^2 + 12^2) = 13. The minus disappears when you square.
- **Direction**: tan θ = 12 ÷ 5, so 67.4° below the i-direction. Always say what the angle is measured from.
- **Unit vector**: divide by the magnitude, {5/13}i − {12/13}j. Same direction, length 1.

::: Speed and direction
? A drone flies at 20 m/s in the direction of 3i − 4j. Find its velocity.
The magnitude of 3i − 4j is 5, but we want 20. That is four times as much.
= 12i − 16j m/s
:::

Do not write 20(3i − 4j). That drone would be doing 100 m/s.

## From A to B

If O is the origin, the way from A to B goes back to O and out again. So

AB = b − a

*End minus start.* The other way round you get BA, which points in the opposite direction, and every sign afterwards is wrong.

::: Do three points lie on a line?
? A = i + 2j, B = 4i + 4j, C = 10i + 8j.
AB = 3i + 2j
BC = 6i + 4j, and that is 2AB
= Parallel, and with B in common: yes. And BC is twice as long as AB.
:::

You need both reasons. Parallel lines alone could be next to each other.

## Will they collide?

At noon a yacht leaves the origin with velocity 3i + 4j km/h. A ferry starts at 10i − 5j with velocity −2i + 4j km/h. How close do they come?

::: Look from one ship at the other
? Find the shortest distance.
Yacht after t hours: 3t i + 4t j
Ferry: (10 − 2t)i + (−5 + 4t)j
Ferry minus yacht: (10 − 5t)i − 5j
The second part is always 5. The first part is 0 when t = 2.
= 5 km apart, at 2 o’clock
:::

Seen from the yacht, the ferry just slides along a straight line. This is called **relative velocity**, and it is a classic in Applied Maths. On a real bridge a radar does the same sum every few seconds.

In many problems the distance does not come out so kindly. Then you write its square as a quadratic in t and find the lowest point, by completing the square or by differentiating.

## Forces in balance

If something hangs still, the forces on it add up to the zero vector. So the i-parts add up to 0, and the j-parts add up to 0. **One vector equation is really two ordinary ones.** That is where the power of the notation lies: you solve the two directions separately, and neither disturbs the other.

## Check yourself

1. Find the magnitude of −8i + 15j.
2. P = 2i + j and Q = 8i + 13j. Find the midpoint of PQ.
3. Two forces, 6i + 2j and −i − 5j, act on a ring. What third force keeps it still?

*Answers: 1. 17. 2. 5i + 7j. 3. −5i + 3j.*
