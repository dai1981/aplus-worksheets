## Part 1: how does unfairness get into a machine?

A computer has no opinion. But it does exactly what its data and its programmers have put into it.

!flow People and history ; Data ; Program ; Decision | Bias can enter at every step.

::: At which step?
? (a) An app for skin diseases was trained nearly only with pictures of light skin. (b) The developer uses the ZIP code to estimate whether somebody pays back a loan. (c) For decades a company mostly hired men; an AI learns from these decisions.
= (a) data: a group is missing. (b) program: a decision of the developer; the ZIP code often says something about income and origin. (c) history: the past was unfair, and the machine learns to go on in the same way.
:::

**(c) is the most difficult one.** The data is *correct*; that is how it really was. But "how it was" is not "how it should be."

### Leaving out a column is not enough

"We have simply deleted the column *gender*." It does not help much: the first name, the school, or the sport can give it away. Such columns are called *proxies*.

### Accuracy hides something

::: Look at the groups
? A program recognizes faces. Group A: 900 pictures, 890 right. Group B: 100 pictures, 70 right. How good is it?
All together: 960 of 1,000, that is 96%.
A: about 99%. B: 70%.
= "96% accurate" sounds excellent. But for group B almost every third result is wrong. Always ask: *for whom?*
:::

## What helps?

- collect data from **all** groups who will use it
- **test** for each group separately
- a **diverse team**: people notice what concerns them
- people decide in the end, not the program alone
- explain how a decision came about, and allow objections
- check again **after** the release, since the world changes

**True or false?** "Computers are always neutral, because they only calculate." *False.* "Bias is always built in on purpose." *Also false:* mostly nobody notices it. That is exactly why one has to look for it.

## Part 2: many together

**Crowdsourcing:** many people, mostly over the internet, contribute information, ideas, work, or money.

| What is collected? | Example |
| knowledge | an encyclopedia that everybody can edit |
| observations | traffic jams reported by drivers |
| ideas | a contest for a new logo |
| money (*crowdfunding*) | 3,000 people pay in advance for a game |
| computing time | PCs that calculate for research at night |

**Citizen science** is the part of it that serves *research*, and ordinary people take part. They count birds, describe galaxies, or read old handwriting.

::: Citizen science or not?
? (a) 80,000 people report which butterflies they have seen. (b) Customers review a restaurant. (c) Three professors write a paper. (d) Schoolchildren all over the country measure the rain for a climate project.
= (a) and (d). (b) is crowdsourcing, but no science. (c) is science, but without citizens.
:::

## Good, but not without problems

| Strength | Weakness | Remedy |
| much data from everywhere | mistakes by laypeople | several people judge the same picture |
| cheap | people drop out | make it interesting, thank them |
| many points of view | only those with internet take part | also offer it on paper, ask actively |

::: Can one trust laypeople?
? Each person recognizes a galaxy type correctly with 80%. Five people vote, and the majority counts. Is the result better or worse than 80%?
For a wrong result at least three of five would have to err at the same time.
= Better: about 94%. That is why the same picture is shown to many.
:::

And here part 1 comes back: birds are reported mostly where many people *walk*. No reports from the swamp does not mean that there are no birds in the swamp.

::: Find the bias
? A city wants to repair the streets. An app reports potholes by itself, using the motion sensor in the phone. Which streets will be repaired first?
= Those in districts where many people have a car, a new phone, and the app. Poor districts and old people are missing in the data: crowdsourcing *with* computing bias.
:::

**Take part yourself:** on a platform such as *Zooniverse* you can classify real research data in five minutes. Do ten examples. Then write down: what was unclear? How does the project prevent your mistakes from doing any harm?
