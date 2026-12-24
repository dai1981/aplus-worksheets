## Whale watching with a question

Every winter tens of thousands of humpbacks swim up the east coast. Volunteers sit on the headlands and write down what they see. One line per sighting, always the same columns. That's a table in a database.

**Table Sightings**

| ID | Place | Month | Whales | Calf |
| 1 | Byron Bay | 6 | 4 | no |
| 2 | Eden | 10 | 3 | yes |
| 3 | Hervey Bay | 8 | 9 | yes |
| 4 | Byron Bay | 7 | 12 | no |
| 5 | Eden | 11 | 2 | yes |
| 6 | Hervey Bay | 9 | 7 | yes |

::: Name it
? a) How many records? b) How many fields? c) What's the primary key?
= a) 6 (rows) b) 5 (columns) c) ID
:::

## Three lines are enough

```sql
SELECT Place, Whales
FROM Sightings
WHERE Whales > 7
```

::: What does it show?
= Hervey Bay 9, Byron Bay 12. The 7 isn't more than 7
:::

A good order for working it out: first **FROM** (which table?), then **WHERE** (put a tick at every row), and only at the end **SELECT** (which columns?).

::: Write the question
? a) everything about Eden b) places with a calf after July c) sightings from Eden or Byron Bay
= a) `SELECT * FROM Sightings WHERE Place = 'Eden'` b) *SELECT Place FROM Sightings WHERE Calf = 'yes' AND Month > 7* c) *... WHERE Place = 'Eden' OR Place = 'Byron Bay'*
:::

::: How many rows does b) give?
IDs 2, 3, 5, 6
= 4, and Eden and Hervey Bay are both there twice. With *SELECT DISTINCT Place* only once each
:::

## Three mistakes people like to make

::: Repair it
? a) *SELECT Place FROM Sightings WHERE Place = Eden* b) *WHERE Place = 'Eden' AND 'Byron Bay'* c) *WHERE Month >= 6 OR Month <= 8* (it's supposed to be winter)
= a) quotes round 'Eden' b) say it in full both times, and with OR c) AND. With OR it's true for **every** month
:::

## A bit more like this?

*LIKE '%Bay'*: ends in Bay. *ORDER BY Whales DESC*: the most first. And counting:

```sql
SELECT Place, SUM(Whales)
FROM Sightings
GROUP BY Place
```

::: What comes out?
= Byron Bay 16, Eden 5, Hervey Bay 16
:::

## Two tables talk

**Places:** *Place, State, Latitude*. In *Sightings* you don't have to write the state every time. If you do need it:

```sql
SELECT Sightings.Month, Places.State
FROM Sightings, Places
WHERE Sightings.Place = Places.Place
AND Whales > 8
```

The third line's the bridge. Without it, **each** sighting would be paired with **each** place: 6 × 3 = 18 rows of nonsense.

## The same thing in Python

```py
s = [["Byron Bay", 6, 4], ["Eden", 10, 3], ["Hervey Bay", 8, 9], ["Byron Bay", 7, 12]]
print([r[0] for r in s if r[2] > 7])
---
['Hervey Bay', 'Byron Bay']
```

::: Then what's a database for?
= millions of rows, many people at the same time, access rights, and you say **what** you want, not **how** to look for it
:::

## Changing things

*INSERT INTO*, *UPDATE ... SET*, *DELETE FROM*. Careful: *DELETE FROM Sightings* without WHERE deletes **everything**. Professionals first write a SELECT with the same WHERE and look at what would be hit.

## Your headland

Observe something for a week: birds at the feeder, utes at the crossing, late buses. At least 25 records with 5 fields. Think beforehand: which values are allowed (one spelling!)? Then write six queries, from easy to hard, at least one with GROUP BY, and give your class the questions as a quiz.
