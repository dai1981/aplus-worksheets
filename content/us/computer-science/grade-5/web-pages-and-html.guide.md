## Look behind the curtain

Every web page is a text with **tags** in it. The browser reads the tags and does not show them. They are like stage directions in a play: "(whispers)" is not spoken aloud, but the actor whispers.

```html
<h1>My cat Momo</h1>
<p>Momo is <b>very</b> lazy.</p>
<img src="momo.jpg" alt="gray cat on a sofa">
<p>Read more about <a href="cats.html">cats</a>.</p>
```

What you see in the browser: a big heading, a line with one bold word, a picture, and a line with a link.

HTML means *HyperText Markup Language*. **Markup** is what a teacher does with a pen: she marks up your text.

## Open and close

Most tags come in pairs. The closing one has a **slash**. Think of a bag: zip open, put something in, zip closed.

| Tag | What it makes |
| `<h1>…</h1>` | the largest heading; h6 is the smallest |
| `<p>…</p>` | a paragraph |
| `<b>…</b>` · `<i>…</i>` | bold · italic |
| `<a href="…">…</a>` | a link |
| `<ul>` with `<li>` | a list with dots |
| `<ol>` with `<li>` | a list with numbers |
| `<img src="…">` | a picture; it has no closing tag |
| `<br>` | a new line; no closing tag |

Why does `<img>` need no closing tag? There is nothing *between* open and close. The picture is just there.

::: What went wrong?
? You write `<b>Hello <p>How are you?</p>`. What do you see?
The b is never closed. Until when is the text bold?
= Everything after it stays bold. Add `</b>` after *Hello*.
:::

## First in, last out

Tags can be inside each other. Close them in the *opposite* order, as with socks and shoes: socks on, shoes on – shoes off, socks off.

- Right: `<p><b>Hi</b></p>`
- Wrong: `<p><b>Hi</p></b>`

::: Put it right
? `<ul><li>milk</ul></li>`
Opened first: ul. Then: li. So li must be closed first.
= `<ul><li>milk</li></ul>`
:::

## Things inside a tag: attributes

`<a href="https://www.nasa.gov">To NASA</a>`

- **href** says *where* the link goes.
- *To NASA* is what you see and click.

`<img src="dog.jpg" alt="brown dog jumping">`

- **src** (source) says *which* picture.
- **alt** describes it in words. A person who cannot see it has it read aloud. You also see it if the picture does not load. A good alt text says what is *important* in the picture, and not just "picture."

::: Why is there no picture?
? `<img src="Dog.JPG">`, but the file is called *dog.jpg*.
On many servers big and small letters are different.
= The browser cannot find it. Write the name exactly the same.
:::

## The skeleton of a page

```html
<html>
  <head>
    <title>Momo</title>
  </head>
  <body>
    <h1>My cat Momo</h1>
    <p>Welcome!</p>
  </body>
</html>
```

- **head:** information *about* the page. The title stands in the tab at the top.
- **body:** everything that you see on the page.

The spaces at the beginning of the lines are only for us, so that we see what is inside what.

## HTML, CSS, JavaScript

Think of a house. **HTML** is the walls and rooms. **CSS** is the paint and the curtains: `h1 { color: green; }`. **JavaScript** is the electricity: it makes a button *do* something. In this unit you are a bricklayer; the painter comes later.

## How would you mark it up?

::: A recipe
? You have a title, a list of ingredients, and steps in order. Which tags?
Does the order matter? For ingredients no, for steps yes.
= h1 for the title, ul for the ingredients, ol for the steps
:::

Do not choose a tag because of how it looks. Choose it because of what the text **is**. An h1 is not "big letters." It is "the most important heading." Search engines and screen readers rely on that.

## Try it right now

Open a simple text editor (Notepad or TextEdit in plain-text mode). Type the page about Momo, but about your own animal. Save it as *page.html* and open it with a browser. Change one thing, save, press reload. You have just done exactly what web designers do all day.

**Peek at others:** on a computer you can right-click on many pages and choose "View page source." It looks wild. But look for *h1, p,* and *img*. You can already read it!
