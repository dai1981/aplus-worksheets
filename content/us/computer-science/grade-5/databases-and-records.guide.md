## A place for everything

Your phone knows 200 contacts. A library knows 80,000 books. How do they find one of them in a blink? With order! A **database** is a collection of facts that is sorted so well that you can ask it questions.

| Name | Animal | Age | Color |
| Rex | dog | 3 | white |
| Luna | cat | 5 | white |
| Leo | dog | 7 | black |
| Bella | dog | 4 | brown |
| Pip | hamster | 2 | white |

- A **record** is one row: all about *one* thing. (Think of an index card.)
- A **field** is one column: *the same fact* about all things.
- The first row has the names of the fields. It is not a record.

::: Count
? How many records and fields are there? What stands in the field *Age* of the record *Leo*?
= 5 records, 4 fields; 7
:::

## Asking questions

A question to a database is called a **query**.

::: One condition
? *Animal = dog*. Which records match? And *Age > 4*?
Go down **one** column with your finger and ask at each row: true or false?
= Rex, Leo, Bella. Luna and Leo.
:::

Is Bella in the second list? She is 4. *Greater than 4* does not include 4.

### AND makes the list shorter

*Animal = dog AND Age > 3:* both must be true.

| Name | dog? | Age > 3? | both? |
| Rex | yes | no | no |
| Luna | no | yes | no |
| Leo | yes | yes | **yes** |
| Bella | yes | yes | **yes** |
| Pip | no | no | no |

### OR makes the list longer

*Color = white OR Animal = dog:* one is enough. Rex (both!), Luna, Leo, Bella, Pip. Here even all five.

::: AND or OR?
? You look for a pet for a small apartment: "a hamster or a cat, and not older than 3." Write the query.
= (Animal = hamster OR Animal = cat) AND Age < 4. Only Pip is left.
:::

## Sorting

You can sort the table by any field. *By Age, smallest first:* Pip, Rex, Bella, Luna, Leo. The facts do not change, only their order. Be careful to sort **whole rows** together. If you sort only the column *Age*, suddenly Rex is 2 years old!

::: Text or number?
? Ages are stored as *text*: "10," "9," "2." How will the computer sort them?
It compares the first character, like letters in a dictionary: 1, then 2, then 9.
= 10, 2, 9. That is why the *type* of a field matters.
:::

## Choose good fields

| Not so good | Better | Why? |
| Name: "Ana Diaz" | First name, Last name | now you can sort by last name |
| Age: 10 | Birthday | the age is wrong next year |
| "yes," "Y," "sure" | a box to check | otherwise you miss some |

**A special field: the ID.** In a school there may be two girls called Emma Brown. So each one gets a number that nobody else has. This is the **primary key**.

## What kind of data?

- *text:* name, color
- *number:* age, weight
- *date:* birthday
- *yes/no:* vaccinated?

A **phone number** is stored as text, although it has only digits. Do you ever add two phone numbers? And a number would lose the 0 at the front.

## Tidy or messy?

::: Spot the mistakes
? *Luna, cat, 5, white · luna, Cat, 5, white · Tom, cat, 400, black · Max, , 3, brown*
Look for: twice the same, impossible, empty.
= Luna is in it twice. A cat of 400 years is a typing mistake. The animal of Max is missing.
:::

Databases help: they can refuse an age over 40 or an empty field. This is called **validation**. It finds what is *impossible*, but not what is only *wrong*: if you type 6 instead of 5, nobody notices.

## Who may look?

The nurse may see your allergies, and the librarian may not. The more a database knows, the more important it is **who** may ask. Which databases are you in? School, doctor, library, a game? What does each one really *need* to know?

## Build one

Interview ten people: first name, birthday month, favorite food, number of siblings, likes winter (yes/no). Then make up three questions: one with *one* condition, one with *AND*, one with *OR*. Which chart would you draw from it?
