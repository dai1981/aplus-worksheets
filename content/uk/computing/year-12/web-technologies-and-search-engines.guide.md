## Three languages, one button

```html
<button id="like" class="big">Like</button>
<p id="count">0</p>
<script src="like.js"></script>
```

```text
/* CSS */
.big { font-size: 24px; background-color: teal; }

// JavaScript
var n = 0;
document.getElementById("like").onclick = function () {
    n = n + 1;
    document.getElementById("count").innerHTML = n;
};
```

::: Who does what?
= HTML: *there is* a button. CSS: it is big and green-blue. JavaScript: *something happens* when you click
:::

::: Reload the page. What does the counter show?
= 0. JavaScript runs in your browser, and forgets. To keep likes for all, the server has to know about them
:::

## Client-side or server-side?

| | Client (browser) | Server |
| speed | at once, no journey | there and back |
| load | on the user’s device | on the server |
| can be seen and changed by the user? | **yes** | no |
| good for | effects, first check of a form | passwords, prices, stock, databases |

::: Attack!
? A shop works out the total in the browser and sends it to the server. What does a rogue do?
= He changes 89.99 to 0.01 and sends it off. **Check in the browser for comfort, on the server for safety.** Always both
:::

::: Six cases
? a) "The passwords don’t match" b) Is the username taken? c) A picture gallery d) Take off a voucher e) Is there an @ in it? f) Store marks
= client: a, c, e. server: b, d, f
:::

## How does a search engine know everything?

It doesn’t search the web when you ask. It has done so *long before*.

!flow crawl ; index ; rank ; answer | The first three happen before you have typed anything

1. **Crawl**: a program (*spider*) loads a page, notes all links, loads those …
2. **Index**: a gigantic table: word → pages on which it stands
3. **Rank**: which are good?

::: A tiny index
? Page 1: "badger eats worm". Page 2: "worm likes rain". Page 3: "badger likes rain". Set up the index, and look up *badger rain*.
badger: 1, 3; eats: 1; worm: 1, 2; likes: 2, 3; rain: 2, 3
= In both lists: page 3
:::

## PageRank: votes that weigh differently

A link is a recommendation. One from an important page counts for more; and whoever recommends a hundred gives each only a hundredth.

PR(A) = (1 − d) + d × ( {PR(T1)//C(T1)} + … + {PR(Tn)//C(Tn)} )

- T1 … Tn: pages that link to A. C: number of links going *out* from that page.
- d = 0.85: the *damping factor*. With 15% probability a bored surfer jumps somewhere else.

!net A=80,50 B=230,50 C=155,140 A>B A>C B>C C>A 320x180 | A links to B and C, B to C, C to A

::: First round, all start with 1
A: only from C, which has 1 link: 0.15 + 0.85 × 1 = 1
B: from A, which has 2 links: 0.15 + 0.85 × 0.5 = 0.575
C: from A and B: 0.15 + 0.85 × (0.5 + 1) = 1.425
= C leads. In the next round you put in the new values, and so on, until hardly anything changes
:::

Let the computer do it (here all pages are worked out anew at the same time):

```py
links = {"A": ["B", "C"], "B": ["C"], "C": ["A"]}
pr = {p: 1.0 for p in links}
for step in range(60):
    new = {}
    for p in links:
        share = 0
        for q in links:
            if p in links[q]:
                share += pr[q] / len(links[q])
        new[p] = 0.15 + 0.85 * share
    pr = new
for p in pr:
    print(p, round(pr[p], 2))
---
A 1.16
B 0.64
C 1.19
```

::: Why is A nearly as good as C, with only *one* link?
= The link comes from the strongest page, and C gives its whole vote to A
:::

::: How would you cheat? And why does it no longer help?
? Build 1,000 pages which all link to yours.
= Nobody links to those, so they are worth almost nothing (0.15 each, but still something in bulk). Search engines find such *link farms* and take no notice of them. And today hundreds of other signals count: content, mobile-friendliness, speed, how fresh it is
:::

## Lossy, lossless, and the first second

::: A page takes 9 seconds on the train. What do you do?
= Photos as JPEG in the size in which they are shown; logos as PNG or SVG; CSS and JavaScript in their own files, so that the browser keeps them (*cache*) and needn’t fetch them again for page two
:::

## Forms: GET or POST?

- **GET** puts the data in the address: `search?q=otter`. Can be bookmarked. *Never for passwords!*
- **POST** sends it in the body of the request.

::: Which one?
? a) search b) log in c) filter by price d) upload a photo
= GET: a, c. POST: b, d
:::
