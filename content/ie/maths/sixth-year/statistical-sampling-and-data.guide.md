## Two million replies, and wrong

In 1936 an American magazine wanted to know who would be the next president. It sent out about ten million cards, and more than two million came back. The answer seemed clear: Landon would win easily. Then came the election. Roosevelt won all but two states, and before long the magazine closed.

What went wrong? The addresses came mostly from lists of car owners and telephone subscribers. In the middle of the Depression, those were the better off. And only people who felt strongly bothered to reply.

A young man named George Gallup asked far fewer people, chose them with more care, and got it right. **A big sample does not cure a biased one.**

## Ways to choose

| Method | How | Watch out |
| Simple random | number everyone, let a computer choose | you need a complete list |
| Stratified | split into groups, sample each in proportion | you must know the group sizes |
| Cluster | choose a few whole groups at random | groups may be very alike |
| Quota | interviewers fill set numbers of each type | not random: they pick who looks friendly |
| Convenience | whoever is there | only good for trying out questions |

::: Stratified
? A school has 180 juniors, 60 Transition Years and 160 seniors. A sample of 40 is wanted. How many from each?
Total 400, so take one in ten.
= 18 juniors, 6 TYs and 16 seniors
:::

After that you still choose **at random** inside each group. Many answers forget to say so.

## How many trout in the lake?

You cannot count them. So catch 60, mark them, and let them go. A week later catch 80. Suppose 12 of them have a mark. That is 15% of the second catch. If the marked fish have mixed in well, then 60 is about 15% of all the trout, so there are about 400.

This is a sample at work, and the assumptions are easy to attack: did any die, did the marks fall off, do fish that have been caught once become shy?

## Average distance from the average

::: Standard deviation by hand
? Find the standard deviation of 4, 6, 7, 7, 11.
Mean: 35 ÷ 5 = 7
Distances: −3, −1, 0, 0, 4. Squares: 9, 1, 0, 0, 16
Mean of the squares: 26 ÷ 5 = 5.2
= √5.2, about 2.28
:::

Learn the key sequence on your own calculator, since the exam expects you to use it. But do it by hand once, so that you know what the number means.

- Add 10 to every value: the mean goes up by 10, the standard deviation stays.
- Double every value: both are doubled.
- One wild value moves the mean and the standard deviation a lot, the median and the interquartile range hardly at all.

## The bell: 68, 95, 99.7

If the data make a bell shape, about 68% lie within one standard deviation of the mean, 95% within two, and 99.7% within three. That is the **empirical rule**.

!bell 175 7 161:189 | Heights with mean 175 cm and standard deviation 7 cm: the shaded part is 95%

So 189 cm or more is about 2.5% of this group: half of the 5% that is left over. A z-score says how many standard deviations you are from the mean, and it lets you compare different things. 72% in a test with mean 60 and σ = 8 is z = 1.5. 80% in a test with mean 74 and σ = 6 is z = 1. The 72 was the better performance.

## How sure is a poll?

For a sample of n people the margin of error at 95% confidence is about {1//√n}.

| Sample | Margin |
| 100 | 10% |
| 400 | 5% |
| 1,000 | about 3.2% |
| 10,000 | 1% |

To make it half as big you need four times as many people. That explains why so many polls in the newspapers ask about a thousand: beyond that, each extra bit of accuracy costs a fortune. And if a party moves from 21% to 23%, nothing at all may have happened.

::: A test at Higher Level
? A machine should fill bags with a mean of 500 g, σ = 6 g. A sample of 36 bags has mean 497.5 g. Is something wrong, at the 5% level?
Standard error: 6 ÷ √36 = 1
z = (497.5 − 500) ÷ 1 = −2.5
−2.5 is outside −1.96 to 1.96
= Reject H_0: there is evidence that the mean has changed
:::

Dividing by 6 instead of by 1 is the usual slip. Single bags vary a lot, means of 36 bags hardly at all.

## Check yourself

1. Why is a survey about buses taken at a bus stop biased?
2. A poll of 2,500 people gives 38%. Write the 95% interval.
3. All wages in a firm go up by €20 a week. What happens to the standard deviation?

*Answers: 1. It leaves out everyone who never takes the bus. 2. Margin 2%, so 36% to 40%. 3. Nothing.*
