## A table with strict order

A paper list allows everything: "Rex, dog, about 5?" A **database** does not. Every column has a fixed type, and every row is complete. That is why it can answer questions in a blink, even with millions of rows.

**Pets**

| id | name | kind | age |
| 1 | Rex | dog | 5 |
| 2 | Momo | cat | 2 |
| 3 | Kiwi | bird | 1 |
| 4 | Bella | dog | 9 |
| 5 | Luna | cat | 7 |

- A row is a **record**: all about *one* animal. Here there are 5.
- A column is a **field**: *one* property of all. Here there are 4.
- *id* is the **primary key**: it is different in each row.

::: Why not take the name as the key?
? What goes wrong?
= One day a second Luna comes. Then nobody knows which one is meant. That is why there are student numbers, order numbers, license plates.
:::

## SQL: ask in three words

**SELECT** *which columns* **FROM** *which table* **WHERE** *which rows*

```sql
SELECT name, age
FROM Pets
WHERE kind = 'dog'
---
Rex, 5
Bella, 9
```

**How to read it as the computer does:** begin with FROM (get the table), then WHERE (cross out rows), and SELECT last (keep only some columns). With a pencil on paper that never fails.

| In SQL | Meaning |
| `*` | all columns |
| `=` | equal (only one sign, not two as in Python) |
| `<>` | not equal |
| `'cat'` | text in single quotation marks |
| `7` | numbers without them |

::: Do it by hand
? SELECT name FROM Pets WHERE age > 4
Rex 5 yes, Momo 2 no, Kiwi 1 no, Bella 9 yes, Luna 7 yes
= Rex, Bella, Luna
:::

## AND makes it smaller, OR makes it larger

```sql
SELECT name FROM Pets
WHERE kind = 'dog' AND age > 6
---
Bella
```

```sql
SELECT name FROM Pets
WHERE kind = 'dog' OR age > 6
---
Rex
Bella
Luna
```

::: The trap from everyday language
? "Give me the cats **and** the birds." Which word belongs in the query?
No animal is a cat *and* a bird at the same time. AND would give an empty result.
= OR: WHERE kind = 'cat' **OR** kind = 'bird'
:::

::: And another one
? What is wrong with WHERE kind = 'cat' OR 'bird'?
= After OR there must be a complete condition again. (You know the same mistake from Python.)
:::

## Put it in order

```sql
SELECT name, age FROM Pets
WHERE kind <> 'bird'
ORDER BY age DESC
---
Bella, 9
Luna, 7
Rex, 5
Momo, 2
```

ASC goes up (A to Z, small to large), and DESC goes down. Without ORDER BY you may not rely on any order.

## Count and calculate

```sql
SELECT COUNT(*) FROM Pets
WHERE age < 6
---
3
```

```sql
SELECT AVG(age) FROM Pets
WHERE kind = 'cat'
---
4.5
```

## Good fields, bad fields

::: Improve this table
? Fields: *name* ("Lea Kurz"), *address* ("Oak St 5, 02134 Boston"), *age* (13). What would you change?
Can you sort by last name? Search by city? What about the age next year?
= Split up: first name, last name, street, zip code, city. And save the **date of birth** instead of the age, for it never becomes wrong.
:::

Zip codes and phone numbers are saved as *text*. Otherwise 02134 loses its zero.

**Validation** checks at the input: the age must be from 0 to 40; the date must exist; the kind must come from a list. But it cannot find everything: if somebody types 5 instead of 6, both are *possible*.

## Two tables instead of one

Rex and Bella belong to Mr. Hill. If his phone number stands in both rows and he gets a new one, you must change it twice. And you will forget one of them! Better:

**Owners:** id 1, Hill, 555-0142. **Pets:** … Rex, *owner* 1; Bella, *owner* 1.

The number 1 in Pets points to the row in Owners. It is called a **foreign key**. Every fact stands in only *one* place.

**Write queries for these questions:** (1) all about the cats, (2) only the names of all animals, from A to Z, (3) the names of dogs under 6, (4) how many birds are there? Do them by hand first. *(3: SELECT name FROM Pets WHERE kind = 'dog' AND age < 6 → Rex)*
