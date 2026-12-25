## Build a page in three visits

Imagine a page for a small cinema, and let us visit the building site three times.

**First visit: the walls.** HTML says *what* everything is.

```html
<h1>The Lantern Cinema</h1>
<p>Tonight at <strong>20.00</strong>: The Quiet Girl</p>
<img src="lantern.jpg" alt="A small cinema with a red door">
<ul>
  <li>Adults €9</li>
  <li>Students €6</li>
</ul>
<a href="book.html">Book a seat</a>
```

**Second visit: the paint.** CSS says how it *looks*.

```text
h1 { color: darkred; font-family: Georgia; }
.sold-out { text-decoration: line-through; }
#footer { font-size: 12px; }
```

`h1` means every main heading. A dot means a **class**, which many elements may share. The sign # means an **id**, which only one element may have.

**Third visit: the electricity.** JavaScript says what it *does*.

```text
document.getElementById("seats").innerHTML = "3 seats left";
```

If you keep the three apart in separate files, the cinema can change its colours in one place for a hundred pages. The coursework theme for *interactive information systems* asks for exactly this: a page, a style, some behaviour and a database behind it.

## Why `alt` matters

The text after *alt* is read aloud to people who cannot see the picture. It appears when the picture does not load. A search engine reads it as well. Headings should be headings (`h1`, `h2`) and not just big letters, because a screen reader jumps from one to the next. This is **universal design**, and it costs you two minutes.

## Browser or server: who does it?

| | Client side (browser) | Server side |
| Language | JavaScript | Python, PHP, JavaScript and others |
| Good for | quick reactions, checking a form before it is sent | passwords, prices, the database |
| Can the user see and change it? | **yes** | no |

::: Where should it happen?
? The cinema’s booking form
Is the email box empty? In the browser, so that the answer comes at once.
Does the seat still exist? On the server, since only it knows all the bookings.
What does the ticket cost? On the server. If the price were worked out in the browser, somebody would soon go to the pictures for 1 cent.
= Check in the browser for comfort, on the server for safety. Often both.
:::

## How does a search engine find the cinema?

!flow A crawler follows links from page to page ; It notes the words of every page in an index ; You type “cinema near me” ; The index gives the pages, and a ranking puts them in order

The **index** works like the one at the back of a book, only with thousands of millions of pages. When you search, nobody runs through the web. It was all done beforehand.

## PageRank: a link is a vote

At the end of the 1990s Larry Page and Sergey Brin had this idea. A page is important if *important* pages link to it. That sounds like going round in circles, and it is: you begin with equal values and calculate until hardly anything changes.

Each page shares out its own weight equally among its links. A share (usually 0.85) is passed on, and the rest, 0.15, everybody gets.

::: One round
? Three pages, each begins with 1. A links to B and C. B links to C. C links to A.
A gets everything from C: 0.15 + 0.85 × 1 = 1
B gets half of A: 0.15 + 0.85 × 0.5 = 0.575
C gets half of A and all of B: 0.15 + 0.85 × 1.5 = 1.425
= C is ahead after the first round. The next round begins with these new values.
:::

So the *number* of links is not all that counts. A link from the page of a newspaper that seldom links to anyone is worth more than a hundred from pages that nobody knows.

Today hundreds of other signs count too: the words, the place, how fresh the page is, whether it works on a phone. And some results are at the top only because somebody has paid. They have to be marked as advertisements. Look for the little word.

## Think about it

Two people type the same words and get different answers, because of their place, their language and what they searched before. Is that a service, or does each of us end up in a bubble? Try it with a classmate and compare the first five results for a question on which people disagree.

## Check yourself

1. Which of the three languages would you change to give all headings a new colour?
2. Someone checks the password with JavaScript in the browser. What is wrong with that?
3. Does a page rise in PageRank if it links to many other pages?

*Answers: 1. CSS. 2. The user can read and change the code. 3. No. Links that come *in* count. Links that go out only share its weight among more pages.*
