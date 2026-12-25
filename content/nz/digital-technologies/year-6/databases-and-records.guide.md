## The library's memory

Your library has thousands of books and does not mix them up. Behind the desk is a **database**. This is a tiny one, for a tramping club that lends out gear:

| Item | Size | Weight (g) | Lent out |
| tent | 2 people | 2100 | yes |
| tent | 4 people | 3900 | no |
| raincoat | M | 450 | no |
| raincoat | S | 380 | yes |
| sleeping bag | M | 1200 | no |

- A **record** is one row: everything about one thing.
- A **field** is one column: the same question about every thing.

::: Count
? How many records and how many fields are there?
= 5 records (the headings do not count) and 4 fields
:::

## Searching: a sieve with a rule

*Weight < 1000* lets through only the light things.

::: Hold up the sieve
? Which records come through?
= The two raincoats
? *Lent out = no*
= The big tent, the M raincoat and the sleeping bag
:::

## AND makes it fewer, OR makes it more

::: Two rules
? *Item = raincoat AND Lent out = no*
= Only one: the M raincoat. Both things have to be true **in the same row**
? *Item = raincoat OR Lent out = no*
= Four: both raincoats, the big tent and the sleeping bag. The M raincoat fits twice but is counted once
:::

People say "and" when they mean *or*. "Show me the tents and the raincoats" is *Item = tent **OR** Item = raincoat*. No thing is a tent and a raincoat at once. With AND the answer would be empty.

## Dirty data

Somebody typed *Raincoat*, somebody *rain coat*, and somebody *jacket*. Now *Item = raincoat* does not find everything. The computer is not stupid. It is exact.

::: Mend the form
? How can a form stop this?
= Let people choose from a list instead of typing. For weight, allow only numbers
:::

It matters which **type** a field has. If weight is stored as text, then 1200 comes before 380 when you sort, because "1" comes before "3".

## Two records, one name

There are two girls called Aroha Smith in the club. Whose raincoat is it? For this, a database gives each record a number that nobody else has: member 41 and member 87. Your library card has one of these.

## Should it be in there?

| Field | Does the club need it? |
| name and phone | yes, if a tent does not come back |
| size | yes |
| what the family earns | no |
| medical notes | only for a trip, and only for the leader |

In New Zealand the Privacy Act says that people may collect only what they need, must keep it safe, and must show you what they hold about you if you ask.

## For families

Make a small database of something at your place: board games with number of players, time and age. Then ask questions of it: "Four players AND under 30 minutes?" As soon as your child says "We should have written down …", they have understood what designing fields means.
