## Notepad is enough

You do not need a program that costs money. Open **Notepad**, type the lines below, choose *Save as*, call the file `market.html` and set *Save as type* to *All files*. Now double-click it. The browser opens your page.

```html
<html>
<head>
<title>Market day</title>
</head>
<body bgcolor="lightyellow">
<h1>Saturday market</h1>
<hr>
<p>Bring <b>cash</b> and a bag.</p>
</body>
</html>
```

If the browser shows the *code* instead of the page, Notepad has added `.txt` behind your back. Rename the file.

## A page is a body with a head

- **head**: things *about* the page. The `<title>` appears on the tab, not on the page.
- **body**: everything that people see.

Whatever you open last you close first, like a lunch box in a school bag in a locker.

::: What is wrong?
? `<b><i>Fresh vetkoek</b></i>`
The i was opened last, so it must be closed first.
= `<b><i>Fresh vetkoek</i></b>`
:::

## Tag, attribute, value

In `<body bgcolor="lightyellow">` the **tag** is *body*, the **attribute** is *bgcolor* and the **value** is *lightyellow*. The examiner likes to ask for these three words.

| Tag | Attribute | What it changes |
| body | bgcolor, background | colour or picture behind the page |
| font | color, size, face | the text |
| hr | width, size, color | the line across |
| h1 to h6 | align | left, center, right |

Two traps: HTML speaks American, so it is `color` and `center`. And quotation marks come in pairs: one missing `"` can swallow half of the page.

::: Say it with the three words
? `<font color="red" size="5">`
= tag: font; attributes: color and size; values: red and 5
:::

## And CSS?

The questions above also mention **CSS**, a second language in which all the colours and sizes stand in one place. On the internet it has replaced tags such as `<font>`. The Grade 10 plan for CAT, however, stops at simple tags and attributes, and in the exam you are given a list of the tags and attributes that you may need. Learn CSS afterwards if you like web pages; for marks learn the table above.

## Tags without a partner

`<br>` breaks a line, `<hr>` draws one, `<img>` fetches a picture. They have nothing inside them, so there is nothing to close.

::: One or two?
? Which of these need a closing tag: p, br, h2, hr, b?
= p, h2 and b
:::

## When nothing changes

1. Have you **saved** the file in Notepad?
2. Have you pressed **F5** in the browser?
3. Are you looking at the right file? Read the address bar.
4. Is there a `>` missing in the line just *above* the place where it goes wrong?

Change one thing, save, refresh, look. Whoever changes ten things at once does not know which one helped.

## In the practical paper

The page is usually half finished. You are told: *Add the text “Market day” so that it appears in the browser tab. – Change the background colour. – Insert a horizontal line below the heading.* So read for the *place* as well as for the tag. **Comments** help you to find it: `<!-- Question 5.2 -->` is not shown in the browser.

::: Where does it go?
? The text must appear in the browser tab.
= between `<title>` and `</title>`, inside the head
:::

## A page for a real person

Ask someone near you who sells something or runs a club: a hairdresser, a coach, a gogo with a spaza shop. Make a page for them with a heading, a line, two paragraphs, one word in bold and one colour that suits the business. Show it to them on a cellphone, listen to what they want changed, and change it. Two corrections from a real client teach you more than ten exercises.
