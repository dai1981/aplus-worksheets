## Two ways to search

| | linear | binary |
| Order needed? | no | **yes, sorted** |
| Idea | one after another | open in the middle, throw away half |
| At most, for 1,000 | 1,000 | 10 |
| For 1,000,000 | 1,000,000 | 20 |

```java
class Search {
    static int binary(int[] a, int target) {
        int low = 0;
        int high = a.length - 1;
        while (low <= high) {
            int mid = (low + high) / 2;
            System.out.print(a[mid] + " ");
            if (a[mid] == target) {
                return mid;
            }
            if (a[mid] < target) {
                low = mid + 1;
            } else {
                high = mid - 1;
            }
        }
        return -1;
    }
}
// main
int[] a = {3, 9, 14, 22, 31, 40, 58, 77};
System.out.println(Search.binary(a, 58));
System.out.println(Search.binary(a, 10));
---
22 40 58 6
22 9 14 -1
```

::: By hand
? Search for 58 in the array above. Write low, high, mid.
0, 7 → 3 (22, too small). 4, 7 → 5 (40, too small). 6, 7 → 6
= found after 3 looks. (0 + 7) / 2 is 3, because it is an int division.
:::

- `low <= high`, not `<`: otherwise the last remaining element is never looked at.
- `mid + 1` and `mid - 1`: otherwise it may never end.

::: How many looks at most?
? 100 elements
100 → 50 → 25 → 12 → 6 → 3 → 1: seven looks
= 7, since 2^7 = 128 is the first power of 2 above 100
:::

## Selection sort: fetch the smallest

In pass i: find the smallest from i on, and swap it to place i.

!cells start: 29 10 14 37 13 / 1: 10* 29 14 37 13 / 2: 10* 13* 14 37 29 / 3: 10* 13* 14* 37 29 / 4: 10* 13* 14* 29* 37* noidx | After pass k the k smallest are in their final places.

```java
int[] a = {29, 10, 14, 37, 13};
for (int i = 0; i < a.length - 1; i++) {
    int m = i;
    for (int j = i + 1; j < a.length; j++) {
        if (a[j] < a[m]) m = j;
    }
    int temp = a[i];
    a[i] = a[m];
    a[m] = temp;
}
for (int x : a) System.out.print(x + " ");
---
10 13 14 29 37
```

## Insertion sort: like cards in your hand

Take the next one, and push it to the left until it fits.

!cells start: 29* 10 14 37 13 / 1: 10* 29* 14 37 13 / 2: 10* 14* 29* 37 13 / 3: 10* 14* 29* 37* 13 / 4: 10* 13* 14* 29* 37* noidx | The green part is in order, but not final: the 13 pushes in at the end.

```java
int[] a = {29, 10, 14, 37, 13};
for (int i = 1; i < a.length; i++) {
    int x = a[i];
    int j = i;
    while (j > 0 && a[j - 1] > x) {
        a[j] = a[j - 1];
        j--;
    }
    a[j] = x;
}
for (int x : a) System.out.print(x + " ");
---
10 13 14 29 37
```

## Which one is it? Read the intermediate step

::: Two passes are over
? Start: 6, 3, 8, 1, 5. After two passes: (a) 1, 3, 8, 6, 5 (b) 3, 6, 8, 1, 5
(a) The *two smallest* are in front. (b) The first three are in order among themselves, and the rest is untouched.
= (a) selection (b) insertion
:::

## How many comparisons?

n elements: (n − 1) + (n − 2) + … + 1 = n(n − 1)/2 <!--wrong-->

| | already sorted | in reverse order |
| selection, n = 5 | 10 | 10 |
| insertion, n = 5 | 4 | 10 |

Selection always works equally hard. Insertion profits when the list is *almost* sorted.

## Merge sort: split and put together

!draw 370 215 ; r 95 8 180 32 #fff+K 5 ; t 185 30 "29 10 14 37" 16 ; r 45 62 110 32 #fff+K 5 ; t 100 84 "29 10" 16 ; r 215 62 110 32 #fff+K 5 ; t 270 84 "14 37" 16 ; r 45 116 110 32 #d7efdf+G 5 ; t 100 138 "10 29" 16 ; r 215 116 110 32 #d7efdf+G 5 ; t 270 138 "14 37" 16 ; r 95 172 180 32 #d7efdf+G 5 ; t 185 194 "10 14 29 37" 16 ; > 150,41 112,60 S ; > 220,41 258,60 S ; > 100,95 100,114 S ; > 270,95 270,114 S ; > 112,149 150,170 S ; > 258,149 220,170 S | Split down to single elements, then merge sorted halves.

Merging is easy: compare the two *front* elements again and again, and take the smaller one. 1,000 elements need only about 10 levels with at most 1,000 comparisons each: about 10,000 instead of 500,000. The price: a second array as an aid.

::: Merge
? 3, 8, 11 and 5, 9, 20: how many comparisons?
3|5, 8|5, 8|9, 11|9, 11|20. Then only the 20 is left.
= 5 comparisons: 3, 5, 8, 9, 11, 20
:::

On the exam you need not *write* the sorting methods, but you must be able to read them, recognize them, and trace them.

::: Is sorting worth it?
? 10,000 names, unsorted. (a) You search once. (b) You search a million times.
= (a) linear. (b) Sort once, then always binary.
:::

**With playing cards:** lay out seven cards and sort them according to all three methods. Say each comparison out loud and count. Then repeat it with an almost sorted row.
