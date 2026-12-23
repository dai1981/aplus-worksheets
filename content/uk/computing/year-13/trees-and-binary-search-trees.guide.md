## A list that can do binary search *and* be changed

A sorted array: found quickly, but for each new item half of them have to budge up. A linked list: easy to change, but slow to search. A **binary search tree** has the best of both.

::: Build it: 50, 30, 70, 20, 40, 60, 35
50 root; 30 left; 70 right; 20: < 50, < 30; 40: < 50, > 30; 60: > 50, < 70; 35: < 50, > 30, < 40
= Each one starts at the *root*, and wanders down until there is a free place
:::

!tree 50(30(20,40(35,45)),70(60,80)) | With 45 and 80 put in as well

::: How many comparisons to find 35? And to find out that 65 isn’t there?
50, 30, 40, 35: 4
50, 70, 60, then right: nothing: 3
= 4; 3
:::

## Three walks round the tree

Draw a line close round the whole tree, beginning on the left of the root. Each node has three dots:

- dot on the **left** → **pre-order**
- dot **underneath** → **in-order**
- dot on the **right** → **post-order**

Write down the node whenever the line passes the dot.

::: For the tree above
= Pre: 50 30 20 40 35 45 70 60 80 / In: 20 30 35 40 45 50 60 70 80 / Post: 20 35 45 40 30 60 80 70 50
:::

::: Quick checks
= Pre begins with the root, post ends with it. In-order of a *search* tree is sorted: if not, there is a mistake somewhere
:::

| Walk | What it is good for |
| pre-order | copying a tree (parents first) |
| in-order | putting out in order |
| post-order | deleting (children first); postfix; sizes of folders |

```py
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def insert(node, value):
    if node is None:
        return Node(value)
    if value < node.value:
        node.left = insert(node.left, value)
    else:
        node.right = insert(node.right, value)
    return node

def in_order(node):
    if node is None:
        return []
    return in_order(node.left) + [node.value] + in_order(node.right)

def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))

root = None
for v in [50, 30, 70, 20, 40, 60, 35, 45, 80]:
    root = insert(root, v)
print(in_order(root), height(root))

root = None
for v in [20, 30, 40, 50, 60]:
    root = insert(root, v)
print(height(root))
---
[20, 30, 35, 40, 45, 50, 60, 70, 80] 4
5
```

::: What has happened with the second one?
= Sorted input → each goes to the right of the last. The tree is a linked list, and searching is O(n). **Balanced**: O(log n)
:::

## How much fits in?

::: Full levels
? 1, 2, 4, 8 … How many nodes at most with 10 levels?
1 + 2 + 4 + 8 + 16 + 32 + 64 + 128 + 256 + 512 = 1,023
= 1,023. So among a thousand items you have found each one after 10 steps at most, *if* the tree is balanced
:::

## Deleting: three cases

::: From the tree above
1 A leaf (20): simply off with it.
2 One child: the child moves up.
3 Two children (30): put in its place the smallest one of the right-hand subtree (its *in-order successor*), and delete that one down there.
? What replaces 30? And what replaces 50?
= 35; 60
:::

::: Why the successor of all things?
= It is greater than everything on the left, and smaller than everything else on the right. So the rule still holds
:::

## In an array, with two pointers

| Index | Left | Data | Right |
| 0 | 1 | 50 | 2 |
| 1 | 3 | 30 | 4 |
| 2 | −1 | 70 | −1 |
| 3 | −1 | 20 | −1 |
| 4 | −1 | 40 | −1 |

::: Put in 60
? Which two things change?
= A new row 5: −1, 60, −1. And in row 2 (70) *left* becomes 5
:::

## Not every tree is a search tree

- **Rooted tree** in general: folders, family tree, structure of a web page (DOM). Any number of children.
- **Binary tree**: at most two.
- **Binary search tree**: binary *and* ordered.

::: A search tree or not?
? Root 40, left 25, right 60; under 25 on the right: 45
= No. 45 is greater than 25, true, but also greater than 40, and lies in the *left* half. It isn’t enough to compare parent and child: the rule goes for the **whole** subtree
:::

::: From the walks back to the tree
? Pre-order: 9 4 2 6 12. In-order: 2 4 6 9 12.
9 is the root (first in pre). In in-order 2 4 6 stands on the left of it, and 12 on the right. Of 2 4 6 the 4 comes first in pre-order.
= 9 with 4 (2, 6) on the left and 12 on the right. Two walks are enough, one alone isn’t (for a tree that needn’t be a search tree)
:::

::: Tree or hash table?
? A shop looks up products a) only by exact number b) often "all between £10 and £20"
= a) hash table, O(1) b) tree: in a hash table neighbours lie all over the place
:::
