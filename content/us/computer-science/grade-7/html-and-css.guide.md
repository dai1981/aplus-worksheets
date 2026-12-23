## Two languages with two jobs

**HTML** says *what* something is: a heading, a paragraph, a list. **CSS** says how it should *look*: blue, large, in the middle. Think of a house: HTML is the walls and rooms, CSS is the paint and furniture.

```html
<!DOCTYPE html>
<html>
  <head>
    <title>My Dog</title>
    <style>
      h1 { color: green; }
    </style>
  </head>
  <body>
    <h1>Meet Rex</h1>
    <p>He is <em>very</em> old.</p>
  </body>
</html>
```

- **head**: about the page. You do not see it *in* the page (the title stands in the tab).
- **body**: everything that you see.

::: Where does it appear?
? "My Dog" and "Meet Rex": which one is in the tab at the top of the browser, and which one on the page?
= *title* → tab; *h1* → page
:::

## The nesting rule

Tags are like boxes in boxes. The one that you open last must be closed first.

- Right: `<b><i>Hi</i></b>`
- Wrong: `<b><i>Hi</b></i>`

*Empty* elements have no closing tag: `<br>`, `<img>`, `<hr>`.

## Attributes: extra information

```html
<a href="food.html">What he eats</a>
<img src="rex.jpg" alt="old brown dog"
     width="300">
<video src="run.mp4" controls></video>
```

| Tag | Attribute | Answers |
| a | href | Where does the link go? |
| img | src | Which file? |
| img | alt | What is in the picture? (for blind people, or if it does not load) |
| video | controls | Should there be a play button? |

::: Why is there no picture?
? `<img href="rex.png">`, and the file is called Rex.PNG. Find two bugs.
= A picture needs *src*, not href. And many servers care about capital letters: the name must match exactly.
:::

## Lists and tables

```html
<ul>
  <li>bones</li>
  <li>balls</li>
</ul>
<table>
  <tr><th>Day</th><th>Miles</th></tr>
  <tr><td>Mon</td><td>2</td></tr>
</table>
```

*ul* has bullets (unordered), and *ol* has numbers (ordered). In a table you write **row by row**: *tr* is a table row, *th* a heading cell, *td* a data cell. There is no tag for a column!

## A CSS rule taken apart

```text
p { color: navy; font-size: 18px; }
```

- `p` is the **selector**: which elements?
- `color` is a **property**: what about them?
- `navy` is the **value**.
- The colon stands in the middle, and the semicolon at the end. One forgotten semicolon can switch off the next line, too.

### Not all paragraphs, only some

| Selector | Hits | In the HTML |
| `p` | every paragraph | `<p>` |
| `.note` | all with this **class** | `<p class="note">` |
| `#top` | the one with this **id** | `<p id="top">` |

A class is like a team shirt: many may wear it. An id is like a passport number: one of a kind.

::: What color?
? CSS: `p { color: black; }` and `.warn { color: red; }`. HTML: `<p class="warn">Hot!</p>`
Both rules fit. The more exact one wins: class beats tag.
= red
:::

## Why keep the look in its own file?

A site has 80 pages. The headings should become purple.

- Color written in every heading: hundreds of changes, and you will forget some.
- One file *style.css* that all pages use: **one** change.

```html
<link rel="stylesheet" href="style.css">
```

This is the same thought as with a variable or a function: write it down **once**, use it often.

## The box around everything

!draw 360 170 ; r 20 10 320 150 #f6efe0+O 4 ; t 180 28 "margin (outside)" 13 ; r 60 38 240 100 #cfe8fb+B 4 ; t 180 56 "padding (inside)" 13 ; r 100 66 160 48 #ffffff+G 4 ; t 180 95 "Hello!" 18 ; t 180 131 "border" 12 B | Each element is a box: content, padding, border, margin.

- Text sticks to the edge? More **padding**.
- Two boxes stick together? More **margin**.

## Is it a "programming language"?

HTML has no loops, no *if*, and no variables. It *describes* a page. That is why it is called a **markup** language. When a page has to calculate or react to clicks, a third language joins in: JavaScript.

**Build it:** open a text editor, type the first example, save it as *dog.html*, and double-click the file. No internet needed! Change one thing at a time and press F5. Then right-click on any page and choose "View page source." Which tags do you know already?
