## Sorting people into rooms

An election office sorts voters: “lives in the same constituency as”. Everyone lives in the same one as himself. If Asha shares it with Bilal, Bilal shares it with Asha. If Bilal shares it with Chitra too, then Asha does. Because of these three facts the office can print separate lists, no voter is missing, and no voter stands on two lists.

That is what an **equivalence relation** does: it cuts a set into separate rooms, the *equivalence classes*. Every sorting comes from such a relation.

| Property | In words | How it fails |
| reflexive | (a, a) for **every** a | one a without its pair |
| symmetric | (a, b) brings (b, a) | one pair without its return |
| transitive | (a, b), (b, c) bring (a, c) | one broken chain |

To *prove* a property, take letters. To *disprove* it, one example with numbers is enough.

::: Testing one relation
? R on the real numbers, a R b if a ≤ b²
Reflexive? Take 1/2: is 1/2 ≤ 1/4? No
Symmetric? 1 ≤ 4² but 4 ≤ 1² is false
Transitive? 3 ≤ (−2)² = 4 and −2 ≤ 1², but 3 ≤ 1² is false
= None of the three
:::

Fractions between 0 and 1 and negative numbers are the best counterexamples. Trying only 1, 2, 3 would have let R pass as reflexive.

## Can a relation be symmetric and transitive, but not reflexive?

A famous wrong proof says: from (a, b) symmetry gives (b, a), transitivity gives (a, a), so R must be reflexive. The gap: perhaps a has no partner b at all. On &#123;1, 2, 3&#125; the relation &#123;(1, 1), (1, 2), (2, 1), (2, 2)&#125; is symmetric and transitive, and 3 is simply lonely. Not reflexive.

## Proving an equivalence relation

::: a − b is divisible by 5, on Z
? Show that it is an equivalence relation and find the class of 0
a − a = 0 is divisible by 5: reflexive
If a − b = 5k then b − a = 5(−k): symmetric
If a − b = 5k and b − c = 5m, add: a − c = 5(k + m): transitive
= Class of 0: all multiples of 5
:::

There are exactly five classes, [0], [1], [2], [3], [4], one for each remainder. The days of the week work the same way with 7: 26 January and 2 February always fall on the same weekday.

| [0] | [1] | [2] | [3] | [4] |
| −5 | −4 | −3 | −2 | −1 |
| 0 | 1 | 2 | 3 | 4 |
| 5 | 6 | 7 | 8 | 9 |

## One-one: no two share

A function was allowed to send two inputs to one output. A **one-one** function gives that up. An Aadhaar number, a PNR, a seat in a train: two different people must not get the same one.

The standard proof is short: suppose f(x₁) = f(x₂), and work until x₁ = x₂.

## Onto: nothing in the codomain is left over

The standard proof here: take any y in the codomain, solve y = f(x) for x, and check that this x lies in the **domain**. That check is where the marks are.

| Function | One-one | Onto |
| R → R, 3 − 4x | yes | yes |
| R → R, x² | no: 2 and −2 | no: −1 has no x |
| N → N, 2x | yes | no: 1 has no x |
| [0, ∞) → [0, ∞), x² | yes | yes |

Look at the second and the last row. The formula is the same. Whether f is one-one or onto depends on the two **sets**, so never answer from the formula alone.

!fn -4 4 -2 9 1 1 x^2 4@-4:4 -2,4 2,4 | A level line cuts y = x² twice: on R it is not one-one

::: A complete proof
? A = R − &#123;3&#125;, B = R − &#123;1&#125;, f(x) = (x − 2)/(x − 3). Show that f is bijective.
One-one: (x₁ − 2)(x₂ − 3) = (x₂ − 2)(x₁ − 3) leads to −3x₁ − 2x₂ = −3x₂ − 2x₁, so x₁ = x₂
Onto: y = (x − 2)/(x − 3) gives x(y − 1) = 3y − 2
x = (3y − 2)/(y − 1), which exists because y ≠ 1
Is x = 3 possible? It would need 3y − 2 = 3y − 3, impossible
= f is one-one and onto
:::

## Counting with small sets

From a set of m elements to one of n elements there are n^m functions: every one of the m elements chooses freely. One-one functions choose without repetition: ⁿPₘ, and none if m > n. For a finite set A, a function from A to **itself** is one-one exactly when it is onto. For infinite sets this fails, as 2x on N shows.

Relations on &#123;1, 2, 3&#125;: there are 2^9 = 512. Reflexive ones: the three pairs (a, a) are fixed and 6 are free, so 2^6 = 64. Equivalence relations: only 5, one for each way to split three persons into rooms.

## In the paper

Unit I, with the inverse trigonometric functions, carries 8 of the 80 marks in 2026–27. Such a question likes a story: a set of students and a set of tasks, “how many functions?”, “is R symmetric?”. Write the property’s name, the condition, and then your proof or your counterexample.

**Ten-minute hunt.** Test these on your own family: *is a brother of*, *was born in the same year as*, *lives within 1 km of*, *is older than*. Only one is an equivalence relation. Which property does each of the others break?
