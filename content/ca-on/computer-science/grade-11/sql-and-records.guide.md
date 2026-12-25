## One sentence that searches a million rows

With a list in Python you would write a loop, an if and a counter. A database wants to know only **what** you’re looking for, not how to look. The language for that is SQL, and it reads almost like English.

Here is a small table called **parks**. All five are Ontario Parks.

| id | name | region | great_lake | founded |
| 1 | Algonquin | central | no | 1893 |
| 2 | Quetico | north | no | 1913 |
| 3 | Sandbanks | east | yes | 1970 |
| 4 | Sleeping Giant | north | yes | 1944 |
| 5 | Rondeau | southwest | yes | 1894 |

The column great_lake says whether the park lies on a Great Lake.

- A **row** is a record: everything about one park.
- A **column** is a field: one kind of information about every park.
- The **primary key**, id, is different in each row. A name wouldn’t be safe: there could be two Silver Lakes.

## SELECT, FROM, WHERE

```sql
SELECT name, founded
FROM parks
WHERE region = 'north'
```

Read it in the order in which the computer works:

!flow FROM: which table? ; WHERE: which rows? ; SELECT: which columns?

| name | founded |
| Quetico | 1913 |
| Sleeping Giant | 1944 |

SELECT chooses **columns**, WHERE chooses **rows**. If a test asks “How many records?”, look at WHERE only.

## AND makes the answer shorter, OR makes it longer

| Condition | Parks |
| region = 'north' AND great_lake = 'yes' | Sleeping Giant |
| region = 'north' OR great_lake = 'yes' | all except Algonquin |
| founded < 1900 | Algonquin, Rondeau |
| founded <= 1913 | Algonquin, Rondeau, Quetico |

::: “Parks in the north and in the east”
? A visitor asks for these. Which word goes into the query?
No single park lies in the north AND in the east at once
Each row has to match one of the two
= region = 'north' OR region = 'east'
:::

In daily speech we say *and*, in the query it has to be OR. This one mistake explains a lot of empty results.

## Sort and shorten

```sql
SELECT *
FROM parks
WHERE great_lake = 'yes'
ORDER BY founded DESC
```

The star means *all columns*. DESC goes from the largest down, so Sandbanks (1970) comes first and Rondeau (1894) last.

## The same thing with Python records

A list of dictionaries is a small table in memory. If you compare the two, SQL makes sense at once.

```py
parks = [
    {"name": "Algonquin",
     "region": "central"},
    {"name": "Quetico",
     "region": "north"},
    {"name": "Sleeping Giant",
     "region": "north"},
]
for p in parks:
    if p["region"] == "north":
        print(p["name"])
---
Quetico
Sleeping Giant
```

The loop is FROM, the if is WHERE, the print is SELECT.

## A name that breaks the database

If a program glues a user’s text straight into a query, somebody can type a piece of SQL rather than a name, and the database will run it. That is **SQL injection**. The remedy is to hand over the text separately, as a parameter:

`cur.execute("SELECT * FROM parks WHERE name = ?", (typed,))`

Then the text stays text, whatever is in it. It also helps honest people: a town such as *St. Mary’s* contains an apostrophe that would break the glued version.

## Design a table before you fill it

Plan a table for a school’s lost and found. Which fields? Which one is the key? Should you store the finder’s phone number, and for how long? The last question isn’t about SQL. Under Canadian privacy rules you collect **only what you need**, and you delete it when you no longer do. Good designers ask that first, because a field that doesn’t exist can’t be stolen.
