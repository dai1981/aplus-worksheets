## Two tables from a crafts fair

All questions on this page go to these two. Copy them on a sheet of paper; you will need them again and again.

| sno | name | craft | price | sold |
| 1 | Meher | shawl | 900 | 12 |
| 2 | Tenzin | cap | 350 | 20 |
| 3 | Lakshmi | sari | 2400 | 5 |
| 4 | Imran | brass | 650 | NULL |
| 5 | Gita | toy | 150 | 40 |
| 6 | Bora | sari | 1800 | 8 |

Table **stall**; Imran has not reported yet. Table **craft**:

| craft | material |
| sari | silk |
| cap | wool |
| toy | wood |
| shawl | wool |

## Five functions that press a column into one number

| Call | Result |
| `COUNT(*)` | 6 |
| `COUNT(sold)` | 5 |
| `SUM(sold)` | 85 |
| `AVG(sold)` | 17 |
| `MAX(price)`, `MIN(price)` | 2400, 150 |

The whole wit lies in Imran’s NULL. Only `COUNT(*)` counts **rows**. All the others pass over NULL. The average is therefore 85 ÷ 5 and not 85 ÷ 6. NULL means “unknown”; it does not mean zero.

::: DISTINCT inside
? What does `SELECT COUNT(DISTINCT craft) FROM stall;` give?
shawl, cap, sari, brass, toy; the second sari does not count.
= 5
:::

## GROUP BY: sort into baskets

```sql
SELECT craft, COUNT(*), MAX(price)
FROM stall
GROUP BY craft;
```

Imagine baskets. Every row goes into the basket of its craft. Then each basket answers with a single line. Hence the rule: after SELECT there may stand only what is the same in the whole basket (`craft`) or an aggregate. `name` has no place there. Which name should the sari basket give, Lakshmi or Bora?

## WHERE before, HAVING after

```sql
SELECT craft, COUNT(*)
FROM stall
WHERE price > 500
GROUP BY craft
HAVING COUNT(*) > 1;
```

Work through it in this order:

1. FROM: six rows.
2. WHERE: Tenzin and Gita are out; four remain.
3. GROUP BY: baskets shawl (1), sari (2), brass (1).
4. HAVING: only baskets with more than one row.
5. SELECT: one line, `sari 2`.

| | WHERE | HAVING |
| Tests | single rows | finished groups |
| Stands | before GROUP BY | after it |
| Aggregates allowed? | no | yes |

::: Repair it
? `SELECT craft, AVG(price) FROM stall WHERE AVG(price) > 1000 GROUP BY craft;`
WHERE looks at single rows, and these have no average.
= drop the WHERE and write HAVING AVG(price) > 1000 after GROUP BY craft; the answer is sari 2100
:::

## Two tables at once

**Cartesian product**: every row with every row.

```sql
SELECT * FROM stall, craft;
```

::: Degree and cardinality
? How many rows and columns does it have?
Rows are multiplied: 6 × 4 = 24.
Columns are added: 5 + 2 = 7.
= cardinality 24, degree 7
:::

Most of these rows are nonsense: Meher’s shawl beside the material of the toy. A condition keeps those that belong together.

**Equi-join**: with `=` on the common column.

```sql
SELECT name, material
FROM stall s, craft c
WHERE s.craft = c.craft;
```

| name | material |
| Meher | wool |
| Tenzin | wool |
| Lakshmi | silk |
| Gita | wood |
| Bora | silk |

Five rows, not six. Brass is missing in the second table, and so Imran falls through the sieve. Such a gap is a gift for the examiner.

As `craft` occurs in both tables, one has to say which one is meant: `s.craft`. Without it, MySQL complains: *Column is ambiguous*. `s` and `c` are **aliases**, short names for the tables.

**Natural join**: `SELECT * FROM stall NATURAL JOIN craft;` looks for the columns of the same name itself and shows the common one only **once**. Equi-join: 7 columns. Natural join: 6.

## All together

```sql
SELECT material, SUM(sold)
FROM stall NATURAL JOIN craft
GROUP BY material;
```

First the join, then the baskets: wool 12 + 20 = 32, silk 5 + 8 = 13, wood 40.

## Traps, collected

- `COUNT(sold)` is not `COUNT(*)` if there is a NULL.
- `SUM` adds values, `COUNT` counts them.
- GROUP BY does not promise any order; for that there is ORDER BY, and it stands at the very end.
- Forgetting the join condition is no error for MySQL. You just get far too many rows. Compare the number with your expectation.

## The shopkeeper’s questions

Go to a shop whose owner you know and ask what he would like to know about his sales: Which article earns the most? In which week was the least sold? Which supplier delivers more than five articles? Write each question as a query with GROUP BY and mark in it which word of his became the basket, which became the aggregate, which became the HAVING. People speak SQL without knowing it.
