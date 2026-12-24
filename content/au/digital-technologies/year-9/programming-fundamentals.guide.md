## Fuel for the Nullarbor

Between Ceduna and Norseman there are about 1,200 km of nearly nothing. How often must you fill up? The whole topic fits into this one trip.

```py
RANGE = 450                      # constant
distance = 1200                  # variable
stops = 0
while distance > RANGE:          # iteration
    distance = distance - RANGE
    stops = stops + 1
if stops >= 2:                   # selection
    print("Take a break as well")
print(stops, "stops,", distance, "km left")
---
Take a break as well
2 stops, 300 km left
```

Find in it: a constant, a variable that counts, sequence, selection, iteration.

::: What changes when *RANGE = 600*?
1200 is more than 600: 600 left. 600 isn't more than 600: stop
= 1 stop, 600 km left, and no break. With **>=** there'd be 2 stops and 0 km left
:::

## Three divisions

| | 1200 and 450 | asks |
| / | 2.666... | exactly how much? |
| // | 2 | how often does it fit in? |
| % | 300 | what's left over? |

::: Turn 500 minutes into hours and minutes
= *500 // 60* gives 8, *500 % 60* gives 20: 8 h 20 min
:::

::: What's *%* good for apart from that?
? a) Is n even? b) Every tenth customer wins. c) After Sunday comes Monday.
= a) *n % 2 == 0* b) *n % 10 == 0* c) *(day + 1) % 7*
:::

## What's worked out first?

Brackets, `**`, then `* / // %`, then `+ −`, then comparisons, then **not**, **and**, **or**.

```py
print(2 + 3 * 2 ** 2)
print(10 - 4 >= 6 and not 3 == 4)
print(7 // 2 * 2 + 7 % 2)
---
14
True
7
```

::: Why does the last line always give the number itself?
= How many times it fits, times 2, plus the rest. It's the check for a division with a remainder
:::

## = isn't ==

*x = 5*: **put** 5 in. *x == 5*: **is** it 5? The first one's an order, the second one a question.

## Which branch?

```py
def fine(over):
    if over > 30:
        return "licence gone"
    elif over > 20:
        return "big fine"
    elif over > 10:
        return "fine"
    else:
        return "warning"

print(fine(25), "|", fine(10), "|", fine(31))
---
big fine | warning | licence gone
```

Only the **first** true one is carried out. If you'd begun with *over > 10*, nobody'd ever lose the licence.

## for or while?

::: Decide
? a) Print the seven days. b) Ask for the PIN until it's right. c) Go through a list. d) Throw the dice until there's a 6.
= a) for b) while c) for d) while: you don't know beforehand how often
:::

::: Why does this never stop?
```text
n = 10
while n != 0:
    n = n - 3
```
10, 7, 4, 1, −2, ...
= It jumps over the 0. *while n > 0* would be safe
:::

::: How many times?
? a) *range(5)* b) *range(2, 9)* c) *range(10, 0, −2)*
= a) 5 b) 7 c) 5: that's 10, 8, 6, 4, 2
:::

## Your trip

Program a longer trip: the user enters the distance, the range and the price per litre. It uses 9 litres for 100 km. The output: number of stops, litres, costs to two decimals, driving time at 100 km/h with a 15-minute break every 2 hours. Test first with numbers you can work out in your head.
