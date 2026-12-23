## One tool for sixty and for sixty million

If you want to find a friend’s birthday in your phone, you scroll. If the DVLA wants to find one car among some forty million, nobody scrolls. They ask a question in a language that is over fifty years old and hardly has any grammar: **SQL**.

Table **Boats**, from a hire firm on the Norfolk Broads:

| BoatID | Name | Type | Berths | Price | Diesel |
| 1 | Kingfisher | cruiser | 6 | 95 | True |
| 2 | Bittern | dinghy | 2 | 30 | False |
| 3 | Marsh Harrier | cruiser | 4 | 80 | True |
| 4 | Otter | canoe | 2 | 18 | False |
| 5 | Swallowtail | dinghy | 4 | 45 | False |
| 6 | Avocet | cruiser | 8 | 120 | True |

## A question in three lines

```sql
SELECT Name, Price
FROM Boats
WHERE Type = 'cruiser'
```

Read it as: *Show me name and price, from the boats, where the type is cruiser.*

**Think in another order than you write!** First FROM (which table?), then WHERE (which *rows* stay?), and only then SELECT (which *columns* do I want to see?).

::: What comes out?
= Kingfisher 95, Marsh Harrier 80, Avocet 120
:::

::: Rows or columns?
? What does `SELECT *` mean? And what if WHERE is missing?
= All the columns. All the rows
:::

## AND, OR, and brackets

::: Name the boats
? a) `WHERE Berths >= 4 AND Price < 90` b) `WHERE Type = 'canoe' OR Price > 100` c) `WHERE NOT Diesel = True AND Berths > 2`
= a) Marsh Harrier, Swallowtail b) Otter, Avocet c) Swallowtail
:::

A customer wants *"a dinghy or a canoe for under £40"*.

```sql
SELECT Name FROM Boats
WHERE (Type = 'dinghy' OR Type = 'canoe') AND Price < 40
```

::: Why the brackets?
? Without them AND comes first, as × comes before +. What would come out then?
All dinghies at any price, plus canoes under 40
= Bittern, Swallowtail, Otter. Swallowtail costs 45, though: too dear
:::

## Put in order

`ORDER BY Price DESC`: from high to low. Without DESC (or with ASC) from low to high.

::: The cheapest three first
? `SELECT Name FROM Boats ORDER BY Price`. What are the first three?
= Otter 18, Bittern 30, Swallowtail 45
:::

## Searching with a gap

`LIKE` with `%` stands for "anything at all".

::: Which boats?
? a) `Name LIKE 'K%'` b) `Name LIKE '%er%'`
Kingfish**er**, Bitt**er**n, Marsh Harri**er**, Ott**er**
= a) Kingfisher b) Kingfisher, Bittern, Marsh Harrier, Otter
:::

## Text in quotation marks, numbers without

::: Find the mistake
? a) `WHERE Type = cruiser` b) `WHERE Price > '90'` c) `SELECT Name WHERE Price < 50 FROM Boats`
= a) quotation marks missing b) then it may compare as text, not as a number c) wrong order: SELECT … FROM … WHERE
:::

## Why two tables are better than one

In the list of bookings somebody writes the customer’s address with each booking. Mrs Hall books 9 times, then moves house. 9 changes, and one is forgotten.

Better: **Customers** (CustomerID, Name, Address) and **Bookings** (BookingID, *CustomerID*, *BoatID*, Date).

- **Primary key**: makes a row unmistakable (CustomerID in *Customers*).
- **Foreign key**: the same number used in another table to point to it.

::: How many changes now?
= One. The bookings only know "customer 7"
:::

::: Would this do as a primary key?
? a) name of the boat b) registration of a car c) date of the booking
= a) no: tomorrow there may be a second *Otter* b) yes c) no
:::

## Little Bobby Tables

What if somebody types something like `x' OR '1'='1` into the name box of a website? If the program simply sticks this into the SQL, the condition becomes true for **every** row, and the whole table pours out. This is an **SQL injection**. Good programs keep input and command strictly apart, and check what comes in. It is one of the oldest tricks, and still it works far too often.
