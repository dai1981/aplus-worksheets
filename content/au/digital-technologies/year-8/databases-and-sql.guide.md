## Who's allowed to be released?

A wildlife hospital looks after 60 animals. Every morning the vet asks: *Which ones are well enough?* Nobody leafs through folders. She writes one sentence.

**Table Patients**

| ID | Name | Species | Weight | Healthy |
| 1 | Bluey | koala | 7.2 | yes |
| 2 | Pip | possum | 1.1 | no |
| 3 | Dot | koala | 5.8 | no |
| 4 | Ziggy | wombat | 24.0 | yes |
| 5 | Moss | possum | 1.9 | yes |

```sql
SELECT Name, Species
FROM Patients
WHERE Healthy = 'yes'
```

Read it aloud: *Show me name and species from the patients where healthy is yes.*

::: What comes out?
= Bluey koala · Ziggy wombat · Moss possum. Three lines, two columns
:::

## Three words, three jobs

- **SELECT**: which **columns** (fields)
- **FROM**: which table
- **WHERE**: which **rows** (records)

A star after SELECT means: all the columns.

::: What does it give?
? *SELECT Weight FROM Patients WHERE Species = 'koala'*
= 7.2 and 5.8. No names: nobody asked for them
:::

## AND, OR, and a trap

::: Koalas over 6 kg
= *WHERE Species = 'koala' AND Weight > 6* → Bluey
:::

::: All koalas and all possums
? The vet says "and" ...
= *WHERE Species = 'koala' OR Species = 'possum'*. With AND you'd get nothing: no animal's both
:::

::: Healthy koalas or possums
? *WHERE Species = 'koala' OR Species = 'possum' AND Healthy = 'yes'*
AND is worked out first. So: all koalas, plus healthy possums.
= Dot is in it, too, although she's ill! Right: *(Species = 'koala' OR Species = 'possum') AND Healthy = 'yes'* → Bluey, Moss
:::

## Put it in order

*ORDER BY Weight DESC* – the heaviest first. *ASC* – the lightest first.

::: What's the first line of *SELECT Name FROM Patients ORDER BY Weight ASC*?
= Pip
:::

## Text in quotes, numbers without

*WHERE Species = 'wombat'* but *WHERE Weight > 20*. If you forget the quotes, the database looks for a **column** called wombat.

## Why every animal needs an ID

Next week a second possum called Pip arrives. *Delete Pip* – which one? The **primary key** exists only once and never changes.

::: What would be a bad primary key?
? Name · Weight · date of arrival · ID
= the first three: all of them may occur twice, and weight changes every day
:::

## Two tables instead of one big one

For each animal there's also who brought it in: name, phone number. If one person brings five animals, his number's in there five times, and if it changes, you're sure to forget one. So: a second table **Finders** with its own ID, and in *Patients* only a **FinderID**. This is called a **foreign key**.

## Your hospital

Design two tables for something you know: a library, a sports club, a second-hand shop. At least 8 records and 5 fields. Write five questions in English, and swap them with someone. Each writes the SQL and does it by hand with the table. At least one question should be answered differently by AND and OR.
