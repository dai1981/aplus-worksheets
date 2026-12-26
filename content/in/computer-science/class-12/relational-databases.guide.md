## The register that contradicted itself

The clerk of a health centre writes down for each visit: name, village, phone, date, complaint. Savitri has been there eleven times. Her phone number therefore stands there eleven times, twice wrongly written and four times out of date. Which one is right? This is called **redundancy** (the same thing more than once) and **inconsistency** (it does not agree). A **database** is the cure: patients in one table, visits in another, and between them a number.

A **DBMS** such as MySQL manages this: it stores, searches, protects, and lets many people work at once.

## The words of the trade

The table **Patient**:

| pid | name | village |
| 11 | Savitri | Sonapur |
| 12 | Yusuf | Rampur |
| 13 | Anita | Sonapur |
| 14 | Yusuf | Belwa |

| Word | Means | Here |
| relation | the table | Patient |
| attribute | a column | village |
| tuple | a row | (12, Yusuf, Rampur) |
| domain | which values are allowed | pid: whole numbers above 0 |
| degree | number of **attributes** | 3 |
| cardinality | number of **tuples** | 4 |

Do not count the heading. Memory aid: **d**egree goes **d**own the columns’ heads, the **c**ardinality **c**ounts the people.

::: After the changes
? In Patient one row is deleted, three are added, and a column “phone” is appended. Give degree and cardinality.
Columns: 3 + 1 = 4.
Rows: 4 − 1 + 3 = 6.
= degree 4, cardinality 6
:::

The order of rows and columns has no meaning in a relation. No two tuples are completely alike.

## Keys: who are you?

- **Candidate key**: every attribute (or group) that could identify a tuple clearly.
- **Primary key**: the candidate that has been chosen. Never NULL, never twice.
- **Alternate key**: the candidates that were not chosen.
- **Foreign key**: an attribute that refers to the primary key of another table.

::: Sort the candidates
? Table Student: admno, rollno_in_class, name, aadhaar. All students of a school with many classes. Which are candidate keys? Which would you choose?
There is a roll number 7 in every class. Names repeat.
admno and aadhaar are different for everybody.
= candidates: admno, aadhaar; primary key: admno, for an Aadhaar number should not be used where it is not needed. aadhaar is then the alternate key
:::

If you are asked for the candidate keys from *data that are shown*, do not only look at whether the values happen to be different. Ask whether they always must be.

A primary key may consist of two attributes: in a table of marks neither the student alone nor the subject alone is unique, but the pair is. A table can have only **one** primary key, yet that one can have several columns.

## The foreign key at work

The table **Visit**:

| vno | pid | complaint |
| 501 | 11 | fever |
| 502 | 13 | cough |
| 503 | 11 | check-up |

`Visit.pid` refers to `Patient.pid`. Savitri’s phone number now stands in exactly one place. And the DBMS watches over it:

::: Allowed or refused?
? (a) Insert the visit (504, 99, cold). (b) Delete patient 11. (c) Insert a second visit for 13.
(a) There is no patient 99. (b) Visits 501 and 503 would point into the void.
(c) A foreign key may occur as often as it likes.
= (a) refused, (b) refused as long as the visits exist, (c) allowed
:::

This is called **referential integrity**. Patient is here the parent, Visit the child.

| | Primary key | Foreign key |
| NULL allowed? | no | yes, as a rule |
| Repetition? | no | yes |
| How many for each table? | one | several |

## Statements for the last five minutes

- “Degree is the number of rows.” False. It is that of the columns.
- “Every table must have a foreign key.” False. It needs one only if it refers to another.
- “An alternate key is a spare in case the primary key gets lost.” False. It is a candidate that was not chosen.
- “Two tuples can have the same name.” True. This is why the name is no key.
- “The domain is the web address.” Not here. It is the set of allowed values.

## Design one on paper

Think of the school library: books, members, loans. Draw three tables with their attributes, underline the primary keys, and draw an arrow from each foreign key to where it points. Now the test by a grumpy librarian: Can the same member borrow the same book twice in a year? Can two copies of one book be told apart? If your design says no, a column or a key is still missing. This half hour with a pencil saves days in the project.
