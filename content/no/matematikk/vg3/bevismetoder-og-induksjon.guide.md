## Dominobrikker
**Induksjon** viser uendelig mange påstander med to steg:
1. *Grunntrinnet*: Første brikke faller. Påstanden gjelder for n = 1.
2. *Induksjonstrinnet*: Faller én, faller den neste. Anta for n = k, og vis for k + 1.
Uten det første står alle. Uten det andre faller bare den første.
::: Summen av oddetall
? Vis at 1 + 3 + 5 + … + (2n − 1) = n².
n = 1: 1 = 1². Stemmer
Anta summen til (2k − 1) er k²
Legg til neste oddetall 2k + 1: k² + 2k + 1
= (k + 1)², og beviset er ferdig
:::
Skriv tydelig *hvor* du bruker antakelsen. Er den ikke brukt, er noe galt.
## Delelighet
Vis at 7ⁿ − 1 er delelig med 6. For k + 1: 7 · 7ᵏ − 1 = 7(7ᵏ − 1) + 6. Første ledd er delelig med 6 etter antakelsen, det andre åpenbart.
## Finn riktig metode
| Påstand | Metode |
| gjelder for alle n ≥ 1 | induksjon |
| «det finnes ingen …» | motsigelse |
| «hvis p, så q» | direkte eller kontrapositivt |
| «alle …» som er usant | ett moteksempel |
## Et klassisk motsigelsesbevis
Det finnes uendelig mange primtall. Anta at det bare er endelig mange. Gang dem sammen, og legg til 1. Det nye tallet gir rest 1 ved deling på hvert av dem, så det må ha en primfaktor som *ikke* står på lista. Motsigelse. Euklid skrev dette for over 2300 år siden.
Produktet pluss 1 trenger ikke selv være et primtall: 2 · 3 · 5 · 7 · 11 · 13 + 1 = 59 · 509.
## Falskt induksjonsbevis
«Alle hester har samme farge.» Med én hest er det sant. Har k hester alltid lik farge, ta bort én av k + 1, og så en annen … Trinnet svikter fra 1 til 2, for da finnes ingen felles hest i de to gruppene.
## Hanois tårn
Flytt n skiver fra pinne A til C. Én om gangen, aldri stor på liten. Finn færrest flytt for 1, 2, 3 og 4. Gjett formelen, og bevis den med induksjon. Skriv en rekursiv funksjon som løser oppgaven. Hvor lenge tar 64 skiver med ett flytt i sekundet?
