## Med og uten tilbakelegging
En pose har 4 grønne og 6 gule kuler. Du trekker to.
| | Med tilbakelegging | Uten |
| grønn, grønn | {4/10} · {4/10} = 0,16 | {4/10} · {3/9} ≈ 0,13 |
| gul, gul | {6/10} · {6/10} = 0,36 | {6/10} · {5/9} ≈ 0,33 |
| én av hver | 0,48 | ≈ 0,53 |
Uten tilbakelegging endres *både* teller og nevner i andre trekk. Kontroller at hver kolonne blir 1.
!tree start(grønn(grønn,gul),gul(grønn,gul)) | Gang langs greinene, legg sammen mellom dem.
## Og, eller
- **Og** betyr at begge skal skje. Gang når hendelsene er uavhengige.
- **Eller** betyr minst én av dem. Legg sammen, men trekk fra det du har telt to ganger.
P(hjerter *eller* konge) = {13/52} + {4/52} − {1/52} = {16/52}. Hjerterkongen var med begge steder.
## Minst én
P(minst én) = 1 − P(ingen). Fem prøver med 10 % sjanse hver: 1 − 0,9⁵ ≈ 0,41. Ikke 50 %.
::: Medisinsk test
? Av 1000 personer har 10 en sykdom. Testen slår ut hos alle de syke, men også hos 5 % av de friske. Du tester positivt. Hvor sannsynlig er det at du er syk?
Falske positive: 5 % av 990 ≈ 50
Positive i alt: 10 + 50 = 60
= {10/60}, omtrent 17 %
:::
Overraskende lavt! De friske er så mange at selv få feil blir flere enn de syke.
## Simuler
Er regningen vanskelig, kan maskinen prøve.
```
treff = 0
gjenta 10000 ganger
  a = tilfeldig tall 1 til 6
  b = tilfeldig tall 1 til 6
  hvis a == 6 eller b == 6
    treff = treff + 1
skriv treff / 10000
```
Den riktige verdien er {11/36} ≈ 0,306. Kjør programmet flere ganger. Hvor mye varierer svaret?
## Rettferdig spill?
To spillere kaster hver sin terning. A vinner hvis produktet er odde, B hvis det er partall. Er det rettferdig? Regn ut, og endre poengene slik at det blir det. Spill 40 runder, og se om det nye forslaget holder.
