## A lost-property box as a table

By Halloween the lost-property box in any school is full. Somebody puts it into a table called `lost`:

| id | item | colour | place | day |
| 1 | hoodie | grey | gym | 4 |
| 2 | bottle | blue | gym | 9 |
| 3 | hoodie | navy | bus | 11 |
| 4 | calculator | grey | room 12 | 11 |
| 5 | hoodie | grey | canteen | 15 |
| 6 | umbrella | black | bus | 19 |

One row is a **record**, one column a **field**. Here there are 6 records with 5 fields each. All the values in a field have the same type: *day* is a whole number, *colour* is text.

## A record in Python

You already know this structure from programming. A record is a **dictionary**, a table is a list of them.

```py
lost = [
  {"id": 1, "item": "hoodie", "colour": "grey", "day": 4},
  {"id": 2, "item": "bottle", "colour": "blue", "day": 9},
  {"id": 3, "item": "hoodie", "colour": "navy", "day": 11},
]
for r in lost:
  if r["item"] == "hoodie" and r["day"] > 5:
    print(r["id"], r["colour"])
---
3 navy
```

That is a loop with a condition. SQL does the same without a loop. You describe **what** you want, not **how** to look for it. Such a language is called *declarative*.

```sql
SELECT id, colour
FROM lost
WHERE item = 'hoodie' AND day > 5;
```

On the full table this gives two rows: *3, navy* and *5, grey*.

## Read it in the right order

You write SELECT, FROM, WHERE. The database works in another order, and so should you:

!flow FROM: which table? ; WHERE: which rows stay? ; SELECT: which columns are shown?

Do it with a pencil: tick the rows, then read only the columns that were asked for. If the question is “how many records?”, count the ticks. The number of columns has nothing to do with it.

## Conditions with teeth

::: Six rows, five questions
? How many records does each condition leave?
colour = 'grey': rows 1, 4, 5, that is 3
day > 11: rows 5 and 6, that is 2. Day 11 itself is not greater than 11.
day >= 11: rows 3, 4, 5, 6, that is 4
item = 'hoodie' AND colour = 'grey': rows 1 and 5, that is 2
item = 'hoodie' OR colour = 'grey': rows 1, 3, 4, 5, that is 4
= AND can only take away, OR can only add.
:::

Row 1 fits both parts of the last condition. It is still counted **once**. That is the most common slip with OR.

If AND and OR meet, AND goes first. `place = 'gym' OR place = 'bus' AND colour = 'black'` gives you *everything* from the gym, and from the bus only what is black. If you meant something else, use brackets.

NOT turns it round: `NOT place = 'bus'` leaves four.

And a text that begins in a certain way: `WHERE place LIKE 'room%'`. The % stands for *anything at all*.

## Sort and count

```sql
SELECT item, day FROM lost ORDER BY day DESC;
SELECT COUNT(*) FROM lost WHERE place = 'bus';
```

The first begins with the umbrella. The second gives a single number, 2.

## Change things, carefully

```sql
INSERT INTO lost (id, item, colour, place, day)
VALUES (7, 'scarf', 'green', 'gym', 20);

UPDATE lost SET place = 'office' WHERE id = 5;

DELETE FROM lost WHERE id = 2;
```

What does `DELETE FROM lost;` do, without the WHERE? It empties the whole table, and nobody asks you whether you are sure. A good habit: first write the condition with SELECT and look at which rows appear. Only then change SELECT into DELETE.

## In your project

In the coursework theme on interactive information systems you connect a web page with a database. When you do that, never paste what the user has typed straight into the query. Hand it over separately:

```text
cursor.execute("SELECT * FROM lost WHERE item = ?", (word,))
```

The question mark is a place holder. Whatever is typed, it stays *data* and cannot become a command.

Ask also whether you need the finder’s name at all. What you do not store, you cannot lose.

## Check yourself

Use the table at the top.

1. What does `SELECT item FROM lost WHERE place = 'gym' AND day < 9` return?
2. How many records does `WHERE colour = 'blue' OR day > 15` leave?
3. How many fields does `SELECT *` show?

*Answers: 1. hoodie. The bottle has day 9, and that is not less than 9. 2. Two: the bottle and the umbrella. 3. Five.*
