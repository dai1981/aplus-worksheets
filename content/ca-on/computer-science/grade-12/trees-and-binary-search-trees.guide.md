## You already know trees

The provincial government, a hockey playoff bracket, the folders on your laptop: in each of them there is one point at the top and everything else branches out from it. Computer scientists draw their trees upside down, with the **root** at the top and the **leaves** at the bottom.

| Word | Meaning |
| root | the only node without a parent |
| leaf | a node without children |
| depth of a node | how many steps from the root |
| height of the tree | the depth of the deepest node |
| binary tree | no node has more than two children |

## A binary search tree has one rule

**Everything on the left is smaller, everything on the right is larger**, and that’s true for every node, not only for the root.

Add 52, 30, 71, 18, 44, 60 one after another. Each number begins at the root and asks: smaller or larger?

!tree 52(30(18,44),71(60,·)) | 44 is smaller than 52: left. It’s larger than 30: right.

::: Where does 47 go?
? Start at the root
47 < 52, so go left
47 > 30, so go right
47 > 44, so go right
= The right child of 44
:::

The common mistake is to compare only with the root and then put the number into any free place. Every step has its own question.

## Searching: half of it goes

Looking for 60? One question at the root and you never have to look at 30, 18 and 44. In a balanced tree with a million nodes, 20 questions are enough.

But now add 1, 2, 3, 4, 5 in that order. Each one goes to the right of the last. The “tree” is a line, and the search is as slow as in a linked list. So the speed is O(log n) only if the tree is **balanced**. Some trees repair themselves after each insertion. That is a topic for university.

## Three walks

Remember them by the place of the **node** itself:

| Walk | Order | With our tree |
| pre-order | **node**, left, right | 52, 30, 18, 44, 71, 60 |
| in-order | left, **node**, right | 18, 30, 44, 52, 60, 71 |
| post-order | left, right, **node** | 18, 44, 30, 60, 71, 52 |

In-order gives the numbers **sorted**. If yours aren’t sorted, there is a mistake in the walk or in the tree.

A trick for paper: draw a line around the whole tree, beginning at the left of the root, close to the nodes. Write a node down when you pass it on its left side (pre-order), underneath (in-order) or on its right side (post-order).

```py
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

def add(node, key):
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = add(node.left, key)
    else:
        node.right = add(node.right, key)
    return node

def in_order(node):
    if node is None:
        return []
    return in_order(node.left) + [node.key] + in_order(node.right)

root = None
for k in [52, 30, 71, 18, 44, 60]:
    root = add(root, k)
print(in_order(root))
---
[18, 30, 44, 52, 60, 71]
```

A tree is made of smaller trees, so recursion fits as if it were made for it. The other two walks are the same function with the middle part moved. Try it.

## What is each walk good for?

- **Pre-order** copies a tree: first the parent, then the children.
- **In-order** prints a sorted list.
- **Post-order** adds up the size of folders: you need the children’s totals before you know the parent’s. It’s also how a calculator works out 3 4 + 5 ×, without any brackets.

## Taking a node away

| The node has | Do this |
| no children | just remove it |
| one child | let the child move up |
| two children | replace it with the **smallest** key in its right subtree |

Why that one? It’s the next larger number, so everything on the left is still smaller and everything on the right is still larger. In our tree, if 52 goes, 60 takes its place.

## Twenty questions

Write a small “guess the animal” program with a tree: each inner node is a yes or no question, each leaf an animal of Ontario. Beaver, loon, moose, snapping turtle, monarch. If the program guesses wrong, it asks for a question that tells the two animals apart, and the tree grows. You’ve then written a program that learns.
