## Be as stupid as a computer

The most important ability with trace tables: **switch off your thinking.** Don’t do what the program probably *means*. Do what is written there, line by line, with a ruler underneath.

## How to set out the table

```text
01  a = 3
02  b = 0
03  while a > 0
04      b = b + a * 2
05      a = a - 1
06  endwhile
07  print(b)
```

| Line | a | b | Output |
| 01 | 3 | | |
| 02 | | 0 | |
| 04 | | 6 | |
| 05 | 2 | | |
| 04 | | 10 | |
| 05 | 1 | | |
| 04 | | 12 | |
| 05 | 0 | | |
| 07 | | | 12 |

- One column for each variable, one for the output.
- Write a value only when it **changes**.
- One change, one row. Never put two things in a row, or you muddle the order.

::: Check line 04 the second time
6 + 2 × 2 = 10
= Right. The new *a* (2) counts, not the old one
:::

::: What is the program for?
? Try it with a = 4.
0 + 8 + 6 + 4 + 2 = 20
4 × 5 = 20
= It gives a × (a + 1): twice the sum of 1 to a
:::

## Loops with *for*: the last time counts too

```text
t = 100
for k = 2 to 5
    t = t - k * k
next k
print(t)
```

::: Fill in
k = 2: 100 − 4 = 96
k = 3: 96 − 9 = 87
k = 4: 87 − 16 = 71
k = 5: 71 − 25 = 46
= 46. If you got 71, you stopped before the 5, as Python would do
:::

## With an array: another column

`v = [8, 3, 9, 5]`

```text
m = v[0]
for i = 1 to 3
    if v[i] < m then
        m = v[i]
    endif
next i
print(m)
```

| i | v[i] | v[i] < m? | m |
| | | | 8 |
| 1 | 3 | yes | 3 |
| 2 | 9 | no | |
| 3 | 5 | no | |

::: What does it do?
= It finds the smallest. A column for the *condition* costs little and prevents slips
:::

## Detective work: where does the mistake sit?

> *This should print the average of 4, 6 and 11.*

```text
01  total = 0
02  nums = [4, 6, 11]
03  for i = 0 to 2
04      total = nums[i]
05  next i
06  print(total / 3)
```

::: Trace, then mend
total: 0, 4, 6, 11. Output 11 ÷ 3, about 3.67. It should be 7.
= Line 04: `total = total + nums[i]`
:::

::: And this one?
? The while loop is to run until the user enters "stop", but it never does so even once.
`word = "stop"` / `while word != "stop"`
= *word* already has the end value at the start. Set it to "" first
:::

::: Refine it
? Line 06 assumes three numbers. How does it work for any number?
= `nums.length` in place of 3, and `for i = 0 to nums.length − 1`
:::

## Reading other people’s pseudocode

```text
n = int(input())
d = 2
while n > 1
    if n MOD d == 0 then
        print(d)
        n = n DIV d
    else
        d = d + 1
    endif
endwhile
```

::: Trace with 90
d 2: print 2, n 45; 45 MOD 2 is 1 → d 3; print 3, n 15; print 3, n 5; → d 4; → d 5; print 5, n 1
= 2, 3, 3, 5: the **prime factors**. 2 × 3 × 3 × 5 = 90
:::

::: Why does d not go up after a hit?
= Because the same prime can be in there several times, like the 3 here
:::

The same thing in Python, to check:

```py
n = 90
d = 2
found = []
while n > 1:
    if n % d == 0:
        found.append(d)
        n = n // d
    else:
        d = d + 1
print(found)
---
[2, 3, 3, 5]
```

## Exam tips from people who mark

1. **Carry errors are forgiven.** If you miscalculate once but go on correctly, only one mark is lost. So: write everything down!
2. The number of rows given is a hint. Two left over at the end? Look whether you have left out a turn.
3. Copy the output *exactly*: `Total: 46` isn’t the same as `46`.
4. Text belongs in quotation marks in the variable’s column, but not in the output.
