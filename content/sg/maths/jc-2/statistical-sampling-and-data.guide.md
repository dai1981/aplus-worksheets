## One spoonful of soup

To find out whether the laksa is salty enough you do not drink the whole pot. One spoon is enough, **if** you have stirred well. A sample is a spoonful of the population, and "stirred well" is what statisticians call **random**.

- **Population**: all objects you want to know something about
- **Sample**: the part you really examine

Testing all is often impossible: too expensive, too slow, or the test destroys the object (how long does a light bulb last?).

## What "random" means in H2

A **simple random sample**: each member of the population has the same chance to be chosen, **and** the selections are independent of each other. (Every possible sample of the same size is equally likely.)

::: Describe it
? A school with 1600 students wants a random sample of 50. How do you proceed?
Number the students from 1 to 1600.
Let a computer choose 50 different random numbers.
= The students with these numbers form the sample.
:::

Not random: the first 50 at the canteen. Early birds have a chance, latecomers have none. The sample is **biased**. A bigger sample does not cure a bias: 500 early birds are still early birds.

Other methods you may read about in the quiz above: **systematic** (every 32nd name), **stratified** (as many from each level as its share), **quota** and **opportunity** sampling (whoever is at hand). The current H2 syllabus asks only for the simple random sample. The others are used in Geography, Economics and in your project work.

## Mean and variance, two kinds

For the numbers of a list the variance is {Σx^2//n} − x̄^2. But usually you have a sample and want to say something about the **population**. Then the sample variance is a little too small on average. Why? The deviations are measured from x̄, which lies in the middle of just these data, and not from the true μ. The correction is n − 1 instead of n.

**Unbiased estimates** (MF27):

- of μ: x̄ = {Σx//n}
- of σ^2: s^2 = {1//n − 1}(Σx^2 − {(Σx)^2//n})

::: From sums
? For 40 students: Σx = 260, Σx^2 = 1846 (hours of sleep debt per week). Find unbiased estimates.
x̄ = 6.5
{67 600/40} = 1690, and 1846 − 1690 = 156
s^2 = {156/39}
= 6.5 h and 4 h²
:::

On the GC: sx is the root of the unbiased estimate, σx the root of the variance with n. Now, unlike at O-Level, you need **sx**.

"Unbiased" means: if you took very many samples, the estimates would hit the true value **on average**. A single one may be off.

## Coded data

::: Σ(x − a) given
? For 50 packets: Σ(x − 500) = −30, Σ(x − 500)^2 = 368. Find x̄ and s^2.
x̄ = 500 − {30/50} = 499.4
{900/50} = 18, and 368 − 18 = 350
s^2 = {350/49}
= 499.4 g and 7.14 g²
:::

Moving all data by 500 changes the mean but not the spread. Multiplying by k multiplies the standard deviation by |k| and the variance by k^2.

## The mean of a sample is a random variable

Take many samples of size n and note each mean. These means scatter as well, but less:

E(X̄) = μ, Var(X̄) = {σ^2//n}

::: Derivation
? X₁, …, X_n are independent with mean μ and variance σ^2.
E(X̄) = {1//n}(μ + … + μ) = μ
Var(X̄) = {1//n^2}(σ^2 + … + σ^2) = {nσ^2//n^2}
= {σ^2//n}
:::

To halve the scatter you need **four** times as many data.

And now the wonder: for large n (about 30 or more), X̄ is approximately **normal**, no matter which shape X has. This is the **Central Limit Theorem**.

::: Bus stop
? Waiting times have mean 6 min and standard deviation 5 min (very skewed). P(mean of 50 passengers over 7 min)?
X̄ ~ N(6, {25/50}) approximately, by the CLT, since n = 50 is large
σ of the mean: 0.7071
= 0.0786
:::

If X is normal itself, you do not need the CLT, and the result is exact for every n. Examiners check whether you mention the CLT **only** when it is needed.

## Common mistakes

1. "The population becomes normal for large n." No, only the sample mean does.
2. σ^2 instead of {σ^2//n}
3. (Σx)^2 and Σx^2 mixed up

## Check yourself

1. n = 10, Σx = 120, Σx^2 = 1530. Find unbiased estimates of μ and σ^2.
2. A list has SD 4. What is it if every value is multiplied by −3 and increased by 10?
3. X has μ = 20, σ = 6. For which n is the standard deviation of X̄ equal to 0.5?
4. Why is a poll on Instagram not a random sample of all Singaporeans?

*(1: 12 and 10. 2: 12. 3: 144. 4: people without an account have no chance to be chosen)*
