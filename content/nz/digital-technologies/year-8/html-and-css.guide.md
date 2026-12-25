## Same house, new paint

HTML builds the house: this is a door, this is a window. CSS paints it. If you mix the two, then you have to repaint every door by hand.

```html
<h1>Tide times</h1>
<p>High water in <b>Raglan</b>: 9.40 am</p>
<p class="warning">Strong currents today</p>
```

```css
h1 { color: navy; font-size: 32px; }
p { font-family: sans-serif; }
.warning { color: white; background: firebrick; }
```

CSS always uses the American spelling, **c-o-l-o-r**. With a u in it, the browser says nothing and simply leaves the line out.

::: Read the rule
? Look at the second line, *p … font-family: sans-serif*. Which part is which?
= *p* is the **selector**: who? *font-family* is the **property**: what? *sans-serif* is the **value**: which one?
:::

## One change, a hundred pages

If the CSS stands in its own file and every page points to it, then one word changes the whole site.

```html
<link rel="stylesheet" href="style.css">
```

::: Count the work
? A club has 40 pages, each with 6 headings. The colour changes. How many places, with the colour in the HTML? With one style file?
= 240. One
:::

## Tag, class or id?

| In the CSS | Fits |
| p | every paragraph |
| .warning | everything with class="warning", as many as you like |
| #menu | the one thing with id="menu" |

::: Which rule wins?
? A paragraph has the class *warning*. The *p* rule says black, the *.warning* rule says white. What colour is it?
= White. The class is more exact than the tag. The more exact rule wins
:::

## The box round everything

!cells margin border padding text padding border margin noidx | From outside to inside and out again

- **padding** is the air inside the frame,
- **border** is the frame,
- **margin** is the distance to the neighbours.

::: How wide is it?
? width 200, padding 10, border 2, margin 0. How wide does the box look?
= 200 + 2 × 10 + 2 × 2 = 224 pixels. Both sides count! (Unless *box-sizing: border-box* is switched on: then it stays 200.)
:::

## Can everybody read it?

Pale grey on white looks elegant and is hard to read, on a phone in the sun or with tired eyes. There is a measure for it, the **contrast ratio**. For normal text it should be at least 4.5 to 1.

::: Three quick tests
? How do you find out in a minute whether your page is any good?
= Look at it on a phone. Turn the brightness right down. Go through it with the Tab key only: can you reach every link?
:::

Never show a meaning by colour **alone**. "The red ones are full" is no help to somebody who cannot tell red from green. Write *full* as well.

## Mistakes that everybody makes

| You see | Look for |
| nothing is coloured | is the name of the file right? |
| everything after one line is wrong | a missing curly bracket or semicolon |
| the picture is missing | capital letters: Kea.JPG is not kea.jpg |
| the wrong rule wins | a more exact rule somewhere else |

## At home

On a computer, right-click on any page and choose *Inspect*. You can change the text and the colours there, and it changes only for you. Turn the news green for a moment, then press reload. It also shows how easily a "screenshot of a web page" can be faked.

## Try it yourself

Build the tide page. Then write a second CSS file, *night.css*, with dark colours, and change only the link line. If you have to touch the HTML anywhere else, something is still painted on the house.
