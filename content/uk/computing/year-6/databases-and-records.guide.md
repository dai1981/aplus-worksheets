## The lost cat

At the animal home in Dundee someone rings up: "I’ve lost my cat. She’s black, and she has a white paw!" There are 60 animals. The keeper does not run from cage to cage. She types.

| ID | Name | Kind | Colour | Age | Arrived |
| 1 | Biscuit | dog | brown | 4 | 02/11 |
| 2 | Minnie | cat | black | 2 | 05/11 |
| 3 | Socks | cat | black | 7 | 09/11 |
| 4 | Rolo | rabbit | brown | 1 | 09/11 |
| 5 | Ziggy | cat | ginger | 3 | 12/11 |
| 6 | Duke | dog | black | 9 | 15/11 |

::: Ask the table
? a) Kind = cat AND Colour = black b) Kind = cat OR Colour = black c) Age > 5 d) Kind = dog AND Age > 5
a) 2, 3 b) cats 2, 3, 5, and the black dog 6 c) 3, 6 d) 6
= a) Minnie, Socks b) Minnie, Socks, Ziggy, Duke c) Socks, Duke d) Duke
:::

**AND makes the list shorter. OR makes it longer.** In everyday life we often say it the other way round: "Show me the cats *and* the dogs." In a database you must say: Kind = cat **OR** Kind = dog. No animal is both!

## Record, field, table

- **Record**: a row; everything about *one* animal. Think of a card in a card box.
- **Field**: a column; the *same* fact about each animal.

::: How many?
? How many records and how many fields has the table?
= 6 records, 6 fields. (The line at the top with the names is not a record)
:::

## Why does every animal need a number?

Next week a second Biscuit arrives. Who gets the tablets? A **key** is a field in which nothing appears twice. Your hospital has a number for you, the library has one, the football club has one.

::: Which would make a good key?
? a) surname b) birthday c) library card number d) hair colour
= c). Two people can share a surname or a birthday
:::

## Neat in, neat out

::: What will the search *Kind = cat* miss?
? The entries: *cat, Cat, kitten, cta, cat*
= At least *kitten* and *cta*. (Some programs treat *Cat* like *cat*, some don’t)
:::

So good databases do not let you type what you like. You get a **list to choose from**. And the age field takes only **numbers**.

::: Which type?
? a) phone number b) price c) date of birth d) *has been to the vet*
= a) text! Otherwise the first 0 gets lost: 07700 becomes 7700. b) number c) date d) yes/no
:::

## Sort, filter, or both?

- **Sort**: everything stays, in another order.
- **Filter**: only what fits stays.

::: What do you need?
? a) Who has been waiting longest? b) All the rabbits. c) The youngest dog.
= a) sort by *Arrived* b) filter c) filter by dog, then sort by age
:::

## Cards or a computer?

With 20 cards in a box you are just as quick. With 20,000 you are not. And there is a second thing: cards can lie in **one** order only. If they are sorted by name, then looking for colour is no fun at all. A database can do it any way round.

::: Where are you a record?
= School register, doctor, dentist, library, swimming club …
:::

## People have rights

If somebody keeps data about people, there are rules in the UK. They may collect only what they **need**, they must keep it **safe**, and you may ask to **see** what is stored about you.

::: Necessary or nosy?
? A swimming club wants to know: name, date of birth, a phone number for emergencies, what your parents earn.
= The last one is none of its business
:::
