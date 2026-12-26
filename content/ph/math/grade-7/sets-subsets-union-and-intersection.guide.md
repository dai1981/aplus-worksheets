## Clubs in one class
Eight learners were asked about two clubs. Choir: Ana, Paolo, Rica, Enzo. Dance: Liza, Jomar, Rica, Enzo. Carlo and Bea joined neither. Count the names: Rica and Enzo appear twice, but they are still only two people.

A **set** is a collection for which you can always decide: is this thing in it or not? "The learners in the choir" is a set. "The good singers" is not, because people will disagree. That is what *well-defined* means.

## Reading the signs

| Sign | Read | Example |
| ∈ | is an element of | 4 ∈ &#123;2, 4, 6&#125; |
| ∉ | is not an element of | 5 ∉ &#123;2, 4, 6&#125; |
| ⊆ | is a subset of | &#123;2, 6&#125; ⊆ &#123;2, 4, 6&#125; |
| ∅ | the empty set | no element at all |
| ∪ | union: in A **or** in B or in both | below |
| ∩ | intersection: in A **and** in B | below |

Elements are separated by commas inside braces. The order does not matter, and nothing is written twice: &#123;a, b&#125; = &#123;b, a&#125;.

∪ looks like a cup that collects everything, ∩ like a bridge that only common things pass.

## Element or subset?
4 ∈ A, but &#123;4&#125; ⊆ A. The number is an element. The set that contains only the number is a subset. It is like one egg and a tray with one egg.

How many subsets does &#123;a, b, c&#125; have? For each element you decide yes or no: 2 × 2 × 2 = 8. They are ∅, &#123;a&#125;, &#123;b&#125;, &#123;c&#125;, &#123;a, b&#125;, &#123;a, c&#125;, &#123;b, c&#125;, &#123;a, b, c&#125;. In general 2ⁿ. The empty set and the set itself always belong to the list, and these are the two that are most often forgotten.

## Union and intersection by hand
::: Two sets of numbers
? U is the set of whole numbers from 1 to 12. A is the set of even numbers in U, B the set of multiples of 3 in U.
A = &#123;2, 4, 6, 8, 10, 12&#125;
B = &#123;3, 6, 9, 12&#125;
In both: 6 and 12.
= A ∩ B = &#123;6, 12&#125; and A ∪ B = &#123;2, 3, 4, 6, 8, 9, 10, 12&#125;
:::

In daily speech "or" often means one of the two but not both: *rice or noodles?* In mathematics "or" includes both.

## Venn diagrams
A rectangle stands for the universal set U, a circle for each set. The overlap is the intersection. **Always fill the overlap first,** then the rest of each circle, then the outside.

::: How many in neither?
? In a class of 40, 22 like basketball, 18 like volleyball and 9 like both. How many like neither?
Both: 9
Only basketball: 22 − 9 = 13
Only volleyball: 18 − 9 = 9
9 + 13 + 9 = 31
40 − 31 = 9
= 9 learners
:::

If you add 22 + 18 = 40 and conclude "neither: 0", you have counted the nine people in the overlap twice. That is why n(A ∪ B) = n(A) + n(B) − n(A ∩ B).

## The complement
A′ is everything in U that is not in A. Without U the question "what is not in A?" has no answer. Some questions here use A ∩ B′: in A, but not in B.

## Special cases
- If A ⊆ B, then A ∩ B = A and A ∪ B = B.
- If two sets have nothing in common, they are **disjoint**: A ∩ B = ∅.

## Survey with circles
Ask at least 20 people two yes-or-no questions, for example *Do you speak Filipino at home?* and *Do you speak another Philippine language at home?* Sort the answers into the four regions of a Venn diagram. Check that the four numbers add up to the number of people. Write four true sentences using *and*, *or*, *only* and *neither*, and give each one in symbols. Which region surprised you? The curriculum uses this same diagram again for the subsets of the real numbers, a few lessons from now.
