## A page for the school fair

What you see: a big heading, a photo of the cake stall, a link to the map. What the browser gets is something quite different: plain text with labels in pointed brackets.

```html
<h1>School fair</h1>
<p>Saturday from <b>10 o'clock</b>.</p>
<img src="cakes.jpg" alt="Table full of cakes">
<a href="map.html">How to find us</a>
```

The labels are called **tags**. They don't say how it looks but **what it is**: a heading, a paragraph, a picture, a link.

## Open and shut, like a gate on a farm

On a farm there's one rule: whoever opens a gate shuts it. *<p>* opens, *</p>* shuts. If you forget it, the sheep run into the next paddock, and suddenly the whole page is a heading.

::: Which gate's open?
? *<h1>Welcome<h1>* · *<b>Free!</b>* · *<p>See you there*
= First: the second tag has no slash. Third: *</p>* is missing
:::

What you opened **last**, you shut **first**:

::: Repair it
? *<p>Come <b>early</p></b>*
= *<p>Come <b>early</b></p>*
:::

## Things that go with it

Some tags need extra information, called an **attribute**: *src* says where the picture is. *href* says where the link goes. *alt* describes the picture in words.

::: Who needs *alt*?
= Someone who's blind and has the page read out. And everybody, if the picture doesn't load
:::

::: Good or bad *alt*?
? For the photo of the cakes: a) *image1* b) *Table with lamingtons and a pavlova*
= b
:::

## Big, small, bullet

| Tag | What it is |
| h1 to h6 | headings, from most to least important |
| p | paragraph |
| ul, li | list and its items |
| b, i | bold, italics |

::: What do you write for a list of three stalls?
= *<ul>*, then three times *<li>…</li>*, then *</ul>*
:::

## Who's it for? Design first

Before you type, ask three visitors: What does Grandpa want to know? (When and where, in **big** letters.) What does a child want? (What's there to do?) What does a mum with a pram want? (Is there a ramp?) Then draw it on paper: the most important thing at the top. That's a **user interface**, and you've just designed one.

::: What's wrong with this design?
? Yellow writing on white, the date right at the bottom, a link called *here*
= Hard to read, the most important thing is hidden, and nobody knows where *here* goes
:::

## Take a look behind it

On a computer right-click on any page and choose *View page source*. Search (Ctrl + F) for *<h1*. Does it match the big heading? Then write your own fair page on paper with at least six tags, and give it to somebody who plays **browser**: they draw exactly what's there. A forgotten gate shows up at once.
