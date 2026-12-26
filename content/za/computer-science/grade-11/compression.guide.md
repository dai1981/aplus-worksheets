## The suitcase

You sit on the suitcase and it closes. Nothing has been thrown out: that is **lossless**. Or you leave the third pair of shoes at home: that is **lossy**. Afterwards the shoes are *not* there.

| | Lossless | Lossy |
| After unpacking | exactly the same | nearly the same |
| Saves | some | very much |
| Formats | ZIP, PNG | JPEG, MP3, MP4 |
| Suits | text, spreadsheets, programs | photos, music, film |

::: May it be lossy?
? (a) the marks of Grade 11 (b) a song for the bus (c) the installer of a printer driver
= (a) no (b) yes (c) no: one wrong bit and it does not start
:::

## Counting instead of repeating

Look at the row WWWWWBBBWW. Say instead: *5W 3B 2W*. That is **run-length encoding**. It shines when there is much of the same in a row, as in a sky or a logo.

::: Pack and unpack
? Pack AAAABBC. Unpack 3X1Y2X.
= 4A2B1C; XXXYXX
:::

And if nothing repeats? Then ABAB becomes 1A1B1A1B: twice as long. No method makes *every* file smaller.

Text is packed in a similar way: a word which occurs again and again is written once into a little dictionary and after that only its number is used. In a report on *municipality* that pays off.

## By how much?

::: Per cent
? A folder of 80 MB becomes a ZIP of 20 MB. How many per cent have been saved?
Saved: 60 MB. 60 ÷ 80 = 0,75
= 75%
:::

Do not say *“It is 25% smaller”*. It is 25% *of* its old size and 75% *smaller*. That slip costs a mark in Mathematical Literacy as well.

::: And in time?
? How long does each take to upload at 10 Mbps?
80 MB = 640 Mb: 64 s. 20 MB = 160 Mb: 16 s.
= 48 seconds saved
:::

## Where you need this in CAT

Compressing and extracting is a *skill* in your plan, not a theory of codes. You must be able to:

1. right-click a folder and choose *Compress to ZIP file*
2. **extract** a ZIP *before* you work in it
3. shrink pictures in a document
4. explain why someone should do this

Run-length encoding itself is not in the CAT plan. It is here because it shows in one line how packing is possible at all.

## The trap in the practical exam

You open the exam folder straight from the ZIP file, work for an hour, save, and the changes are gone or lie in a temporary folder. **Extract first.** Check in the title bar that the path does not contain *Temp* or *.zip*.

::: What went wrong?
? Naledi opens *Letter.docx* inside a ZIP. Word says *Read-Only*.
= She has not extracted it. She must extract the folder and open the file from there.
:::

## Not twice

A ZIP of forty JPEG photos is hardly smaller than the photos themselves. They have been squeezed already, and a lemon gives juice only once. For photos a *lower resolution* helps, not ZIP. ZIP still has one advantage: forty files become **one** attachment.

## The squeeze contest

Take four files: a long Word document without pictures, a photo from your phone, an MP3 and a spreadsheet with many rows. Guess for each how many per cent ZIP will save. Then try it and enter guess and result in a table with a formula for the percentage. Who in the group was closest? Find the reason for the greatest surprise and write it down in one sentence that would earn two marks.
