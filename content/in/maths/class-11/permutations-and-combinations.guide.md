## Do not list, multiply

A thali place offers 3 breads, 4 sabzis and 2 sweets. How many different plates with one of each? Listing takes a page. Thinking takes a line: for each of the 3 breads there are 4 sabzis, and for each of those pairs 2 sweets.

!flow bread: 3 ways ; sabzi: 4 ways ; sweet: 2 ways ; 24 plates | “And then” means multiply

That is the **fundamental principle of counting**. Multiply when the choices follow one another (*and*). Add when they exclude one another (*or*): one bread **or** one sweet is 3 + 2 = 5 choices.

## Empty boxes

Draw one box for every place to be filled and write in each the number of choices still open.

::: Three-digit even numbers from 1, 2, 3, 4, 5, 6
? (i) Digits may repeat (ii) digits may not repeat
Start with the fussy box, the units place: 2, 4 or 6
(i) 6 × 6 × 3 = 108
(ii) Units 3, then 5 left for the next box, then 4
= (i) 108 (ii) 4 × 5 × 3 = 60
:::

Always begin with the box that has a condition. If 0 is among the digits, the first place is fussy as well, because 045 is not a three-digit number.

## Deriving ⁿPᵣ

Fill r seats from n people. The first seat has n choices, the second n − 1, and the r-th has n − (r − 1).

::: From boxes to factorials
? ⁿPᵣ = n(n − 1)(n − 2) … (n − r + 1)
Multiply and divide by (n − r)(n − r − 1) … 3 · 2 · 1
The top becomes the complete product n!
= ⁿPᵣ = n!/(n − r)!
:::

Put r = n: all people are seated, in n! ways. The formula says n!/0!. The two agree only if **0! = 1**. That is a decision made so that the rule has no exception, and there is a sensible story behind it: an empty shelf can be arranged in exactly one way.

## Deriving ⁿCᵣ

Choose a team of 3 from 5 friends, and then let them stand in a row for a photo. Each team gives 3! = 6 photos. So photos = teams × 6, or ⁵P₃ = ⁵C₃ × 3!, that is 60 = 10 × 6.

In general ⁿPᵣ = ⁿCᵣ × r!, and therefore ⁿCᵣ = n!/(r!(n − r)!).

| | Arrange (order counts) | Select (order does not) |
| Words | rank, arrange, queue, digits, code | choose, team, committee, handshake |
| Test | does swapping two give something new? Yes | swapping changes nothing |
| 3 of 5 | 60 | 10 |

Choosing 3 to come is the same as choosing 2 to stay at home: ⁿCᵣ = ⁿC₍ₙ₋ᵣ₎. So replace ²⁰C₁₈ by ²⁰C₂ = 190 and save the ink.

## Words with repeated letters

::: MISSISSIPPI
? In how many ways can its letters be arranged? In how many of them do the four I’s not come together?
11 letters: I 4 times, S 4 times, P 2 times, M once
11! ÷ (4! 4! 2!) = 34,650
Four I’s tied into one block: 8 objects with S 4 times and P 2 times: 8! ÷ (4! 2!) = 840
34,650 − 840
= 33,810
:::

Why divide by 4!? If the I’s had different colours, every word would appear 4! = 24 times. Take away the colours and those 24 become one.

Two tools were used here. *Together*: tie the letters with a string and count the block as one object (then multiply by the arrangements inside the block, if its members differ). *Not together*: total minus together.

::: A row for the class photo
? 5 girls and 3 boys stand in a row, and no two boys are next to each other
Girls first: 5! = 120
They leave 6 gaps, the two ends included
Boys into 3 of the 6 gaps, in order: 6 × 5 × 4 = 120
= 120 × 120 = 14,400
:::

Note the difference: “the boys are not all together” is a weaker condition than “no two boys together”, and it has another answer.

## “At least”: cases or complement

::: A committee
? 7 persons are chosen from 9 boys and 4 girls. How many ways with at least 3 girls?
3 girls and 4 boys: ⁴C₃ × ⁹C₄ = 4 × 126 = 504
4 girls and 3 boys: ⁴C₄ × ⁹C₃ = 1 × 84 = 84
= 504 + 84 = 588
:::

A tempting shortcut goes: first take 3 girls, then any 4 of the remaining 10. That gives 4 × 210 = 840, too many. A group with all four girls is counted four times, once for each girl who might be “the later one”. If you have two **steps** for the same sort of person, look for double counting.

## India counted early

In the *Sushruta Samhita* the six tastes (sweet, sour, salty, pungent, bitter, astringent) are combined one at a time, two at a time and so on: 6, 15, 20, 15, 6, 1, together 63. Around 850 Mahavira gave a general rule for selections which is, in our symbols, the formula for ⁿCᵣ. You are learning in this chapter something that was worked out for medicine, for perfumes and for the metres of poetry.

## A plan for every question

1. Say in words what one “outcome” looks like: a number, a row, a team.
2. Swap two members. New outcome? Then arrange. Same? Then select.
3. Fill the fussy place first.
4. Test your method with tiny numbers, say 3 people, where you can list everything.

Step 4 is the one toppers use and others skip. Try it tonight with the photo of 2 girls and 2 boys: list all 24 rows, tick those in which no two boys touch, and see whether the gap method gives the same 12.
