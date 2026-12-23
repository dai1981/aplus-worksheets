## It is only a question

log₂ 8 looks like a difficult calculation. But it is a question, written in a short form: **2 to which power is 8?** The answer is 3. That is all.

So whenever you see a logarithm, read it aloud as a question.

| Written | Ask | Answer |
| log₅ 25 | 5 to which power is 25? | 2 |
| log 1,000 | 10 to which power is 1,000? | 3 |
| log₃ {1/9} | 3 to which power is {1/9}? | −2 |
| log₁₆ 4 | 16 to which power is 4? | {1/2} |
| log₇ 1 | 7 to which power is 1? | 0 |
| ln e^4 | e to which power is e^4? | 4 |

**The answer of a logarithm is an exponent.** If you keep this one sentence in mind, everything else in the chapter follows from it.

If no base is written, it is 10. "ln" has the base e.

## Change the form

log₂ 8 = 3 and 2^3 = 8 say the same thing. The base stays at the bottom, and the other two trade places.

::: Turn it into a power
? Find x: log₄ x = 3, and log_x 49 = 2.
4^3 = x.
x^2 = 49. A base must be positive.
= 64 and 7
:::

::: Not a whole number
? Evaluate log₈ 32.
Both are powers of 2: 8 = 2^3 and 32 = 2^5.
(2^3)^x = 2^5, so 3x = 5.
= {5/3}
:::

## What is forbidden

Which power of 2 gives −4? None. And which one gives 0? None either. So the number behind the log must be **positive**. For log(x − 5), x must be greater than 5.

The answer, on the other hand, may be anything: negative, zero, a fraction.

!fn -3 9 -4 6 1 1 ln(x)/ln(2) 2^x ~x 8,3 | log₂ x (green) is the mirror image of 2^x. It grows without end, but unbelievably slowly.

How slowly? For log₂ x to reach 10, x must be 1,024. For 20, it must be more than a million.

## Three rules, one reason

Exponents follow rules that you know: when you multiply powers, you add the exponents. Since logarithms **are** exponents, they follow the same rules.

| Powers | Logarithms |
| 10^2 × 10^3 = 10^5 | log(MN) = log M + log N |
| 10^5 ÷ 10^2 = 10^3 | log({M/N}) = log M − log N |
| (10^2)^3 = 10^6 | log(M^p) = p × log M |

Test it: log 100 + log 1,000 = 2 + 3 = 5, and log 100,000 = 5. Good.

And what is log(100 + 1,000)? log 1,100 is about 3.04. That is not 5. For a **sum**, there is no rule. Just leave it alone. Likewise, {log 1,000//log 100} = {3/2} is not the same as log 1,000 − log 100 = 1.

## Expand

::: Take it apart
? Expand log₂ {8x^3//y√z}.
Top minus bottom: log₂ 8 + log₂ x^3 − log₂ y − log₂ √z.
Exponents to the front, √z = z^(1/2).
= 3 + 3 log₂ x − log₂ y − {1/2} log₂ z
:::

Everything in the denominator gets a minus, **each** single factor. And do not overlook that log₂ 8 is simply 3.

## Condense

Now backward. First bring the numbers in front back into the exponent, and only then combine.

::: Put it together
? Write 2 log x + log 5 − 3 log y as one logarithm.
log x^2 + log 5 − log y^3.
= log {5x^2//y^3}
:::

::: Numbers can be nice
? Evaluate log₆ 4 + log₆ 9.
Neither of them is nice alone. Together: log₆ 36.
= 2
:::

Such problems are made for you to condense them. log 4 + log 25 = log 100 = 2 is another one.

## Your calculator knows only two bases

It has log and ln. For all other bases, divide.

log₂ 20 = {log 20//log 2} = {1.3010/0.3010} = 4.32

Is that plausible? 2^4 = 16 and 2^5 = 32, so the answer must lie between 4 and 5. Always make this estimate first. If you divide the wrong way around, you get 0.23, and you notice it.

It does not matter whether you take log or ln, as long as both are the same.

## They undo each other

A logarithm and a power with the same base cancel each other, like "times 5" and "divided by 5".

- log₃ 3^7 = 7
- 3^(log₃ 7) = 7
- e^(ln x) = x

::: Undo it
? Simplify e^(2 ln 5).
2 ln 5 = ln 25.
= 25
:::

## Why anybody invented this

Around 1600, astronomers spent months multiplying long numbers by hand. Then John Napier published tables of logarithms. Suddenly you could look up two numbers, **add** them, and look up the result. A multiplication had become an addition. People said that he had doubled the life of the astronomers.

Today they serve another purpose: they make huge ranges readable. An earthquake of magnitude 7 shakes the ground 10 times as strongly as one of magnitude 6. The pH of lemon juice is 2 and that of water is 7, so lemon juice is 10^5 = 100,000 times more acidic. The scale only counts the zeros.
