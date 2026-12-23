## A mountain rescue team’s logbook

Table **Callouts**

| ID | Date | Place | People | Hours | Helicopter |
| 41 | 2026-01-08 | Tryfan | 2 | 5.5 | True |
| 42 | 2026-01-19 | Cwm Idwal | 1 | 2.0 | False |
| 43 | 2026-02-02 | Tryfan | 3 | 7.5 | False |
| 44 | 2026-02-14 | Pen yr Ole Wen | 1 | 4.0 | True |
| 45 | 2026-03-01 | Cwm Idwal | 4 | 3.5 | False |

One row = one **record**. One column = one **field**.

::: Which data type for each field?
= ID integer, Date date, Place string, People integer, Hours real, Helicopter Boolean
:::

::: What would you take as a primary key, and why not Place?
= ID, because it is different for each record. Tryfan occurs twice
:::

## Reading an SQL query out loud

```sql
SELECT Date, People
FROM Callouts
WHERE Place = "Tryfan" AND Hours > 6
```

::: What comes out?
Tryfan: 41 and 43. More than 6 hours: only 43.
= 2026-02-02, 3
:::

**Output exactly what is asked for.** Only the fields after SELECT, in *that* order. If you copy down the whole row, you lose the mark.

::: Three more
? a) `SELECT Place FROM Callouts WHERE Helicopter = True` b) `SELECT * FROM Callouts WHERE People >= 3` c) `SELECT ID FROM Callouts WHERE Hours < 4 OR People = 3`
= a) Tryfan, Pen yr Ole Wen b) rows 43 and 45 complete c) 42, 43, 45
:::

## Writing one: a gap text in your head

> *Show the place and the hours of all callouts which took 4 hours or less without a helicopter.*

::: Underline as you read
Fields: place, hours. Table: Callouts. Conditions: Hours at most 4; Helicopter False.
= `SELECT Place, Hours FROM Callouts WHERE Hours <= 4 AND Helicopter = False`
:::

::: Every word a decision
? "more than", "at least", "up to", "under"
= `>`, `>=`, `<=`, `<`
:::

::: "Callouts to Tryfan and Cwm Idwal"
? Why is AND wrong?
= No callout is in two places at once: the answer would be empty. `Place = "Tryfan" OR Place = "Cwm Idwal"`. The everyday "and" often is an OR in SQL
:::

## Find five mistakes

```text
SELECT Place AND Date
FROM Callout
WERE People => 2
AND Place = Tryfan
```

::: Mend it
= A comma in place of AND; *Callouts*; *WHERE*; `>=`; quotation marks around "Tryfan"
:::

## Records in a program

In the exam language you can put things of *different* types that belong together into a **record**:

```text
record callout
    place : string
    people : integer
    hours : real
endrecord

first = callout("Tryfan", 2, 5.5)
print(first.place)
```

::: Record or array?
? a) the temperatures of one week b) title, author, year and price of a book
= a) array: seven values of one type b) record: different types that describe *one* thing
:::

In Python a dictionary does it:

```py
callouts = [
    {"place": "Tryfan", "people": 2, "hours": 5.5},
    {"place": "Cwm Idwal", "people": 1, "hours": 2.0},
    {"place": "Tryfan", "people": 3, "hours": 7.5},
]
total = 0
for c in callouts:
    if c["place"] == "Tryfan":
        total = total + c["hours"]
print(total)
---
13.0
```

::: Which SQL would do the same?
= `SELECT SUM(Hours) FROM Callouts WHERE Place = "Tryfan"`. The *for* is FROM, the *if* is WHERE, and *total* is SUM. SQL says only **what** you want, Python also **how**
:::

## Why a database rather than a spreadsheet?

::: Three reasons
= Several people can work in it at once. Millions of records are found quickly. And rules can be set that nobody can get round, such as "People must be at least 1"
:::
