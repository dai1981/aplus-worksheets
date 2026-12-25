## A family tree that hangs upside down

In computer science trees grow downwards. At the top is the **root**, at the bottom are the **leaves**. Each node except the root has exactly *one* parent, and there are no circles. The folders on your disk form one, and so do the elements of a web page and the teams in a knockout cup.

In a **binary** tree nobody has more than two children. If in addition the rule *smaller to the left, larger to the right* holds everywhere, you have a **binary search tree**, and it can do something remarkable.

(Trees are not demanded in the Leaving Certificate. But they show best what recursion is good for, and that is demanded.)

## Plant one

Put in, in this order: 45, 20, 70, 30, 60, 10, 85, 25.

::: Where does 25 go?
? Always start at the root
25 < 45: to the left
25 > 20: to the right
25 < 30: to the left, and there it is empty
= The left child of 30
:::

!tree 45(20(10,30(25)),70(60,85))

Each new number becomes a **leaf**. Nothing that is already there is moved. And you must go through the tree from the top *every time*. If you only compare with the root, 25 ends up somewhere wrong.

## Look for something

Is 65 there? 45, right. 70, left. 60, right: nothing. After three looks you know that it is missing. In a list of eight you would have had to look at all eight.

If the tree is nicely balanced, every step halves what is left. A million numbers need about 20 steps. That is binary search, but unlike in a sorted array you can also **add** new things quickly.

There is a catch. Put in 10, 20, 25, 30, 45 in this order. Each goes to the right of the one before. The tree is a stick, and searching it is no better than in a list. Clever trees turn themselves round a little after each step to stay balanced.

## Three walks

You walk round the tree. The only question is *when* you write down a node.

| Walk | Order | On our tree |
| pre-order | **node**, left, right | 45 20 10 30 25 70 60 85 |
| in-order | left, **node**, right | 10 20 25 30 45 60 70 85 |
| post-order | left, right, **node** | 10 25 30 20 60 85 70 45 |

The names tell you: *pre* before, *in* between, *post* after the children.

A trick for paper: draw a line round the whole tree, starting on the left of the root, close along every branch. Put a dot on each node, on its **left** for pre-order, **below** it for in-order, on its **right** for post-order. Now collect the numbers in the order in which your line meets the dots.

Two checks. *In-order* always gives the numbers **sorted**. If it does not, there is a mistake in the tree or in your walk. In *pre-order* the root is first, in *post-order* it is last.

What is each good for? In-order for sorted output. Pre-order for making a copy, because the parents come before their children. Post-order for deleting, or for the size of folders: first the inner ones, then the outer one.

## Recursion makes it short

```py
def add(tree, value):
  if tree is None:
    return [value, None, None]
  if value < tree[0]:
    tree[1] = add(tree[1], value)
  else:
    tree[2] = add(tree[2], value)
  return tree

def in_order(tree):
  if tree is None:
    return []
  return in_order(tree[1]) + [tree[0]] + in_order(tree[2])

def height(tree):
  if tree is None:
    return 0
  return 1 + max(height(tree[1]), height(tree[2]))

t = None
for v in [45, 20, 70, 30, 60, 10, 85, 25]:
  t = add(t, v)
print(in_order(t))
print(height(t))
---
[10, 20, 25, 30, 45, 60, 70, 85]
4
```

Each function has the same base case, *there is no tree here*, and otherwise asks the left and the right part the same question. Written with loops it would be three times as long. For pre-order you move one single piece in the line with `return`. Which one?

## Taking one out

Three cases:

1. A **leaf**: cut it off.
2. **One child**: the child moves up into its place.
3. **Two children**: put the next larger number there. Go one step right, then left as far as you can. To remove 20, take 25.

Try it on our tree: remove 45. One step right is 70, then left as far as possible is 60. So 60 becomes the new root, and the rule still holds everywhere.

## Tree or graph?

Every tree is a graph, but a graph is a tree only if it is connected and has no cycle. And then it has exactly one edge fewer than nodes. Count here: 8 nodes, 7 edges.

## Check yourself

1. Put 50 into the tree. Where does it go?
2. A tree gives in post-order: 3, 9, 6. Which is the root?
3. In which order of input do the numbers 1 to 7 make a perfectly balanced tree?

*Answers: 1. It becomes the left child of 60. 2. 6. 3. For example 4, 2, 6, 1, 3, 5, 7: always the middle first.*
