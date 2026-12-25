## Fold a newspaper

A sheet of newspaper is about 0.05 mm thick. Fold it once: 2 layers. Twice: 4. Seven times is about all that hands can do. But suppose you could go on.

!graph 200 1000 5_folds:32 6:64 7:128 8:256 9:512 10:1024 | Layers of paper after each fold

After 10 folds there are 1,024 layers, about 5 cm. After 20 folds there are 1,024 × 1,024, more than ten lakh layers: about 52 m, as high as a tall building. After 30 folds it is about 54 km, and after 43 folds it would reach beyond the Moon.

Adding goes upstairs one step at a time. Multiplying by the same number takes a lift that keeps getting faster. For this we need a short way of writing: 2 × 2 × 2 × … with thirty twos is **2^30**.

## Count the factors, and the laws follow

You do not have to learn the laws. Write the factors out, and count.

- 2^3 × 2^4: three twos and four twos are seven twos, so 2^7.
- 2^7 ÷ 2^3: three of the seven are cancelled, four remain, so 2^4.
- (2^3)^4: four groups of three twos, so 2^12.
- 2^3 × 5^3: pair them up, (2 × 5)^3 = 10^3.

| Looks similar | but is |
| 2^3 × 2^4 | 2^7, not 4^7 |
| 2^3 + 2^4 | 8 + 16 = 24, no law fits |
| (−2)^4 | 16 |
| −2^4 | −16: only the 2 has the power |
| (3a)^2 | 9a^2, not 3a^2 |

::: Powers with letters
? Simplify (2m³)² × 5m
(2m³)² is 2m³ × 2m³, so 4m⁶
4 × 5 = 20 and m⁶ × m = m⁷
= 20m⁷
:::

## Down through zero

Go down one step at a time and divide by 2 each time:

!flow 8 ; 4 ; 2 ; 1 | The powers 3, 2, 1 and 0 of the number 2

If you want the pattern to continue, there is no choice: 2^0 has to be **1**. Go on halving: 2^(−1) is a half, 2^(−2) a quarter, 2^(−3) an eighth. A negative exponent does not make a negative number. It tells you how often you have **divided**.

## Lakhs, crores and the power of ten

Indian number names follow the powers of ten. A thousand is 10^3, a lakh 10^5, a crore 10^7. In old texts there are names for far larger ones. In the *Lalitavistara*, a book on the life of the Buddha, names go up to 10^53.

Scientists write a number between 1 and 10 and then a power of ten. This is **standard form**, or scientific notation.

::: Write 6,40,00,000 in standard form
? 6 crore 40 lakh people
Put the point behind the first digit: 6.4
From there it moves 7 places to the right
= 6.4 × 10⁷
:::

::: And something tiny
? A red blood cell is about 0.000007 m wide
The first digit is 7
The point moves 6 places to the left
= 7 × 10⁻⁶ m
:::

For comparing, look at the **exponent first**. 2 × 10^9 is larger than 9 × 10^8, though 9 looks more impressive than 2. The exponent is the size of the house, and the number in front only the floor.

For multiplying, deal with both parts separately: (3 × 10^4) × (5 × 10^3) = 15 × 10^7. Then put it in order again: 1.5 × 10^8.

## Estimate like a scientist

How many seconds old are you? A year has about 365 × 24 × 3,600 = 3,15,36,000 seconds, so roughly 3 × 10^7. A child of 13 has lived about 4 × 10^8 seconds. How often has your heart beaten, with about 80 beats a minute? A year has about 5 × 10^5 minutes. So it is about 4 × 10^7 beats a year, and about 5 × 10^8 in your life so far.

Nobody needs the last digits. What counts is whether it is 10^8 or 10^10.

## The king who lost a chessboard

An old story says that the inventor of chess asked for one grain of rice on the first square, two on the second, four on the third, and so on. On the last square alone lie 2^63 grains. Take 64 squares on paper and a handful of rice, and really begin. On which square do you need a cup? On which one a sack? Take about 50 grains for a gram, and work out the weight on square 21.

Then ask your family a harder question: would they rather have ₹1 lakh today, or 1 rupee today, 2 tomorrow, 4 the day after, for 20 days?
