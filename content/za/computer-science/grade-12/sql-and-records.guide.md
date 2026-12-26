## Two languages for the same question

In Access you can look at every query in two ways: as a **grid** (*Design View*) and as **text** (*SQL View*). The questions above use the text, the CAT exam the grid. If you can go from one to the other you have understood what a query does.

```sql
SELECT Surname, Balance
FROM Clients
WHERE Province = "Limpopo" AND Balance > 500
ORDER BY Balance DESC;
```

| Text | In the grid |
| SELECT Surname, Balance | fields with a tick at *Show* |
| FROM Clients | the table at the top |
| WHERE … AND … | criteria in the *same* row |
| WHERE … OR … | criteria in *different* rows |
| ORDER BY … DESC | *Sort: Descending* |

::: Translate into words
= “Show the surnames and balances of all the clients from Limpopo who owe more than R500, the highest amount first.”
:::

## Criteria for matric

| You are looking for | Write |
| everything beginning with Ma | Like "Ma*" |
| four letters, beginning with J | Like "J???" |
| nothing entered | Is Null |
| not from Durban | Not "Durban" |
| from 1 to 31 March 2026 | Between #2026/03/01# And #2026/03/31# |

`*` stands for as many characters as you like, `?` for exactly one. Dates stand between `#`, text in `"`, numbers without anything.

::: Spot the mistake
? `Surname = "Ma*"` brings up no records at all.
Without *Like* Access looks for someone whose surname really has a star in it.
= Like "Ma*"
:::

::: Is Null or zero?
? The field *Paid* is empty for Vusi and contains 0 for Elna. Whom does *Is Null* find?
= only Vusi. Zero is a value; empty means that nobody has entered anything.
:::

## OR is a trap

*“Learners from Soweto or Alexandra who are in Grade 12.”* In the grid you must repeat Grade 12 in **both** rows:

| | Town | Grade |
| Criteria | "Soweto" | 12 |
| or | "Alexandra" | 12 |

If you leave out the second 12, you get *all* the learners from Alexandra. In SQL you need brackets for this: `(Town = "Soweto" OR Town = "Alexandra") AND Grade = 12`.

## Calculate in a query, count in a report

- New field: `VAT: [Price]*0,15` or `Age: Year(Date())-Year([Born])`. Whether Access wants 0,15 or 0.15 depends on the settings of Windows; try it out.
- In the **report**: *Group & Sort*, then `=Sum([Amount])`, `=Count([Surname])` in the *Group Footer*, and the grand total in the *Report Footer*.

::: Where does it go?
? The number of learners must appear below *each* school, and at the very end the number of all of them.
= the first one in the group footer, the second in the report footer
:::

## Good records, bad records

A record is only as good as its entry. *JHB, Jhb, Johannesburg, Joburg*: four towns for a computer, one for you. A **combo box** or a validation rule such as `In ("Johannesburg", "Durban")` prevents this. And one kind of information per field: *“Dube, Sipho, 082 …”* in one cell can never again be sorted cleanly.

## CRUD, and the word you must not mix up

The set above also contains INSERT, UPDATE and DELETE. That is genuine SQL and belongs to *Information Technology*; in CAT you type into the table or form. One thing is worth taking along: `DELETE FROM Clients;` **without a WHERE** deletes everybody. Computers do not ask whether you meant it.

::: Careful
? What does `UPDATE Clients SET Balance = 0;` do?
= It sets the balance of *all* the clients to 0, for there is no WHERE.
:::

## Checking before you hand in

Count: does the number of records look reasonable? Read *one* record and check each condition with your finger. Is the field that was only needed for the criteria still showing, although it was not asked for? Have you saved the query under **exactly** the name in the question?

## Twenty questions

Each person writes a query in ordinary words about the same table, for example the residents of a hostel or the players of a club: *Who … but not … and since when …?* The slips go into a cap. Draw one, build it in the grid, look at the SQL text, and read it aloud *as text* to the group. Can they guess the original sentence? If they arrive at a different one you have found a mistake that would have cost marks in Paper 1, and it was free.
