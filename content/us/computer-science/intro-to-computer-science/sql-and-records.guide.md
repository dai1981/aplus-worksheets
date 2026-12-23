## How to answer every SQL question

You see a table and a query. Always go in this order, with a pencil:

1. **FROM** – which table?
2. **WHERE** – go through it row by row and tick those that fit.
3. **ORDER BY** – sort the ticked ones.
4. **SELECT** – copy only the columns that are wanted.

**Pets**

| Name | Animal | Age | Color |
| Leo | dog | 7 | black |
| Rex | dog | 3 | white |
| Luna | cat | 5 | white |
| Milo | hamster | 1 | brown |
| Bella | dog | 4 | brown |
| Tom | cat | 4 | black |

::: How many records?
? SELECT Name FROM Pets WHERE Age > 3 AND Color = 'black'
Leo: 7 yes, black yes ✓. Rex: 3 is not over 3, no. Luna: white. Milo: no. Bella: brown. Tom: 4 yes, black yes ✓.
= 2: Leo and Tom
:::

**The edge again:** Rex with 3 is *not* over 3. If "3 or older" is meant, it must say `>= 3`.

## AND, OR, and brackets

```sql
SELECT Name FROM Pets
WHERE Animal = 'dog' OR Animal = 'cat'
AND Age < 5
---
Leo
Rex
Bella
Tom
```

Why is seven-year-old Leo in it? **AND binds more strongly than OR.** SQL reads: *dog*, or (*cat* and under 5). With brackets it is different:

```sql
SELECT Name FROM Pets
WHERE (Animal = 'dog' OR Animal = 'cat')
AND Age < 5
---
Rex
Bella
Tom
```

::: In words
? Find all animals that are neither white nor older than 5.
Not white *and* not older than 5
= WHERE Color <> 'white' AND Age <= 5 → Milo, Bella, Tom
:::

## Useful extras

| | Example | Finds |
| BETWEEN | `Age BETWEEN 3 AND 5` | 3, 4, and 5 |
| LIKE | `Name LIKE 'L%'` | Leo, Luna (% = anything) |
| IN | `Animal IN ('cat', 'dog')` | cats and dogs |

```sql
SELECT Animal, COUNT(*), AVG(Age)
FROM Pets
GROUP BY Animal
---
cat, 2, 4.5
dog, 3, 4.67
hamster, 1, 1.0
```

**GROUP BY** makes a little pile for each kind of animal and calculates for each pile.

## Records in Python

A database is not always worth it. In a program a record can be a dictionary, and the table a list of them:

```py
pets = [
    {"name": "Leo", "age": 7},
    {"name": "Rex", "age": 3},
    {"name": "Luna", "age": 5}]
for p in pets:
    if p["age"] > 3:
        print(p["name"])
---
Leo
Luna
```

Compare: the *for* is FROM, the *if* is WHERE, and the *print* is SELECT!

| Array (2D list) | Record |
| all the same type | each field has its own type |
| you ask by number: `t[2][1]` | you ask by name: `p["age"]` |
| grid, picture, chessboard | person, book, order |

## Change data

```sql
INSERT INTO Pets
VALUES ('Coco', 'rabbit', 2, 'gray');
UPDATE Pets SET Age = 8
WHERE Name = 'Leo';
DELETE FROM Pets
WHERE Name = 'Milo';
```

::: The most expensive forgotten line
? What does DELETE FROM Pets do without a WHERE?
No condition means: all rows fit.
= It deletes **everything**, without asking. Professionals first try the same WHERE with a SELECT and look at what would be hit.
:::

## Why a primary key?

Suppose there are two dogs named Bella. *UPDATE Pets SET Age = 5 WHERE Name = 'Bella'* makes both a year older. With a key, *WHERE id = 17*, you hit exactly one.

A good key is **unique**, **never empty**, and **never changes**. Is the email address a good one? It is unique, but people change it. So most systems use a number that means nothing.

## Two tables, one question

**Owners**

| OwnerID | LastName |
| 1 | Hill |
| 2 | Diaz |

If Pets has a column OwnerID, you can put the two together:

```sql
SELECT Pets.Name, Owners.LastName
FROM Pets JOIN Owners
ON Pets.OwnerID = Owners.OwnerID
```

*ON* says how the rows find each other: like two halves of a ticket with the same number.

::: Why not one large table?
? Mr. Hill has three animals and moves. What happens (a) with everything in one table (b) with two tables?
= (a) The address must be changed three times. If one is forgotten, the data contradicts itself. (b) Only one row changes.
:::

## Never glue input into a query

A program builds this: `"... WHERE Name = '" + text + "'"`. Now somebody types not a name but a piece of SQL that makes the condition always true. The database then hands out *all* the records. This attack is called **SQL injection**. The remedy: placeholders.

```py norun
q = "SELECT * FROM Pets WHERE Name = ?"
db.execute(q, (text,))
```

The database now knows: whatever comes in there is only *data* and never a command.

**Try it for real:** Python already contains a database. *import sqlite3*, then *connect("pets.db")*, and you can run all the queries of this page. Build the table, and check your answers from the examples above.
