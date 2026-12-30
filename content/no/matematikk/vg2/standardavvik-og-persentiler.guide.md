## Hva måler standardavviket?
En typisk avstand fra gjennomsnittet. To kaffemaskiner fyller i snitt 200 ml. Den ene har standardavvik 2 ml, den andre 15 ml. Bare en av dem får stå.
!fn 170 230 0 0.2 10 0.05 (0.1995)*exp(-(x-200)^2/8) ~(0.0266)*exp(-(x-200)^2/450) | Samme gjennomsnitt, ulik spredning.
## Regn for hånd én gang
| x | x − 6 | (x − 6)² |
| 2 | −4 | 16 |
| 5 | −1 | 1 |
| 7 | 1 | 1 |
| 10 | 4 | 16 |
Gjennomsnitt 6. Sum av kvadratene 34. **Variansen** er 34 : 4 = 8,5, og standardavviket √8,5 ≈ 2,9. Summen av avvikene selv er alltid null, og derfor må vi kvadrere.
## n eller n − 1?
Har du *alle* verdiene, deler du på n. Har du bare et utvalg og vil anslå hele gruppa, deler du på n − 1. Regneark har begge: STDAV.P og STDAV.S. GeoGebra skriver σ og s.
## Fra frekvenstabell
Gang hvert kvadrat med frekvensen. For grupperte data bruker du klassemidten. Resultatet blir da en tilnærming.
::: Poengsummene
? 10 elever har 4 poeng, 20 har 5 og 10 har 6. Finn standardavviket.
Gjennomsnitt 5, i alt 40 elever
10 · 1 + 20 · 0 + 10 · 1 = 20
√(20 : 40) = √0,5
= Omtrent 0,71
:::
## Persentiler
90. persentil er verdien som 90 % ligger under eller på. Medianen er 50. persentil, kvartilene 25. og 75. Helsesykepleieren bruker persentilkurver for høyde. Et barn på 10. persentil er *ikke* sykt, bare lavere enn de fleste.
## Hva skjer når …
- alle får 5 ekstra: snittet øker 5, standardavviket er uendret.
- alt dobles: begge dobles.
## Hvem er best, relativt sett?
Regn z = {x − snitt//standardavvik}. Finn resultater i to øvelser, for eksempel lengde og 100 meter, for minst ti utøvere. Hvem har den mest imponerende enkeltprestasjonen? Drøft hvorfor det går an å sammenlikne sekunder og meter på denne måten.
