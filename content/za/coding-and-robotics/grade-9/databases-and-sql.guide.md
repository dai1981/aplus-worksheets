## The team that lost its data

At a robot competition there are 60 teams, 240 people, four rounds. At first somebody has it all on paper. Then a coach phones: *“We’ve got a new member.”* Which sheet was it? Data that change and that many people need belong in a **database**.

## Table, record, field

| TeamID | Name | School | Points |
| 1 | Mamba | Kuruman | 84 |
| 2 | Bolts | Mthatha | 91 |
| 3 | Rooikat | Paarl | 77 |
| 4 | Voltage | Mthatha | 68 |

A row is a **record**: everything about *one* team. A column is a **field**: the same kind of fact about *all*. **TeamID** is the **primary key**: never twice, never empty.

::: Count
? How many records and how many fields does the table have?
= 4 records, 4 fields (the row with the headings does not count)
:::

## Asking in SQL

**SQL** is a language for questions. It sounds almost like English:

```sql
SELECT Name, Points
FROM Teams
WHERE School = "Mthatha";
```

- **SELECT**: *what* do I want to see? (`*` means all the fields)
- **FROM**: *out of which* table?
- **WHERE**: *under which condition*?

Do it with your finger: go through the rows one by one, ask the question of the condition, tick or cross. Only then write down the fields that are wanted.

::: What comes out?
? The query above
Row 1 no, 2 yes, 3 no, 4 yes
= Bolts 91 and Voltage 68
:::

## AND makes it stricter, OR more generous

::: With AND
? `WHERE School = "Mthatha" AND Points > 80`
= only Bolts
:::

::: With OR
? `WHERE School = "Mthatha" OR Points > 80`
Mamba (84), Bolts (both), Voltage (Mthatha)
= three teams
:::

Note: Bolts satisfies both and is nevertheless listed only once.

## Putting in order

`ORDER BY Points DESC` puts the largest at the top; `ASC` the smallest. For a race where the shortest *time* wins you need ASC. Think of the sport and not of the word “best”.

## Rubbish in, rubbish out

If somebody types *mthata*, the query does not find it. So the entry is checked: this is called **validation**. *Points must lie between 0 and 100. The school is chosen from a list.* But validation does not notice everything: 48 instead of 84 is a permitted number and still wrong. Against that only comparing with the original helps: **verification**.

::: Will validation find it?
? The rule is 0 to 100. Someone enters (a) 840 (b) 48 instead of 84.
= (a) yes (b) no
:::

## Database or spreadsheet?

The same questions above also contain sums with `=SUM(B2:B6)`. Rule of thumb: **calculating** with a few numbers: spreadsheet. **Finding and combining** among many records, many people at the same time: database.

And whatever is stored about people falls under **POPIA**. Ask yourself for each field: do we really need this? The points, yes. The home address of a thirteen-year-old, no.

## The archive of the ordinary

Set up a table of trees in your street, taxis at the rank by route, or books in the class library: at least five fields, a primary key and twenty records, collected by the whole group. Each person writes three SQL queries **and** the result expected, worked out by hand. Swap. Where the expected answer and the other person’s answer differ, find out together who is right: the query, the hand, or the data.
