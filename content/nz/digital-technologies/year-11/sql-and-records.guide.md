## A question for the archive

A small museum on the West Coast has photographed its collection: gold pans, a piano that came by ship, school slates. Everything is in one table, **Items**.

| id | name | year | room | loan |
| 1 | gold pan | 1866 | A | no |
| 2 | piano | 1874 | B | no |
| 3 | school slate | 1901 | A | yes |
| 4 | miner's lamp | 1912 | A | no |
| 5 | tram ticket | 1938 | C | yes |

First the words, because they are asked for: a **record** is one row, a **field** one column. Here there are 5 records with 5 fields each.

## Four questions

::: Write the SQL, then say what comes out
? Everything from room A.
= `SELECT * FROM Items WHERE room = 'A'`: records 1, 3 and 4. The star means *all fields*
? Only the names of things from before 1900.
= `SELECT name FROM Items WHERE year < 1900`: gold pan, piano
? What stands in room A and is not lent out?
= `SELECT name FROM Items WHERE room = 'A' AND loan = 'no'`: gold pan, miner's lamp
? How many are lent out?
= `SELECT COUNT(*) FROM Items WHERE loan = 'yes'`: 2
:::

::: Does it include 1901?
? *year > 1901* and *year >= 1901*
= The first gives records 4 and 5, the second 3, 4 and 5
:::

## Looking for a piece of a word

`WHERE name LIKE '%slate%'` finds *school slate*, *slate pencil* and *slates*. The % stands for anything at all, also nothing.

`WHERE year BETWEEN 1900 AND 1920` takes both ends with it: records 3 and 4.

## Records in a program

```py
items = [
    {"id": 1, "name": "gold pan", "year": 1866, "room": "A"},
    {"id": 2, "name": "piano", "year": 1874, "room": "B"},
    {"id": 3, "name": "school slate", "year": 1901, "room": "A"}]

for item in items:
    if item["room"] == "A" and item["year"] < 1900:
        print(item["name"])
---
gold pan
```

The *for* with the *if* is WHERE, and the *print* is SELECT. In SQL you say **what** you want. In Python you say **how** to find it.

::: List or record?
? Five temperatures. A person with a name, an age and "has paid".
= A list: all of the same kind. A record: different types that belong to one thing. Many people are a **list of records**
:::

## Real SQL, in Python

```py
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE Items (id INTEGER PRIMARY KEY, name TEXT, year INTEGER)")
db.executemany("INSERT INTO Items (name, year) VALUES (?, ?)",
               [("gold pan", 1866), ("piano", 1874), ("tram ticket", 1938)])
wanted = 1870
for row in db.execute("SELECT name FROM Items WHERE year > ? ORDER BY year DESC", (wanted,)):
    print(row[0])
---
tram ticket
piano
```

The question marks are not decoration. What the user typed goes there **as a value** and never as part of the command. That stops SQL injection.

## One table, or two?

A family has lent the museum eleven things. If their address stands in eleven records and they move house, you will change ten of them. So: a table **Lenders** with an id, and in Items only this *lender_id*.

::: What is it called?
? *id* in Lenders, *lender_id* in Items.
= Primary key. Foreign key: it points to the primary key of the other table
:::

## Not everything belongs on the web

Among the photos there is one of a tangi, and one of a carved box that the family does not want to be shown. A field *public yes/no* is not enough. It takes a conversation. Who decides about taonga and what is known about them is not a technical question, but your table has to have **room** for the answer: a field for who has to be asked.

## At home

Make a real database: the preserves in the cupboard, tools that have been lent out, records or games. Python has *sqlite3* already built in. Ask it something that you could not answer by looking.

## Try it yourself

1. All things from room A or C, the oldest first.
2. Why is *WHERE year = '1901'* asking for trouble?
3. Somebody deletes with `DELETE FROM Items` and forgets the WHERE. What is left? What habit protects you? *(Nothing. Always write it as a SELECT first and look at what it hits.)*
