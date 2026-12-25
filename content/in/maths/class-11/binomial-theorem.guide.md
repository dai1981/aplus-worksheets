## A staircase Pingala climbed first

Books in Europe name the triangle below after Pascal (1653). In India it goes back to Pingala’s work on the metres of Sanskrit verse, more than 2000 years ago. His rule was explained by Halayudha in the tenth century under the name **Meru-prastara**, the staircase of Mount Meru. The question was not algebra at all: in a line of n syllables, each short or long, how many lines have exactly r long ones?

!draw 340 200 ; t 170 26 "1" 16 G ; t 145 56 "1" 16 G ; t 195 56 "1" 16 G ; t 120 86 "1" 16 G ; t 170 86 "2" 16 K ; t 220 86 "1" 16 G ; t 95 116 "1" 16 G ; t 145 116 "3" 16 K ; t 195 116 "3" 16 K ; t 245 116 "1" 16 G ; t 70 146 "1" 16 G ; t 120 146 "4" 16 K ; t 170 146 "6" 16 O ; t 220 146 "4" 16 K ; t 270 146 "1" 16 G ; t 45 176 "1" 16 G ; t 95 176 "5" 16 K ; t 145 176 "10" 16 O ; t 195 176 "10" 16 O ; t 245 176 "5" 16 K ; t 295 176 "1" 16 G | Meru-prastara: each number is the sum of the two above it

It is the same question as ours. In (a + b)⁴ every bracket says a or b, just as every syllable is short or long.

## Where the coefficients come from

Write (a + b)³ as (a + b)(a + b)(a + b). To get one term of the product, take one letter out of each bracket. The term a²b arises when b is taken from **one** of the three brackets, and that bracket can be chosen in ³C₁ = 3 ways: baa, aba, aab. So the coefficient is 3.

For any n: the term aⁿ⁻ʳbʳ arises when b is taken from r of the n brackets, which can be done in ⁿCᵣ ways. That is the whole theorem:

(a + b)ⁿ = ⁿC₀aⁿ + ⁿC₁aⁿ⁻¹b + ⁿC₂aⁿ⁻²b² + … + ⁿCₙbⁿ

## The proof NCERT gives, by induction

The counting above is already a proof. The textbook uses another one, and you may be asked for its key step.

::: Step from k to k + 1
? Suppose the theorem holds for (a + b)^k. Multiply by one more (a + b).
a^(k + 1 − r) b^r appears twice: from a × (term with b^r) and from b × (term with b^(r − 1))
Its coefficient is ᵏCᵣ + ᵏCᵣ₋₁
Pascal’s rule: ᵏCᵣ + ᵏCᵣ₋₁ = ᵏ⁺¹Cᵣ
= That is the theorem for k + 1
:::

For n = 1 it is true: (a + b)¹ = a + b. So it is true for 2, for 3, and for every natural number. And Pascal’s rule is nothing but “each number is the sum of the two above it”.

## Expanding without a slip

Make three columns: coefficient, first quantity, second quantity. Then multiply across.

::: (2x − 3)⁴
? a = 2x and b = −3, the sign goes with the 3
Coefficients 1, 4, 6, 4, 1
Powers of 2x: 16x⁴, 8x³, 4x², 2x, 1
Powers of −3: 1, −3, 9, −27, 81
16x⁴, then 4 × 8 × (−3) = −96, then 6 × 4 × 9 = 216, then 4 × 2 × (−27) = −216, then 81
= 16x⁴ − 96x³ + 216x² − 216x + 81
:::

Two controls in five seconds: the exponents in each term add up to 4 when you count (2x) and (−3), and for x = 1 the left side is (−1)⁴ = 1 while the right side is 16 − 96 + 216 − 216 + 81 = 1.

The most frequent slip is 2x⁴ for (2x)⁴. The bracket is raised as a whole: 16x⁴.

## Big powers in your head

::: (98)⁵
? 98 = 100 − 2
100⁵ = 10,00,00,00,000
5 × 100⁴ × 2 = 1,00,00,00,000
10 × 100³ × 4 = 4,00,00,000
10 × 100² × 8 = 8,00,000
5 × 100 × 16 = 8,000 and 2⁵ = 32, with signs +, −, +, −, +, −
= 9,03,92,07,968
:::

::: Which is larger, (1.1)¹⁰⁰⁰⁰ or 1000?
? Do not calculate it
(1 + 0.1)¹⁰⁰⁰⁰ = 1 + 10000 × 0.1 + more positive terms
= 1 + 1000 + more
= (1.1)¹⁰⁰⁰⁰ is larger
:::

Two terms were enough. Compound interest works the same way: (1 + r)ⁿ is always more than 1 + nr, and the difference is the interest on interest.

## Sums hidden in the theorem

Choose a and b cleverly and the expansion tells you something about the triangle.

| Put | Then | Meaning |
| a = 1, b = 1 | sum of ⁿCᵣ = 2ⁿ | all subsets of n things |
| a = 1, b = −1 | alternate sum = 0 | as many even as odd subsets |
| a = 1, b = 2 | sum of ⁿCᵣ 2ʳ = 3ⁿ | three choices for each thing |

::: A remainder
? Show that 6ⁿ − 5n leaves remainder 1 when divided by 25
6ⁿ = (1 + 5)ⁿ = 1 + 5n + terms with 5², 5³ and higher powers
6ⁿ − 5n = 1 + 25 × (a natural number or 0)
= Remainder 1
:::

Test it: n = 3 gives 216 − 15 = 201, and 201 = 25 × 8 + 1.

## What is examined

CBSE lists for 2026–27 the history, the statement and proof for positive integers, Pascal’s triangle and simple applications. The general term Tᵣ₊₁ = ⁿCᵣaⁿ⁻ʳbʳ and the middle term are set aside for formative work; JEE asks them nearly every year. Remember only this about T₇: seventh term, so r = **6**.

**For your notebook’s last page.** Continue the staircase to row 10. Colour every odd number. A pattern of triangles inside triangles appears, and no one has told you to expect it.
