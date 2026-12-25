## Who rang about the whale?

A summer of phone calls: people along the coast ring in when they see whales. Everything goes into one table, called **Sightings**.

| id | day | place | species | number |
| 1 | 3 | Kaikōura | sperm whale | 2 |
| 2 | 3 | Akaroa | hector | 6 |
| 3 | 5 | Kaikōura | orca | 4 |
| 4 | 8 | Tauranga | orca | 7 |
| 5 | 9 | Kaikōura | sperm whale | 1 |

Questions to a table are asked in **SQL**. It almost reads like English.

```sql
SELECT day, number
FROM Sightings
WHERE species = 'orca'
```

- **SELECT**: which columns do I want to see?
- **FROM**: in which table?
- **WHERE**: which rows may stay?

::: What comes back?
? Do it by hand.
= Two rows: 5, 4 and 8, 7. Only two columns, because only two were asked for
:::

A good order for your finger is WHERE first (cross out rows), then SELECT (cover up columns).

## AND, OR, and one bracket

::: Three queries
? `WHERE place = 'Kaikōura' AND number > 1`
= Rows 1 and 3
? `WHERE place = 'Kaikōura' OR number > 5`
= Rows 1, 2, 3, 4 and 5: all of them
? Orca or sperm whales, but only in groups of more than 5. What do you write?
= `WHERE (species = 'orca' OR species = 'sperm whale') AND number > 5`: only row 4. Without the bracket, AND goes first and belongs only to the sperm whales. Then every orca gets through, and row 3 with its 4 animals slips in
:::

Text stands in single quotes, numbers without. `number > '3'` compares like a dictionary in some systems, and then 12 comes before 3.

## Sort, count, add

```sql
SELECT place, number FROM Sightings ORDER BY number DESC
SELECT COUNT(*) FROM Sightings WHERE place = 'Kaikōura'
SELECT SUM(number) FROM Sightings WHERE species = 'orca'
```

::: COUNT or SUM?
? The second line and the third line: which numbers come out?
= 3 and 4 + 7 = 11. COUNT counts **calls**, SUM adds **whales**. "How many orca were seen?" and "How often were orca seen?" are different questions
? Are there really 11 orca?
= Nobody knows. The same family may have swum from Kaikōura to Tauranga. A query answers what is in the table and not what is in the sea
:::

## Why every row has a number

On day 3 there might be two calls about sperm whales at Kaikōura, both with 2 animals. Then two rows look the same. The **primary key**, here *id*, is never given twice.

::: A good key?
? *Name. Date of birth. Phone number. National Student Number.*
= Names are shared and change. Birthdays are shared. Families share phones and swap them. The student number is made for the job: one each, for life
:::

## Two tables instead of one

If the callers' names and phone numbers stood in every row, a new phone number would have to be changed in twenty places. So people go into a table of their own, and *Sightings* keeps only the **id** of the caller.

| People.id | name | phone |
| 14 | M. Tamihana | 021 … |

That column in *Sightings* is called a **foreign key**. It points to a row somewhere else.

## Table or spreadsheet?

::: What would you take?
? The budget for a trip. 40 000 sightings, entered by thirty people at once.
= A spreadsheet: you try out numbers. A database: it checks what is entered, stays quick and lets many people in at the same time
:::

## At home

Think about a list at your place: seedlings, eggs, model cars. Write down three questions that you would like to ask it. Only then decide on the columns. People who start with the columns always find out later that one is missing.

## Try it yourself

1. Write a query: place and day of all sightings after day 4.
2. Find a question that this table **cannot** answer. Which column would you add?
3. What does `WHERE species = 'Orca'` give? (In many systems nothing at all. Capitals can matter.)
