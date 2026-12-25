## Start in the middle

Sixty students are asked what they do after school: music (M), sport (S) or drama (D). The answers come as totals, and the totals overlap.

- 22 do music, 29 do sport and 15 do drama.
- 9 do music and sport, 7 do music and drama, 6 do sport and drama.
- 4 do all three.

How many do none of them? Adding 22 + 29 + 15 gives 66, more than there are students. The people who do two things have been counted twice.

A Venn diagram has a place for everyone exactly **once**. The secret is to fill it from the inside out.

!draw 360 290 ; r 8 8 344 272 W+K 4 ; c G 3 "M55 115A80 80 0 1 0 215 115A80 80 0 1 0 55 115" ; c G 3 "M145 115A80 80 0 1 0 305 115A80 80 0 1 0 145 115" ; c G 3 "M100 190A80 80 0 1 0 260 190A80 80 0 1 0 100 190" ; t 72 40 "M" 17 G ; t 290 40 "S" 17 G ; t 262 240 "D" 17 G ; t 98 100 "10" 15 ; t 262 100 "18" 15 ; t 180 232 "6" 15 ; t 180 78 "5" 15 ; t 130 162 "3" 15 ; t 230 162 "2" 15 ; t 180 138 "4" 15 O ; t 40 262 "12" 15 | Every region holds people who are nowhere else

!flow The middle: 4 ; Two at a time, less the 4 ; One at a time, less what is already in the circle ; The outside

::: The regions one after another
? Fill in the diagram and find how many do none.
Music and sport only: 9 − 4 = 5. Music and drama only: 7 − 4 = 3. Sport and drama only: 6 − 4 = 2.
Music only: 22 − 5 − 3 − 4 = 10. Sport only: 29 − 5 − 2 − 4 = 18. Drama only: 15 − 3 − 2 − 4 = 6.
Inside the circles: 10 + 18 + 6 + 5 + 3 + 2 + 4 = 48
= 60 − 48 = 12 do none
:::

“9 do music and sport” **includes** the 4 who do drama too. Writing 9 into the overlap is the classic mistake. Only the word “only” leaves them out.

## Reading the signs

| Sign | Say | Region |
| M ∪ S | M **or** S, or both | everything in either circle |
| M ∩ S | M **and** S | the overlap |
| M′ | not M | everything outside M |
| M \ S | M less S | in M but not in S |
| #M or n(M) | the number in M | 22 |

In maths “or” always allows both. In a café, “tea or coffee” does not.

In Irish textbooks the universal set is often written U and the number of elements with the sign #. Some of the questions above use ξ and n(A). They mean the same.

::: A sign puzzle
? Which region is (M ∪ S)′ ∩ D, and how many are in it?
Outside both M and S, but inside D: drama only.
= 6 students
:::

Work out the bracket first and then take the complement. (M ∪ S)′ is the same as M′ ∩ S′: “not in either” means “not in the one and not in the other”. The name for this is De Morgan’s law. In your own words you have used it all your life.

## With an x inside

::: The middle is unknown
? In a class of 30, 18 have a dog, 14 have a cat and 5 have neither. How many have both?
Let x have both. Dog only: 18 − x. Cat only: 14 − x.
18 − x + x + 14 − x + 5 = 30
37 − x = 30
= x = 7
:::

A quick way to see it: 18 + 14 + 5 is 7 too many, and those 7 were counted twice.

For the **least** and the **greatest** possible overlap, push the circles as far apart, or as far inside each other, as the numbers allow. That is a favourite question at Junior Cycle Higher Level.

## From sets to probability

Pick one of the 60 students. The chance of music is 22 out of 60. Now I tell you that the student does sport. Everybody outside S disappears, and there are only 29 left. Of these, 9 do music.

P(M | S) = {#(M ∩ S)//#S} = {9/29}

The upright line is read “given that”. **What stands after the line is the new whole.** Turn it round, and you get P(S | M) = {9/22}, which is not the same at all.

Conditional probability is on the Leaving Certificate Higher Level course, and a Venn diagram is the clearest way to do it.

Are music and sport independent? If they were, then P(M ∩ S) would be P(M) × P(S). Here that would be about 0.177, but it is 9 out of 60, or 0.15. So they are not quite independent: sporty students in this group are a bit less likely to play music.

## Check yourself

1. How many of the 60 do exactly two of the three?
2. Describe with set signs: students who do sport but neither of the others.
3. A school has 100 students. 70 have a phone and 60 have a bicycle. What is the smallest number that can have both?

*Answers: 1. 10. 2. S less (M ∪ D), or S ∩ M′ ∩ D′. 3. 30.*
