## How exact do you want it?

A calculator says that a runner covered 5 km at 4.166666667 minutes per kilometre. Nobody needs that. But how much *do* you need? That depends on what you want to do with it.

| Situation | Sensible accuracy |
| price in a shop | nearest cent |
| paying cash | nearest 5 cents |
| petrol per litre | tenth of a cent |
| height of a person | nearest cm |
| distance between two cities | nearest km, or even 10 km |
| 100 m sprint | hundredth of a second |

An answer with nine decimal places looks clever, but it isn't. It pretends that you've measured something that you haven't measured at all.

## The routine

1. Mark the last digit that you want to keep.
2. Look at the *one* digit after it. 0 to 4: leave it. 5 to 9: one more.
3. Drop the rest.

::: Chain reaction
? Round 6.997 to 2 decimal places.
Keep 6.99. After it there's a 7, so up.
9 hundredths and 1 more make 10 hundredths: carry on to the tenths, and there it happens again.
= 7.00
:::

Write 7.00 and not 7. The two zeros say: "I know this to the hundredth." Someone who writes 7 has perhaps only measured to the nearest whole number.

In front of the decimal point, the gaps must be filled: 5313 to the nearest hundred is 5300, and not 53.

## Five cents

Australia took the 1c and 2c coins out of circulation in the early 1990s. If you pay **cash**, the *total* is rounded to the nearest 5 cents.

| Last digit | 1, 2 | 3, 4 | 6, 7 | 8, 9 |
| becomes | 0 | 5 | 5 | 10 |

::: Cash or card?
? Three items cost $4.99, $2.49 and $6.98. What do you pay by card, and what in cash?
Total: $14.46
Cash: 6 goes to 5.
= card $14.46, cash $14.45
:::

Only the total is rounded, once, at the very end. If every single item were rounded, it would be 5.00 + 2.50 + 7.00 = $14.50.

That's a rule for everything in maths: **don't round until the end.** Rounding in between adds a small error each time, and small errors grow up.

## When the rule isn't allowed to decide

::: Minibuses
? 53 students are going on an excursion. A minibus takes 12. How many are needed?
53 ÷ 12 = 4.41…
By the rule that's 4. But then 5 students are left standing there.
= 5 minibuses
:::

::: Hotdogs
? You have $20. A hotdog costs $3.50. How many can you buy?
20 ÷ 3.5 = 5.71…
By the rule that's 6. But that would cost $21.
= 5
:::

So before you round, imagine the scene. "Does it have to be enough?" → up. "Does it have to fit?" → down.

## Estimates with one digit

To check something, round every number to its **first** digit and calculate in your head.

::: Is it possible?
? 483 × 7.2 ÷ 0.61 = 5700.98…
500 × 7 ÷ 0.6 = 3500 ÷ 0.6
Dividing by 0.6 makes it bigger: 35 000 ÷ 6 is nearly 6000.
= Yes, that's the right size
:::

For percentages and roots, take the nearest easy number: 19.6% is about {1/5}, and √65 is about 8.

A good estimate also says on which side it lies. 38.7 × 21.4: you've gone up with 40 and down with 20, so 800 will be quite close. 42 × 23 ≈ 40 × 20: you've gone down twice, so the real answer must be more than 800. (It's 966.)

## Catch the wrong key

Typical typing mistakes leave traces:

- **ten or a hundred times too big or small:** decimal point forgotten
- **far too small:** ÷ pressed instead of ×
- **a little bit wrong:** two digits swapped (54 for 45)

The first two are found by any estimate. The third one isn't! For that you have to calculate a second time, best in a different order.

::: Find the slip
? Leo wants to know 24 × $18.95 and gets $45.48.
About 24 × 20 = 480
45.48 is ten times too small.
= He typed 2.4. The right answer is $454.80
:::

## How precise is a measurement?

You measure a desk: 1.4 m. If you've rounded to the nearest tenth, the true length is somewhere between 1.35 m and 1.45 m. That's a gap of 10 cm! Will the desk fit into a corner that's 1.42 m wide? You can't know. Measure again, to the centimetre.

## Fermi questions

The physicist Enrico Fermi was famous for estimating things that nobody knows. Try some:

- How many hours have you slept in your life?
- How many litres of water does your school use in a week?
- How many pizzas are eaten in Australia on a Friday night?

Write down each assumption ("27 million people, one in twenty has pizza, one pizza for two of them …"). Your result may be wrong by a factor of two, and it's still a good answer. If it's wrong by a factor of a hundred, look for the assumption that's to blame.

## For parents and carers

Many teenagers trust the display blindly. A house rule might help: *no calculator without a guess first*. And if you still pay in cash, let your child predict what the till will round to. It's one of the few places where the maths book and real life are exactly the same.
