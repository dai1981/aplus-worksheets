## Twenty islands and a boat

In Clew Bay lie well over a hundred small islands. Suppose somebody wants to visit 20 of them by boat and come home by the shortest way. A pencil and a map will give a nice route in five minutes. To be **sure** that there is no shorter one, a computer would have to compare more than a million million million possible round trips. Not every problem that is easy to say is easy to solve.

So before you program, ask three questions.

!flow Can a computer do it at all? ; Can it be done in a sensible time? ; Which method suits it?

## Can it be done at all?

Some things have no algorithm. Alan Turing showed in 1936 that no program can decide for *every* other program whether it will ever stop. Others are possible but **intractable**: the exact solution takes longer than anybody can wait. The islands belong here.

And some questions are simply not for computers. *Is this painting beautiful? Is this punishment fair?* A program can give an answer. It has only learnt it from people, with their mistakes.

## A toolbox

**Divide and conquer.** Cut the problem into halves until it is trivial. Binary search and quicksort do this.

**Backtracking.** Try a way. In a dead end go back to the last fork and take the next. Sudokus and mazes are solved like this.

**Heuristics.** A rule of thumb that is quick and mostly good. For the islands: *always go to the nearest one you have not visited*. You usually get a route that is perhaps a quarter too long, in a fraction of a second. But nobody promises it. The Leaving Certificate names heuristics expressly: know the word, an example, and the price.

**Data mining.** Search huge amounts of data for patterns nobody has asked for. A supermarket finds that people who buy candles also buy matches (no surprise), or that on Thursdays before a storm much more bread is sold.

**Performance modelling.** Do not build it, calculate it first. How many tills does a shop need on the 23rd of December?

**Pipelining.** The output of one step is the input of the next, and all of them work at once.

**Visualisation.** Turn numbers into a picture, so that the eye can do what the head cannot.

::: Which tool?
? Choose one for each.
Find the way out of a cave system: backtracking.
Find where a fault lies on a 12 km cable: divide and conquer. Test in the middle, then in the middle of the faulty half.
A satnav that must answer in one second: a heuristic.
A flood map for the Shannon: modelling, and visualisation to show it.
= Often two are used together.
:::

## Backtracking in a few lines

Can you pay an amount exactly with these stamps, each used at most once?

```py
def pay(amount, stamps, used):
  if amount == 0:
    return used
  if amount < 0 or stamps == []:
    return None
  first = stamps[0]
  rest = stamps[1:]
  answer = pay(amount - first, rest, used + [first])
  if answer is None:
    answer = pay(amount, rest, used)
  return answer

print(pay(14, [9, 7, 4, 5, 2], []))
print(pay(18, [9, 7, 4, 5, 2], []))
print(pay(3, [9, 7, 4], []))
---
[9, 5]
[9, 7, 2]
None
```

It takes the first stamp and tries. If that leads to a dead end, it takes the step *back* and tries without it. That is all there is to backtracking.

## Thinking ahead, thinking at the same time

**Caching.** Keep what you will probably need again. The browser stores the logo of a page. That is quick, until the logo changes and you still see the old one.

**Concurrency.** What can go on at the same time? In a kitchen the potatoes boil while the meat is in the oven. But you cannot mash them before they are cooked. Look for the steps that *depend* on each other: they set the minimum time. The rest can be shared out.

**Conditions beforehand.** What must be true before a step begins? A binary search needs a sorted list. If you write that down, you save the next person a day of searching for an error.

## A small model to try

Put twenty dots on paper as islands. Draw a route by the rule *nearest next*. Measure it with a ruler. Then try to beat it by eye. Most people succeed, often at the end, where the rule has left a few islands lying about and has to go all the way back for them. That is the typical weakness of a greedy rule: it never thinks of tomorrow.

## Check yourself

1. What is the difference between *impossible* and *intractable*?
2. A burglar’s bag holds 10 kg. He takes the most valuable thing first, then the next that fits. What kind of method is it, and is it always best?
3. In a recipe, which steps can be done at the same time?

*Answers: 1. For an impossible problem there is no algorithm, for an intractable one there is, but it takes far too long. 2. A heuristic. No: one heavy gold cup may keep out three things that together are worth more. 3. Those that do not need each other’s result.*
