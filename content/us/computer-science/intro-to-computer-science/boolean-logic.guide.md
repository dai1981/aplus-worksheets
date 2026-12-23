## Laws for true and false

You can calculate with logic just as with numbers. These rules make long conditions short.

| Law | with AND | with OR |
| identity | A AND 1 → A | A OR 0 → A |
| null | A AND 0 → 0 | A OR 1 → 1 |
| same twice | A AND A → A | A OR A → A |
| opposite | A AND NOT A → 0 | A OR NOT A → 1 |
| twice NOT | NOT NOT A → A | |

::: Simplify
? (A AND B) OR (A AND NOT B)
In both brackets there is A. B is once on and once off, so it does not matter.
A AND (B OR NOT B) → A AND 1
= A. Four gates have become a single wire!
:::

## De Morgan's laws

- NOT (A **AND** B) is the same as (NOT A) **OR** (NOT B)
- NOT (A **OR** B) is the same as (NOT A) **AND** (NOT B)

"Break the bar, change the sign." A proof by table:

| A | B | A AND B | NOT (A AND B) | NOT A | NOT B | NOT A OR NOT B |
| 0 | 0 | 0 | **1** | 1 | 1 | **1** |
| 0 | 1 | 0 | **1** | 1 | 0 | **1** |
| 1 | 0 | 0 | **1** | 0 | 1 | **1** |
| 1 | 1 | 1 | **0** | 0 | 0 | **0** |

The two bold columns are equal in every row. Two expressions are **equivalent** if this is so, and a single different row is enough to disprove it.

## In programs

The opposite of a comparison is a very common source of mistakes:

| Condition | its opposite |
| `x > 5` | `x <= 5` (not `x < 5`!) |
| `x == 5` | `x != 5` |
| `a > 5 and b > 5` | `a <= 5 or b <= 5` |
| `a > 5 or b > 5` | `a <= 5 and b <= 5` |

::: The loop that never ends, or never starts
? "Ask again until the answer is yes or no." A student writes: while answer != "yes" or answer != "no". What happens?
If the answer is "yes", then it is not "no", so the second part is true.
= The condition is *always* true: an endless loop. It must be **and**: go on as long as it is not yes *and* not no.
:::

```py
for ans in ["yes", "no", "maybe"]:
    wrong = ans != "yes" or ans != "no"
    right = ans != "yes" and ans != "no"
    print(ans, wrong, right)
---
yes True False
no True False
maybe True True
```

Clearer still: `while answer not in ("yes", "no")`.

## Python is lazy, and that is good

With *and*, Python stops as soon as the first part is false, since the result is clear by then. This is called **short-circuit evaluation**.

```py
nums = []
if len(nums) > 0 and nums[0] > 5:
    print("big")
else:
    print("fine")
---
fine
```

Turn the two parts around, and the program crashes, for `nums[0]` does not exist. *The guard must stand in front.*

## Read a circuit diagram

Go from the **output back** to the inputs. The last gate is the *main* operation of the expression, the one that is done at the end.

!draw 364 150 ; - 20,34 92,34 G ; - 20,62 92,62 G ; r 92 24 60 48 #eaf4ec+G 10 ; t 122 53 "AND" 14 ; - 152,48 236,48 G ; - 20,112 92,112 G ; r 92 92 60 40 #fbe3b5+O 10 ; t 122 117 "NOT" 14 ; - 152,112 200,112 G ; - 200,112 200,78 G ; - 200,78 236,78 G ; r 236 38 60 50 #cfe8fb+B 10 ; t 266 68 "OR" 14 ; - 296,63 336,63 G ; t 12 39 "A" 14 ; t 12 67 "B" 14 ; t 12 117 "C" 14 ; t 348 68 "Q" 14 | The last gate is OR. At its top arrives A AND B, below it NOT C.

::: Write it down
? What is the expression, and what is Q for A = 0, B = 1, C = 0?
Q = (A AND B) OR (NOT C)
0 OR 1<!--wrong-->
= 1
:::

## From a table to an expression

Sometimes you know what should come out and look for the circuit. Take only the rows with a **1** and write one AND for each.

| A | B | Q |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Row 2: NOT A AND B. Row 3: A AND NOT B. Join them with OR:

Q = (NOT A AND B) OR (A AND NOT B)

This is **XOR**: exactly one of the two. In Python, for truth values, simply `a != b`.

::: A light with two switches
? The lamp in the stairway has a switch at the top and one at the bottom. Whichever you flip, the light changes. Which gate is this?
Both down: off. One flipped: on. Both flipped: off.
= XOR
:::

## How many rows, how many functions?

With n inputs a truth table has 2^n rows. For 4 inputs that is 16. Write the columns quickly like this: the last one changes in every row (0 1 0 1 …), the one before it every 2 rows, then every 4, then every 8.

**One gate for everything:** with *NAND* (AND followed by NOT) alone, you can build all other gates. NOT A is A NAND A. Can you find AND and OR? *(AND: turn NAND around once more. OR: first turn both inputs around, then NAND. Why? De Morgan!)*
