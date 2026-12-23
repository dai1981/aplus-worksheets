## Pointers instead of moving house

On paper you simply cross things out in a queue. A computer could shift all the items up by one. With 10,000 that would be madness. So the items stay where they are, and only a **pointer** moves.

## Stack

!draw 440 190 ; r 150 20 120 34 W+K 0 ; r 150 54 120 34 W+K 0 ; r 150 88 120 34 Y+K 0 ; r 150 122 120 34 L+K 0 ; r 150 156 120 30 L+K 0 ; t 210 111 "pear" 16 ; t 210 145 "fig" 16 ; t 210 177 "plum" 16 ; t 130 177 "0" 14 ; t 130 145 "1" 14 ; t 130 111 "2" 14 ; t 130 77 "3" 14 ; t 130 43 "4" 14 ; > 350,105 276,105 R ; t 390 110 "top = 2" 14 | The array has five places. Free ones may contain old rubbish: nobody looks at it.

```text
procedure push(item)                 function pop()
    if top == maxSize - 1 then           if top == -1 then
        print("Overflow")                    print("Underflow")
    else                                 else
        top = top + 1                        item = stack[top]
        stack[top] = item                    top = top - 1
    endif                                    return item
endprocedure                             endif
                                     endfunction
```

::: The order is what counts
? Why first *top + 1* and then store, but when taking out first read and then *top − 1*?
= *top* points at the topmost *full* place. When putting in, we need the next one; when taking out, precisely this one
:::

::: Where are there stacks?
= Undo in a word processor; the Back button; return addresses of subprograms (call stack); interrupts; checking brackets
:::

### Check brackets

```py
def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if len(stack) == 0 or stack.pop() != pairs[ch]:
                return False
    return len(stack) == 0

print(balanced("(a[1] + b)"), balanced("(a[1) + b]"), balanced("((a)"))
---
True False False
```

::: Why does counting not suffice?
? "(a[1) + b]" has two of each open and shut.
= They overlap. A stack knows which one was opened *last*, and that must be shut first
:::

## Queue

**front** points to the first one, **rear** to the last one. enqueue: rear + 1. dequeue: front + 1.

::: What happens to a simple queue in an array after a while?
? Size 5. Five in, three out.
= rear is at the end: "full", although three places in front are free
:::

### Circular queue: bite your own tail

rear = (rear + 1) MOD maxSize

!draw 440 210 ; f L+K "M220 105 L220 15 A90 90 0 0 1 305.6 77.2 Z" ; f W+K "M220 105 L305.6 77.2 A90 90 0 0 1 272.9 177.8 Z" ; f W+K "M220 105 L272.9 177.8 A90 90 0 0 1 167.1 177.8 Z" ; f L+K "M220 105 L167.1 177.8 A90 90 0 0 1 134.4 77.2 Z" ; f L+K "M220 105 L134.4 77.2 A90 90 0 0 1 220 15 Z" ; t 256 62 "F" 18 ; t 170 122 "D" 18 ; t 182 62 "E" 18 ; t 276 20 "0" 14 ; t 322 140 "1" 14 ; t 220 208 "2" 14 ; t 118 146 "3" 14 ; t 160 20 "4" 14 ; t 60 140 "front = 3" 14 R ; t 350 40 "rear = 0" 14 B | D, E, F: F has slipped round to place 0

::: Go on from there
? enqueue(G), enqueue(H), dequeue(), enqueue(J)
rear 1: G; rear 2: H (now full); dequeue gives D, front 4; rear 3: J
= front = 4, rear = 3. In order: E, F, G, H, J
:::

::: Full or empty?
? If front = (rear + 1) MOD maxSize, it may be either!
= So keep a *counter* of the items, or always leave one place free
:::

## Record, list, tuple, array

| | Types mixed? | Can be changed? | Size |
| array | no | yes | fixed |
| list | yes | yes | grows |
| tuple | yes | **no** | fixed |
| record | yes, with names | yes | fixed |

::: Which would you take?
? a) coordinates of a lighthouse b) temperature at 24 hours c) shopping list d) a pupil with name, form, date of birth
= a) tuple b) array c) list d) record
:::

## Linked list: a paper chase

Each item knows only where to find the next.

| Address | Data | Next |
| 0 | Leeds | 3 |
| 1 | Bath | 4 |
| 2 | York | null |
| 3 | Truro | 2 |
| 4 | Derby | 0 |

start = 1

::: Read it out
1 Bath → 4 Derby → 0 Leeds → 3 Truro → 2 York
= in alphabetical order, though they are all over the place in memory
:::

::: Insert "Hull" at address 5
? Which pointers change?
= Hull gets next = 0 (Leeds); Derby gets next = 5. Two pointers, nobody moves. First Hull’s, then Derby’s: the other way round you would have lost the way to Leeds
:::

::: The disadvantage
? You want the 500th item.
= You have to go through all 499 before it. With an array: straight there
:::

## Trees and graphs in a nutshell

- **Tree**: one root, no circles, exactly one way to each node.
- **Graph**: nodes and edges, as you like. Edges can be *directed* or *weighted*.

::: Tree or graph?
? a) folders on a disk b) roads between towns c) a family’s descendants d) who follows whom
= tree: a, c. graph: b, d (d is directed)
:::

**Adjacency matrix**: quick to look up, but wastes room if there are few edges. **Adjacency list**: saves room, but you have to search.
