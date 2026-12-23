## A spreadsheet that grew

A vet has kept everything in one table for years.

| Visit | Date | Owner | Phone | Pets (type) | Treatment, cost |
| 1 | 3 May | Hughes | 0151 … 21 | Rex (dog), Tib (cat) | jab 30, check-up 25 |
| 2 | 9 May | Shah | 0151 … 87 | Kiki (parrot) | claws 12 |
| 3 | 20 May | Hughes | 0151 … 21 | Rex (dog) | teeth 90 |

::: What goes wrong? Look for the three *anomalies*
= **Update**: the Hughes family gets a new number, so it has to be changed in two places. **Insertion**: a new client without a visit can’t be entered. **Deletion**: if we delete visit 2, Mr Shah’s phone number is gone too
:::

## Three steps, and at each one a question

### 1NF: is there only *one* value in each cell?

Every cell atomic, no repeating groups, a primary key. Make a row for each pet and visit.

VisitPet (**VisitID**, **PetID**, Date, OwnerID, OwnerPhone, PetName, Type, Treatment, Cost)

The key is **composite**: only both together make a row unmistakable.

### 2NF: does everything depend on the *whole* key?

- PetName, Type → depend only on PetID. **Partial dependency!** Out.
- Date → depends only on VisitID. Out.
- Treatment → needs both. Stays.

### 3NF: does anything depend on something that *isn’t* a key?

- OwnerPhone → depends on OwnerID, and only by way of that on the pet. **Transitive dependency.** Out.
- Cost → depends on Treatment. Out.

::: The sentence for remembering it
= *Every attribute depends on the key, the whole key, and nothing but the key.* (1NF, 2NF, 3NF)
:::

!net Owner=70,40,Owner Pet=190,40,Pet VisitPet=310,110,VisitPet Visit=400,40,Visit Treat=190,170,Treatment Owner-Pet Pet-VisitPet Visit-VisitPet Treat-VisitPet 450x200 | An owner has many pets, a visit many pets, a pet many visits

::: Why is there a table in the middle?
= Between *Pet* and *Visit* there is a **many-to-many** relationship. You can’t store that directly. A link table turns it into two one-to-many ones
:::

## SQL across several tables

```sql
SELECT Pet.Name, Visit.Date
FROM Pet
INNER JOIN VisitPet ON Pet.PetID = VisitPet.PetID
INNER JOIN Visit ON Visit.VisitID = VisitPet.VisitID
WHERE Pet.Type = 'dog'
ORDER BY Visit.Date DESC
```

::: Read it aloud
= "Name and date of all visits of dogs, the latest first." Each JOIN follows a foreign key to its home
:::

::: Write it
? a) Put in a new treatment "X-ray" for 75. b) All claw treatments now cost 14. c) Delete visit 2.
= a) `INSERT INTO Treatment (Name, Cost) VALUES ('X-ray', 75)` b) `UPDATE Treatment SET Cost = 14 WHERE Name = 'claws'` c) `DELETE FROM Visit WHERE VisitID = 2`. Forget the WHERE in b or c, and it hits *all* rows
:::

**Referential integrity**: a foreign key may not point into empty space. If visit 2 is deleted, the rows in VisitPet that refer to it must go as well (*cascade*), or the database refuses.

## A transaction: all or nothing

You move £50 from A to B. After the taking away and before the adding, the power goes.

| | Means | Here |
| **A**tomicity | all or nothing | the £50 are back with A |
| **C**onsistency | from one valid state to another | the total is the same |
| **I**solation | as if everyone were alone | nobody sees the half-way state |
| **D**urability | what is done stays done | it survives the next power cut |

::: Two clerks, one seat
? Both see "seat 12 free". Both sell.
= **Record locking**: whoever comes first locks the record; the other has to wait, and then sees "taken". Danger: A has locked 12 and wants 13, B has 13 and wants 12. Both wait for ever: **deadlock**
:::

## Indexing

::: Why not index every field?
? An index is like the one at the back of a book.
= Searching becomes far quicker. But the index takes up room, and with *each* change it must be brought up to date. So index only what is often searched for (secondary key), for instance the surname
:::
