## One text, two looks

The local surf club has a page. In summer it's to be sunny yellow, in winter deep blue. The text stays the same. That's exactly why the work is divided:

- **HTML** says **what** it is: heading, list, picture.
- **CSS** says **how** it looks: colour, size, distance.

```html
<h1>Nippers</h1>
<p class="info">Sunday, 8.30 am, bring <b>water</b>.</p>
<ul>
<li>rash vest</li>
<li>sunscreen</li>
</ul>
```

```text
h1 { color: navy; font-size: 40px; }
.info { background-color: lightyellow; }
li { color: teal; }
```

::: What do you change for the winter version?
= Only the CSS. Not a word of the text
:::

## How to read a rule

**li &#123; color: teal; &#125;** – *who* (li) &#123; *what* (color): *how* (teal); &#125;

| Selector | Applies to |
| li | every list item |
| .info | everything with class="info" |
| #map | the **one** thing with id="map" |

::: Which rule colours what?
? *p &#123; color: grey; &#125;* and *.info &#123; color: red; &#125;*. The paragraph has class="info".
= Red. The more **precise** rule wins against the general one
:::

::: Find three mistakes
? *h1 &#123; colour: navy, font-size: 40px*
= *color* (the language was made in American English), a semicolon instead of the comma, and &#125; is missing
:::

## Nest like Russian dolls

What opens inside has to close inside: *<ul><li>...</li></ul>*. If you indent it, you can see at a glance who's inside whom.

## Links: near and far

*href="news.html"* → a page in the same folder (**relative**). *href="https://www.example.com/news"* → any place in the world (**absolute**).

::: You move your whole site to another address. Which links break?
= The absolute ones that point to your own old address. The relative ones come along
:::

## Everything is a box

Around every element there's a box: **content**, around it **padding** (air inside), then the **border**, then **margin** (distance from the neighbours).

!draw 440 200 ; r 40 14 360 172 L+B 4 ; r 80 38 280 124 W+K 0 ; r 120 66 200 68 Y+K 0 ; t 220 105 "content" 16 ; t 220 55 "padding" 14 ; t 220 31 "margin" 14 B ; t 220 180 "the black line is the border" 12 | Think of a picture: canvas, mount, frame, and the gap to the next one on the wall.

::: The text sticks to the border. Padding or margin?
= padding
:::

## Can everybody read it?

About 1 in 5 people in Australia lives with a disability. So: strong contrast, no text only as an image, **alt** on every picture, links that say where they go. It helps the others, too: anybody who's ever looked at a phone in bright sun knows why contrast matters.

::: Which is better?
? *alt="photo"* or *alt="Two nippers carrying a board into the waves"*
= the second
:::

## Is HTML programming?

It has no variables, no if, no loop. It **describes**. For *doing* something (counting, checking, moving) you need JavaScript.

## Two faces

Write the HTML for a page about something you love: h1, two paragraphs, a list, a picture with alt, a link. Then **two** different CSS files, one loud, one elegant. Show both to three people and ask what they think the page is about. Has the look changed the content after all?
