## The questions on the notice board

At a crafts fair somebody has written on the board: *Who sells something under ₹500? What comes from Odisha? Who has not reported yet?* SQL was made so that one can write such sentences almost as they are spoken. We ask this table, **stall**:

| sno | name | place | craft | price |
| 1 | Meher | Kutch | shawl | 900 |
| 2 | Tenzin | Ladakh | cap | 350 |
| 3 | Lakshmi | Odisha | sari | 2400 |
| 4 | Imran | Agra | brass | 650 |
| 5 | Gita | Odisha | toy | 150 |
| 6 | Bora | Assam | sari | 1800 |

A sixth column, **sold**, says how many pieces went: 12, 20, 5, NULL, 40, 8.

## Building or furnishing?

| DDL: the house | DML: the furniture |
| CREATE, ALTER, DROP | INSERT, UPDATE, DELETE, SELECT |
| changes the structure | works with the rows |

Three words of farewell are often confused. `DELETE FROM stall WHERE sno = 4;` removes rows. `ALTER TABLE stall DROP sold;` removes a column. `DROP TABLE stall;` removes the lot.

## Build the table

```sql
CREATE TABLE stall (
  sno INT PRIMARY KEY,
  name VARCHAR(20) NOT NULL,
  place VARCHAR(20),
  craft CHAR(10),
  price FLOAT,
  sold INT
);
```

**CHAR(10)** always reserves ten places, **VARCHAR(20)** only as many as are needed, up to 20. Dates are written `'2027-01-26'`, in quotes, with the year first. **Constraints** are rules: PRIMARY KEY, NOT NULL, UNIQUE.

```sql
INSERT INTO stall VALUES
  (7, 'Joy', 'Goa', 'lamp', 500, 3);
ALTER TABLE stall ADD phone CHAR(10);
UPDATE stall SET price = price + 50
  WHERE craft = 'cap';
```

An UPDATE or DELETE without WHERE hits **every** row. The shortest line in SQL can do the most damage.

`SHOW TABLES;` lists the tables, `DESC stall;` shows the structure (DESC is here *describe*), `USE mela;` chooses the database.

(For the queries below the table is again as at the top.)

## Asking: SELECT, FROM, WHERE

```sql
SELECT name, price FROM stall
WHERE price BETWEEN 350 AND 900;
```

Result: Meher 900, Tenzin 350, Imran 650. **Both** ends belong to it.

| Condition | Finds |
| `craft IN ('cap', 'toy')` | Tenzin, Gita |
| `NOT craft = 'sari'` | all except Lakshmi and Bora |
| `price > 1000 AND place = 'Assam'` | Bora |
| `name LIKE '_e%'` | Meher, Tenzin |
| `sold IS NULL` | Imran |

**LIKE** knows two jokers: `%` stands for any number of characters, even none; `_` for exactly one.

::: Write the pattern
? Names (a) that begin with T, (b) that end in i, (c) with exactly five letters.
(a) T, then anything. (b) anything, then i. (c) five times one letter.
= (a) 'T%', (b) '%i', (c) five underscores in quotes
:::

::: Why is the answer empty?
? `SELECT name FROM stall WHERE sold = NULL;` shows nothing. Why?
NULL means unknown. Is one unknown equal to another? Nobody can tell, so it is not true.
= write sold IS NULL; the opposite is IS NOT NULL
:::

## Without doubles, in order, with a better name

`SELECT DISTINCT craft FROM stall;` shows shawl, cap, sari, brass, toy: five rows instead of six.

```sql
SELECT name, price * sold AS income
FROM stall
WHERE craft = 'sari'
ORDER BY income DESC;
```

Bora 14400, then Lakshmi 12000. `AS` gives the column a readable heading (**alias**). `ORDER BY` sorts upwards unless DESC follows. With two columns, `ORDER BY craft, price DESC`, the second decides only where the first is equal.

What is price × sold for Imran? 650 × unknown is unknown: NULL.

## The order of writing

SELECT … FROM … WHERE … GROUP BY … HAVING … ORDER BY … ;

::: Put in order and foresee
? `ORDER BY price`, `FROM stall`, `WHERE price < 1000`, `SELECT name`. What is the first row of the result?
SELECT name FROM stall WHERE price < 1000 ORDER BY price;
Meher, Tenzin, Imran and Gita remain. Upwards by price.
= Gita, with 150
:::

## What the correctors complain about

- Text without quotes: `WHERE craft = sari`. MySQL looks for a column of the name sari.
- `=>` instead of `>=`.
- `BETWEEN 900 AND 350`: the smaller number must come first, otherwise nothing is found.
- `ALTER` for changing a value. That is UPDATE.
- A semicolon in the middle of the query, before ORDER BY.
- Commas after the last column name.

## Twenty questions about your street

Make a table of the shops in your street or village: number, name, kind, opening time, distance from home. Twelve rows are enough. Then let each member of the family ask one question in ordinary words. You write the query on paper, work out the answer by hand, and only after that let MySQL answer. Keep those in which the two disagreed. In the practical examination you will have to find the output of four SQL questions connected with one or two tables, and this is the very exercise for it.
