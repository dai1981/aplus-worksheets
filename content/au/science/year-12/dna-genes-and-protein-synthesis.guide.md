## Two metres in a speck

Each of your cells holds two metres of DNA in a nucleus about 6 µm wide. It is as if you stuffed 40 km of fine thread into a tennis ball, and could still find any sentence on it within seconds. And although a cell in your eye and a cell in your liver have the *same* thread, they read different pages. This guide follows one sentence all the way from the thread to the finished protein.

## The molecule

| | DNA | mRNA | tRNA |
| Strands | 2, antiparallel | 1 | 1, folded |
| Sugar | deoxyribose | ribose | ribose |
| Bases | A T C G | A **U** C G | A U C G |
| Lifetime | the life of the cell | minutes to hours | reused |
| Job | archive | working copy | brings amino acids |

*Antiparallel:* one strand runs 5′ → 3′, the other 3′ → 5′. This detail explains almost everything that follows, because **DNA polymerase can only build in the 5′ → 3′ direction**.

::: Chargaff
? In the DNA of a Tasmanian devil 29% of the bases are A. How much G? Can you say the same about its mRNA?
A = T = 29% → 58%; C + G = 42%
= 21% G. For mRNA no: it has one strand, and there is no partner that would force A = U
:::

## Replication

1. **Helicase** opens the helix by breaking the hydrogen bonds.
2. **Primase** lays down a short RNA primer.
3. **DNA polymerase** adds nucleotides, 5′ → 3′, and proofreads.
4. *Leading* strand: in one go. *Lagging* strand: in pieces (**Okazaki fragments**).
5. **Ligase** joins the pieces.

::: Meselson and Stahl in your head
? Bacteria grown in heavy ¹⁵N are moved to light ¹⁴N. What share of the DNA molecules contains heavy nitrogen after 1, 2 and 3 divisions?
Only the two original strands are heavy. They always end up in 2 molecules.
2 of 2; 2 of 4; 2 of 8
= 100%, 50%, 25%. After *one* division all are of medium weight: this ruled out the "conservative" model
:::

*Telomeres.* At the end of the lagging strand there is no room for a last primer. So chromosomes get shorter with every division. The enzyme that repairs this, *telomerase*, was discovered in 1984 by **Elizabeth Blackburn**, who was born in Hobart: Nobel Prize 2009.

## From gene to protein

!draw 360 214 ; r 10 10 340 92 L 10 ; t 58 30 "nucleus" 14 ; r 26 42 74 30 G 8 ; t 63 62 "DNA" 14 W ; r 142 42 86 30 O 8 ; t 185 62 "pre-mRNA" 13 ; r 268 42 70 30 Y 8 ; t 303 62 "mRNA" 14 ; > 102,57 138,57 K ; > 230,57 264,57 K ; t 120 92 "transcription" 13 ; t 247 92 "splicing" 13 ; > 303,74 303,140 K ; t 248 126 "nuclear pore" 13 ; r 252 144 98 34 S 10 ; t 301 166 "ribosome" 14 ; > 248,161 172,161 K ; t 208 152 "translation" 13 ; r 64 144 104 34 R 10 ; t 116 166 "polypeptide" 14 W ; > 60,161 24,161 K ; t 40 196 "folding" 13 ; t 210 200 "Golgi, export or use in the cell" 13 D | In bacteria there is no nucleus and no splicing. Ribosomes start while the mRNA is still being made.

**Transcription.** RNA polymerase binds to the *promoter*, reads the **template strand** 3′ → 5′ and builds the mRNA 5′ → 3′. The mRNA therefore looks like the *coding* strand, with U instead of T.

**Processing** (eukaryotes): introns out, exons joined, cap at the front, poly-A tail behind. By *alternative splicing* about 20 000 human genes give rise to more than 100 000 different proteins.

**Translation.** Start at AUG. tRNA with the matching *anticodon* → peptide bond → the ribosome moves on by one codon → stop at UAA, UAG or UGA.

::: From the template to the peptide
? Template strand, 3′ TAC CGT AAA CTC ATT 5′. mRNA? Peptide? (AUG Met, GCA Ala, UUU Phe, GAG Glu, UAA stop)
mRNA: 5′ AUG GCA UUU GAG UAA 3′
= Met–Ala–Phe–Glu. The stop codon brings *no* amino acid
:::

::: Counting backwards
? A protein consists of 146 amino acids. How many bases does the coding part of the mRNA have at least, including start and stop? Why is the gene ten times as long in reality?
146 × 3 + 3 (stop) = 441, plus 3 if the first Met was cut off later.
= Introns, promoter and untranslated regions
:::

**Properties of the code:** *triplet* (4³ = 64 codons for 20 amino acids), *degenerate* (several codons for one amino acid: many mutations stay silent), *non-overlapping*, and *almost universal*. The last one is the reason why a bacterium can produce human insulin, and it is strong evidence for a common ancestor.

## The same book, different pages

| Level | Switch | Example |
| chromatin | methyl groups on DNA: silent. Acetyl groups on histones: open | X inactivation |
| transcription | transcription factors bind to promoter or enhancer | hormones such as testosterone |
| after transcription | splicing, microRNA | RNA interference |
| protein | folding, cutting, attaching groups | insulin is cut out of proinsulin |

RNA interference as a tool in plants was developed to a large extent at **CSIRO in Canberra** by *Peter Waterhouse and Ming-Bo Wang* in the 1990s. A short double-stranded RNA tells the cell: "destroy any mRNA that looks like this". Crops can be protected from viruses in this way.

::: Hot or cold?
? In central bearded dragons, embryos with ZZ chromosomes are male. If the eggs lie above 32 °C, ZZ animals become *female*. The DNA doesn't change. What does?
= Gene expression. Heat alters how certain mRNAs are spliced, and other proteins are made. Scientists at the University of Canberra showed this. In a warmer climate it could upset the balance of the sexes
:::

**Epigenetics:** methylation patterns can be passed on from cell to daughter cell, and are influenced by food, stress and toxins. *It is not a change in the sequence*, and thus no mutation.

## The mistakes that examiners list

- "The DNA leaves the nucleus."
- "Amino acids are made during translation." They are *joined*. tRNA brings them ready-made.
- "The anticodon is on the mRNA."
- "Codons on tRNA code for..." The table always lists **mRNA codons**.
- T in RNA, U in DNA.
- Confusing *replication* and *transcription*: whole genome against one gene; DNA polymerase against RNA polymerase.

## Activity: code your name

Every amino acid has a one-letter abbreviation (M = Met, A = Ala, T = Thr...). Write your name (or a word without B, J, O, U, X, Z) as a peptide. Find an mRNA, then the template strand of the DNA. How many *different* mRNAs would give the same name? Multiply the numbers of codons, and you will see what "degenerate" means.
