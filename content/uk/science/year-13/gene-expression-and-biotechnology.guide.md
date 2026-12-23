## Every cell has the whole library

Skin and liver have the same DNA. What makes them different is which books are open.

| Cell | Can become |
| **totipotent** | everything, also the placenta: first few divisions |
| **pluripotent** | every cell of the body |
| **multipotent** | a few kinds: bone marrow |
| **unipotent** | one kind: heart muscle |

::: iPS cells
? In 2006 Shinya Yamanaka turned skin cells back into pluripotent cells, using genes for four transcription factors. Which ethical problem does that avoid, and what risk remains?
= No embryos are destroyed. But such cells may divide out of control
:::

## Switches

**Transcription factor:** goes into the nucleus, binds to the promoter, starts or stops transcription.

::: Oestrogen, in order
? It opens the binding site for DNA / it passes through the membrane (lipid-soluble) / RNA polymerase starts / it binds to a receptor
= Through the membrane → binds to the receptor → its shape changes, and the DNA-binding site is free → into the nucleus, binds to the promoter → RNA polymerase starts
:::

**Epigenetics:** the letters stay, but the access changes.

| | On | Off |
| DNA **methylation** | less | **more** |
| histone **acetylation** | **more** (DNA is looser) | less |

::: Remember which
= **M**ethylation **m**utes. **A**cetylation **a**ctivates
:::

::: Agouti mice
? Genetically the same, one yellow and fat, one brown and slim. The mother of the brown one had food with many methyl groups. Explain.
= The gene was methylated in the brown one, so it is switched off. That can last a lifetime, sometimes longer
:::

**RNA interference (siRNA):** double-stranded RNA is cut → one strand binds in an enzyme complex → finds the complementary mRNA → it is cut. So a protein is not *translated*, although the gene is read.

In 1961 **Mary Lyon** at Harwell in Oxfordshire was looking at mice with spotted coats. She had the idea that in each cell of a female one of the two X chromosomes is switched off, at random, quite early. A tortoiseshell cat shows it to you: orange or black in patches, depending on which X is asleep. That is why such cats are nearly always female.

## Cancer: accelerator and brake

| | Normal job | Goes wrong when |
| **proto-oncogene** | accelerator | stuck *on* (mutation, less methylation) |
| **tumour suppressor** | brake | *lost* (mutation, more methylation) |

::: How many hits?
? For which is one damaged allele enough, for which must both be lost?
= Accelerator: one. Brake: both. In families with a faulty *BRCA1* the first brake is broken from birth
:::

::: Benign or malignant?
= Benign: grows slowly, in a capsule, stays where it is. Malignant: grows fast, invades tissue, spreads (**metastasis**)
:::

## Cutting, joining, multiplying

::: Three ways to get a gene
= 1) From mRNA with **reverse transcriptase**: no introns, and plenty of mRNA in the right cell. 2) Cut out with **restriction enzymes**. 3) "Gene machine": built from the known amino acid sequence
:::

::: Why no introns?
? A human gene is put into a bacterium straight from the genome, and the protein is wrong. Why?
= Bacteria cannot splice. They translate the introns as well
:::

!flow cut_gene_and_plasmid ; join_with_ligase ; into_the_cell ; find_the_right_ones | The *same* restriction enzyme for both, so that the sticky ends match.

::: Markers
? 10,000 cells: only 1 in 100 takes up a plasmid, and in half of those the plasmid closed without the gene. How many are useful? How do you find them?
10000 ÷ 100 = 100
100 ÷ 2 = 50
= 50. The gene is put *into the middle* of a marker (e.g. one for glowing green): the cells you want do **not** glow, but survive the antibiotic
:::

### PCR

| °C | What |
| 95 | strands separate |
| 55 | **primers** bind |
| 72 | *Taq* polymerase copies |

::: Why does the curve level off?
? After 30 cycles 2³⁰ = 1,073,741,824 copies in theory. In practice fewer.
= Primers and nucleotides run out, and the enzyme wears out
:::

::: Why primers?
= The polymerase can only extend, not begin. They mark the piece you want. And they stop the strands from joining again
:::

## Leicester, 10 September 1984, 9:05 in the morning

**Alec Jeffreys** pulled an X-ray film out of the developer. On it were bars, different for every member of a family. Within minutes he and his team were writing down what one could do with it. **VNTRs**: short sequences, repeated a different number of times in each person.

The first case was not a crime. A boy from Ghana was to be sent away, because the officials did not believe that he was his mother’s son. The bars proved it. In 1986 the police in Leicestershire asked him about the murder of two girls. A 17-year-old had confessed. The DNA showed that he was *innocent*, and later led to the real culprit.

!draw 440 200 ; r 60 24 60 150 W+K ; r 140 24 60 150 W+K ; r 220 24 60 150 W+K ; r 300 24 60 150 W+K ; r 70 50 40 6 K ; r 70 86 40 6 K ; r 70 120 40 6 K ; r 70 150 40 6 K ; r 150 50 40 6 K ; r 150 70 40 6 K ; r 150 120 40 6 K ; r 150 138 40 6 K ; r 230 70 40 6 K ; r 230 104 40 6 K ; r 230 138 40 6 K ; r 230 160 40 6 K ; r 310 60 40 6 K ; r 310 96 40 6 K ; r 310 128 40 6 K ; r 310 160 40 6 K ; t 90 192 "mother" 13 ; t 170 192 "child" 13 ; t 250 192 "man 1" 13 ; t 330 192 "man 2" 13 ; t 400 40 "large" 12 ; t 400 164 "small" 12 | Every band of the child must come from one of the two parents.

::: Who is the father?
? First cross out the bands that come from the mother.
= Two bands of the child match the mother. The other two match man 1. Man 2 has neither of them
:::

::: Steps for 5 marks
= Extract, amplify (PCR), cut with restriction enzymes, **electrophoresis** (DNA is negative, goes to +, small ones go furthest), transfer to a membrane, labelled **probes**, develop
:::

::: Gene therapy
? Why does it have to be repeated for the lungs in cystic fibrosis, but perhaps not in bone marrow?
= Lung cells die and are shed. Stem cells pass the new gene on to all their daughter cells
:::
