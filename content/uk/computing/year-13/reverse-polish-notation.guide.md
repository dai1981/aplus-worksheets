## Cook the way it is written

*"Take two eggs, take flour, mix."* First the ingredients, then what is done with them. That is postfix. Our ordinary notation says: *"Two eggs mix flour"*, and we have to know rules (brackets, × before +) so as not to do it in the wrong order.

The idea came from a Polish logician, **Jan Łukasiewicz**, who in the 1920s put the operator *in front*. *Reverse* Polish puts it at the back.

## Infix → postfix by hand: put in all the brackets

::: 3 + 4 × (6 − 1)
All brackets: (3 + (4 × (6 − 1)))
Pull each operator out to the right, behind its own bracket: (3 (4 (6 1 −) ×) +)
Take away the brackets
= 3 4 6 1 − × +
:::

**Check:** the numbers are in the *same order* as before. Only the operators have moved.

::: Try these
? a) 8 − 3 − 2 b) (5 + 2) × (9 − 6) c) 12 ÷ (4 − 1) + 7
= a) 8 3 − 2 − b) 5 2 + 9 6 − × c) 12 4 1 − ÷ 7 +
:::

::: A trap in a)
? Why not 8 3 2 − −?
8 − (3 − 2) = 7
= That would be 8 − (3 − 2). Minus goes from left to right: (8 − 3) − 2, that is 3
:::

## Working it out with a stack

::: 5 2 + 9 6 − ×
5 → [5]; 2 → [5, 2]; + → [7]; 9 → [7, 9]; 6 → [7, 9, 6]; − → [7, 3]; × → [21]
= 21
:::

In the exam draw it as a row of little towers:

!draw 440 150 ; r 14 100 44 28 L+K 0 ; r 76 100 44 28 L+K 0 ; r 76 72 44 28 L+K 0 ; r 138 100 44 28 Y+K 0 ; r 200 100 44 28 L+K 0 ; r 200 72 44 28 L+K 0 ; r 262 100 44 28 L+K 0 ; r 262 72 44 28 L+K 0 ; r 262 44 44 28 L+K 0 ; r 324 100 44 28 L+K 0 ; r 324 72 44 28 Y+K 0 ; r 386 100 44 28 Y+K 0 ; t 36 120 "5" 16 ; t 98 120 "5" 16 ; t 98 92 "2" 16 ; t 160 120 "7" 16 ; t 222 120 "7" 16 ; t 222 92 "9" 16 ; t 284 120 "7" 16 ; t 284 92 "9" 16 ; t 284 64 "6" 16 ; t 346 120 "7" 16 ; t 346 92 "3" 16 ; t 408 120 "21" 16 ; t 36 146 "5" 14 R ; t 98 146 "2" 14 R ; t 160 146 "+" 14 R ; t 222 146 "9" 14 R ; t 284 146 "6" 14 R ; t 346 146 "−" 14 R ; t 408 146 "×" 14 R | Underneath in red: what has just been read. Yellow: a result.

**The order when popping!** The first one popped is the **right-hand** operand.

::: 10 4 − and 4 10 −
Pop 4, pop 10: 10 − 4 = 6
Pop 10, pop 4: 4 − 10 = −6
= 6 and −6
:::

```py
def rpn(text):
    stack = []
    for t in text.split():
        if t in "+-*/":
            right = stack.pop()
            left = stack.pop()
            if t == "+":
                stack.append(left + right)
            elif t == "-":
                stack.append(left - right)
            elif t == "*":
                stack.append(left * right)
            else:
                stack.append(left / right)
        else:
            stack.append(int(t))
    return stack.pop()

print(rpn("3 4 6 1 - * +"), rpn("8 3 - 2 -"), rpn("12 4 1 - / 7 +"))
---
23 3 11.0
```

::: How do you notice a wrong expression?
? a) `5 +` b) `5 2 3 +`
= a) When popping there is nothing left: underflow b) At the end there are two on the stack instead of one
:::

## It is a tree, read afterwards

(5 + 2) × (9 − 6)

!tree ×(+(5,2),−(9,6)) | Post-order: left, right, node

::: Three ways round the same tree
= Pre-order: × + 5 2 − 9 6 (Polish). In-order: 5 + 2 × 9 − 6 (infix, with the brackets *missing*!). Post-order: 5 2 + 9 6 − ×
:::

::: Back again: postfix → infix
? 7 2 3 × + 5 −
Stack of text: 7; 2; 3 → (2 × 3) → (7 + (2 × 3)) → ((7 + (2 × 3)) − 5)
7 + 6 − 5 = 8
= 7 + 2 × 3 − 5, that is 8
:::

## How does a compiler turn it round? Dijkstra’s shunting yard

Picture a railway: numbers go straight through. Operators wait on a siding (a stack).

1. Number → out at once.
2. Operator → first let out all on the siding with *higher or equal* rank, then drive in.
3. "(" → onto the siding. ")" → let out all up to "(".
4. At the end: empty the siding.

::: 3 + 4 × 2 − 1
3 out; + in; 4 out; × in (higher than +); 2 out; −: × out, + out, − in; 1 out; − out
= 3 4 2 × + 1 −
:::

## Why go to all this trouble?

::: Three advantages
= No brackets and no rules of precedence needed. Can be worked out in one go from left to right, with a simple stack. Suits virtual machines: Java bytecode works in just this way
:::

::: Hewlett-Packard’s pocket calculators worked like this for decades. How do you type in 15% of 80, plus 6?
80 × 15 = 1,200; 1,200 ÷ 100 = 12; 12 + 6 = 18
= 80 15 × 100 ÷ 6 +, giving 18, without a single =
:::
