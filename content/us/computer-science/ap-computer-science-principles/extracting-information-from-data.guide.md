## Data is not yet information

"37, 38, 41, 40." These are data. "The fever has been rising for three days": that is information. **Information is the collection of facts and patterns that you draw from data.** To get there, you go through these steps:

!flow Collect ; Clean ; Filter ; Look for patterns | Often around the circle several times.

## Cleaning: make it uniform, do not change it

A survey asked for the state. People typed: *TX, tx, Texas, Texs, " TX"*. For a computer these are five different states. **Cleaning** makes one of them, *without* changing what is meant.

::: Clean or forged?
? (a) "Feb 3" and "2/3" are both turned into 2026-02-03. (b) An unexpected high value is deleted because it spoils the graph. (c) A missing age is replaced by 0.
= (a) cleaning. (b) forgery, unless you can prove a measuring error. (c) dangerous: the 0 pulls down the average. Better "unknown."
:::

## Filtering a table by hand

| Name | Animal | Age | Color |
| Leo | dog | 7 | black |
| Luna | cat | 5 | white |
| Daisy | rabbit | 3 | brown |
| Ollie | cat | 9 | brown |
| Tom | cat | 4 | black |
| Max | cat | 2 | black |

::: Two conditions
? How many rows remain with *cat* AND *Age ≥ 4*? How many with *cat* OR *black*?
AND: Luna 5, Ollie 9, Tom 4 ✓, Max 2 ✗ → 3
OR: Leo (black), Luna, Ollie, Tom, Max → 5
= 3 and 5. With AND it gets fewer, with OR more. If your OR result is smaller, count again.
:::

::: In which order?
? A table has 10,000 pets. You want the *average age of the black cats*. Which steps, in which order?
= 1. Filter: cat. 2. Filter: black. 3. Average of the column Age. (1 and 2 can be swapped, 3 cannot!)
:::

## With code

```csp
ages ← [7, 5, 3, 9, 4, 2]
sum ← 0
n ← 0
FOR EACH a IN ages {
  IF (a ≥ 4) {
    sum ← sum + a
    n ← n + 1
  }
}
DISPLAY(sum / n)
---
6.25
```

*Danger:* if nobody is 4 or older, n is 0, and you divide by zero.

## Metadata

| The data | Metadata about it |
| photo | date, place, camera, size |
| phone call (what was said) | who, with whom, how long |
| song | artist, year, genre |

If you change the metadata, the data itself does not change. A photo with a wrong date is still the same photo. Metadata helps to *find, sort, and organize*.

::: What can you answer with metadata alone?
? You have for each email: sender, receiver, date, size. Not the text. (a) Who writes to Ana the most? (b) Is Ana happy with her job? (c) At what time of day is most mail sent?
= (a) and (c), but not (b). Such questions are nearly certain in the exam: go through each question and look for the column you would need. No column, no answer.
:::

## Correlation is not cause

Cities with more libraries have more traffic accidents. Do books make people drive badly? No: both depend on the *number of inhabitants*. A third quantity stands behind them.

::: Three explanations
? Students who sleep more have better grades. What could be the reason?
= (1) Sleep helps learning. (2) The other way around: with good grades one has less stress and sleeps better. (3) Something else: a quiet home helps both. The data alone cannot decide. For that you need further research, for example an experiment.
:::

## Where bias comes from

- **Who was asked?** An online survey about internet access hardly reaches those without it.
- **Who answered?** Mostly those who are very angry or very happy.
- **What was not recorded?**

**More data does not remove the bias.** A million answers from the wrong group are still from the wrong group.

## Large data sets

- **Parallel systems** may be needed: one computer would take too long.
- **Scalability** is important: can the system deal with ten times as much?
- **Combining sources** shows what no single one shows: weather data + bicycle rentals. But it also makes it easier to identify people.

::: Combine
? Table A: student number, bus line. Table B: student number, late arrivals. What can be found out only with both of them?
= Whether students on a certain bus line are late more often. The common column (student number) connects them.
:::

## Choose the right picture

| You want to show … | Take |
| change over time | line graph |
| comparison of groups | bar graph |
| relation of two quantities | scatter plot |
| spread of values | histogram |

**Do it yourself:** ask 15 people how long they slept and how they feel from 1 to 5. Clean, filter, make a scatter plot. Write one sentence that your data supports, and one that somebody could *wrongly* conclude from it.
