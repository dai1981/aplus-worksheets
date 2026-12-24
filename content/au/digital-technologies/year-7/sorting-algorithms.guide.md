## A sheepdog's three tricks

Eight sheep with numbers on their backs are to stand in order. The dog can only ever compare **two**. How does he do it? Three dogs, three methods.

## Bubbles: always the neighbours

He runs along the row. If two are the wrong way round, they swap.

!cells Start: 6 2 8 3 / 6_and_2: 2 6 8 3 / 6_and_8: 2 6 8 3 / 8_and_3: 2 6 3 8* | First pass: 3 comparisons, 2 swaps. The 8 is now certainly in its place.

::: Second pass on [2, 6, 3, 8]?
? 2 and 6 ok. 6 and 3 swap.
= [2, 3, 6, 8]. The last place doesn't need looking at any more
:::

::: How does the dog know he's finished?
= If he's gone right through **without a single swap**. So he runs once more, although it's already right
:::

## Insertion: from the hand into the row

On the left everything's already sorted. He takes the next one and pushes it into the right gap.

!cells Start: 6* 2 8 3 / Take_2: 2* 6* 8 3 / Take_8: 2* 6* 8* 3 / Take_3: 2* 3* 6* 8* | Green is sorted.

::: [4, 7, 9, 1]: how much work is it?
= 7 and 9 stay. Only the 1 has to go right to the front. For lists that are **nearly** sorted this is unbeatable
:::

## Merge: divide the mob

Split into halves, again and again, until every group has one sheep. One is always sorted! Then join two sorted groups: only ever compare the two at the **front**.

::: Merge [3, 7, 12] and [5, 6, 20]
3 · 5 · 6 · 7 · 12 · 20
= Five comparisons for six numbers. The 20 comes at the end without being asked
:::

::: What's wrong with this?
? [3, 7] and [1, 9] → *3, 7, 1, 9*
= They were only put one behind the other. 1 has to be compared with 3 first
:::

## The bill

| Sheep | Bubble (about) | Merge (about) |
| 10 | 45 | 25 |
| 100 | 5,000 | 650 |
| 10,000 | 50 million | 130,000 |

With ten sheep it doesn't matter. With ten thousand one dog's home for dinner, and the other one next month. The price for that: merge needs an extra **paddock** (more memory).

## Recognise the dog

::: Which method was it?
? a) [5, 1, 4, 2] → [1, 4, 2, 5] b) [5, 1, 4, 2] → [1, 5, 4, 2] → [1, 4, 5, 2] c) [5] [1] [4] [2] → [1, 5] [2, 4]
= a) bubble: the largest is at the end b) insertion: the left part grows c) merge
:::

## Sorted by what?

Words are sorted by letters, and there *"10"* comes before *"9"*, because 1 comes before 9! If your list looks strange, look at whether it contains numbers or text.

## Shearing shed Olympics

Eight people get cards with numbers. Three teams are dogs, each with their own method, and a fourth team counts comparisons and swaps. First with a random row. Then with one that's nearly right. Then with one that's exactly back to front. Who wins each time? Make a table, and write one sentence on when you'd send which dog.
