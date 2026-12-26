## Twenty-five marks for one thing

In the Class X board paper for Computer Applications, half of the 50 theory marks belong to HTML, and the practical consists almost entirely of web pages. No other unit is so well worth your evenings. And you need nothing but a text editor and a browser.

Type this into Notepad, save it as `fair.html` and open it with a double click.

```html
<html>
  <head>
    <title>Village Fair</title>
  </head>
  <body bgcolor="lightyellow">
    <h1>Fair at Nagaur</h1>
    <p>Camels and <b>chillies</b></p>
    <hr>
    <img src="camel.jpg"
         alt="A decorated camel">
    <a href="trains.html">Trains</a>
  </body>
</html>
```

The head is for the browser: the title stands in the tab, not on the page. The body is what people see.

## Boxes inside boxes

Tags are opened and closed like steel boxes put into one another. The one opened last is closed first.

- Right: `<b><i>Welcome</i></b>`
- Wrong: `<b><i>Welcome</b></i>` <!--wrong-->

In the second line the outer box is closed while the inner one still stands open. Browsers are patient and often show it all the same; an examiner is less so.

A few tags have nothing to enclose, and therefore no partner: `<br>` (new line), `<hr>` (line across) and `<img>`. They are called **empty elements**. All others are **container elements**.

::: Tag or attribute?
? In `<img src="map.png" width="200">`, what is the tag, what are the attributes and what are the values?
The name directly after the bracket is the tag.
What stands before each = sign is an attribute, what stands behind it is a value.
= tag img; attributes src and width; values map.png and 200
:::

## The tags that CBSE names

| Purpose | Tags | Remember |
| Headings | `<h1>` to `<h6>` | h1 is the largest, h6 the smallest |
| Text | `<p>` `<br>` `<b>` `<i>` `<u>` `<sup>` `<sub>` | sub for H₂O, sup for 10³ |
| Lists | `<ul>` `<ol>` `<li>` `<dl>` `<dt>` `<dd>` | dt is the word, dd its description |
| Links | `<a href="…">` | for a mail: mailto: |
| Tables | `<table>` `<tr>` `<th>` `<td>` | row by row |
| Media | `<img>` `<audio>` `<video>` | controls shows the buttons |
| Forms | `<form>` `<input>` `<select>` | the type decides |

## Tables are built row by row

There is no tag for a column. You write the first row from left to right, then the second. If a cell is to reach over two columns, use `colspan`; over two rows, `rowspan`.

```html
<table border="1">
  <tr><th>Day</th><th>Event</th></tr>
  <tr>
    <td>Monday</td>
    <td>Wrestling</td>
  </tr>
  <tr>
    <td colspan="2">Tuesday: rest</td>
  </tr>
</table>
```

::: Count the cells
? In the table above, how many `<td>` does the last row have, and why is that no mistake?
The first two rows have two cells each.
The last cell carries colspan="2" and counts for two.
= one td, and the table is still complete
:::

## A form asks questions

```html
<form>
  Name: <input type="text" name="n"><br>
  <input type="password" name="p">
  <input type="radio" name="f"> Veg
  <input type="radio" name="f"> Egg
  <input type="checkbox"> Bus
  <input type="submit" value="Send">
</form>
```

**Radio** buttons with the same `name` allow only one choice. **Checkboxes** allow several. If your two radio buttons can both be on, the names differ. That is the most frequent mistake in the lab.

## CSS: the clothes

HTML says *this is a heading*. CSS says *headings are dark green*. If you want to change the colour of 40 headings, you change one line.

```html
<style>
  h1 { color: darkgreen; }
  p {
    font-family: Georgia;
    margin: 10px;
  }
  img {
    border: 2px solid maroon;
    padding: 6px;
    float: right;
  }
</style>
```

The pattern is always: selector, brace, property, **colon**, value, **semicolon**. In HTML there is an equals sign, in CSS a colon. Those who write `color=green` in CSS get no error message, only a black heading.

**Margin** is the space outside the border, between the neighbours. **Padding** is the space inside, between the border and the picture. Think of a parcel: padding is the straw in the box.

::: Why does it stay black?
? `h1 { colour: green }` changes nothing. Why?
CSS knows only the American spelling.
It silently passes over a property that it does not know.
= it must be `color`
:::

## An image that does not appear

Check in this order: Is the file name exactly right, small and capital letters included? Is the ending .jpg or .jpeg? Does the picture lie in the same folder as the page? Nine times out of ten it is one of these three. The text in `alt` appears in the meantime, and a screen reader reads it to blind visitors. So write what one sees there, not “image1”.

## Ten pages for the report file

The practical wants at least ten HTML pages. Do not make ten that have nothing to do with one another. Make one small website about something you know better than your teacher: your village, your team, your grandmother’s pickles. One page with a table of prices, one with a form for orders, one with a list, one with a video, all joined by links. Then you can answer any question in the viva, for you have thought of everything yourself.
