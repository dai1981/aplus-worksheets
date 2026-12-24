## One letter, one plane ticket

In the early 1980s bacteria that live in hot springs were a hobby of a few specialists. Then an enzyme from one of them, *Thermus aquaticus*, made it possible to copy DNA in a test tube. Today **PCR** stands behind paternity tests, COVID swabs, the labels on fish at the market and the breeding programme of the Tasmanian devil. This guide starts with nature's own changes to DNA, and then looks at ours.

## Mutations: size and consequence

| Point mutation | Codon change | Effect on the protein |
| **silent** | GAA → GAG | Glu → Glu: none |
| **missense** | GAG → GUG | Glu → Val: sickle cell anaemia |
| **nonsense** | GAG → UAG | stop: far too short |
| **frameshift** (insertion/deletion) | everything after it | mostly useless |

THE CAT ATE THE RAT → delete the first E → THC ATA TET HER AT. *Three* bases missing do much less harm: one amino acid is lost, but the frame stays (this is the most common cause of cystic fibrosis).

**Chromosomal mutations:** deletion, duplication, inversion, translocation. **Mutagens:** UV-B (joins neighbouring T: dimers), ionising radiation, chemicals (benzopyrene in smoke), some viruses.

::: Is a mutation passed on?
? UV light damages a skin cell. Radiation damages an egg cell. Difference for the children?
= *Somatic*: only that person (cancer possible). *Germ-line*: may be passed on. Only the second kind is raw material for evolution
:::

In Queensland more people per head get melanoma than nearly anywhere else. The cause is simple: skin adapted to northern Europe under a sun at 27° S.

## The toolbox

| Tool | Does | Comes from |
| **restriction enzyme** | cuts at a certain sequence, often with *sticky ends* | bacteria, against viruses |
| **ligase** | glues sugar and phosphate | every cell |
| **plasmid** | carries the gene into the bacterium | bacteria |
| **reverse transcriptase** | mRNA → cDNA, *without introns* | retroviruses |
| **Taq polymerase** | copies at 72 °C | hot springs |
| **Cas9 + guide RNA** | cuts where the guide leads | bacteria, against viruses |

::: Fragments
? A *circular* plasmid of 5000 bp is cut in 3 places: 400, 1900, 4200. A *linear* piece of the same length at the same positions. Fragments?
Circular: 1500, 2300, and 5000 − 4200 + 400 = 1200
Linear: 400, 1500, 2300, 800
= 3 and 4 fragments. *n* cuts: circle → n, line → n + 1
:::

::: Why cDNA?
? A bacterium with the complete human insulin gene makes a useless protein. Why? Solution?
Bacteria can't splice out introns.
= Start from the mRNA of pancreas cells and make cDNA. *Insulin* has been produced in this way since 1982
:::

## PCR: 30 rounds

!draw 360 196 ; - 40,170 344,170 K 3 ; - 40,170 40,10 K 3 ; - 44,150 60,30 R 4 ; - 60,30 92,30 R 4 ; - 92,30 112,104 B 4 ; - 112,104 144,104 B 4 ; - 144,104 160,74 G 4 ; - 160,74 220,74 G 4 ; - 220,74 232,30 R 4 ; - 232,30 260,30 R 4 ; - 260,30 280,104 B 4 ; - 280,104 306,104 B 4 ; - 306,104 320,74 G 4 ; - 320,74 340,74 G 4 ; t 78 20 "95 °C" 13 R ; t 130 124 "55 °C" 13 B ; t 190 64 "72 °C" 13 G ; t 78 156 "separate" 13 R ; t 132 144 "primers bind" 13 B ; t 204 98 "Taq builds" 13 G ; t 190 190 "one cycle, about 2 minutes" 13 ; t 20 14 "T" 14 | The three steps, over and over again.

> copies = start × **2ⁿ**

::: Blood on a leaf
? A trace contains 8 copies. How many cycles are needed for over 10 million?
8 × 2ⁿ > 10⁷ → 2ⁿ > 1.25 × 10⁶
2²⁰ = 1.05 × 10⁶, 2²¹ = 2.1 × 10⁶
= 21 cycles, about 45 minutes. *The flip side:* a single copy that has drifted in is multiplied just as faithfully. So: gloves, separate rooms, a control without DNA
:::

In a real-time PCR you read off the *Ct value*: how many cycles until the signal appears. **Low Ct = much virus.**

## Gel electrophoresis

DNA is negative (phosphate) → it moves to the **positive** pole. Small pieces slip through the mesh faster → further. A *ladder* with known sizes serves as a ruler.

**DNA profile:** not genes are compared, but short repeats (STRs) at about 20 loci. At each locus you have two lengths, one from each parent.

::: Whose joey?
? Loci (repeats): mother 8/11, 14/16. Joey 11/12, 14/19. Male X: 12/13, 17/19. Male Y: 12/12, 15/16. Father?
From the father come 12 and 19.
= X. Y has 12, but no 19. One mismatch rules him out, *one match proves nothing*
:::

Rangers and customs use the same technique against smuggling: feathers, eggs and scales tell the species, and often even the region.

## Editing with CRISPR

!flow guide_RNA_finds ; Cas9_cuts ; cell_repairs ; gene_changed | Without a template the repair is sloppy: gene switched off. With a template: a new sequence.

*An example with a hot debate:* cane toads. Researchers in Sydney and Queensland are working on tadpoles without the gene for a toxin-activating enzyme: they are meant to be harmless "teachers" for quolls. Another idea is **gene drives** against mice on islands: a gene that passes itself on to nearly *all* offspring instead of half.

::: Arguments, sorted
? Assign to *benefit, risk, value*: "Quolls survive." "The gene drive could reach other continents." "Who may decide for all?" 
= The first two can be investigated, the third can't be answered by science alone. A good evaluation names all three kinds and gives a reasoned judgement
:::

**GM crops in Australia:** *Bt cotton* carries a bacterial gene against caterpillars. The use of insecticides has fallen by more than 85%. At least a small part of the field has to be planted with *non-GM* refuge plants. Why? So that enough non-resistant moths survive and dilute the resistance. (Selection!) The *Gene Technology Regulator* examines each application.

**The Gardasil vaccine** was developed from the work of *Ian Frazer and Jian Zhou* at the University of Queensland: the shell protein of the virus, produced in yeast, assembles by itself into empty, harmless particles. Australia may be the first country to eliminate cervical cancer.

## Not everyone's data

Genomes of Aboriginal and Torres Strait Islander people were once collected without asking, and samples lay in freezers for decades. Today the *National Centre for Indigenous Genomics* in Canberra works under an Indigenous-led board: communities decide what happens with the samples, or whether they are returned. "Technically possible" isn't "allowed".

## Precise language

| Not | But |
| "Mutations arise *because* bacteria need resistance." | They are random. Selection comes afterwards. |
| "All mutations are harmful." | Most are neutral. |
| "PCR copies the whole genome." | Only the piece between the primers. |
| "Transgenic = genetically modified." | Transgenic: gene from *another species*. |

## At the kitchen table

Extract DNA from strawberries: crush, add salt + detergent + water, filter, carefully pour ice-cold alcohol on top. White threads appear at the boundary. Explain the job of each ingredient (membrane, proteins, charge, solubility). And why strawberries? They are *octoploid*: eight sets of chromosomes.
