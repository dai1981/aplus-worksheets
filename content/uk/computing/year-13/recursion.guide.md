## A queue in the dark

You are standing in a queue in a dark cinema, and want to know your place. You tap the person in front: *"What number are you?"* She doesn’t know either, and asks the one in front of her. Finally the first one says: *"I’m number 1!"* Then the answer comes back: 2, 3, 4 … and you add 1.

- **Base case**: the first one knows it without asking.
- **Recursive case**: ask somebody who is *nearer to the front*, and add 1.
- **Unwinding**: the answers travel back.

```py
def place(people_in_front):
    if people_in_front == 0:
        return 1
    return 1 + place(people_in_front - 1)

print(place(5))
---
6
```

::: What if the first person is missing?
= Everybody asks for ever, and nobody answers. The stack fills up: **stack overflow** (Python: *RecursionError*)
:::

## The call stack, watched while it works

`power(2, 3)`: 2 to the power of 3

```text
function power(b, n)
    if n == 0 then
        return 1
    endif
    return b * power(b, n - 1)
endfunction
```

| Step | Stack (top on the right) | |
| 1 | power(2, 3) | waits for … |
| 2 | power(2, 3), power(2, 2) | waits |
| 3 | …, power(2, 1) | waits |
| 4 | …, power(2, 0) | returns 1 |
| 5 | power(2, 3), power(2, 2), power(2, 1) | 2 × 1 = 2 |
| 6 | power(2, 3), power(2, 2) | 2 × 2 = 4 |
| 7 | power(2, 3) | 2 × 4 = 8 |

::: What is stored in each *stack frame*?
= The parameters, the local variables, and the **return address**: where to go on afterwards. That is why each n on this list can have a different value
:::

## Before or after? One line, and all is different

```py
def a(n):
    if n > 0:
        print(n, end=" ")
        a(n - 1)

def b(n):
    if n > 0:
        b(n - 1)
        print(n, end=" ")

a(4)
print()
b(4)
---
4 3 2 1
1 2 3 4
```

::: Why?
= *a* prints on the way **down**, *b* on the way **back up**. The last one called is the first to finish: LIFO
:::

## Three questions for writing one

1. *When is it so easy that I know the answer at once?* → base case
2. *How do I make the problem a little smaller?* → recursive call
3. *How do I make my answer out of the smaller one?* → combine

::: Digit sum: 5,274 → 18
1 One digit: the number itself. 2 n DIV 10. 3 Add n MOD 10.
```text
function digits(n)
    if n < 10 then
        return n
    endif
    return n MOD 10 + digits(n DIV 10)
endfunction
```
4 + (7 + (2 + 5)) = 18
= 18
:::

::: Turn a word round
1 "" stays "". 2 Without the first letter. 3 Hang the first one on at the back.
= `return reverse(word[1:]) + word[0]`
:::

::: Euclid
? `gcd(a, b)`: if b == 0 then a, otherwise gcd(b, a MOD b). gcd(84, 36)?
gcd(84, 36) → gcd(36, 12) → gcd(12, 0)
= 12
:::

## When it goes off the rails: Fibonacci

```py
calls = 0
def fib(n):
    global calls
    calls += 1
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

for n in [5, 10, 20]:
    calls = 0
    print(n, fib(n), calls)
---
5 5 15
10 55 177
20 6765 21891
```

!tree f4(f3(f2,f1),f2(f1,f0)) | f2 is worked out twice already here, and with larger n thousands of times

::: What helps?
= Remember results that are known (**memoisation**), or use a loop with two variables: 20 steps instead of 21,891
:::

## Recursion or iteration?

| | Recursion | Iteration |
| reads | short, close to the definition | longer |
| memory | a frame for each call | constant |
| speed | overhead for each call | a little faster |
| suits | trees, divide and conquer, fractals, nested folders | simple repeating |

::: Rewrite as a loop
? *place(n)* above
= `p = 1`, `for i in range(n): p = p + 1`. Each recursion can be turned into a loop, if need be with a stack of your own
:::

::: Towers of Hanoi in three sentences
? Move n discs from A to C.
= Move n − 1 to B. Move the largest to C. Move the n − 1 from B to C. For the number of moves: M(n) = 2 × M(n − 1) + 1, so 1, 3, 7, 15 … = 2ⁿ − 1
:::

::: Trace for 5 marks
```text
function mystery(s)
    if s.length <= 1 then
        return True
    endif
    if s.left(1) != s.right(1) then
        return False
    endif
    return mystery(s.substring(1, s.length - 2))
endfunction
```
? mystery("LEVEL"), mystery("ROVER")
"LEVEL": L = L → "EVE": E = E → "V" → True
"ROVER": R = R → "OVE": O and E differ → False
= True, False. It checks for a palindrome
:::
