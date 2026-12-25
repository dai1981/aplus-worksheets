## Look behind the page

Every page you visit is a text. If you are on a computer, you can press *View page source*, and there it is: strange words in pointed brackets. It is not secret. It is **HTML**, the language in which you tell the browser what each piece **is**.

```html
<h1>Our river</h1>
<p>We counted <b>41</b> eels.</p>
<img src="eel.jpg" alt="A long dark eel">
<a href="map.html">Where we were</a>
```

| Tag | What it says |
| h1 | this is the main heading |
| p | this is a paragraph |
| b | this is bold |
| img | here comes a picture |
| a | this is a link |

## Open and shut

Most tags are like a gate. You open it and you shut it behind you. The shutting one has a **/**.

::: Who left the gate open?
? `<p>We counted <b>41 eels.</p>` What happens on the page?
= The b is never closed, so the browser may make everything after it bold, right to the bottom
? And `<h1>Our river<h1>`?
= The second one has no /. The browser thinks a new heading begins
:::

`img` is the odd one out. A picture has no text inside it, so there is nothing to shut.

## Boxes in boxes

What you open last, you shut first, like a lunch box in a school bag.

::: Right or wrong?
? `<p><b>Kia ora</b></p>` / `<p><b>Kia ora</p></b>`
= Right. Wrong: the bag was closed before the lunch box
:::

## A list

```html
<h2>What we found</h2>
<ul>
  <li>eels</li>
  <li>kōura</li>
  <li>one gumboot</li>
</ul>
```

**ul** makes dots, **ol** makes numbers.

::: Dots or numbers?
? The steps for making fried bread. The birds in our garden.
= Numbers, because the order matters. Dots
:::

## The words nobody sees

`alt` tells what is in the picture. Somebody who cannot see it has it read aloud.

::: Which alt is better?
? *picture1* / *eel* / *A long dark eel between two stones in shallow water*
= The last one. Close your eyes and let somebody read them to you: only one of them gives you a picture
:::

## A real address

Take apart **https://www.doc.govt.nz/nature**. *https* means that the way there is locked. *www.doc.govt.nz* is the name of the server; the .govt.nz tells you that it belongs to the government. */nature* is the page on it.

## Make your own

Open a plain text program, type the first example, save it as **river.html** and double-click on it. No internet needed. Then break something on purpose, save, and look. You learn more from ten broken pages than from one that was copied.

## For families

A page about your child's own thing (pet, team, grandparent's boat) is worth more than a page about "a topic". Ask to see the source and let them explain one line to you. And ask before a photo of someone else goes on it, even if the page never leaves the computer: it is a good habit.
