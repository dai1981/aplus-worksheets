## Only two words to remember, but exactly

- **Lossless:** the original can be **completely reconstructed**.
- **Lossy:** only an **approximation** can be reconstructed, but usually the number of bits is reduced much more.

The exam often asks: *"In which situation would you choose …?"* Then look for the priority in the text.

| The text says … | Choose |
| every detail, exact copy, later editing, legal, medical | lossless |
| smallest size, slow connection, limited storage, quick | lossy |
| text, code, bank data | lossless, always |

::: Read for the priority
? A photographer sends a client 500 previews by a slow connection. The client only wants to choose. Later the chosen ones are printed as a poster.
= Previews: lossy. For the poster: lossless (or the original file). The same person, the same photos, but two different needs.
:::

## Run-length encoding

::: Encode and count
? RRGGGGGRRRGGGGGGRRRRRR
2 R, 5 G, 3 R, 6 G, 6 R
Check: 2 + 5 + 3 + 6 + 6 = 22 characters. Count the original: 22 ✓
= 2R 5G 3R 6G 6R
:::

The check by adding takes five seconds and finds nearly every mistake.

::: And backward
? 3A 1B 4A
= AAABAAAA
:::

In pseudocode, a run-length encoder for bits looks like this. It stores only the *lengths*:

```csp
data ← [0, 0, 0, 1, 1, 0]
runs ← []
n ← 1
i ← 2
REPEAT LENGTH(data) - 1 TIMES {
  IF (data[i] = data[i - 1]) {
    n ← n + 1
  }
  ELSE {
    APPEND(runs, n)
    n ← 1
  }
  i ← i + 1
}
APPEND(runs, n)
DISPLAY(runs)
---
[3, 2, 1]
```

::: Why the last APPEND?
? What would be missing without it?
Within the loop a run is only stored when the *next* one starts. After the last run none starts.
= The last run (the 1). Forgotten last pieces are among the most common errors with lists.
:::

## A dictionary of patterns

Another lossless idea: give a symbol to a pattern that repeats.

::: Unpack it
? ⚙ = "round " and the text: "The wheels on the bus go ⚙and ⚙, ⚙and ⚙"
Put in the pattern each time.
= The wheels on the bus go round and round , round and round
:::

It is worth it only when the pattern is long or comes often. The dictionary itself needs space, too!

## True or false? Typical traps

1. *"Fewer bits always means less information."* **False.** With lossless compression all of the information is still there.
2. *"Lossy is always smaller than lossless."* **False** as a strict sentence. *Usually*, yes, but a tiny drawing with three colors can be smaller as a PNG than as a JPEG.
3. *"Compressing makes data secret."* **False.** Anybody can unpack a ZIP. Secret is *encryption*.
4. *"Each algorithm works well on each file."* **False.** It depends on how much is repeated.

::: Find the best candidate
? Which one shrinks the most with run-length encoding? (a) a black-and-white drawing with large areas (b) a photo of a forest (c) random numbers
= (a). In (b) and (c) neighbors are almost never equal, and the "compressed" file could even be larger.
:::

## Calculate with sizes

::: How much is saved?
? 8 MB becomes 2 MB with lossless and 0.5 MB with lossy compression. The connection carries 4 megabits per second. How long does each one take?
8 MB × 8 = 64 megabits, 64 ÷ 4 = 16 s
2 MB: 16 ÷ 4 = 4 s
0.5 MB: 4 ÷ 4 = 1 s
= 16, 4, and 1 second
:::

(Bandwidth is in *bits*, sizes are in *bytes*. That is why × 8.)

## Once gone, always gone

Take a photo, save it as a JPEG, open it, save it again, and do this 50 times. It gets worse each time, since every time details are thrown away. This is called *generation loss*. With PNG, the 50th copy is exactly equal to the first. That is a good reason to keep one lossless original.

**Three-sentence summary for your notes:** Compression reduces bits. Lossless = exactly back. Lossy = smaller, but never exactly back. Now cover the page and explain to somebody why your bank does not use lossy compression. *($1,204.17 would become "about $1,200.")*
