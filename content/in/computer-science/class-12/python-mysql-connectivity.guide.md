## The boy at the tea stall

You sit in the office on the third floor; the tea is made below. A boy runs back and forth. You tell him what you want, he goes, he brings the glasses. He does not cook, and you do not run. In our chapter Python sits in the office, MySQL stands at the stove, and the boy is the **cursor**.

## Six steps, always the same

```py norun
import mysql.connector as sql
con = sql.connect(host="localhost",
    user="root", password="tiger",
    database="mela")
cur = con.cursor()
cur.execute("SELECT * FROM stall")
for row in cur.fetchall():
    print(row)
con.close()
```

1. Import the module.
2. `connect` opens the line: host, user, password, database.
3. `cursor` calls the boy.
4. `execute` gives him **one** order in SQL.
5. Fetch the result, or `commit` the change.
6. Close.

!flow Python program ; Cursor: execute ; MySQL server ; Cursor: fetch | The order goes down, the rows come back up

In the examination there are often four gaps in just this program. Write it by heart three times and you have them.

## Fetching: how many glasses?

| Call | Gives | Nothing left |
| `fetchone()` | one tuple | None |
| `fetchmany(n)` | a list of up to n tuples | [] |
| `fetchall()` | a list of all remaining tuples | [] |

“Remaining” is the important word. The cursor remembers what has already been brought.

::: Counting the rest
? A query finds 8 rows. After `fetchone()` and `fetchmany(3)` comes `fetchall()`. How many rows does it bring?
1 + 3 = 4 have been collected.
= 4
:::

`rowcount` (no brackets, for it is an attribute) tells how many rows the last command found or changed.

A row is a **tuple**: `row[0]` is the first column. If you ask `SELECT name FROM stall`, you get `('Gita',)`, with a comma, and the name itself is `row[0]`.

## Changes must be sealed

INSERT, UPDATE and DELETE alter the table, but at first only provisionally. `con.commit()` makes it permanent. It belongs to the **connection**, not to the cursor. If you forget it, the program runs without an error, and tomorrow the row is not there. SELECT needs no commit.

::: Find the gap
? `cur.execute("UPDATE stall SET price = 160 WHERE sno = 5")`, then `con.close()`. What is missing, and what is the result?
The change was not confirmed.
= con.commit() before closing; otherwise the old price remains
:::

## Values from the user: %s or format

The syllabus names two ways.

```py norun
n = int(input("Stall number: "))
q = "SELECT * FROM stall WHERE sno = %s"
cur.execute(q, (n,))

p = "SELECT * FROM stall WHERE sno = {}"
cur.execute(p.format(n))
```

With `%s` the values come **separately, as a tuple**. For a single value, remember the comma: `(n,)`. Never put quotes around `%s`; the module does that itself.

With `format` you build the string yourself, and for text you need the quotes: `"… WHERE name = '{}'".format(x)`.

::: Why one of them is safer
? The user types `' OR '1'='1` as a name. What happens in each case?
With format the condition becomes: name = '' OR '1'='1'. The second part is always true.
With %s the whole input is treated as one strange name.
= format shows or deletes *all* rows (SQL injection); %s finds nothing
:::

For the board both are right. In the project, use `%s`.

## Insert and count: a function of the kind that is asked

```py norun
def add_stall(sno, name, price):
    con = sql.connect(host="localhost",
        user="root", password="tiger",
        database="mela")
    cur = con.cursor()
    q = """INSERT INTO stall
           (sno, name, price)
           VALUES (%s, %s, %s)"""
    cur.execute(q, (sno, name, price))
    con.commit()
    print(cur.rowcount, "row added")
    con.close()
```

Three values, three `%s`, three elements in the tuple. If the numbers do not agree, there is an error.

## When it will not run

| Message | Cause |
| ModuleNotFoundError | connector not installed: `pip install mysql-connector-python` |
| Access denied | user or password wrong |
| Can’t connect to MySQL server | the server is not running |
| Unknown database | create it first, or check the spelling |
| Unread result found | a SELECT was not fetched before the next execute |

Put the connection into `try … except`, and your project will survive the viva even if the server is asleep.

## Without a server at home

Python carries a tiny database with it: `sqlite3`. `connect("mela.db")`, `cursor`, `execute`, `fetchall` and `commit` are the same words, only the placeholder is `?` instead of `%s`. You can practise the whole flow with it. For the examination write MySQL.

## The project that everybody needs

Eight marks lie in the project, three in the viva. Choose something for which somebody is really waiting: the blood donors of your colony, the lending of cricket kits, the medicines of your grandmother. Menu, five functions (add, show, search, change, delete), one table to begin with. Let the user test it for a week. The sentence “We changed the search because my aunt could not find anything” is worth more in the viva than a tenth function.
