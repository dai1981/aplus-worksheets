## Look behind the scenes

Every web page has a back, as a piece of embroidery has. In a browser on a computer press the right mouse button and choose *View page source*. Help, what a jungle! But it is all made of one idea: **tags** that wrap the content.

```html
<h1>Our Eco Club</h1>
<p>We meet <b>every Tuesday</b> at the pond.</p>
```

::: What does the browser make of it?
= A big title *Our Eco Club*, and a sentence underneath, in which *every Tuesday* is bold. You do not see the tags themselves
:::

## A sandwich

The opening tag is the lower slice of bread, the closing tag with the **/** is the upper one. The filling lies between.

::: Which sandwich is falling apart?
? a) `<p>Hello</p>` b) `<b>Hello<b>` c) `<h1>Hello</p>`
= b) the / is missing: everything after it would be bold. c) two different sorts of bread
:::

When sandwiches are inside one another, the inner one must be closed first.

::: Right or wrong?
? a) `<p>I <b>love</b> newts.</p>` b) `<p>I <b>love</p></b> newts.`
= a) right b) wrong: crossed over
:::

## The basic set

| Tag | What for | Comes from |
| `<h1>` … `<h6>` | headings, from large to small | heading |
| `<p>` | a paragraph | paragraph |
| `<b>` | bold | bold |
| `<ul>` and `<li>` | a list with dots, and its lines | unordered list, list item |
| `<a>` | a link | anchor |
| `<img>` | a picture | image |

```html
<h2>What we found</h2>
<ul>
  <li>newts</li>
  <li>pond skaters</li>
  <li>one football</li>
</ul>
```

::: Count the tags
? How many *li* sandwiches are there? What do you do for a fourth thing?
= Three. One more line with `<li>…</li>`, before `</ul>`
:::

## Links and pictures need an extra

Where should the link go? Which picture? That stands **inside** the opening tag:

```html
<a href="pond.html">See our pond</a>
<img src="newt.jpg" alt="A newt with an orange belly">
```

- **href**: where to
- **src**: from where
- **alt**: what is in the picture, in words

::: Who needs *alt*?
= People who can’t see, and have the page read out to them. Also: everybody, if the picture does not load
:::

::: Write a good alt text
? A photo: three children in wellies are pulling a shopping trolley out of the pond.
= "Three children in wellies pull a rusty shopping trolley out of the pond". Not just "photo1"
:::

::: What can’t you see?
? Why does `<img>` have no closing tag?
= Nothing stands between. A picture has no filling
:::

## A picture that isn’t there

::: Why?
? The page says `src="Newt.JPG"`. The file is called *newt.jpg*. On my computer it works, on the web it doesn’t.
= Many servers distinguish between capitals and small letters. Best to write file names small, and without spaces
:::

## Make it on paper first

Real designers draw boxes on paper first. This is called a **wireframe**.

1. For **whom** is the page? (parents, Year 3, visitors?)
2. What should they **find** first?
3. Which pages are there, and how do the links go?

!tree Home(Our_pond,What_we_do(Photos,Dates),Join_us) | Every page should be no more than two clicks from Home.

## Whose picture is it?

A picture that you find is not yours. Somebody made it. Draw your own, take your own photo, or look for pictures with a licence that allows it (**Creative Commons**), and write down who made it.

::: Write a page
? Heading *My favourite animal*, one paragraph in which one word is bold, and a list with two facts.
= `<h1>My favourite animal</h1>`, then `<p>The <b>puffin</b> lives on cliffs.</p>`, then `<ul>` with two `<li>` lines, and `</ul>`
:::

Type it in a plain text editor, save it as *animal.html*, and double-click on it. Congratulations: you have written a web page, the same way as it was done in 1991.
