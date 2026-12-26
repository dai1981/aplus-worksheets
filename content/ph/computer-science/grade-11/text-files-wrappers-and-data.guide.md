## The brownout test

Your store program runs perfectly. Then the light goes out. All variables lived in RAM; all sales of the day are gone. A program that should be useful must write to a **file**.

```java
FileWriter w = new FileWriter("stock.txt");
w.write("bigas 30\nsuka 12\n");
w.close();
FileWriter more = new FileWriter("stock.txt", true);
more.write("toyo 7\n");
more.close();
Scanner in = new Scanner(new File("stock.txt"));
int sum = 0;
while (in.hasNext()) {
  String item = in.next();
  int n = in.nextInt();
  sum += n;
}
in.close();
System.out.println(sum);
---
49
```

One little word decides: with `true`, the new text is **appended**. Without it, the old file is overwritten, and there is no question “Are you sure?”.

## Ask before you read

| Question | Then read with |
| `in.hasNext()` | `in.next()`: one word |
| `in.hasNextInt()` | `in.nextInt()`: one number |
| `in.hasNextLine()` | `in.nextLine()`: a whole line |

If you read without asking, a **NoSuchElementException** waits at the end of the file. For large files the guide also names `BufferedReader`; its `readLine()` gives `null` when nothing is left.

## Text that looks like a number

In a file everything is text. `"12" + "7"` is `"127"`. To calculate, you must convert:

```java
String line = "suka;12;18.50";
String[] t = line.split(";");
int n = Integer.parseInt(t[1]);
double p = Double.parseDouble(t[2]);
System.out.println(t[0] + ": " + n * p);
---
suka: 222.0
```

`Integer` and `Double` are **wrapper classes**. They can do two things: carry a primitive value where an object is needed, as in `ArrayList<Integer>`, and translate text into numbers.

## When something goes wrong

The file is missing, or somebody typed “twelve”. A good program does not die; it has a plan B.

```java
String typed = "twelve";
try {
  int n = Integer.parseInt(typed);
  System.out.println("ordered " + n);
} catch (NumberFormatException e) {
  System.out.println("Please type digits, for example 12.");
} finally {
  System.out.println("Next customer.");
}
---
Please type digits, for example 12.
Next customer.
```

`try` is the attempt, `catch` the plan B, `finally` runs in any case. Problems with files are **checked** exceptions: Java will not compile until you catch them or write `throws IOException` behind the method.

You can also invent your own. A shop has other emergencies than Java:

```java
class OutOfStockException extends Exception {
  public OutOfStockException(String m) { super(m); }
}
// main
try {
  throw new OutOfStockException("no more ice");
} catch (OutOfStockException e) {
  System.out.println(e.getMessage());
}
---
no more ice
```

## Data about people

A file with names, birthdays and debts is not just a file. In the Philippines the **Data Privacy Act of 2012 (RA 10173)** asks you: Do you need this? Does the person know? Who can open it? Leave out what you do not need. A list of who owes how much does not belong on the counter, neither on paper nor on the screen.

::: Less is safer
? The store wants to call customers when the rice arrives. Which data does it need?
name, cellphone number; not the birthday, not the address
= two fields. What you never collected cannot be stolen.
:::

## What comes next in the course

After files, the guide moves on to threads (two things at the same time) and to windows with buttons (Swing). The simplest window is one line: `JOptionPane.showMessageDialog(null, "Mabuhay!");`. The logic behind the button is what you have practiced here.

## Final project idea

A stock list that survives a brownout: read the file at the start, sell and add during the day, write it back after **every** sale. Then pull the plug (of the program, not of the computer) and start again. Is everything still there?
