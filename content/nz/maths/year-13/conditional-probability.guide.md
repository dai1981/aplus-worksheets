## Taxi in the night

In a town 85% of the taxis are green and 15% are blue. At night there's an accident. A witness says: "It was blue." Tests show that she recognises the colour correctly in 80% of cases in the dark. How likely is it that the taxi was blue?

Nearly everyone says 80%. Take 1000 nights like this one:

| | says blue | says green | |
| really blue | 120 | 30 | 150 |
| really green | 170 | 680 | 850 |
| | 290 | 710 | 1000 |

{120/290} = **41%**. So it was more likely green! The witness is good. But there are so many green taxis that her few mistakes outnumber her hits. This question by the psychologists Kahneman and Tversky has led whole juries astray.

## The formula

P(A | B) = {P(A ∩ B)//P(B)}. *Of all the cases in which B happens, how many have A as well?*

In the table: go to the B column, and look at nothing else. That's really all there is.

Turned round: P(A ∩ B) = P(B) × P(A | B). That's the rule for multiplying along a tree.

## Which way round?

| Statement | Symbol |
| 80% of the blue ones are recognised as blue | P(says blue, given blue) |
| How sure is it that "blue" is true? | P(blue, given says blue) |

Two different questions, two different answers. Mixing them up has a name in court: the *prosecutor's fallacy*. "The chance of a match in an innocent person is 1 in 10 000" does **not** mean "the chance that he's innocent is 1 in 10 000". In a country of 5 million, 500 innocent people match as well.

## From given probabilities

::: P(A) = 0.5, P(B | A) = 0.6, P(B | A′) = 0.3. P(A | B)?
? P(A ∩ B) = 0.5 × 0.6 = 0.3
P(A′ ∩ B) = 0.5 × 0.3 = 0.15
P(B) = 0.45
0.3 ÷ 0.45
= {2/3}
:::

The structure's always the same: *the path that I want ÷ all the paths that lead there*.

## Independent: three equal tests

1. P(A | B) = P(A)
2. P(B | A) = P(B)
3. P(A ∩ B) = P(A) × P(B)

One is enough. In the exam: calculate both sides, compare, sentence. "0.24 ≠ 0.27, so not independent."

And with *real data* they'll never be exactly equal. Then compare the *size* of the difference and the sample size. "The proportions 0.24 and 0.27 are close to each other. With 80 people that may well be chance."

## Three circles with conditions

120 Year 13 students: Calculus (C) 45, Statistics (S) 70, Physics (P) 38. C and S 15, C and P 30, S and P 12, all three 8. Start in the middle.

- only two of them: C and S without P: 7. C and P without S: 22. S and P without C: 4
- only C: 45 − 7 − 22 − 8 = 8. Only S: 51. Only P: 4
- none: 120 − 104 = 16

P(P | C) = {30/45} = {2/3}. P(P | C′) = {8/75} = 0.107. So a calculus student is about 6 times as likely to do physics. Does calculus *cause* physics? Of course not. It's the timetable, interests, careers.

## Someone gives you information

There are two bags: 3 red and 1 white; 1 red and 3 white. You choose one without looking and take a ball: red. *How likely is it that you've got the first bag?* {3/8} ÷ {4/8} = {3/4}.

You put it back and draw again from the same bag: red again. Now? {9//9 + 1} = **0.9**. With each piece of news you know more. Spam filters, medical diagnosis and the search for lost ships work in exactly this way: with *Bayes*, one clue after another.

## In 91585

*Apply probability concepts in solving problems* is an external of 4 credits. The specifications like: two-way tables, trees, Venn diagrams with three sets, risk, and a comparison of *theoretical probability* and *experimental estimate*. For Excellence, reasons are what counts: "I've assumed that the days are independent. In a week of storms that isn't true."

## Try these

1. P(A ∩ B) = 0.18, P(B) = 0.45. P(A | B)?
2. 4% are ill. The test finds 95% of them, false alarm 10%. P(ill | positive)?
3. Two dice: P(sum 8 | first is even)?
4. P(A) = 0.4, P(B) = 0.35, P(A ∪ B) = 0.61. Independent?

*Answers: 0.4. 0.038 ÷ 0.134, about 0.28. {3/18} = {1/6}. Intersection 0.14 = 0.4 × 0.35, yes.*

## For families

Ask the taxi question at the table before anyone's seen the solution. Collect guesses. Then go through it with 1000 nights. It's the best argument against "but there was a witness!", and it helps with the next worrying test result: "How common is it at all?"
