## The bones and the clothes

Take the web page of a local club. Somebody had to say *this is the title, this is a list of fixtures, this is a link*. That is **HTML**, the skeleton. Somebody else said *the title is maroon, the list has a white background*. That is **CSS**, the clothes. The same skeleton can wear new clothes every season.

```html
<!DOCTYPE html>
<html>
  <head>
    <title>Kilcrea Chess Club</title>
  </head>
  <body>
    <h1>Kilcrea Chess Club</h1>
    <p>We meet every <strong>Tuesday</strong>.</p>
    <ul>
      <li>Beginners: 6 pm</li>
      <li>Juniors: 7 pm</li>
    </ul>
    <a href="contact.html">Write to us</a>
    <img src="board.jpg" alt="A chess board after five moves">
  </body>
</html>
```

The words in `<head>` are about the page. Only `<body>` is shown. The title appears in the tab of the browser, not on the page itself, and that is why the name stands there twice.

## Tags come in pairs, like brackets

`<p>` opens and `</p>` closes. What was opened last must be closed first:

| Right | Wrong |
| `<p><strong>Now</strong></p>` | `<p><strong>Now</p></strong>` |

A few tags have no partner because there is nothing to put between them. `<img>` and `<br>` are the ones you will meet most.

Extra information goes *inside* the opening tag as an **attribute**: `href` says where a link goes, `src` where a picture comes from, and `alt` what the picture shows. Do not skip `alt`. People who cannot see have it read out to them, and everybody sees it if the picture does not load. Public bodies in Ireland are obliged by law to make their websites accessible, and `alt` is where that starts.

## Choosing the right tag

| You have | Use | Not |
| the main heading | `<h1>`, once | a paragraph in big letters |
| a shopping list | `<ul>` with `<li>` | lines with a dash |
| steps in order | `<ol>` with `<li>` | numbers typed by hand |
| results of matches | `<table>`, `<tr>`, `<td>` | spaces to line things up |

If you use the tag that fits the *meaning*, a search engine and a screen reader understand your page as well.

## Now the clothes

```text
h1 {
  color: maroon;
  text-align: center;
}
li {
  font-size: 18px;
}
```

Read it aloud: *every h1: colour maroon, text in the middle.* The word in front is the **selector**. Each line in the curly brackets is a property, a colon, a value and a semicolon. One rule styles every `<li>` on the page, so ten more items need no more CSS. The word is *color*, in the American spelling, and the browser simply ignores *colour*.

## What happens when you press Enter

!flow The browser asks the web server for the page ; The server sends the HTML as text ; The browser asks again for each picture and CSS file ; It draws the page

So a page with 30 pictures means more than 30 requests. HTTP is the set of rules for these questions and answers, and in HTTPS they are encrypted as well.

## Find the bug

A page shows everything after the heading in huge letters. What went wrong? Probably somebody wrote `<h1>News<h1>`. The slash is missing, so the heading never ended. When a page looks odd from one point *onwards*, look at the tag just before that point.

## Your own page

Building a small website about a topic you care about is part of Strand 2 of the Coding short course. Start on paper: draw three boxes for three pages and an arrow for every link. Write the HTML until it reads well *without* any colour. Only then add CSS. And use pictures you took yourself, or ones whose licence allows it.

## Check yourself

1. Which tag makes an item in a list?
2. `<a src="map.html">Map</a>` does not work. Why?
3. You want all paragraphs in dark blue. HTML or CSS?

*Answers: 1. &lt;li&gt;. 2. A link needs href, not src. 3. CSS: p, then color: darkblue; in curly brackets.*
