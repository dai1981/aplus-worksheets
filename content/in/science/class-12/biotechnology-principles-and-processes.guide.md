## Scissors, glue, taxi

In 1972 Cohen and Boyer put a foreign gene into a bacterium, and it copied it as if it were its own. Everything they needed they borrowed from bacteria: scissors (**restriction enzymes**), glue (**ligase**), taxi (**plasmid**). The unit has 12 marks with the next chapter, and the paper is fond of *diagrams with mistakes*. So understand *why* each part is there.

## The scissors

*Eco* R I: E from *Escherichia*, co from *coli*, R from strain RY13, I for the first enzyme. It cuts a **palindrome**:

> 5′-G▼AATTC-3′
>
> 3′-CTTAA▲G-5′

Both strands read the same from 5′ to 3′. The cut is staggered: *sticky ends* AATT.

::: Is it a palindrome?
? 5′-GGATCC-3′, 5′-GAATCC-3′, 5′-AAGCTT-3′?
Write the partner and read it backwards
GGATCC → partner read 5′→3′: GGATCC, yes
GAATCC → GGATTC, no
AAGCTT → AAGCTT, yes
= First and third. Gene *and* vector must be cut with the **same** enzyme, otherwise the ends do not fit.
:::

::: How many pieces?
? A DNA has 3 EcoRI sites. How many fragments if it is linear, how many if circular?
3 + 1 = 4; ring: 3
= 4 and 3. With a single cut a ring becomes one line.
:::

## Looking at them: the gel

DNA is negative → moves to the **anode**; small pieces go further. Ethidium bromide + *UV* → orange bands. *Elution:* cut the band out.

## The taxi: pBR322

| Part | What for |
| *ori* | copying, and how many copies |
| ampᴿ, tetᴿ | markers: who got in? |
| cloning sites | one place for each enzyme |
| *rop* | protein for replication |

::: Which colony is the right one?
? Your gene was put into tetᴿ at the BamH I site. Three colonies: A grows on neither ampicillin nor tetracycline, B on both, C on ampicillin only.
A has no plasmid
B has plasmid, *tet* whole, so without insert
C: *tet* broken
= C. **Insertional inactivation.** More convenient: blue-white. Gene in *lacZ* → *white* colonies are the ones you want; one plate is enough.
:::

For plants: *Agrobacterium tumefaciens*, a natural genetic engineer; its Ti plasmid has been disarmed. For animals: disarmed retroviruses.

**In at the door:** Ca²⁺ on ice, 42 °C heat shock, ice; or micro-injection (animals), *gene gun* with gold (plants).

## PCR: one becomes a thousand million

!cycle Denature 94 °C ; Anneal 54 °C ; Extend 72 °C | Two primers, four nucleotides, Taq polymerase

::: Thirty rounds
? How many copies from one molecule after 10, 20, 30 rounds?
2^10 = 1024
2^20 = 1048576
2^30 = 1073741824
= A thousand, ten lakh, over a hundred crore. *Taq* from a hot spring bacterium survives 94 °C; otherwise one would have to add new enzyme each round. In 2020 half of India learnt the word RT-PCR: first turn the RNA of the virus into DNA.
:::

## Seven steps, one answer

1. Isolate DNA (lysozyme for bacteria, *cellulase* for plants, *chitinase* for fungi; RNase, protease; cold ethanol).
2. Cut.
3. PCR.
4. Ligate.
5. Into the host.
6. Grow in quantity.
7. **Downstream**: separate, purify, preserve, test.

**Bioreactor:** 100–1000 L, stirrer, O₂, pH, temperature, foam control, sampling port. *Stirred-tank* and *sparged*: in the second, bubbles give more surface for O₂.

*Two pillars:* genetic engineering and **sterile** conditions. One foreign germ and the whole tank is lost.

**Field and lab diary:** cut paper strips with 60 letters of DNA (both strands). Hide two GAATTC. “Cut” with scissors in the staggered way, exchange a piece with your neighbour’s strip, glue. Which bonds did the scissors open, which the hydrogen bonds hold? Then take pBR322 on paper as a ring and mark what antibiotic you would use for an insert in ampᴿ.
