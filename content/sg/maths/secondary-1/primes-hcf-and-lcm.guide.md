## The atoms of numbers

In chemistry, water can be split into hydrogen and oxygen, and there it ends. Whole numbers behave in the same way. Split 360 as you like, 36 × 10 or 18 × 20 or 5 × 72, and go on splitting. You always finish with the same bricks: 2, 2, 2, 3, 3, 5. No other number has this set.

This is why 1 is **not** called a prime. If it were, you could write 6 = 2 × 3 = 1 × 2 × 3 = 1 × 1 × 2 × 3, and the "one set of bricks" would be gone.

## Is it a prime?

Test only primes, and only up to the square root.

::: Is 217 a prime?
? √217 is between 14 and 15. Test 2, 3, 5, 7, 11, 13.
217 ÷ 7 = 31. Stop.
= No, 217 = 7 × 31
:::

**Why is the square root enough?** Factors come in pairs. If both partners were greater than the root, their product would be greater than the number. So the smaller partner is never beyond the root.

## Prime factorisation as an ID card

::: 1260 in index notation
? Divide by primes in order.
1260 ÷ 2 = 630, ÷ 2 = 315, ÷ 3 = 105, ÷ 3 = 35, ÷ 5 = 7, ÷ 7 = 1
= 2^2 × 3^2 × 5 × 7
:::

From this card you can read a lot without any further division:

- 1260 is divisible by 28, because 2^2 × 7 is inside.
- It is not divisible by 8, because there are only two 2s.
- It is not a perfect square, because 5 and 7 stand alone.

## Square roots and cube roots

In a perfect square every index is even, in a perfect cube every index is a multiple of 3. For the root, you share the bricks equally.

::: Root without a calculator
? √1764
1764 = 2^2 × 3^2 × 7^2
Take half of each index: 2 × 3 × 7
= 42
:::

::: Smallest multiplier
? What is the smallest positive integer k for which 1260k is a perfect square?
The indices of 5 and 7 are odd. Each needs one more.
= k = 5 × 7 = 35
:::

Exam questions love this type. Ask: "Which index does not fit yet?" For a cube, 1260 = 2^2 × 3^2 × 5 × 7 needs 2 × 3 × 5^2 × 7^2 = 7350.

## HCF and LCM from the cards

| | 2 | 3 | 5 | 7 |
| 84 | 2^2 | 3 | – | 7 |
| 90 | 2 | 3^2 | 5 | – |
| HCF: lowest index | 2 | 3 | – | – |
| LCM: highest index | 2^2 | 3^2 | 5 | 7 |

HCF = 6, LCM = 4 × 9 × 5 × 7 = 1260.

The HCF must fit into **both**, so it can use only what both have. The LCM must contain **both**, so it needs the greater supply of every prime.

Check: 84 × 90 = 7560 and 6 × 1260 = 7560. For two numbers, HCF × LCM is always their product, because of each prime one gets the lower and the other the higher index. For three numbers this is no longer true!

## HCF or LCM in a story?

- **Cutting, packing, sharing into the largest equal groups** → HCF
- **Meeting again, first common moment, smallest square** → LCM

::: Tiles
? A wall of 252 cm by 180 cm is covered with equal square tiles, as large as possible, none cut. How many are needed?
252 = 2^2 × 3^2 × 7 and 180 = 2^2 × 3^2 × 5, so HCF = 36
7 tiles along, 5 tiles up
= 35 tiles
:::

::: Lights
? Three lamps blink every 12, 18 and 20 seconds. They blink together at 9.00 pm. When next?
LCM of 2^2 × 3, 2 × 3^2 and 2^2 × 5 is 2^2 × 3^2 × 5 = 180
= 9.03 pm
:::

## Working backwards

The HCF of two numbers is 12, their LCM is 360. One number is 72. The other is 12 × 360 ÷ 72 = 60. Check: 72 = 2^3 × 3^2, 60 = 2^2 × 3 × 5. Correct.

## Check yourself

1. Write 792 as a product of prime factors.
2. Find the HCF and LCM of 48 and 180.
3. Find the smallest k for which 792k is a perfect square.
4. Explain why the product of two consecutive integers is always even.

*(1: 2^3 × 3^2 × 11. 2: 12 and 720. 3: 22. 4: one of them has the factor 2.)*
