## Do as the hands do

“Take three eggs. Take the sugar. *Beat them together.*” In the kitchen you first have the things and then hear what to do with them. In arithmetic we write it differently: 3 **+** 4, with the order in the middle. And this one habit forces us to have brackets and rules about what comes first.

**Reverse Polish notation** puts the operator *after* its two numbers, as in the kitchen: `3 4 +`.

It was thought of by people who built computers, and it goes back to the Polish logician Jan Łukasiewicz, who had put the operator *in front*. He spent his last years in Dublin, as a professor at the Royal Irish Academy, and died there in 1956.

(For the Leaving Certificate you do not need it. If you enjoy stacks, you will enjoy this.)

## Work it out with a stack

Rule: a **number** goes on the stack. An **operator** takes the top two off, calculates, and puts the result back.

::: 8 3 2 × − 5 +
? What does the stack look like after each sign?
8 → 8
3 → 8 3
2 → 8 3 2
× → 8 6
− → 2
5 → 2 5
+ → 7
= 7. In the usual form: 8 − 3 × 2 + 5
:::

With + and × the order of the two does not matter. With − and ÷ it does: **what came off second stands on the left**. For `9 4 −` the 4 comes off first and then the 9, and it is 9 − 4 = 5 and not −5.

At the end exactly **one** number must be left. If there are two, an operator is missing. If the stack is empty when you need two, there is one too many. So a stack also finds errors.

## From the usual form to RPN

For short ones, do it by hand like this. Put a bracket round *every* operation. Then move each operator to just behind its closing bracket, and rub out all the brackets.

::: (6 + 2) × 5 − 4
? Convert
all brackets: (((6 + 2) × 5) − 4)
move them: (((6 2) + 5) × 4) −
rub out: 6 2 + 5 × 4 −
check: 8, then 40, then 36. And (6 + 2) × 5 − 4 is 36.
= 6 2 + 5 × 4 −
:::

Notice that **the numbers stay in the same order**. Only the operators move. If your numbers have changed places, look again.

For a computer there is a method by Dijkstra, called the *shunting yard* because it works like wagons on sidings. Numbers go straight through. Operators wait on a stack until one comes that is of equal or lower rank.

## The same thing as a tree

Draw 8 − 3 × 2 as a tree. At the top stands what is calculated *last*.

!tree −(8,×(3,2))

If you walk round it and note a node

- **before** its children: − 8 × 3 2 (Polish notation, as Łukasiewicz wrote it)
- **between** them: 8 − 3 × 2 (our usual form, only that brackets may get lost)
- **after** them: 8 3 2 × − (reverse Polish)

Now the names *pre-order*, *in-order* and *post-order* make sense. Compilers build just such a tree from your line of code and then read it off in post-order.

## A calculator as a short program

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
      stack.append(float(t))
  return stack.pop()

print(rpn("8 3 2 * - 5 +"))
print(rpn("6 2 + 5 * 4 -"))
print(rpn("1 2 3 4 5 + + + +"))
---
7.0
36.0
15.0
```

The order of the two *pop* lines is the point where it is most easily spoilt. Swap them and see which tests still pass. The third one does, since plus does not care. A good test needs a minus.

## Why would anyone use it?

- **No brackets, no rules of order.** The calculator only ever looks at the next sign.
- **A small, simple program.** For decades there were pocket calculators that worked like this. Engineers loved them, and nobody dared to borrow one.
- **It is hidden everywhere.** The bytecode that Python makes from your program is stack work of this kind. Printers that understand PostScript calculate in RPN too.

## Two riddles

1. `4 2 3` are the numbers, in this order. Where do you put one + and one × to get 14? To get 20? (4 2 3 + × is 20, 4 2 × 3 + is 11, 4 2 + 3 × is 18, 4 2 3 × + is 10. So 14 cannot be done.)
2. What does `5 +` tell you? (That a number is missing. The stack runs empty.)

## Check yourself

1. Work out 7 2 − 3 ×.
2. Convert 4 × (9 − 6).
3. Which usual expression belongs to 12 4 ÷ 5 +?

*Answers: 1. 15. 2. 4 9 6 − ×. 3. 12 ÷ 4 + 5, that is 8.*
