## Playing is allowed

In this chapter numbers are not used to measure anything. They are pieces in a game. Still, you learn what mathematicians do all day: try something out, suspect a rule, and then look for a reason.

## Supercells

Write numbers in a row. A cell is a **supercell** if its number is larger than those next to it.

!mgrid .#.#. | A row of five: at most three supercells fit, at the first, third and fifth place. Here only two are coloured

In 430, 910, 285, 672, 340 the supercells are 910 and 672. Now some questions that take longer:

- Can two neighbours both be supercells? No, one of them would have to be larger than the other **and** smaller.
- What is the largest number of supercells in a row of 9? Take every second cell and begin at the edge: 5.
- Can a row have no supercell at all? Not if all numbers are different, because the largest of them always is one.

## Turning numbers round

121, 5,005 and 48,684 are **palindromes**. They read the same from both sides. To count the five-digit ones, you only have to choose the first three digits. The other two are then fixed: 9 × 10 × 10 = 900.

Clocks and calendars know them too. 10:01, 12:21 and 5:55 are palindromes. So was the date 20/02/2002. After 12:21 you have to wait until 1:01.

::: Reverse and add
? What happens with 87?
87 + 78 = 165
165 + 561 = 726
726 + 627 = 1,353
1,353 + 3,531
= 4,884, a palindrome
:::

## The magic of 6174

In 1949 **D. R. Kaprekar**, a school teacher in Devlali near Nashik, found something astonishing. Choose a four-digit number whose digits are not all the same. Arrange the digits from large to small and from small to large, and subtract. Do it again with the result.

::: Beginning with 3,087
? How many steps does it take to reach 6174?
8,730 − 0378 = 8,352
8,532 − 2,358
= 6,174 after two steps
:::

More than seven steps are never needed. And 6174 itself? 7,641 − 1,467 = 6,174. The number swallows its own tail. With three digits everybody ends at 495.

Watch the zeros: from 3,087 you get 0378. Leave out the zero, and you still subtract 378. But if a **result** has only three digits, such as 999, treat it as 0999.

## A question nobody can answer

Take any number. Even: halve it. Odd: times 3, plus 1.

!flow 7 ; 22 ; 11 ; 34 | It goes on: 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1

It was always 1 at the end, for every number that anyone has ever tried, and computers have tried enormous amounts. But no one has a proof. This is the **Collatz conjecture**. A conjecture is a guess that looks very good and still waits for a reason. Begin with 27 if you have a free afternoon: it climbs above 9,000 before it comes down.

## Winning on purpose

Two players start at 0 and take turns to add 1, 2 or 3. Whoever says 21 wins. Is it luck? Work backwards. If you say 17, your friend can only reach 18, 19 or 20, and you say 21. So 17 is as good as winning. In the same way 13, 9, 5 and 1 are safe places. **Begin with 1**, and always fill up to 4.

What changes if the goal is 22? Or if you may add 1 to 4?

## Rough numbers are useful

How many breaths do you take in a day? Nobody counts them. Say 15 a minute. In an hour it is about 900, and in a day about 21,600. Your answer may be a few thousand away from the truth, and it is still helpful: it is surely neither 200 nor 20 lakh.

## For the evening

Play the 21 game with your parents and lose twice on purpose. Then win every time, and let them find out how you do it. The one who explains the trick may invent the next rule.
