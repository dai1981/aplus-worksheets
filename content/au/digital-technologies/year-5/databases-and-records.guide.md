## Lost property, week 9

37 jumpers, 14 hats, 22 drink bottles and one single flipper. The office has had enough: every item gets a line in a **database**.

| ID | Item | Colour | Name_in_it | Week |
| 101 | jumper | navy | yes | 7 |
| 102 | hat | navy | no | 8 |
| 103 | bottle | pink | yes | 8 |
| 104 | jumper | navy | no | 9 |
| 105 | jumper | grey | yes | 9 |

- One **line** = one **record** = everything about **one** thing.
- One **column** = one **field** = the same question for everything.

::: How many?
? How many records? How many fields?
= 5 records, 5 fields. (The headings aren't a record.)
:::

## Ask precisely

Not *"Have you got my jumper?"* but: **Item = jumper AND Colour = navy AND Name_in_it = no**.

::: Which records?
= Only 104. **AND** makes the pile smaller
:::

::: And with OR?
? *Item = hat OR Item = bottle*
= 102 and 103. **OR** makes the pile bigger
:::

::: Tricky!
? *"Show me hats and bottles,"* you say. Why does *Item = hat AND Item = bottle* find nothing?
= No single thing is both a hat **and** a bottle. The computer checks each line by itself. You mean OR
:::

## Why does everything have an ID?

104 and another navy jumper without a name look exactly the same in the table. The number makes sure that each one exists **only once**. You've got one like that as well: on your library card.

## Neat or messy

::: Why does the search *Colour = navy* find too little?
? Entries: *navy · Navy blue · dark blue · nvay*
= Four spellings for the same thing. Use a list to choose from instead of free typing
:::

Decide for every field what may go in: **text**, a **number**, **yes/no**, a **date**.

::: Which type?
? a) Week b) Name_in_it c) Item d) phone number
= a) number b) yes/no c) text d) text! You don't calculate with it, and the 0 at the front would disappear
:::

## Sort or search?

**Sorting** puts everything in a different order (oldest first). **Searching** shows only part of it. Nothing gets deleted with either of them.

## What doesn't belong in it?

Somebody suggests: *Let's write down which child is always losing things.* Stop! That's personal. Is it needed to give back a jumper? No. Then it stays out. Whoever collects data collects only what's necessary, and says what for.

## Your collection

Shells, books, footy cards, insects in the garden: at least 12 records, 5 fields, one of them an ID. Think up three questions: one with AND, one with OR, and one that **can't** be answered with your fields. Which field is missing for the third one?
