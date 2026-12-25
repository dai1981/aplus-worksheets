## Measuring Ireland with one line

In 1827 and 1828 a team led by Thomas Colby measured a straight line on the flat shore of Lough Foyle, in the north-west. It was nearly 12.7 km long, and they laid it out with specially built metal bars, a few metres at a time. After that they hardly measured another length. They climbed hills, measured **angles**, and calculated the rest of the country.

How can one length and a lot of angles be enough? With the sine rule.

::: One triangle of the survey (angles invented)
? Baseline AB = 12.7 km. The angle at A to a hilltop C is 64° and at B it is 71°. How far is C from A?
Third angle: 180° − 64° − 71° = 45°
AC is opposite B, and AB is opposite C:
{AC//sin 71°} = {12.7//sin 45°}
AC = 12.7 × sin 71° ÷ sin 45°
= about 17.0 km
:::

Now AC is known, and it can be the baseline of the next triangle. Hill by hill, the net spread to the whole island.

## A level with the Junior Cycle?

For Junior Cycle you need sin, cos and tan in **right-angled** triangles only. The rules on this page are for every triangle and belong to Leaving Certificate. If you are in Third Year, take it as a preview. You already have everything needed to understand it.

## Why the sine rule is true

Drop a height h from C onto AB.

!draw 340 190 ; p H+G 40,160 300,160 210,30 ; ~ 210,30 210,160 K 2 ; t 28 166 "A" 15 ; t 314 166 "B" 15 ; t 210 22 "C" 15 ; t 224 110 "h" 14 O ; t 112 88 "b" 14 ; t 268 88 "a" 14 | One height, two right-angled triangles

On the left, h = b sin A. On the right, h = a sin B. It is the same height, so b sin A = a sin B. Divide both sides by sin A × sin B:

{a//sin A} = {b//sin B}

The same picture gives the area. It is half the base c times h, and h is b sin A, so the area is {1/2}bc sin A: two sides and the angle **between** them.

## Which rule?

| You know | Use |
| a side and its opposite angle, plus one more thing | sine rule |
| two sides and the angle between them | cosine rule |
| all three sides | cosine rule, turned round |

Look for a complete pair: a side together with the angle facing it. If there is one, take the sine rule. If not, cosine.

::: Two roads out of town
? Two straight roads leave a town at an angle of 60°. After 8 km on one and 5 km on the other, how far apart are you?
c^2 = 8^2 + 5^2 − 2 × 8 × 5 × cos 60°
c^2 = 89 − 40 = 49
= 7 km
:::

The cosine rule is Pythagoras with a correction. At 90° the cosine is 0 and the last piece vanishes. Below 90° the third side is shorter than Pythagoras says. Above 90° the cosine is negative, so the piece is added and the side is longer.

Work out 2ab cos C as **one block** before you subtract. Doing 89 − 80 first and then multiplying by cos 60° is a very common slip.

::: Three sides, one angle
? A triangle has sides 7, 8 and 13. Find its largest angle.
The largest angle faces the longest side, 13.
cos C = (49 + 64 − 169) ÷ (2 × 7 × 8), which is −56 ÷ 112
cos C = −0.5
= 120°
:::

A negative cosine is good news. It tells you straight away that the angle is obtuse.

## The answer the calculator hides

Sin 40° and sin 140° are equal. So when you use the sine rule to find an **angle**, your calculator gives only the acute one.

::: Two triangles, one question
? a = 6, b = 9 and A = 35°. Find B.
sin B = 9 × sin 35° ÷ 6, about 0.860
B is about 59.4°, or 180° − 59.4° = 120.6°
With A = 35° both leave room for a third angle.
= 59.4° or 120.6°
:::

This is the case SSA from congruent triangles: two sides and an angle not between them do not fix a triangle. The cosine rule never has this problem, because cosine tells acute and obtuse apart.

## Check yourself

1. Find the area of a triangle with sides 10 cm and 12 cm and an angle of 30° between them.
2. You know all three angles of a triangle and nothing else. Can you find a side?
3. A triangle has sides 5, 6 and 10. Is its largest angle acute or obtuse?

*Answers: 1. 30 cm². 2. No. You need at least one length, just as the surveyors did. 3. Obtuse, since 25 + 36 is less than 100.*
