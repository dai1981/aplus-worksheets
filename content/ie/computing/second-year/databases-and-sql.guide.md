## The questions a library gets

*Which books on whales do you have? Who has not brought back a book? How many were borrowed in May?* On paper cards each question means a long afternoon. In a **database** it is one line. The computer is only quick because somebody first put the facts into order.

| id | title | shelf | pages | out |
| 1 | Whales of the West | N4 | 96 | yes |
| 2 | Bread at Home | K1 | 140 | no |
| 3 | The Seal Summer | F2 | 210 | no |
| 4 | Islands by Boat | N4 | 180 | no |

- The whole thing is a **table**. Let us call it `books`.
- A row is a **record**: everything about *one* book.
- A column is a **field**: *one* kind of fact about all books.
- `id` is the **primary key**. No two books share it, even if they had the same title.

Here are 4 records with 5 fields. The heading does not count as a record.

## Ask in SQL

```sql
SELECT title, pages
FROM books
WHERE shelf = 'N4';
```

**SELECT** names the columns you want to see, **FROM** the table, and **WHERE** is a sieve for the rows. The answer is *Whales of the West, 96* and *Islands by Boat, 180*.

How do you find it on paper? In three passes:

1. Read WHERE. Put a tick at each row that fits.
2. Read SELECT. Cover the columns that were not asked for.
3. Count or copy what you can still see.

`SELECT *` means *all columns*. It has nothing to do with the number of rows.

## AND and OR

::: Try them on the table above
? How many records are found by each?
WHERE shelf = 'N4' AND pages > 100
row 1: shelf yes, pages no. Row 4: both yes. That is 1 record.
WHERE shelf = 'N4' OR pages > 100
row 1: shelf yes. Row 2: pages yes. Row 3: pages yes. Row 4: both.
= AND finds 1 record, OR finds 4.
:::

**AND makes the result smaller, OR makes it larger.** People often say *and* when they mean OR: “Show me the books on N4 and on F2.” One book cannot stand on two shelves, so with AND the list would be empty.

Two more traps. `pages > 180` does **not** find the book with exactly 180 pages. For that you need `>=`. And text stands in quotation marks, numbers do not: `shelf = 'N4'`, but `pages = 96`.

You can sort as well:

```sql
SELECT title FROM books ORDER BY pages DESC;
```

DESC is short for *descending*, so the thickest book comes first.

## When a spreadsheet is enough

For the money of a class trip a spreadsheet is ideal. Each cell has a name made of a letter and a number, and formulas begin with `=`.

| | A | B |
| 1 | Item | Cost |
| 2 | bus | 180 |
| 3 | tickets | 240 |
| 4 | snacks | 60 |

`=SUM(B2:B4)` gives 480, `=MAX(B2:B4)` gives 240 and `=AVERAGE(B2:B4)` gives 160. The colon means *from … to*. Change the price of the bus, and all three follow by themselves.

Move to a database when there are thousands of rows, when several people work at the same time, or when a fact would otherwise have to be typed in again and again.

## Whose data is it?

As soon as names are in a table, the law has a say. Under the GDPR you may only collect what you really need, you must keep it safe, and people may ask to see what is stored about them. A survey for a school project is better off without names.

## Check yourself

1. How many fields has a table with name, age, town and club?
2. Which records does `WHERE pages < 140` find in the table above?
3. What does `=MIN(B2:B4)` give in the spreadsheet?

*Answers: 1. Four. 2. Only record 1. 140 is not smaller than 140. 3. 60.*
