## Hvor hører dette hjemme?
Komplekse tall står ikke i kompetansemålene for R2, men du møter dem i Matematikk X og i første semester på mange realfagsstudier. Har du kontroll på R1, er du klar.
## Et tall til siden
x² = −1 har ingen løsning på tallinja. Da *utvider* vi tallene, akkurat som da brøk og negative tall ble innført. Vi lager et tall i med i² = −1, og beholder alle vanlige regneregler.
!fn -4 5 -4 5 1 1 .z,3,2 .k,3,-2 .w,-2,1 | z = 3 + 2i, den konjugerte 3 − 2i og w = −2 + i. Realdelen langs x-aksen, imaginærdelen langs y-aksen.
## Regneartene
| Regneart | Eksempel |
| pluss | (3 + 2i) + (−2 + i) = 1 + 3i |
| gange | (3 + 2i)(−2 + i) = −6 + 3i − 4i + 2i² = −8 − i |
| konjugere | 3 + 2i blir 3 − 2i |
Den eneste nye regelen er at 2i² blir −2.
::: Divisjon
? {3 + 2i//1 − i}
Utvid med 1 + i
Telleren: 3 + 3i + 2i + 2i² = 1 + 5i
Nevneren: 1 − i² = 2
= {1/2} + {5/2}i
:::
Nevneren blir alltid reell, for (a + bi)(a − bi) = a² + b².
## Absoluttverdien
|z| = √(a² + b²) er avstanden til origo. |3 + 2i| = √13. Et komplekst tall kan ikke være «større» enn et annet, men det kan ligge lenger unna null.
## Potenser av i
i, −1, −i, 1, og så forfra. i²⁰²⁷: 2027 gir rest 3 ved deling på 4, altså −i.
## Andregradslikninger får alltid svar
x² − 4x + 13 = 0: x = {4 ± √(−36)//2} = 2 ± 3i. Løsningene er konjugerte, og summen er 4, akkurat som før.
## Fallgruver
√(−4) · √(−9) er 2i · 3i = −6, ikke √36 = 6. Regelen for produktet av røtter gjelder bare når tallene under rota ikke er negative. Skriv derfor alltid om til i før du ganger. Og imaginærdelen til 3 − 2i er −2, ikke −2i.
## Mandelbrotmengden
Velg et komplekst tall c. Start med z = 0, og gjenta z → z² + c. Holder tallene seg små, hører c til mengden. Skriv programmet, og farg punktene mellom −2 og 1 langs den reelle aksen. Zoom inn på kanten. Hva finner du der?
