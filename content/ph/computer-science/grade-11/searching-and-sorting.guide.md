## Fifty customers and no order

The curriculum guide sets a concrete task: sort customer transactions that are stored in an array. So let us take a real problem. Five payments came in: ₱340, ₱120, ₱560, ₱90, ₱210. Four algorithms put them in order, and each one thinks differently.

## Bubble sort: only neighbors

Compare the first two. Wrong order? Swap. One step on, compare again.

!cells 340 120 560 90 210 / Pass_1: 120 340 90 210 560* / Pass_2: 120 90 210 340* 560* / Pass_3: 90 120 210* 340* 560* | Green elements are at their final place. After each pass one more is safe.

```java
int[] pay = {340, 120, 560, 90, 210};
for (int end = pay.length - 1; end > 0; end--) {
  for (int i = 0; i < end; i++) {
    if (pay[i] > pay[i + 1]) {
      int t = pay[i]; pay[i] = pay[i + 1]; pay[i + 1] = t;
    }
  }
}
System.out.println(Arrays.toString(pay));
---
[90, 120, 210, 340, 560]
```

The swap needs a third variable. Try to exchange a glass of water and a glass of juice without a third glass.

## Selection sort: find the smallest, then swap

!cells 340 120 560 90! 210 / Swap_1: 90* 120 560 340 210 / Swap_2: 90* 120* 560 340 210 / Swap_3: 90* 120* 210* 340 560 | The smallest of the rest moves to the front of the rest.

It makes at most one swap per round. Good if moving things is hard work, as with heavy boxes.

## Insertion sort: like a hand of cards

Take the next card, push the larger ones to the right, drop it into the gap. If the row is **almost sorted**, it is wonderfully fast. Tonight’s two late payments into a long sorted list: insertion sort hardly notices them.

## Merge sort: divide the work

Cut the pile in half, let each half be sorted in the same way, then merge two sorted piles by always taking the smaller top card. It needs extra memory, but look at the last column:

| Number of payments | Bubble sort, comparisons | Merge sort, at most about |
| 10 | 45 | 34 |
| 1,000 | 499,500 | 10,000 |
| 100,000 | 5 billion | 1.7 million |

## Now find something

In an unsorted list you must look at everybody: **linear search**. In a sorted one you may open the middle, like a dictionary: **binary search**.

```java
int[] pay = {90, 120, 210, 340, 560, 610, 700};
int low = 0, high = pay.length - 1, target = 610, checks = 0;
while (low <= high) {
  int mid = (low + high) / 2;
  checks++;
  if (pay[mid] == target) { System.out.println("index " + mid + ", checks " + checks); break; }
  if (pay[mid] < target) low = mid + 1;
  else high = mid - 1;
}
---
index 5, checks 2
```

::: A million receipts
? How often can you halve 1,000,000 before one is left?
2 multiplied by itself 20 times is a little more than a million
= at most 20 checks instead of a million
:::

Two typical mistakes: `low = mid` instead of `mid + 1` (it may never end), and a list that was **not sorted**. Then binary search gives an answer without blushing, and it is wrong.

## In real life

`Arrays.sort(pay);` is one line, and professionals use it. So why learn four others? Because you will be asked *why* a program is slow. And because these four show you how to think: compare, choose, insert, divide.

## Play it

Take ten playing cards and a friend with a stopwatch. Sort them once in each way, strictly by the rules, and count the comparisons. Which one felt natural? It is very probably insertion sort. Your hands knew it already.
