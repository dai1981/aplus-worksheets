## Tre spørsmål før du regner
1. Hvor mange valg må tas?
2. Kan det samme velges flere ganger?
3. Betyr rekkefølgen noe?
| Situasjon | Gjenta? | Rekkefølge? | Regn |
| pinkode med fire sifre | ja | ja | 10⁴ |
| pall med tre av åtte | nei | ja | 8 · 7 · 6 |
| to elevråd av ti | nei | nei | 10 · 9 : 2 |
## Hvorfor dele på to?
Velger du Ola og så Kari, er det samme par som Kari og så Ola. Hvert par er talt *to* ganger. Velger du tre, er hver gruppe talt 3 · 2 · 1 = 6 ganger. Derfor er tre av ti 720 : 6 = 120.
## Passord
Åtte små bokstaver: 29⁸ ≈ 5 · 10¹¹. Tolv: 29¹² ≈ 3,5 · 10¹⁷. Fire bokstaver til gjør det over 700 000 ganger vanskeligere å gjette. *Lengde* slår rare tegn. Men er passordet et vanlig ord, hjelper ikke regnestykket.
::: Norske bilskilt
? Et skilt har to bokstaver og fem sifre. Første siffer er ikke null. Bruk 20 tillatte bokstaver. Hvor mange skilt finnes?
20 · 20 · 9 · 10 · 10 · 10 · 10
400 · 90 000
= 36 000 000
:::
## Betingelser først
Fem personer på rad, men Ada og Bo må sitte sammen. Lim dem sammen til én: fire «ting» gir 24 rekkefølger. Ada og Bo kan bytte plass: 24 · 2 = 48.
Skal de *ikke* sitte sammen? 120 − 48 = 72.
## Fra å telle til å beregne sjanse
Hva er sannsynligheten for at Ada og Bo havner ved siden av hverandre tilfeldig? {48/120} = {2/5}.
## Program som teller for deg
```
antall = 0
for a i range(1, 7)
  for b i range(1, 7)
    hvis a + b == 9
      antall = antall + 1
skriv antall
```
Svaret er 4. Endre 9 til hver sum fra 2 til 12.
## Korteste vei i rutebyen
Gatene danner et rutenett. Du skal fire kvartaler øst og tre nord. Hvor mange korteste veier finnes? Begynn med 1 · 1, 2 · 1 og 2 · 2, og skriv antallet i hvert kryss. Hvordan finner du neste tall av de to forrige? Hvilket kjent talltrekant dukker opp?
