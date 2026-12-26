## Skeleton and clothes

**HTML** is the skeleton: here is a heading, there a list, there a picture. **CSS** is the clothing: green, large, in the middle. If you take off the CSS, the page is ugly but complete. If you take away the HTML, there is nothing left to dress.

In your subject this belongs to *application skills*. And it goes well with robots: many of them are controlled through a little web page which the robot itself delivers.

## Start small

```html
<!DOCTYPE html>
<html>
<head>
  <title>Team Mamba</title>
  <style>
    h1 { color: darkgreen; }
    p  { font-size: 18px; }
  </style>
</head>
<body>
  <h1>Our robot</h1>
  <p>It finds the way out of a maze.</p>
  <img src="mamba.jpg" alt="A green robot with three wheels">
</body>
</html>
```

Save it as `index.html`, open it with the browser, and you have made a web page.

::: Head or body?
? Where does *Team Mamba* appear?
= on the tab of the browser, for the title is in the head
:::

## Opened, closed

Most tags come in pairs. What was opened last is closed first. A few stand alone: `img`, `br`, `hr`.

::: Repair
? `<ul><li>wheels<li>motor</ul></li>`
= `<ul><li>wheels</li><li>motor</li></ul>`
:::

## Attributes tell you more

`<a href="team.html">The team</a>`: *href* is the address. `<img src="..." alt="...">`: *src* is the file, *alt* a description for people who cannot see the picture, and for everybody whose data has just run out.

If the picture does not appear it is nearly always one of three things: spelling, capital letters (`Mamba.JPG` is not `mamba.jpg`), wrong folder.

## A CSS rule reads like a sentence

`h1 { color: darkgreen; }` – *All h1: colour dark green.* **Selector**, then in curly brackets **property**, colon, **value**, semicolon.

| Property | Does |
| color | colour of the writing |
| background-color | colour behind it |
| font-size | size of the letters |
| text-align | left, center, right |
| border | frame |

::: What does it say?
? `p { text-align: center; background-color: yellow; }`
= every paragraph: centred writing on a yellow background
:::

Note the American spelling: *color*, *center*. With *colour* nothing happens, and the browser does not complain either.

::: Why is nothing blue?
? `h2 { color blue }`
= The colon is missing (and the semicolon should be there).
:::

## Why keep the two apart?

You have ten pages and want all headings in red. With CSS in *one* place you change **one** word. Without it you would have to change every single heading and forget the last one.

## Can everybody read it?

Yellow on white is a punishment. Light grey on white too, especially outdoors on a phone. Large enough, dark on light, short lines, an *alt* for each picture. This is called **accessibility**, and it helps not only blind people but everyone who is sitting in the sun at a taxi rank.

::: What do you improve?
? Pink writing on red, size 9, a picture without alt
= strong contrast, a larger font, and a description of the picture
:::

## The page for the robot’s birthday

Make a page about your robot or an invention of your own: a name, what it can do as a list, a picture *you* took or drew, a table with its data, a link to a second page about the team. Exactly **three** colours, chosen as hex codes. Then hand your phone to somebody who does not know the project and say nothing for a minute. Afterwards ask: what does the robot do? If they cannot answer, it is not they who have to change something, but the page.
