## When the spreadsheet is no longer enough

A spaza shop with thirty articles is happy with a spreadsheet. A clinic with nine thousand patients is not: there you want to *ask*, to stop wrong entries, and to print letters. For that there is a **database**: in CAT usually Microsoft Access.

It has four kinds of objects:

| Object | What it is for | Picture |
| table | stores the data | the cabinet |
| query | picks some of it out | the question |
| form | shows one record, for typing in | the counter |
| report | arranges it for printing | the notice on the wall |

::: Which object?
? (a) The secretary enters new learners one by one. (b) The principal wants a neat list per class with totals.
= (a) form (b) report
:::

## Rows, columns, and one that never repeats

A **record** is a row: everything about one thing. A **field** is a column: one kind of fact about all. The **primary key** is a field in which no value occurs twice. Surnames are useless for that; in Polokwane there are a great many Mamabolos.

::: Find the key
? A library table has Title, Author, Shelf and BookNo. It has three copies of the same novel.
= BookNo: the only one which differs for each copy
:::

## The right type for each field

- **Short Text**: also for *cellphone and ID numbers*. A number would swallow the zero in front, and you never add them up.
- **Number**: goals, quantities
- **Currency**: rand
- **Date/Time**: with it Access can work out who is overdue
- **Yes/No**: paid?

**Field properties** stop nonsense at the door: *Field Size* 13 for ID numbers, *Default Value* “Gauteng”, *Required* Yes, a *Validation Rule* `>=0 And <=100` with a *Validation Text* that politely says what is wrong.

::: Two marks
? Why is the field size of an ID number 13 and not left at 255?
= A South African ID number has exactly 13 digits (1), so nobody can type in more than that by mistake (1).
:::

## Asking a question

In Access you drag the fields into a grid and write the **criteria** below them.

| You want | Criteria |
| learners from Tembisa | "Tembisa" |
| more than 50 points | >50 |
| both at once | in the *same* row |
| the one or the other | in *different* rows |

And this is what Access writes in the background, and what the questions above are about:

```sql
SELECT Surname, Points
FROM Learners
WHERE Town = "Tembisa" AND Points > 50;
```

**SQL** itself is examined in *Information Technology*, not in CAT. But if you can read the three lines, *what – from where – under which condition*, you will never again mix up the grid.

::: Same row or different rows?
? All the learners who are in Grade 11 and play chess.
= same row: that is AND
:::

::: And now?
? All the learners who live in Tembisa or in Kempton Park.
= different rows: that is OR
:::

## A field that calculates

In a query you may invent one: `Total: [Price]*[Quantity]`. Name, colon, field names in square brackets. In a report you calculate at the foot: `=Sum([Total])`. Compare the two; this difference is a favourite in Paper 1.

## The house of a thousand objects

Build a database for something you really have: soccer boots in the team, plants in the school garden, books at home. One table with a key, five fields with *four different types*, one validation rule, twelve records. Then make two queries and one report. Let someone else type three more records through your form and watch silently where they hesitate. Each hesitation shows something you can improve.
