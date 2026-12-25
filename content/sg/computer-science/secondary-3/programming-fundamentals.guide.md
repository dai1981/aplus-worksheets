## Read these four lines aloud

```py
price = 6.50
price = price * 1.09
print(price)
print(round(price, 2))
---
7.085000000000001
7.09
```

In mathematics `price = price * 1.09` would be nonsense. In Python the sign `=` is not "equals". Read it as **"becomes"**: *price becomes the old price times 1.09.* The right side is worked out first, then the result is put into the name on the left.

(And where does the last 1 in 7.085000000000001 come from? Computers store decimals in binary, and most of them do not fit exactly. For money, round when you print.)

For comparing, Python needs its own sign, `==`. One sign stores, two signs ask.

## // and % are a team

Sharing 17 sweets among 5 children: each gets 3 and 2 are left. `17 // 5` is 3, `17 % 5` is 2. The single slash gives 3.4 and always a float, even when it divides evenly: `10 / 5` is 2.0.

::: How long is the ride?
? A trip takes 137 minutes. Show hours and minutes.
137 // 60 = 2
137 % 60 = 17
check: 2 × 60 + 17 = 137
= 2 h 17 min
:::

You will use `%` for three jobs again and again:

- *is it even?* `n % 2 == 0`
- *does it divide?* `n % 7 == 0`
- *the last digit:* `n % 10`

## Selection: only one door opens

```py
psi = 120
if psi > 300:
  print("hazardous")
elif psi > 200:
  print("very unhealthy")
elif psi > 100:
  print("unhealthy")
else:
  print("fine to go out")
---
unhealthy
```

Python tries the doors from top to bottom and goes through the **first** one that fits. All others are skipped, even if they would fit as well. That is why the order matters. With `psi > 100` at the top, 250 would already stop there.

Three separate `if` lines are different: then every question is asked, and several answers may appear.

## Two loops, two questions

*Do I know how many times?* Then use `for`.

*Am I waiting for something?* Then use `while`.

```py
# input: 9
# input: 12
# input: 4
n = int(input("A number from 1 to 5: "))
while n < 1 or n > 5:
  n = int(input("Try again: "))
print("Thank you,", n)
---
Thank you, 4
```

Two questions decide whether a while loop works: Is there a line inside that can change the condition? Will it become false some day? If not, the program runs for ever, and you have to stop it by hand.

::: Which values?
? for i in range(0, 8, 2): print(i * 3)
start 0, stop before 8, step 2
i is 0, 2, 4, 6
3 × 6 = 18
= The last number printed is 18.
:::

## input() always gives text

`input()` hands you a string, even if somebody types 15. Then `"15" + 1` is an error and `"15" * 2` is "1515". Put `int()` or `float()` around it: `age = int(input("Age: "))`. Count the closing brackets, because there must be two.

## Comments and names

A line that starts with `#` is for people. Good names save half of the comments: `total_fare` explains itself, `x2` does not. Names may not begin with a digit or contain spaces, and capital letters count: `Total` and `total` are two variables.

If a value should never change, such as the GST rate, write it in capitals at the top: `GST = 0.09`. When the rate changes, you change one line instead of ten.

## Before you press Run

- Is there a colon at the end of every `if`, `elif`, `else`, `for`, `while` and `def`?
- Does the block below it start four spaces further in?
- Did you write `==` in the conditions?

## A small project

Write a program for the fare gate: read the balance of a card, take off $1.40 and show the rest. If the balance is below $3, show "Please top up" as well. Test it with 10, 3 and 2.99.
