## The same phone number eleven times

A music school keeps its lessons in one big table.

| pupil | phone | instrument | teacher | room |
| Ruairí | 085 111 2222 | fiddle | Ms Lacey | 2 |
| Ruairí | 085 111 2222 | piano | Mr Boland | 5 |
| Éabha | 086 333 4444 | fiddle | Ms Lacey | 2 |

It works, for a while. Then:

- Ruairí gets a new number. You have to change it in every one of his rows. Forget one, and he has two numbers. (*update*)
- A new teacher has started but has no pupils yet. There is no row for her. (*insert*)
- Éabha stops. You delete her row, and if she was the only fiddler, the knowledge that Ms Lacey is in room 2 goes with her. (*delete*)

All three troubles come from the same cause: one fact is stored in several places. That is **redundancy**. The cure is called **normalisation**.

**How far must you go?** For the Leaving Certificate you should be able to work with a database in a project. The normal forms, ACID and locking go beyond the specification. The basic idea, *each fact in one place*, will still make your project better.

## Cut it into tables

| PUPILS | | | | TEACHERS | | | | LESSONS | |
| pupil_id | name | phone | | teacher_id | name | room | | pupil_id | teacher_id |
| 1 | Ruairí | 085 111 2222 | | 10 | Ms Lacey | 2 | | 1 | 10 |
| 2 | Éabha | 086 333 4444 | | 11 | Mr Boland | 5 | | 1 | 11 |
| | | | | | | | | 2 | 10 |

Each table is about **one kind of thing**. The number that makes a row unmistakable is its **primary key**. If this number appears in another table in order to point back, it is there called a **foreign key**.

Why not use the name as the key? Because one day there will be two people called Ruairí Kelly.

The table in the middle, *lessons*, is needed because one pupil can have several teachers and one teacher several pupils: a *many-to-many* relationship. It is always broken up by a table of its own.

## The three steps, with one question each

| Form | Question | In our example |
| 1NF | Is there just one value in each box? | not “fiddle, piano” in one field |
| 2NF | Does each fact depend on the **whole** key? | the phone depends on the pupil only, so out it goes |
| 3NF | Does it depend on **nothing but** the key? | the room depends on the teacher, so it goes to the teachers |

A saying among programmers sums it up: every fact depends on *the key, the whole key, and nothing but the key*.

## Put it together again

Nobody wants to read numbers. A **join** brings the tables together when you ask.

```sql
SELECT pupils.name, teachers.name, teachers.room
FROM lessons
JOIN pupils ON lessons.pupil_id = pupils.pupil_id
JOIN teachers ON lessons.teacher_id = teachers.teacher_id
WHERE teachers.room = 2;
```

ON says which numbers belong together. The result is Ruairí and Éabha, each with Ms Lacey in room 2. The facts were stored once and are shown as often as you like.

**Referential integrity** means that no foreign key may point to nothing. The database refuses to delete Ms Lacey while lessons still point to her.

## Two people, one last ticket

At 9.00 the concert has one ticket left. Two people press *Buy* in the same moment. Both programs read “1 left”. Both sell. Now 151 people have 150 seats.

::: ACID, told with that ticket
? What must a safe transaction promise?
**Atomic:** paying and getting the ticket happen together, or neither does.
**Consistent:** afterwards all rules still hold. There are never −1 tickets.
**Isolated:** two buyers do not see each other’s half-finished work.
**Durable:** once it says “sold”, it stays sold, even if the power fails a second later.
= The database *locks* the record for the first buyer. The second waits a moment and then reads “0 left”.
:::

Locking has a danger of its own. A holds the ticket and waits for the seat plan. B holds the seat plan and waits for the ticket. Neither lets go: a **deadlock**. The database has to notice and send one of them back to the start.

## An index makes it quick

To find one name among a million rows the database would have to read them all. With an **index** on that field it looks in a sorted list, as you do in the back of a book. That costs some space, and each new row takes a little longer. So put an index on what is *searched* often, and not on everything.

## Is it always right to normalise?

Mostly. But if a page is read a million times a day and hardly ever changed, people sometimes store a copy on purpose, because joins take time. That is a decision with a reason and not carelessness. Know the rule first, and then you may break it.

## Check yourself

1. In LESSONS, what kind of key is *teacher_id*?
2. A field contains “hurling, chess, drama”. Which normal form is broken?
3. Money leaves one account and the computer crashes before it reaches the other. Which letter of ACID prevents that?

*Answers: 1. A foreign key. 2. The first. 3. A, atomicity.*
