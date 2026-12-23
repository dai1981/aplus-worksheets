## The fastest librarian in the world

You type three words. In half a second you get a list of millions of pages. Did the search engine just read millions of pages? No! It did the work **before** you asked.

!flow Crawl:_robots_read_pages ; Index:_a_huge_list_of_words ; Rank:_the_best_ones_first | Two of the three steps are done long before you search.

## Step 1: Crawl

A **crawler** (also *spider* or *bot*) is a program. It opens a page, reads it, and follows every **link** on it to the next page. There it does the same. Like a spider it runs along the threads of the *web*.

::: Can the spider find it?
? You make a page about your hamster. No other page has a link to it. Will the crawler find it?
It only follows links.
= Probably not, unless you tell the search engine about it.
:::

It comes back again and again, to a news page every few minutes and to a quiet page perhaps once a month. So the very newest things may be missing.

## Step 2: Index

It writes down which word is on which page. Here are three small pages:

- Page A: *The cat sleeps.*
- Page B: *The dog chases the cat.*
- Page C: *A dog sleeps all day.*

| Word | Pages |
| cat | A, B |
| dog | B, C |
| sleeps | A, C |
| chases | B |

::: Use the index
? You search for *dog sleeps*. Which page has both words?
dog: B, C. sleeps: A, C. What is in both lists?
= Page C. We never had to read the pages again!
:::

That is the secret of the speed. In a thick book you also look at the back and do not read all 400 pages.

## Step 3: Rank

A million pages have the word "cat." Which one goes on top? The engine gives points, a bit like a judge at a contest:

- Are your words in the **title** or only once at the bottom?
- Do many **other pages link** to it? A link is like a vote.
- Is it **new**? (Important for "weather," not for "dinosaurs.")
- Is it easy to read and quick to open?
- Is it **near** you? (Important for "pizza.")

The two founders of Google had the idea with the links in 1998, as students: *a page is important if important pages point to it.*

::: Who is on top?
? Page X says "volcano" 200 times and nobody links to it. Page Y says it 8 times, and 50 schools and museums link to it.
= Page Y. Just repeating a word is an old trick, and it does not work any more.
:::

## What the list does not tell you

- **Ads:** Some places are *sold*. Look for "Sponsored."
- **Not everything is in it.** Pages behind a password, such as your report card, do not belong there. Good!
- **It guesses who you are.** Where you live and what you clicked before can change the list.
- **First does not mean true.** It means "many people found this useful."
- **AI answers** at the top are put together by a program from many pages. They can mix things up. Look for the pages that they name.

## Search like a pro

| You type | What it does |
| "red panda" | exactly these two words side by side |
| jaguar -car | leaves out pages with *car* |
| volcano site:nasa.gov | searches only at NASA |

::: Your turn
? You need facts about the planet Mercury and not about the metal or the car brand. Give two ways.
= *mercury planet* or *mercury -metal -car* or *mercury site:nasa.gov*
:::

## Be a search engine

Play it with your family. Everyone writes one sentence about an animal on a card. You make an index on a big sheet. Then somebody "searches" for two words. How fast can you find the cards? Now agree on rules for the ranking: who should be on top? You will notice that this is the hardest part, because there is no single right answer.
