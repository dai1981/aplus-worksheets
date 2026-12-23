## The skeleton and the clothes

HTML says **what** something is: a heading, a list, a picture. CSS says **how it looks**. The same skeleton can wear a school uniform or a clown’s costume.

```html
<!DOCTYPE html>
<html>
  <head>
    <title>Llanberis Climbing Club</title>
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
    <h1>Llanberis Climbing Club</h1>
    <p>We climb <em>every</em> Thursday.</p>
  </body>
</html>
```

- **head**: things *about* the page. The title appears on the tab.
- **body**: what you see on the page.

::: Where does it belong?
? a) a photo b) the text for the tab c) the link to the stylesheet d) a menu
= body: a, d. head: b, c
:::

## A CSS rule has three parts

```text
h1 {
  color: navy;
  font-size: 36px;
}
```

**Whom?** `h1` (the selector). **What?** `color` (the property). **How?** `navy` (the value). A colon in the middle, a semicolon at the end, and curly brackets around it all.

Yes: CSS uses the *American* spelling. If you write the British one, the rule is ignored without a word!

This rule contains three slips:

```text
p {
  colour: red;
  font-size = 18px
  text-align: centre;
}
```

::: Find them
= `color` without u. A colon instead of `=`, and a semicolon after 18px. `center`, not centre
:::

## Tag, class, id

What if only *one* paragraph should be red? Give it a name.

```html
<p class="warning">Bring your own helmet.</p>
<p>Shoes can be hired.</p>
```

```text
.warning { background: #FFE0E0; }
```

| Selector | Hits | Think of |
| `p` | all paragraphs | every pupil |
| `.warning` | everything with that class | everyone with a team shirt |
| `#logo` | one single thing | the captain |

::: What turns pink?
= Only the helmet line. A class may be used as often as you like, an id only once per page
:::

## Everything is a box

!draw 440 220 ; r 20 10 400 200 Y+K 0 ; r 70 36 300 148 O+K 0 ; r 84 48 272 124 T+K 0 ; r 124 74 192 72 L+K 0 ; t 220 115 "content" 18 ; t 220 65 "padding" 14 ; t 220 28 "margin" 14 ; t 220 202 "the line between: border" 13 | From the inside out: content, padding, border, margin

- **padding**: air *inside* the frame.
- **margin**: distance to the *neighbours*.

::: Padding or margin?
? a) The writing sticks to the edge of its coloured box. b) Two photos touch each other.
= a) more padding b) more margin
:::

::: How wide is it?
? width 200px, padding 20px, border 5px (on both sides each)
200 + 2 × 20 + 2 × 5 = 250
= 250 pixels, unless you have set `box-sizing: border-box`
:::

## Why keep them in separate files?

A website has 40 pages. The headings should be green instead of blue.

::: Count
? Colour in each page: how many changes? One stylesheet for all: how many?
= 40, or 1. And with 40 you are certain to forget one
:::

## Links: two sorts of address

- **absolute**: `href="https://www.metoffice.gov.uk"`: to another site
- **relative**: `href="routes.html"`: next door, in the same folder
- `href="photos/snowdon.jpg"`: in a folder underneath
- `href="../index.html"`: one folder up

::: On my laptop it works …
? … but on the web the picture is missing. The code says `src="C:\Users\Megan\cat.jpg"`.
= That path exists only on Megan’s laptop. Put the picture into the project folder, and write `src="cat.jpg"`
:::

## For everybody

About one in five people in the UK has a disability. Good pages work for them as well, and thereby get better for all.

1. **alt** text for each picture that means something
2. Dark writing on a light ground, or the reverse, with a strong contrast
3. Headings in the right order: h1, h2, h3
4. Link text that says something: not *click here*, but *Timetable for climbing*

::: Test
? Put your mouse away. Can you get everywhere with the **Tab** key? And: make the window as narrow as a phone. Does it still fit?
= If not, you have found your next two jobs
:::
